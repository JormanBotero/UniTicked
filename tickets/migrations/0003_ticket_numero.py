from django.db import migrations, models


def backfill_numero(apps, schema_editor):
    Ticket = apps.get_model('tickets', 'Ticket')
    tickets = Ticket.objects.order_by('reportado_por_id', 'fecha_reporte')
    counts = {}
    for ticket in tickets:
        key = ticket.reportado_por_id
        counts[key] = counts.get(key, 0) + 1
        if ticket.numero == 0:
            Ticket.objects.filter(pk=ticket.pk).update(numero=counts[key])


class Migration(migrations.Migration):

    dependencies = [
        ('tickets', '0002_remove_ticket_asignado_a'),
    ]

    operations = [
        migrations.AddField(
            model_name='ticket',
            name='numero',
            field=models.PositiveIntegerField(default=0, editable=False, verbose_name='Número de ticket'),
            preserve_default=True,
        ),
        migrations.RunPython(backfill_numero, migrations.RunPython.noop),
    ]
