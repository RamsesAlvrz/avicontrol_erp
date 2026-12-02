from rest_framework import serializers

from .models import Cliente


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = ['id', 'razon_social', 'ruc', 'direccion', 'telefono', 'activo']  # el usuario vinculado no se expone

    def validate_ruc(self, value):
        """Regla: el RUC peruano tiene exactamente 11 dígitos (la unicidad la controla el modelo)."""
        value = value.strip()
        if not (value.isdigit() and len(value) == 11):
            raise serializers.ValidationError('El RUC debe tener exactamente 11 dígitos numéricos.')
        return value
