from django.db import models

from granjas.models import Transporte
from ventas.models import OrdenVenta

# ==========================================================
# App `despachos` — Entrega de las órdenes pagadas (Laboratorio 14 - Parte 2)
# ==========================================================


class Despacho(models.Model):
    """Una orden pagada se despacha una sola vez, en un transporte de la granja."""

    PROGRAMADO, EN_RUTA, ENTREGADO = 'PROGRAMADO', 'EN_RUTA', 'ENTREGADO'
    ESTADOS = [(PROGRAMADO, 'Programado'), (EN_RUTA, 'En ruta'), (ENTREGADO, 'Entregado')]

    # OneToOne + PROTECT: cada orden tiene como máximo un despacho y no se borra si ya fue despachada.
    orden = models.OneToOneField(OrdenVenta, on_delete=models.PROTECT, related_name='despacho')
    # PROTECT: no se puede borrar un vehículo con despachos registrados.
    transporte = models.ForeignKey(Transporte, on_delete=models.PROTECT, related_name='despachos')
    fecha_programada = models.DateField()
    estado = models.CharField(max_length=10, choices=ESTADOS, default=PROGRAMADO)

    class Meta:
        ordering = ['-fecha_programada']

    def __str__(self):
        return f'Despacho {self.orden.numero} - {self.transporte.placa}'
