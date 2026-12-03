from rest_framework import serializers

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
