from django.db import models
from django.conf import settings


class Ticket(models.Model):

    class Estado(models.TextChoices):
        ABIERTO = 'abierto', 'Abierto'
        EN_PROGRESO = 'en_progreso', 'En Progreso'
        RESUELTO = 'resuelto', 'Resuelto'

    numero = models.PositiveIntegerField(
        default=0,
        editable=False,
        verbose_name='Número de ticket',
    )
    ubicacion = models.CharField(
        max_length=100,
        verbose_name='Ubicación',
    )
    identificador_equipo = models.CharField(
        max_length=50,
        verbose_name='Identificador del equipo',
    )
    descripcion = models.TextField(
        verbose_name='Descripción del problema',
    )
    fecha_reporte = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Fecha de reporte',
    )
    estado = models.CharField(
        max_length=15,
        choices=Estado.choices,
        default=Estado.ABIERTO,
        verbose_name='Estado',
    )
    fecha_actualizacion = models.DateTimeField(
        auto_now=True,
        verbose_name='Última actualización',
    )
    reportado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='tickets_reportados',
        verbose_name='Reportado por',
    )
    nota_resolucion = models.TextField(
        blank=True,
        verbose_name='Nota de resolución',
    )

    def save(self, *args, **kwargs):
        if not self.numero:
            ultimo = Ticket.objects.filter(
                reportado_por=self.reportado_por
            ).aggregate(models.Max('numero'))['numero__max']
            self.numero = (ultimo or 0) + 1
        super().save(*args, **kwargs)

    def __str__(self):
        return (
            f"Ticket #{self.numero} - "
            f"{self.identificador_equipo} "
            f"({self.get_estado_display()})"
        )

    class Meta:
        verbose_name = 'Ticket'
        verbose_name_plural = 'Tickets'
        ordering = ['-fecha_reporte']
