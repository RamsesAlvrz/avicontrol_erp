
from rest_framework.routers import DefaultRouter
from .api_views import (
    EquipamientoViewSet,
    OrdenVentaViewSet,
    VeterinarioViewSet,
    LoteViewSet
)

router = DefaultRouter()

# Recursos de la Parte 1
router.register(
    'equipamientos',
    EquipamientoViewSet,
    basename='equipamiento'
)

# Lab 14: la ruta /api/ordenes/ pasa a la app ventas (órdenes B2B).
# Las órdenes históricas de la app granjas (Labs 07-08) se consultan aquí.
router.register(
    'ordenes-granja',
    OrdenVentaViewSet,
    basename='ordenventa'
)

# Recursos de la Parte 2
router.register(
    'veterinarios',
    VeterinarioViewSet,
    basename='veterinario'
)

router.register(
    'lotes',
    LoteViewSet,
    basename='lote'
)

urlpatterns = router.urls
