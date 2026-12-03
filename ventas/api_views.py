import uuid
from decimal import Decimal

from django.db import transaction
from django.db.models import F
from rest_framework import filters, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import DetalleVenta, OrdenVenta, Pago, ProductoAvicola
from .serializers import CrearOrdenSerializer, OrdenVentaSerializer, ProductoAvicolaSerializer

# ==========================================================
# Controladores de ventas (Laboratorio 14 - Parte 2, Ejercicio 11)
# ==========================================================


class ProductoAvicolaViewSet(viewsets.ModelViewSet):
    queryset = ProductoAvicola.objects.all()
    serializer_class = ProductoAvicolaSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['categoria', 'descripcion']


class StockInsuficiente(Exception):
    """Interrumpe la transacción para que no quede nada a medias."""


class OrdenVentaViewSet(viewsets.ModelViewSet):
    """
    /api/ordenes/          GET listar (con ?search= y ?estado=) · POST crear (create propio)
    /api/ordenes/{id}/     GET ver · PATCH editar estado/observación · DELETE eliminar (solo PENDIENTE)
    /api/ordenes/{id}/pagar/  POST pago simulado -> estado PAGADO
    """

    serializer_class = OrdenVentaSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['numero', 'cliente__razon_social', 'cliente__ruc']
    http_method_names = ['get', 'post', 'patch', 'delete', 'head', 'options']

    def get_queryset(self):
        # select_related / prefetch_related: una sola consulta para cliente y pocas para el detalle.
        qs = OrdenVenta.objects.select_related('cliente').prefetch_related('detalles__producto', 'pagos')
        estado = self.request.query_params.get('estado')
        return qs.filter(estado=estado) if estado else qs

    def create(self, request, *args, **kwargs):
        """Registra la orden aplicando las reglas de negocio en el servidor."""
        entrada = CrearOrdenSerializer(data=request.data)
        entrada.is_valid(raise_exception=True)                 # 400 con el detalle del error
        datos = entrada.validated_data
        try:
            with transaction.atomic():                         # todo o nada
                orden = OrdenVenta.objects.create(cliente=datos['cliente'],
                                                  observacion=datos.get('observacion', ''))
                total = Decimal('0.00')
                for linea in datos['lineas']:
                    producto, jabas = linea['producto'], linea['cantidad_jabas']
                    # Descuento atómico en la BD: solo si hay stock suficiente.
                    if not ProductoAvicola.objects.filter(pk=producto.pk, stock_jabas__gte=jabas).update(
                            stock_jabas=F('stock_jabas') - jabas):
                        raise StockInsuficiente(
                            f'Stock insuficiente de jabas {producto.categoria}: '
                            f'hay {producto.stock_jabas} y se piden {jabas}.')
                    subtotal = producto.precio_jaba * jabas      # precio leído de la base de datos
                    DetalleVenta.objects.create(orden=orden, producto=producto, cantidad_jabas=jabas,
                                                precio_unitario=producto.precio_jaba, subtotal=subtotal)
                    total += subtotal
                orden.total = total                             # total calculado en Django
                orden.save(update_fields=['total'])
        except StockInsuficiente as error:
            return Response({'detalle': str(error)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(self.get_serializer(orden).data, status=status.HTTP_201_CREATED)

    def destroy(self, request, *args, **kwargs):
        """Solo se elimina una orden PENDIENTE y se devuelve su stock en la misma transacción."""
        orden = self.get_object()
        if orden.estado != OrdenVenta.PENDIENTE:
            return Response({'detalle': 'Solo se pueden eliminar órdenes pendientes de pago.'},
                            status=status.HTTP_400_BAD_REQUEST)
        with transaction.atomic():
            for d in orden.detalles.all():
                ProductoAvicola.objects.filter(pk=d.producto_id).update(stock_jabas=F('stock_jabas') + d.cantidad_jabas)
            orden.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(detail=True, methods=['post'])
    def pagar(self, request, pk=None):
        """Pago simulado: registra el Pago (monto = total del servidor) y pasa la orden a PAGADO."""
        orden = self.get_object()
        if orden.estado != OrdenVenta.PENDIENTE:
            return Response({'detalle': f'La orden ya está {orden.estado}.'}, status=status.HTTP_400_BAD_REQUEST)
        metodo = request.data.get('metodo', 'YAPE')
        if metodo not in dict(Pago.METODOS):
            return Response({'metodo': ['Método de pago no válido.']}, status=status.HTTP_400_BAD_REQUEST)
        with transaction.atomic():
            Pago.objects.create(orden=orden, monto=orden.total, metodo=metodo,
                                referencia=f'SIM-{uuid.uuid4().hex[:10].upper()}')
            orden.estado = OrdenVenta.PAGADO
            orden.save(update_fields=['estado'])
        # Se vuelve a leer la orden para que la respuesta incluya el pago recién creado.
        orden = self.get_queryset().get(pk=orden.pk)
        return Response(self.get_serializer(orden).data)
