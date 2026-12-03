from django.db import models

# ==========================================================
# App `clientes` — Clientes comerciales
# Laboratorio 13 - Parte 2: proyecto integrador AviControl ERP (comercio B2B).
#
# En la Semana 13 solo se diseña la estructura: los modelos completos
# se escriben en la Semana 14. Entidades previstas:
#   - Cliente        -> razón social, RUC/DNI (único), dirección, teléfono, usuario (1:1).
#   - (En la Semana 14 se trasladará aquí el modelo Cliente que hoy vive en la app granjas.)
#
# Reglas de negocio que se validarán en Django (serializers / modelos):
#   - El RUC debe tener 11 dígitos y ser único.
#   - Un cliente solo puede consultar sus propios pedidos.
# ==========================================================
