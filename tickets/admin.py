from django.contrib import admin
from .models import Ticket


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = (
        'pk',
        'identificador_equipo',
        'ubicacion',
        'estado',
        'reportado_por',
        'fecha_reporte',
    )
    list_filter = ('estado', 'ubicacion')
    search_fields = (
        'identificador_equipo',
        'descripcion',
        'reportado_por__username',
    )
    readonly_fields = (
        'fecha_reporte',
        'fecha_actualizacion',
    )
