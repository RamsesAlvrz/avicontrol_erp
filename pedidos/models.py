from django.contrib.auth.models import User
from django.db import models

from catalogo.models import Producto

# ==========================================================
# App `pedidos` — Pedidos y pagos de la tienda de huevos AviControl (B2C)
# Laboratorio 14 - Parte 1, Ejercicio 4
# El carrito vive en React; al confirmar se crea aquí un Pedido con su detalle.
# ==========================================================


class Cliente(models.Model):
    """Consumidor final que compra en la tienda."""

    nombre = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    # Lab 15: cada cliente inicia sesión con su propio usuario (contraseña con hash en auth_user).
    # CASCADE: si se elimina la cuenta, se elimina su ficha de cliente (los pedidos lo impiden con PROTECT).
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True, related_name='cliente_tienda')

    def __str__(self):
        return self.nombre


class Pedido(models.Model):
    """Cabecera del pedido. El total lo calcula SIEMPRE el servidor."""

    # choices: la base de datos guarda el código y Django muestra la etiqueta.
    PENDIENTE, PAGADO, ENTREGADO, CANCELADO = 'PENDIENTE', 'PAGADO', 'ENTREGADO', 'CANCELADO'
    ESTADOS = [
        (PENDIENTE, 'Pendiente de pago'),
        (PAGADO, 'Pagado'),
        (ENTREGADO, 'Entregado'),
        (CANCELADO, 'Cancelado'),
    ]

    # PROTECT: un cliente con pedidos no se borra (se perdería el historial de ventas).
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, related_name='pedidos')
    fecha = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=10, choices=ESTADOS, default=PENDIENTE)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    class Meta:
        ordering = ['-id']

    def __str__(self):
        return f'Pedido {self.id} - {self.cliente} - {self.estado}'


class DetallePedido(models.Model):
    """Una línea del pedido: qué producto, cuántas unidades y a qué precio."""

    # CASCADE: si se borra el pedido, sus líneas no tienen sentido sin él.
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='detalles')
    # PROTECT: no se puede borrar un producto que ya figura en pedidos.
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT, related_name='detalles')
    cantidad = models.PositiveIntegerField()
    # Precio copiado del catálogo en el momento de la compra (si luego cambia, el pedido no se altera).
    precio_unitario = models.DecimalField(max_digits=8, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f'{self.cantidad} x {self.producto.nombre}'


class Pago(models.Model):
    """Pago simulado del pedido (la pasarela real se integra en la Semana 16)."""

    METODOS = [('TARJETA', 'Tarjeta (pasarela)'), ('YAPE', 'Yape'), ('TRANSFERENCIA', 'Transferencia')]
    APROBADO, RECHAZADO = 'APROBADO', 'RECHAZADO'
    ESTADOS = [(APROBADO, 'Aprobado'), (RECHAZADO, 'Rechazado')]

    # PROTECT: un pedido con pagos registrados no se puede borrar.
    pedido = models.ForeignKey(Pedido, on_delete=models.PROTECT, related_name='pagos')
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    metodo = models.CharField(max_length=15, choices=METODOS, default='TARJETA')
    estado = models.CharField(max_length=10, choices=ESTADOS, default=APROBADO)
    # Solo la referencia que devuelve la pasarela; NUNCA el número de tarjeta ni el CVV.
    referencia = models.CharField(max_length=60)
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Pago {self.referencia} - S/ {self.monto}'
