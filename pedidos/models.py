from django.db import models

# ==========================================================
# App `pedidos` — Pedidos de la tienda de huevos
# Laboratorio 13 - Parte 1: tienda en línea simple de huevos AviControl (B2C).
#
# En la Semana 13 solo se diseña la estructura: los modelos completos
# se escriben en la Semana 14. Entidades previstas:
#   - Pedido         -> cliente, fecha, estado (PENDIENTE, PAGADO, ENVIADO, ENTREGADO), total.
#   - DetallePedido  -> pedido (FK), producto (FK a catalogo.ProductoHuevo), cantidad,
#                         precio_unitario copiado del catálogo en el momento de la compra.
#
# Reglas de negocio que se validarán en Django (serializers / modelos):
#   - La cantidad pedida no puede superar el stock (se valida en Django, no solo en React).
#   - El pedido y su descuento de stock se guardan en una sola transacción (todo o nada).
#   - Los montos usan DecimalField, nunca float.
# ==========================================================
