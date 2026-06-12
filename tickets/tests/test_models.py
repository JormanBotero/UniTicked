from django.test import TestCase
from django.contrib.auth import get_user_model
from ..models import Ticket

User = get_user_model()


class TicketModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser', password='pass123456',
            email='test@example.com'
        )

    def test_create_ticket_default_estado_abierto(self):
        ticket = Ticket.objects.create(
            ubicacion='Oficina 101',
            identificador_equipo='PC-001',
            descripcion='No enciende',
            reportado_por=self.user,
        )
        assert ticket.estado == Ticket.Estado.ABIERTO

    def test_str_shows_pk_equipo_and_estado(self):
        ticket = Ticket.objects.create(
            ubicacion='Oficina 101',
            identificador_equipo='PC-001',
            descripcion='No enciende',
            reportado_por=self.user,
        )
        assert 'Ticket #' in str(ticket)
        assert 'PC-001' in str(ticket)

    def test_nota_resolucion_default_empty(self):
        ticket = Ticket.objects.create(
            ubicacion='Oficina 101',
            identificador_equipo='PC-001',
            descripcion='No enciende',
            reportado_por=self.user,
        )
        assert ticket.nota_resolucion == ''

    def test_fecha_reporte_auto_now_add(self):
        from django.utils import timezone
        ticket = Ticket.objects.create(
            ubicacion='Oficina 101',
            identificador_equipo='PC-001',
            descripcion='No enciende',
            reportado_por=self.user,
        )
        assert ticket.fecha_reporte is not None
        now = timezone.now()
        delta = now - ticket.fecha_reporte
        assert delta.total_seconds() < 5

    def test_ordering_newest_first(self):
        t1 = Ticket.objects.create(
            ubicacion='A', identificador_equipo='PC-01',
            descripcion='Problema 1', reportado_por=self.user
        )
        t2 = Ticket.objects.create(
            ubicacion='B', identificador_equipo='PC-02',
            descripcion='Problema 2', reportado_por=self.user
        )
        tickets = list(Ticket.objects.all())
        assert tickets[0] == t2
        assert tickets[1] == t1
