from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Ticket
from .forms import TicketForm


def redirigir_admin(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.is_staff:
            return redirect('/admin/')
        return view_func(request, *args, **kwargs)
    return wrapper


@login_required
@redirigir_admin
def dashboard(request):
    if request.user.es_tecnico():
        tickets = Ticket.objects.select_related('reportado_por').all()
    else:
        tickets = Ticket.objects.filter(
            reportado_por=request.user
        ).select_related('reportado_por')

    return render(
        request,
        'tickets/dashboard.html',
        {'tickets': tickets}
    )


@login_required
@redirigir_admin
def crear_ticket(request):
    if not request.user.es_estandar():
        messages.error(
            request,
            'Solo los usuarios estándar pueden crear tickets.'
        )
        return redirect('tickets:dashboard')

    if request.method == 'POST':
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.reportado_por = request.user
            ticket.save()
            messages.success(request, 'Ticket creado exitosamente.')
            return redirect('tickets:detalle', pk=ticket.pk)
    else:
        form = TicketForm()

    return render(
        request,
        'tickets/crear_ticket.html',
        {'form': form}
    )


@login_required
@redirigir_admin
def detalle_ticket(request, pk):
    ticket = get_object_or_404(
        Ticket.objects.select_related('reportado_por'),
        pk=pk,
    )

    if request.user.es_estandar() and ticket.reportado_por != request.user:
        messages.error(
            request,
            'No tienes permiso para ver este ticket.'
        )
        return redirect('tickets:dashboard')

    if request.method == 'POST' and request.user.es_tecnico():
        estado = request.POST.get('estado')

        if estado in dict(Ticket.Estado.choices):
            ticket.estado = estado

            if estado == Ticket.Estado.RESUELTO:
                ticket.nota_resolucion = request.POST.get(
                    'nota_resolucion',
                    ''
                )

            ticket.save()

            messages.success(
                request,
                f'Ticket actualizado a "{ticket.get_estado_display()}".'
            )

        return redirect('tickets:detalle', pk=ticket.pk)

    return render(
        request,
        'tickets/detalle_ticket.html',
        {'ticket': ticket}
    )
