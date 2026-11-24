from django.db import models

# ==========================================================
# App `despachos` — Despachos y entregas
# Laboratorio 13 - Parte 2: proyecto integrador AviControl ERP (comercio B2B).
#
# En la Semana 13 solo se diseña la estructura: los modelos completos
# se escriben en la Semana 14. Entidades previstas:
#   - Despacho       -> orden de venta (1:1), transporte (FK), fecha programada, estado.
#   - (Usa el modelo Transporte de la app granjas: placa, conductor, capacidad.)
#
# Reglas de negocio que se validarán en Django (serializers / modelos):
#   - Solo se despacha una orden con pago confirmado.
#   - La carga del despacho no puede superar la capacidad del transporte.
# ==========================================================
