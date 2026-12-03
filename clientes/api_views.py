from rest_framework import filters, viewsets

from ventas.permisos import EsAdministrador, EsPersonal

from .models import Cliente
from .serializers import ClienteSerializer


class ClienteViewSet(viewsets.ModelViewSet):
    """CRUD de clientes mayoristas con búsqueda por razón social o RUC."""

    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['razon_social', 'ruc']

    def get_permissions(self):
        # Lab 15: el personal consulta clientes; solo el administrador los crea, edita o elimina.
        if self.action in ('list', 'retrieve'):
            return [EsPersonal()]
        return [EsAdministrador()]
