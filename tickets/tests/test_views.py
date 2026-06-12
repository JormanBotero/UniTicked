from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from ..models import Ticket

User = get_user_model()


class DashboardViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.url = reverse('tickets:dashboard')
        self.estandar = User.objects.create_user(
            username='estandar', password='pass123456',
            email='estandar@example.com'
        )
        self.tecnico = User.objects.create_user(
            username='tecnico', password='pass123456',
            email='tecnico@example.com', rol=User.Rol.TECNICO
        )
        Ticket.objects.create(
            ubicacion='A', identificador_equipo='PC-01',
            descripcion='Problema 1', reportado_por=self.estandar
        )
        Ticket.objects.create(
            ubicacion='B', identificador_equipo='PC-02',
            descripcion='Problema 2', reportado_por=self.tecnico
        )

    def test_without_login_redirects(self):
        response = self.client.get(self.url)
        self.assertRedirects(
            response, f'/accounts/login/?next={self.url}'
        )

    def test_estandar_sees_only_own_tickets(self):
        self.client.login(username='estandar', password='pass123456')
        response = self.client.get(self.url)
        assert response.status_code == 200
        assert len(response.context['tickets']) == 1

    def test_tecnico_sees_all_tickets(self):
        self.client.login(username='tecnico', password='pass123456')
        response = self.client.get(self.url)
        assert response.status_code == 200
        assert len(response.context['tickets']) == 2

    def test_uses_correct_template(self):
        self.client.login(username='estandar', password='pass123456')
        response = self.client.get(self.url)
        self.assertTemplateUsed(response, 'tickets/dashboard.html')


class CrearTicketViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.url = reverse('tickets:crear')
        self.estandar = User.objects.create_user(
            username='estandar', password='pass123456',
            email='estandar@example.com'
        )
        self.tecnico = User.objects.create_user(
            username='tecnico', password='pass123456',
            email='tecnico@example.com', rol=User.Rol.TECNICO
        )

    def test_without_login_redirects(self):
        response = self.client.get(self.url)
        self.assertRedirects(
            response, f'/accounts/login/?next={self.url}'
        )

    def test_tecnico_redirected(self):
        self.client.login(username='tecnico', password='pass123456')
        response = self.client.get(self.url)
        self.assertRedirects(response, reverse('tickets:dashboard'))

    def test_estandar_creates_ticket(self):
        self.client.login(username='estandar', password='pass123456')
        response = self.client.post(self.url, {
            'ubicacion': 'Oficina 101',
            'identificador_equipo': 'PC-001',
            'descripcion': 'No enciende',
        })
        assert Ticket.objects.count() == 1
        ticket = Ticket.objects.first()
        assert ticket.reportado_por == self.estandar
        self.assertRedirects(
            response, reverse('tickets:detalle', args=[ticket.pk])
        )


class DetalleTicketViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.estandar = User.objects.create_user(
            username='estandar', password='pass123456',
            email='estandar@example.com'
        )
        self.other = User.objects.create_user(
            username='other', password='pass123456',
            email='other@example.com'
        )
        self.tecnico = User.objects.create_user(
            username='tecnico', password='pass123456',
            email='tecnico@example.com', rol=User.Rol.TECNICO
        )
        self.ticket = Ticket.objects.create(
            ubicacion='A', identificador_equipo='PC-01',
            descripcion='Problema', reportado_por=self.estandar,
        )
        self.url = reverse('tickets:detalle', args=[self.ticket.pk])

    def test_without_login_redirects(self):
        response = self.client.get(self.url)
        self.assertRedirects(
            response, f'/accounts/login/?next={self.url}'
        )

    def test_owner_sees_ticket(self):
        self.client.login(username='estandar', password='pass123456')
        response = self.client.get(self.url)
        assert response.status_code == 200
        self.assertTemplateUsed(response, 'tickets/detalle_ticket.html')

    def test_not_owner_redirected(self):
        self.client.login(username='other', password='pass123456')
        response = self.client.get(self.url)
        self.assertRedirects(response, reverse('tickets:dashboard'))

    def test_tecnico_updates_status(self):
        self.client.login(username='tecnico', password='pass123456')
        response = self.client.post(
            self.url, {'estado': 'resuelto', 'nota_resolucion': 'Arreglado'}
        )
        self.assertRedirects(response, self.url)
        self.ticket.refresh_from_db()
        assert self.ticket.estado == Ticket.Estado.RESUELTO
