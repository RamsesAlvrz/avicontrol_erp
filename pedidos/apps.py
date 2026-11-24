"""
App `pedidos` — Pedidos de la tienda de huevos.

Laboratorio 13 - Parte 1: tienda en línea simple de huevos AviControl (B2C).
Registra la compra del cliente: el pedido (cabecera) y sus líneas (detalle).
El carrito vive en React; solo al confirmar se convierte en un pedido aquí.
"""
from django.apps import AppConfig


class PedidosConfig(AppConfig):
    # Tipo de clave primaria por defecto para los modelos de esta app.
    default_auto_field = "django.db.models.BigAutoField"
    # Nombre con el que se registra en INSTALLED_APPS (config/settings.py).
    name = "pedidos"
    # Nombre legible que se muestra en el panel y en el admin.
    verbose_name = "Pedidos de la tienda de huevos"
