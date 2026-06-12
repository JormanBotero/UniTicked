import pytest
from accounts.forms import RegistroForm, LoginForm
from accounts.models import CustomUser


@pytest.fixture
def datos_registro_validos():
    return {
        'username': 'usuario01',
        'first_name': 'Carlos',
        'last_name': 'López',
        'email': 'carlos@test.com',
        'password1': 'ClaveSegura123!',
        'password2': 'ClaveSegura123!',
    }


class TestRegistroForm:

    def test_formulario_valido(self, db, datos_registro_validos):
        """El formulario con datos correctos debe ser válido."""
        form = RegistroForm(data=datos_registro_validos)
        assert form.is_valid()

    def test_guarda_rol_estandar(self, db, datos_registro_validos):
        """El formulario siempre debe guardar rol Estándar."""
        form = RegistroForm(data=datos_registro_validos)
        assert form.is_valid()
        usuario = form.save()
        assert usuario.rol == CustomUser.Rol.ESTANDAR

    def test_guarda_nombre_y_apellido(
        self, db, datos_registro_validos
    ):
        """El formulario debe guardar nombre y apellido."""
        form = RegistroForm(data=datos_registro_validos)
        assert form.is_valid()
        usuario = form.save()
        assert usuario.first_name == 'Carlos'
        assert usuario.last_name == 'López'

    def test_guarda_email(self, db, datos_registro_validos):
        """El formulario debe guardar el email correctamente."""
        form = RegistroForm(data=datos_registro_validos)
        assert form.is_valid()
        usuario = form.save()
        assert usuario.email == 'carlos@test.com'

    def test_sin_email_es_invalido(
        self, db, datos_registro_validos
    ):
        """El formulario sin email debe ser inválido."""
        datos_registro_validos['email'] = ''
        form = RegistroForm(data=datos_registro_validos)
        assert not form.is_valid()
        assert 'email' in form.errors

    def test_sin_nombre_es_invalido(
        self, db, datos_registro_validos
    ):
        """El formulario sin nombre debe ser inválido."""
        datos_registro_validos['first_name'] = ''
        form = RegistroForm(data=datos_registro_validos)
        assert not form.is_valid()
        assert 'first_name' in form.errors

    def test_sin_apellido_es_invalido(
        self, db, datos_registro_validos
    ):
        """El formulario sin apellido debe ser inválido."""
        datos_registro_validos['last_name'] = ''
        form = RegistroForm(data=datos_registro_validos)
        assert not form.is_valid()
        assert 'last_name' in form.errors

    def test_contrasenas_distintas_invalida(
        self, db, datos_registro_validos
    ):
        """Las contraseñas distintas deben hacer el form inválido."""
        datos_registro_validos['password2'] = 'OtraClave456!'
        form = RegistroForm(data=datos_registro_validos)
        assert not form.is_valid()
        assert 'password2' in form.errors

    def test_email_invalido_es_invalido(
        self, db, datos_registro_validos
    ):
        """Un email con formato incorrecto debe ser inválido."""
        datos_registro_validos['email'] = 'esto-no-es-un-email'
        form = RegistroForm(data=datos_registro_validos)
        assert not form.is_valid()
        assert 'email' in form.errors


class TestLoginForm:

    def test_campos_requeridos(self, db):
        """El formulario vacío debe ser inválido."""
        form = LoginForm(data={})
        assert not form.is_valid()

    def test_sin_username_es_invalido(self, db):
        """El formulario sin username debe ser inválido."""
        form = LoginForm(data={'username': '', 'password': 'clave'})
        assert not form.is_valid()
