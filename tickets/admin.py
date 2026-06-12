from django.contrib import admin
from .models import Ticket


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = (
        'numero',
        'identificador_equipo',
        'ubicacion',
        'estado',
        'reportado_por',
        'fecha_reporte',
    )
    list_filter = ('estado', 'ubicacion', 'reportado_por')
    list_editable = ('estado',)
    search_fields = (
        'identificador_equipo',
        'ubicacion',
        'descripcion',
        'reportado_por__username',
    )
    readonly_fields = (
        'fecha_reporte',
        'fecha_actualizacion',
    )
    fieldsets = (
        ('Equipo y Ubicación', {
            'fields': ('identificador_equipo', 'ubicacion')
        }),
        ('Descripción del problema', {
            'fields': ('descripcion',)
        }),
        ('Estado', {
            'fields': ('estado',)
        }),
        ('Resolución', {
            'fields': ('nota_resolucion',),
            'classes': ('wide',),
        }),
        ('Información del reporte', {
            'fields': ('reportado_por', 'fecha_reporte',
                       'fecha_actualizacion'),
            'classes': ('collapse',),
        }),
    )
