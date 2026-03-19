from django.db import models


class Usuario(models.Model):
    """
    Modelo de Usuario para la billetera virtual.
    """
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    email = models.EmailField(unique=True, verbose_name="Correo Electrónico")
    saldo = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0.00,
        verbose_name="Saldo"
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    fecha_actualizacion = models.DateTimeField(auto_now=True, verbose_name="Última Actualización")

    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"
        ordering = ['-fecha_creacion']

    def __str__(self):
        return f"{self.nombre} ({self.email})"


class Transaccion(models.Model):
    """
    Modelo de Transacción para registrar movimientos de dinero.
    """
    TIPO_CHOICES = [
        ('ingreso', 'Ingreso'),
        ('egreso', 'Egreso'),
    ]

    monto = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        verbose_name="Monto"
    )
    fecha = models.DateTimeField(auto_now_add=True, verbose_name="Fecha")
    tipo = models.CharField(
        max_length=10,
        choices=TIPO_CHOICES,
        verbose_name="Tipo de Transacción"
    )
    usuario = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name='transacciones',
        verbose_name="Usuario"
    )
    descripcion = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name="Descripción"
    )

    class Meta:
        verbose_name = "Transacción"
        verbose_name_plural = "Transacciones"
        ordering = ['-fecha']

    def __str__(self):
        return f"{self.tipo.capitalize()} - ${self.monto} - {self.usuario.nombre}"

    def save(self, *args, **kwargs):
        """
        Al guardar una transacción, actualiza el saldo del usuario.
        """
        is_new = self.pk is None
        
        if is_new:
            # Nueva transacción: actualizar saldo
            if self.tipo == 'ingreso':
                self.usuario.saldo += self.monto
            elif self.tipo == 'egreso':
                self.usuario.saldo -= self.monto
            self.usuario.save()
        
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        """
        Al eliminar una transacción, revertir el saldo del usuario.
        """
        if self.tipo == 'ingreso':
            self.usuario.saldo -= self.monto
        elif self.tipo == 'egreso':
            self.usuario.saldo += self.monto
        self.usuario.save()
        
        super().delete(*args, **kwargs)
