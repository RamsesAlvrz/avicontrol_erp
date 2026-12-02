from django.db import transaction
from django.db.models import F
from rest_framework import serializers

from catalogo.models import Producto

from .models import Cliente, DetallePedido, Pago, Pedido

# Serializers de pedidos (Laboratorio 14 - Parte 1, Ejercicio 8)


class DetallePedidoSerializer(serializers.ModelSerializer):
    producto_nombre = serializers.CharField(source='producto.nombre', read_only=True)

    class Meta:
        model = DetallePedido
        fields = ['producto', 'producto_nombre', 'cantidad', 'precio_unitario', 'subtotal']


class PagoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pago
        fields = ['id', 'monto', 'metodo', 'estado', 'referencia', 'fecha']


class PedidoSerializer(serializers.ModelSerializer):
    """Lectura de un pedido con su detalle y sus pagos (todo de solo lectura)."""

    cliente_nombre = serializers.CharField(source='cliente.nombre', read_only=True)
    detalles = DetallePedidoSerializer(many=True, read_only=True)
    pagos = PagoSerializer(many=True, read_only=True)

    class Meta:
        model = Pedido
        fields = ['id', 'cliente', 'cliente_nombre', 'fecha', 'estado', 'total', 'detalles', 'pagos']
        read_only_fields = fields


class LineaPedidoSerializer(serializers.Serializer):
    """Una línea que envía React: solo el producto y la cantidad (nunca el precio)."""

    producto = serializers.IntegerField()
    cantidad = serializers.IntegerField(min_value=1)


class CrearPedidoSerializer(serializers.Serializer):
    """Datos de entrada para registrar un pedido."""

    cliente = serializers.PrimaryKeyRelatedField(queryset=Cliente.objects.all())
    lineas = LineaPedidoSerializer(many=True)

    def validate_lineas(self, value):
        if not value:
            raise serializers.ValidationError('El pedido debe tener al menos una línea.')
        return value


class PedidoCrearSerializer(serializers.Serializer):
    """
    Lab 15 - Ejercicio 6: alta de pedido validada en el servidor.
    React solo envía {"producto": id, "cantidad": n}. El cliente sale del usuario
    autenticado y el total lo calcula Django con el precio guardado en la base de datos.
    Cualquier campo extra (por ejemplo "total") se ignora.
    """

    producto = serializers.IntegerField()
    cantidad = serializers.IntegerField()

    def validate_cantidad(self, value):
        if not 1 <= value <= 20:
            raise serializers.ValidationError('La cantidad debe estar entre 1 y 20 unidades.')
        return value

    def validate_producto(self, value):
        producto = Producto.objects.filter(pk=value).first()
        if producto is None:
            raise serializers.ValidationError('El producto no existe.')
        if not producto.activo:
            raise serializers.ValidationError('El producto no está disponible.')
        return producto  # desde aquí se trabaja con el objeto, no con el id

    def validate(self, datos):
        if datos['producto'].stock < datos['cantidad']:
            raise serializers.ValidationError(
                {'cantidad': f"Stock insuficiente: quedan {datos['producto'].stock} unidades."})
        return datos

    def create(self, datos):
        cliente = self.context['cliente']
        producto, cantidad = datos['producto'], datos['cantidad']
        with transaction.atomic():
            # Descuento atómico: solo si todavía hay stock en el momento de guardar.
            if not Producto.objects.filter(pk=producto.pk, stock__gte=cantidad).update(stock=F('stock') - cantidad):
                raise serializers.ValidationError({'cantidad': 'El stock cambió; intenta de nuevo.'})
            subtotal = producto.precio * cantidad          # precio de la BD, no del navegador
            pedido = Pedido.objects.create(cliente=cliente, total=subtotal)
            DetallePedido.objects.create(pedido=pedido, producto=producto, cantidad=cantidad,
                                         precio_unitario=producto.precio, subtotal=subtotal)
        return pedido
