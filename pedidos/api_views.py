import uuid
from decimal import Decimal

from django.db import transaction
from django.db.models import F
from rest_framework import mixins, status, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.response import Response

from catalogo.models import Producto

from .models import DetallePedido, Pago, Pedido
from .serializers import CrearPedidoSerializer, PedidoCrearSerializer, PedidoSerializer

# ==========================================================
# Controladores de pedidos (Laboratorio 14 - Parte 1, Ejercicio 8)
# ==========================================================


class PedidoViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin,
                    mixins.CreateModelMixin, viewsets.GenericViewSet):
    """
    Lab 15 - Ejercicio 5: pedidos privados.
      GET  /api/pedidos/       -> solo los pedidos del usuario (el administrador ve todos)
      GET  /api/pedidos/{id}/  -> 404 si el pedido es de otro cliente
      POST /api/pedidos/       -> alta validada con PedidoCrearSerializer
    """

    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = Pedido.objects.select_related('cliente').prefetch_related('detalles__producto', 'pagos')
        if self.request.user.is_staff:
            return qs
        # Filtrar por el dueño: un pedido ajeno "no existe" para este usuario (404).
        return qs.filter(cliente__usuario=self.request.user)

    def get_serializer_class(self):
        return PedidoCrearSerializer if self.action == 'create' else PedidoSerializer

    def create(self, request, *args, **kwargs):
        cliente = getattr(request.user, 'cliente_tienda', None)
        if cliente is None:
            raise PermissionDenied('Tu usuario no tiene una ficha de cliente.')
        entrada = PedidoCrearSerializer(data=request.data, context={'cliente': cliente})
        entrada.is_valid(raise_exception=True)          # 400 con el detalle de cada regla
        pedido = entrada.save()
        return Response(PedidoSerializer(pedido).data, status=status.HTTP_201_CREATED)


class StockInsuficiente(Exception):
    """Se lanza dentro de la transacción para deshacer TODO el pedido."""


@api_view(['POST'])
@permission_classes([IsAdminUser])   # Lab 15: el alta con varias líneas y cliente explícito es solo para el administrador
def crear_pedido(request):
    """
    POST /api/pedidos/crear/  {"cliente": 1, "lineas": [{"producto": 1, "cantidad": 2}]}

    Reglas de negocio aplicadas en el servidor:
      1. El precio se toma de la base de datos (React solo envía producto y cantidad).
      2. El stock se descuenta con F() en la propia base de datos, solo si alcanza.
      3. Pedido + detalle + descuento de stock van en UNA transacción (todo o nada).
      4. El total lo calcula Django sumando los subtotales con Decimal.
    """
    entrada = CrearPedidoSerializer(data=request.data)
    entrada.is_valid(raise_exception=True)          # 400 si faltan datos o son inválidos
    datos = entrada.validated_data

    try:
        with transaction.atomic():
            pedido = Pedido.objects.create(cliente=datos['cliente'])
            total = Decimal('0.00')
            for linea in datos['lineas']:
                producto = Producto.objects.filter(pk=linea['producto'], activo=True).first()
                if producto is None:
                    raise StockInsuficiente(f"El producto {linea['producto']} no existe o no está activo.")
                cantidad = linea['cantidad']
                # UPDATE ... SET stock = stock - cantidad WHERE id = X AND stock >= cantidad
                # Si no se actualizó ninguna fila, no había stock suficiente.
                actualizados = Producto.objects.filter(pk=producto.pk, stock__gte=cantidad).update(
                    stock=F('stock') - cantidad
                )
                if actualizados == 0:
                    raise StockInsuficiente(
                        f'Stock insuficiente para {producto.nombre}: hay {producto.stock} y se piden {cantidad}.'
                    )
                subtotal = producto.precio * cantidad        # precio leído de la BD
                DetallePedido.objects.create(
                    pedido=pedido, producto=producto, cantidad=cantidad,
                    precio_unitario=producto.precio, subtotal=subtotal,
                )
                total += subtotal
            pedido.total = total
            pedido.save(update_fields=['total'])
    except StockInsuficiente as error:
        # La excepción salió del bloque atomic(): Django hizo ROLLBACK y el stock quedó igual.
        return Response({'detalle': str(error)}, status=status.HTTP_400_BAD_REQUEST)

    return Response(PedidoSerializer(pedido).data, status=status.HTTP_201_CREATED)


@api_view(['POST'])
def pagar_pedido(request, pk):
    """
    POST /api/pedidos/{id}/pagar/  {"metodo": "TARJETA"}

    Pago SIMULADO: en la Semana 16 este paso lo confirmará la pasarela real.
    Se registra el Pago con una referencia (nunca datos de tarjeta) y el pedido pasa a PAGADO.
    """
    try:
        pedido = Pedido.objects.get(pk=pk)
        # Lab 15: solo el dueño del pedido (o un administrador) puede pagarlo.
        if not request.user.is_staff and pedido.cliente.usuario_id != request.user.id:
            raise Pedido.DoesNotExist
    except Pedido.DoesNotExist:
        return Response({'detalle': 'El pedido no existe.'}, status=status.HTTP_404_NOT_FOUND)
    if pedido.estado != Pedido.PENDIENTE:
        return Response({'detalle': f'El pedido ya está {pedido.estado}.'}, status=status.HTTP_400_BAD_REQUEST)

    with transaction.atomic():
        Pago.objects.create(
            pedido=pedido,
            monto=pedido.total,                                   # el monto sale del servidor
            metodo=request.data.get('metodo', 'TARJETA'),
            referencia=f'SIM-{uuid.uuid4().hex[:10].upper()}',    # referencia simulada de la pasarela
        )
        pedido.estado = Pedido.PAGADO
        pedido.save(update_fields=['estado'])

    return Response(PedidoSerializer(pedido).data, status=status.HTTP_200_OK)
