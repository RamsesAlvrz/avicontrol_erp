from rest_framework import serializers

from ventas.models import OrdenVenta

from .models import Despacho


class DespachoSerializer(serializers.ModelSerializer):
    orden_numero = serializers.CharField(source='orden.numero', read_only=True)
    transporte_placa = serializers.CharField(source='transporte.placa', read_only=True)

    class Meta:
        model = Despacho
        fields = ['id', 'orden', 'orden_numero', 'transporte', 'transporte_placa', 'fecha_programada', 'estado']

    def validate_orden(self, value):
        """Regla: solo se despacha una orden que ya fue pagada."""
        if value.estado != OrdenVenta.PAGADO:
            raise serializers.ValidationError('Solo se pueden despachar órdenes en estado PAGADO.')
        return value
