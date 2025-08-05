from django.utils import timezone
from django.db import models

class Caja(models.Model):
    created_at = models.DateField(
        verbose_name='Fecha de ingreso',
        default=timezone.now,
        blank=False,
        null=False
    )
    tipo = models.CharField(max_length=50, 
        choices=[
            ('ingreso', 'Ingreso'),
            ('gasto', 'Gasto'),
            ('cigarro', 'Cigarro'),
        ],
        blank=False,
        null=False
        )
    
    metodo_pago = models.CharField(
        max_length=10,
        choices=[
            ('efectivo', 'Efectivo'),
            ('debito', 'Débito'),
        ],
        blank=False,
        null=False
    )
    description = models.CharField(max_length=255, blank=True, null=True)
    monto = models.IntegerField()

    class Meta:
        verbose_name = 'Caja'
        verbose_name_plural = 'Cajas'

    def __str__(self):
        if self.created_at:
            return self.created_at.strftime('%d-%m-%Y')
        return 'Sin fecha'

