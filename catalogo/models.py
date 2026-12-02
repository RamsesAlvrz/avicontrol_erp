from django.db import models

# ==========================================================
# App `catalogo` — Catálogo de la tienda de huevos AviControl (B2C)
# Laboratorio 14 - Parte 1, Ejercicio 2
#
# Cada clase es una TABLA de SQLite y cada atributo una COLUMNA:
#   models.CharField        -> varchar(n)
#   models.DecimalField     -> decimal (número exacto, para dinero)
#   models.PositiveIntegerField -> integer unsigned (CHECK >= 0)
#   models.BooleanField     -> bool
#   models.ForeignKey       -> columna <campo>_id (bigint) con FOREIGN KEY
# ==========================================================


class Categoria(models.Model):
    """Categoría comercial del huevo: EXTRA, GRANDE, MEDIANO..."""

    # varchar(50) NOT NULL UNIQUE: no puede haber dos categorías con el mismo nombre.
    nombre = models.CharField(max_length=50, unique=True)

    class Meta:
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    """Producto que se vende en la tienda (bandeja de 30 huevos, paquete de 15...)."""

    # varchar(100) NOT NULL
    nombre = models.CharField(max_length=100)
    # decimal(8,2) NOT NULL: dinero SIEMPRE con DecimalField, nunca float.
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    # integer unsigned NOT NULL CHECK (stock >= 0)
    stock = models.PositiveIntegerField(default=0)
    # bool NOT NULL: permite ocultar un producto sin borrarlo.
    activo = models.BooleanField(default=True)
    # bigint categoria_id NOT NULL REFERENCES catalogo_categoria(id)
    # PROTECT: no se puede borrar una categoría que todavía tiene productos.
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name='productos')

    class Meta:
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'
        ordering = ['id']

    def __str__(self):
        return f'{self.nombre} (S/ {self.precio})'
