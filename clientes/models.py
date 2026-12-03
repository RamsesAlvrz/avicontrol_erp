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

    class Meta:
        verbose_name = 'Cliente mayorista'
        verbose_name_plural = 'Clientes mayoristas'
        ordering = ['razon_social']

    def __str__(self):
        return f'{self.razon_social} ({self.ruc})'
