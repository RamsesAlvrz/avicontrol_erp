from rest_framework import viewsets

from ventas.permisos import EsAdministrador, EsPersonal

from .models import Despacho
from .serializers import DespachoSerializer


class DespachoViewSet(viewsets.ModelViewSet):
    queryset = Despacho.objects.select_related('orden', 'transporte')
    serializer_class = DespachoSerializer

    def get_permissions(self):
        # Lab 15: el personal programa despachos; solo el administrador los elimina.
        return [EsAdministrador()] if self.action == 'destroy' else [EsPersonal()]
