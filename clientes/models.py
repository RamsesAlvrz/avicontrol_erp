from django.contrib.auth.models import User
from django.db import models

# ==========================================================
# App `clientes` — Clientes mayoristas de AviControl ERP (B2B)
# Laboratorio 14 - Parte 2, Ejercicio 10
# ==========================================================


class Cliente(models.Model):
    """Distribuidora, bodega o mercado que compra jabas de huevo a la granja."""

    razon_social = models.CharField(max_length=150)
    # RUC peruano: 11 dígitos y único (la regla de formato se valida en el serializer).
    ruc = models.CharField(max_length=11, unique=True)
    direccion = models.CharField(max_length=200)
    telefono = models.CharField(max_length=15, blank=True)
    activo = models.BooleanField(default=True)
    # Lab 15: usuario con el que el cliente mayorista inicia sesión para ver SOLO sus órdenes.
    # SET_NULL: si se elimina la cuenta, el cliente y su historial de ventas se conservan.
    usuario = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True,
                                   related_name='cliente_mayorista')

    class Meta:
        verbose_name = 'Cliente mayorista'
        verbose_name_plural = 'Clientes mayoristas'
        ordering = ['razon_social']

    def __str__(self):
        return f'{self.razon_social} ({self.ruc})'
