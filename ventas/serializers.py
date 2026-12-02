from rest_framework import serializers

from clientes.models import Cliente

from .models import DetalleVenta, OrdenVenta, Pago, ProductoAvicola

# ==========================================================
# Serializers de ventas (Laboratorio 14 - Parte 2, Ejercicio 11)
# ==========================================================


class ProductoAvicolaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductoAvicola
        fields = ['id', 'categoria', 'descripcion', 'precio_jaba', 'stock_jabas', 'activo']

    def validate_precio_jaba(self, value):
        """Regla: el precio por jaba debe ser mayor que cero."""
        if value <= 0:
            raise serializers.ValidationError('El precio por jaba debe ser mayor que cero.')
        return value


class DetalleVentaSerializer(serializers.ModelSerializer):
    producto_descripcion = serializers.CharField(source='producto.descripcion', read_only=True)

    class Meta:
        model = DetalleVenta
        fields = ['id', 'producto', 'producto_descripcion', 'cantidad_jabas', 'precio_unitario', 'subtotal']


class PagoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pago
        fields = ['id', 'monto', 'metodo', 'referencia', 'fecha']


class OrdenVentaSerializer(serializers.ModelSerializer):
    """Lectura y edición de la orden. Lo calculado por el servidor es de solo lectura."""

    cliente_razon_social = serializers.CharField(source='cliente.razon_social', read_only=True)
    cliente_ruc = serializers.CharField(source='cliente.ruc', read_only=True)
    detalles = DetalleVentaSerializer(many=True, read_only=True)
    pagos = PagoSerializer(many=True, read_only=True)

    class Meta:
        model = OrdenVenta
        fields = ['id', 'numero', 'cliente', 'cliente_razon_social', 'cliente_ruc', 'fecha',
                  'estado', 'total', 'observacion', 'detalles', 'pagos']
        # El número, la fecha, el total y el cliente no se pueden cambiar desde React.
        read_only_fields = ['numero', 'cliente', 'fecha', 'total']

    def validate_estado(self, value):
        """Regla: una orden cancelada o entregada ya no cambia de estado."""
        if self.instance and self.instance.estado in (OrdenVenta.CANCELADO, OrdenVenta.ENTREGADO):
            raise serializers.ValidationError(f'La orden ya está {self.instance.estado} y no se puede modificar.')
        return value


class LineaVentaSerializer(serializers.Serializer):
    producto = serializers.PrimaryKeyRelatedField(queryset=ProductoAvicola.objects.filter(activo=True))
    cantidad_jabas = serializers.IntegerField(min_value=1, max_value=500)


class CrearOrdenSerializer(serializers.Serializer):
    """Entrada para registrar una orden: cliente y líneas (React nunca envía precios ni total)."""

    cliente = serializers.PrimaryKeyRelatedField(queryset=Cliente.objects.filter(activo=True))
    lineas = LineaVentaSerializer(many=True)
    observacion = serializers.CharField(max_length=200, required=False, allow_blank=True)

    def validate_lineas(self, value):
        """Regla: al menos una línea y sin productos repetidos."""
        if not value:
            raise serializers.ValidationError('La orden debe tener al menos una línea.')
        ids = [linea['producto'].id for linea in value]
        if len(ids) != len(set(ids)):
            raise serializers.ValidationError('Un producto no puede repetirse en la misma orden.')
        return value
