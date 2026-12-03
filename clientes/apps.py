"""
App `clientes` — Clientes comerciales.

Laboratorio 13 - Parte 2: proyecto integrador AviControl ERP (comercio B2B).
Gestiona a los compradores mayoristas: distribuidoras, bodegas y mercados que
compran jabas de huevo a la granja. Cada usuario cliente ve solo sus pedidos.
"""
from django.apps import AppConfig


class ClientesConfig(AppConfig):
    # Tipo de clave primaria por defecto para los modelos de esta app.
    default_auto_field = "django.db.models.BigAutoField"
    # Nombre con el que se registra en INSTALLED_APPS (config/settings.py).
    name = "clientes"
    # Nombre legible que se muestra en el panel y en el admin.
    verbose_name = "Clientes comerciales"
