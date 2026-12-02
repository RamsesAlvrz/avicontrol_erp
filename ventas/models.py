from django.contrib.auth.models import User
from django.db import models

from clientes.models import Cliente

# ==========================================================
# App `ventas` — Ventas B2B de jabas de huevo (Laboratorio 14 - Parte 2)
#   ProductoAvicola : catálogo mayorista (precio por jaba y stock)
#   OrdenVenta      : ENTIDAD PRINCIPAL (cabecera de la venta)
#   DetalleVenta    : DETALLE de la orden (una línea por producto)
#   Pago            : pago registrado de la orden (simulado hasta la Semana 16)
# ==========================================================


class ProductoAvicola(models.Model):
    """Jaba de huevo por categoría (1 jaba = 360 huevos = 12 bandejas de 30)."""

    CATEGORIAS = [('EXTRA', 'Extra'), ('GRANDE', 'Grande'), ('MEDIANO', 'Mediano'), ('PEQUENO', 'Pequeño')]

    categoria = models.CharField(max_length=10, choices=CATEGORIAS, unique=True)
    descripcion = models.CharField(max_length=150)
    precio_jaba = models.DecimalField(max_digits=8, decimal_places=2)    # dinero: Decimal, nunca float
    stock_jabas = models.PositiveIntegerField(default=0)                 # nunca negativo (CHECK >= 0)
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Producto avícola'
        verbose_name_plural = 'Productos avícolas'
        ordering = ['id']

    def __str__(self):
        return f'Jaba {self.get_categoria_display()} - S/ {self.precio_jaba}'


class OrdenVenta(models.Model):
    """Orden de venta a un cliente mayorista: entidad principal del módulo comercial."""

    PENDIENTE, PAGADO, EN_RUTA, ENTREGADO, CANCELADO = 'PENDIENTE', 'PAGADO', 'EN_RUTA', 'ENTREGADO', 'CANCELADO'
    ESTADOS = [
        (PENDIENTE, 'Pendiente de pago'),
        (PAGADO, 'Pagado'),
        (EN_RUTA, 'En ruta'),
        (ENTREGADO, 'Entregado'),
        (CANCELADO, 'Cancelado'),
    ]

    # Número correlativo legible (OV-000001); lo genera el servidor, nunca el cliente.
    numero = models.CharField(max_length=12, unique=True, editable=False)
    # PROTECT: un cliente con órdenes no se puede borrar (se perdería el historial de ventas).
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, related_name='ordenes')
    fecha = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=10, choices=ESTADOS, default=PENDIENTE)
    total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    observacion = models.CharField(max_length=200, blank=True)
    # Lab 15: usuario que registró la orden. Lo asigna el servidor con request.user (nunca React).
    # PROTECT: no se puede borrar un usuario que tiene ventas registradas (auditoría).
    registrado_por = models.ForeignKey(User, on_delete=models.PROTECT, null=True, blank=True,
                                       related_name='ordenes_registradas')

    class Meta:
        verbose_name = 'Orden de venta'
        verbose_name_plural = 'Órdenes de venta'
        ordering = ['-id']

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if not self.numero:  # el número depende del id, que existe recién después de guardar
            self.numero = f'OV-{self.id:06d}'
            super().save(update_fields=['numero'])

    def __str__(self):
        return f'{self.numero} - {self.cliente.razon_social}'


class DetalleVenta(models.Model):
    """Línea de la orden: producto, jabas, precio tomado del catálogo y subtotal."""

    # CASCADE: las líneas no existen sin su orden.
    orden = models.ForeignKey(OrdenVenta, on_delete=models.CASCADE, related_name='detalles')
    # PROTECT: un producto que ya se vendió no se puede borrar (se desactiva con activo=False).
    producto = models.ForeignKey(ProductoAvicola, on_delete=models.PROTECT, related_name='detalles')
    cantidad_jabas = models.PositiveIntegerField()
    precio_unitario = models.DecimalField(max_digits=8, decimal_places=2)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f'{self.cantidad_jabas} jabas {self.producto.categoria}'


class Pago(models.Model):
    """Pago de la orden. Solo se guarda la referencia de la operación, nunca datos de tarjeta."""

    METODOS = [('YAPE', 'Yape'), ('TRANSFERENCIA', 'Transferencia'), ('EFECTIVO', 'Efectivo'), ('TARJETA', 'Tarjeta (pasarela)')]

    # PROTECT: una orden con pagos no se puede borrar.
    orden = models.ForeignKey(OrdenVenta, on_delete=models.PROTECT, related_name='pagos')
    monto = models.DecimalField(max_digits=12, decimal_places=2)
    metodo = models.CharField(max_length=15, choices=METODOS)
    referencia = models.CharField(max_length=60)
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.orden.numero} - {self.metodo} - S/ {self.monto}'
