from rest_framework import viewsets

from .models import Despacho
from .serializers import DespachoSerializer


class DespachoViewSet(viewsets.ModelViewSet):
    queryset = Despacho.objects.select_related('orden', 'transporte')
    serializer_class = DespachoSerializer
