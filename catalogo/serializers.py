from rest_framework import serializers

from .models import Categoria, Producto

# ==========================================================
# Serializers del catálogo (Laboratorio 14 - Parte 1, Ejercicio 5)
# Un serializer traduce el modelo a JSON (para responder) y el JSON a
# modelo (para guardar), validando los datos que llegan del cliente.
# ==========================================================


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre']


class ProductoSerializer(serializers.ModelSerializer):
    # Campo de solo lectura para mostrar el nombre de la categoría junto al id.
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)

    class Meta:
        model = Producto
        fields = ['id', 'nombre', 'precio', 'stock', 'activo', 'categoria', 'categoria_nombre']

    def validate_precio(self, value):
        """Regla de negocio: el precio debe ser mayor que cero (si no, responde 400)."""
        if value <= 0:
            raise serializers.ValidationError('El precio debe ser mayor que cero.')
        return value
