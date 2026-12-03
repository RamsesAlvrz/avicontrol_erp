from django.db import models

# ==========================================================
# App `catalogo` — Catálogo de la tienda de huevos
# Laboratorio 13 - Parte 1: tienda en línea simple de huevos AviControl (B2C).
#
# En la Semana 13 solo se diseña la estructura: los modelos completos
# se escriben en la Semana 14. Entidades previstas:
#   - CategoriaHuevo  -> EXTRA, GRANDE, MEDIANO (nombre, descripción).
#   - ProductoHuevo   -> bandeja de 30 unidades: nombre, categoría (FK),
#                          precio (DecimalField), stock (PositiveIntegerField), activo.
#
# Reglas de negocio que se validarán en Django (serializers / modelos):
#   - El precio debe ser mayor que cero y se lee de la base de datos, nunca del navegador.
#   - Solo se muestran productos activos y con stock mayor que cero.
# ==========================================================
