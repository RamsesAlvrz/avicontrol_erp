"""
App `despachos` — Despachos y entregas.

Laboratorio 13 - Parte 2: proyecto integrador AviControl ERP (comercio B2B).
Organiza la entrega de las órdenes pagadas: qué transporte las lleva y en qué
estado está cada entrega.
"""
from django.apps import AppConfig


class DespachosConfig(AppConfig):
    # Tipo de clave primaria por defecto para los modelos de esta app.
    default_auto_field = "django.db.models.BigAutoField"
    # Nombre con el que se registra en INSTALLED_APPS (config/settings.py).
    name = "despachos"
    # Nombre legible que se muestra en el panel y en el admin.
    verbose_name = "Despachos y entregas"
