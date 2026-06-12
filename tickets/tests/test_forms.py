from django.test import TestCase
from ..forms import TicketForm


class TicketFormTest(TestCase):
    def test_valid(self):
        form = TicketForm(data={
            'ubicacion': 'Oficina 101',
            'identificador_equipo': 'PC-001',
            'descripcion': 'No enciende',
        })
        assert form.is_valid() is True

    def test_missing_ubicacion_fails(self):
        form = TicketForm(data={
            'identificador_equipo': 'PC-001',
            'descripcion': 'No enciende',
        })
        assert form.is_valid() is False
        assert 'ubicacion' in form.errors

    def test_missing_identificador_equipo_fails(self):
        form = TicketForm(data={
            'ubicacion': 'Oficina 101',
            'descripcion': 'No enciende',
        })
        assert form.is_valid() is False
        assert 'identificador_equipo' in form.errors

    def test_missing_descripcion_fails(self):
        form = TicketForm(data={
            'ubicacion': 'Oficina 101',
            'identificador_equipo': 'PC-001',
        })
        assert form.is_valid() is False
        assert 'descripcion' in form.errors
