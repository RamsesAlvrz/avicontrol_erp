"""
App `catalogo` — Catálogo de la tienda de huevos.

Laboratorio 13 - Parte 1: tienda en línea simple de huevos AviControl (B2C).
Publica los productos que el visitante puede ver y comprar: bandejas de
huevo por categoría (EXTRA, GRANDE, MEDIANO) con su precio y stock.
"""
from django.apps import AppConfig


class CatalogoConfig(AppConfig):
    # Tipo de clave primaria por defecto para los modelos de esta app.
    default_auto_field = "django.db.models.BigAutoField"
    # Nombre con el que se registra en INSTALLED_APPS (config/settings.py).
    name = "catalogo"
    # Nombre legible que se muestra en el panel y en el admin.
    verbose_name = "Catálogo de la tienda de huevos"
