from rest_framework import filters, viewsets
from rest_framework.permissions import AllowAny, IsAdminUser

from .models import Categoria, Producto
from .serializers import CategoriaSerializer, ProductoSerializer

# ==========================================================
# Controladores (ViewSets) del catálogo (Laboratorio 14 - Parte 1, Ejercicio 5)
# En Django el "controlador" se llama view: recibe la petición HTTP, decide
# qué hacer según el método y devuelve la respuesta.
# ==========================================================


class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class ProductoViewSet(viewsets.ModelViewSet):
    """CRUD completo de productos: list, retrieve, create, update, partial_update, destroy."""

    # select_related evita el problema N+1 al leer categoria.nombre (Lab 07).
    queryset = Producto.objects.select_related('categoria').all()
    serializer_class = ProductoSerializer
    # Búsqueda: /api/productos/?search=extra filtra por nombre o por categoría.
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nombre', 'categoria__nombre']
    ordering_fields = ['precio', 'stock', 'nombre']

    def get_permissions(self):
        """Lab 15: ver el catálogo es público; crear, editar y eliminar solo un administrador."""
        if self.action in ('list', 'retrieve'):
            return [AllowAny()]
        return [IsAdminUser()]
