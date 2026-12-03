from django.db import models

# ==========================================================
# App `ventas` — Ventas y pedidos B2B
# Laboratorio 13 - Parte 2: proyecto integrador AviControl ERP (comercio B2B).
#
# En la Semana 13 solo se diseña la estructura: los modelos completos
# se escriben en la Semana 14. Entidades previstas:
#   - OrdenVenta     -> ENTIDAD PRINCIPAL: cliente (FK), número de comprobante, fecha,
#                         estado de entrega, monto total.
#   - DetalleVenta   -> DETALLE: orden (FK), producción de huevo (FK), cantidad de jabas,
#                         precio unitario y subtotal.
#   - Pago           -> orden (FK), método (transferencia, Yape, efectivo), monto, fecha.
#   - (Se apoya en ProduccionHuevo de la app granjas para el stock de jabas.)
#
# Reglas de negocio que se validarán en Django (serializers / modelos):
#   - La cantidad de jabas no puede superar el stock disponible.
#   - El monto total se calcula en Django sumando los subtotales (no se confía en React).
#   - La orden y el descuento de stock se registran con transaction.atomic.
# ==========================================================
