from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter

from config.api_auth import cerrar_sesion, yo

from catalogo.api_views import CategoriaViewSet, ProductoViewSet
from clientes.api_views import ClienteViewSet
from despachos.api_views import DespachoViewSet
from granjas.api_urls import router as granjas_router
from pedidos.api_views import PedidoViewSet, crear_pedido, pagar_pedido
from ventas.api_views import OrdenVentaViewSet, ProductoAvicolaViewSet

# ==========================================================
# Rutas de la API con un router (Laboratorio 14 - Ejercicio 6)
# router.register('productos', ProductoViewSet) genera automáticamente:
#   GET    /api/productos/        -> list      (listar)
#   POST   /api/productos/        -> create    (crear)
#   GET    /api/productos/{id}/   -> retrieve  (ver uno)
#   PUT/PATCH /api/productos/{id}/ -> update / partial_update (editar)
#   DELETE /api/productos/{id}/   -> destroy   (eliminar)
# ==========================================================
router = DefaultRouter()
# Parte 1: tienda de huevos (B2C)
router.register('categorias', CategoriaViewSet, basename='categoria')
router.register('productos', ProductoViewSet, basename='producto')
router.register('pedidos', PedidoViewSet, basename='pedido')
# Parte 2: proyecto integrador AviControl ERP (ventas B2B)
router.register('clientes', ClienteViewSet, basename='cliente')
router.register('productos-avicolas', ProductoAvicolaViewSet, basename='producto-avicola')
router.register('ordenes', OrdenVentaViewSet, basename='orden')
router.register('despachos', DespachoViewSet, basename='despacho')
# Se suman las rutas de la app granjas (Labs 08-12) para que /api/ las liste todas.
router.registry.extend(granjas_router.registry)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('granjas/', include(('granjas.urls', 'granjas'), namespace='granjas')),

    # Lab 15: inicio de sesión con token (verifica el hash y devuelve {"token": "..."}).
    path('api/login/', obtain_auth_token, name='api-login'),
    path('api/me/', yo, name='api-me'),
    path('api/logout/', cerrar_sesion, name='api-logout'),

    # Operaciones de negocio del pedido (Lab 14, Ejercicio 8): van antes del router.
    path('api/pedidos/crear/', crear_pedido, name='crear-pedido'),
    path('api/pedidos/<int:pk>/pagar/', pagar_pedido, name='pagar-pedido'),

    # Toda la API REST queda bajo /api/
    path('api/', include(router.urls)),

    # Redirección principal al módulo web de granjas
    path('', RedirectView.as_view(pattern_name='granjas:granja_list', permanent=False)),
]
