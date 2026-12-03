"""
App `ventas` — Ventas y pedidos B2B.

Laboratorio 13 - Parte 2: proyecto integrador AviControl ERP (comercio B2B).
Módulo central del comercio: la orden de venta (entidad principal) con sus
detalles, el descuento del stock de jabas y el registro del pago.
"""
from django.apps import AppConfig


class VentasConfig(AppConfig):
    # Tipo de clave primaria por defecto para los modelos de esta app.
    default_auto_field = "django.db.models.BigAutoField"
    # Nombre con el que se registra en INSTALLED_APPS (config/settings.py).
    name = "ventas"
    # Nombre legible que se muestra en el panel y en el admin.
    verbose_name = "Ventas y pedidos B2B"
