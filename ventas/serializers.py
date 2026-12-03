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
    # Lab 15: solo el nombre de usuario de quien registró (nunca datos de su cuenta ni su contraseña).
    registrado_por = serializers.CharField(source='registrado_por.username', read_only=True, default=None)

    # Lab 15: cambios de estado permitidos (lo que no está aquí responde 400).
    TRANSICIONES = {
        OrdenVenta.PENDIENTE: {OrdenVenta.CANCELADO},          # pasar a PAGADO solo con /pagar/
        OrdenVenta.PAGADO: {OrdenVenta.EN_RUTA, OrdenVenta.CANCELADO},
        OrdenVenta.EN_RUTA: {OrdenVenta.ENTREGADO},
        OrdenVenta.ENTREGADO: set(),
        OrdenVenta.CANCELADO: set(),
    }

    class Meta:
        model = OrdenVenta
        fields = ['id', 'numero', 'cliente', 'cliente_razon_social', 'cliente_ruc', 'fecha',
                  'estado', 'total', 'observacion', 'registrado_por', 'detalles', 'pagos']
        # Lo calcula o lo fija el servidor: React no puede cambiarlo.
        read_only_fields = ['numero', 'cliente', 'fecha', 'total', 'registrado_por']

    def validate_estado(self, value):
        """Regla 1: solo se permiten las transiciones de TRANSICIONES."""
        if self.instance and value != self.instance.estado:
            permitidos = self.TRANSICIONES[self.instance.estado]
            if value not in permitidos:
                destino = ', '.join(sorted(permitidos)) or 'ninguno (estado final)'
                raise serializers.ValidationError(
                    f'No se puede pasar de {self.instance.estado} a {value}. Permitido: {destino}.')
        return value

    def validate_observacion(self, value):
        """Regla 2: la observación se guarda sin espacios sobrantes y con un máximo de 200 caracteres."""
        value = value.strip()
        if len(value) > 200:
            raise serializers.ValidationError('La observación admite como máximo 200 caracteres.')
        return value


class LineaVentaSerializer(serializers.Serializer):
    producto = serializers.PrimaryKeyRelatedField(queryset=ProductoAvicola.objects.filter(activo=True))
    cantidad_jabas = serializers.IntegerField(min_value=1, max_value=500)


class CrearOrdenSerializer(serializers.Serializer):
    """Entrada para registrar una orden: cliente y líneas (React nunca envía precios ni total)."""

    cliente = serializers.PrimaryKeyRelatedField(queryset=Cliente.objects.all())
    lineas = LineaVentaSerializer(many=True)
    observacion = serializers.CharField(max_length=200, required=False, allow_blank=True)

    def validate_cliente(self, value):
        """Regla 3: no se registran órdenes para un cliente desactivado."""
        if not value.activo:
            raise serializers.ValidationError('El cliente está desactivado.')
        return value

    def validate_lineas(self, value):
        """Regla 4: al menos una línea y sin productos repetidos."""
        if not value:
            raise serializers.ValidationError('La orden debe tener al menos una línea.')
        ids = [linea['producto'].id for linea in value]
        if len(ids) != len(set(ids)):
            raise serializers.ValidationError('Un producto no puede repetirse en la misma orden.')
        return value
