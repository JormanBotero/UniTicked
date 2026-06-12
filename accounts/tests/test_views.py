import pytest
from django.urls import reverse
from accounts.models import CustomUser


@pytest.fixture
def usuario_estandar(db):
    return CustomUser.objects.create_user(
        username='estandar01',
        email='estandar@test.com',
        password='Password123!',
        first_name='Juan',
        last_name='Pérez',
        rol=CustomUser.Rol.ESTANDAR,
    )


@pytest.fixture
def usuario_tecnico(db):
    return CustomUser.objects.create_user(
        username='tecnico01',
        email='tecnico@test.com',
        password='Password123!',
        first_name='Ana',
        last_name='Gómez',
        rol=CustomUser.Rol.TECNICO,
    )


class TestRegistroView:

    def test_get_registro_retorna_200(self, client):
        """GET /accounts/registro/ debe retornar 200."""
        url = reverse('accounts:registro')
        response = client.get(url)
        assert response.status_code == 200

    def test_get_registro_usa_template_correcto(self, client):
        """GET /accounts/registro/ debe usar el template correcto."""
        url = reverse('accounts:registro')
        response = client.get(url)
        assert 'accounts/registro.html' in [
            t.name for t in response.templates
        ]

    def test_post_registro_valido_crea_usuario(self, db, client):
        """POST con datos válidos debe crear un usuario."""
        url = reverse('accounts:registro')
        datos = {
            'username': 'nuevo01',
            'first_name': 'Pedro',
            'last_name': 'Ruiz',
            'email': 'pedro@test.com',
            'password1': 'ClaveSegura123!',
            'password2': 'ClaveSegura123!',
        }
        client.post(url, datos)
        assert CustomUser.objects.filter(
            username='nuevo01'
        ).exists()

    def test_post_registro_valido_redirige(self, db, client):
        """POST con datos válidos debe redirigir al dashboard."""
        url = reverse('accounts:registro')
        datos = {
            'username': 'nuevo01',
            'first_name': 'Pedro',
            'last_name': 'Ruiz',
            'email': 'pedro@test.com',
            'password1': 'ClaveSegura123!',
            'password2': 'ClaveSegura123!',
        }
        response = client.post(url, datos)
        assert response.status_code == 302

    def test_usuario_autenticado_en_registro_recibe_js(
        self, client, usuario_estandar
    ):
        """Usuario autenticado en /registro/ recibe JS."""
        client.force_login(usuario_estandar)
        url = reverse('accounts:registro')
        response = client.get(url)
        assert response.status_code == 200
        assert b'location.replace' in response.content


class TestLoginView:

    def test_get_login_retorna_200(self, client):
        """GET /accounts/login/ debe retornar 200."""
        url = reverse('accounts:login')
        response = client.get(url)
        assert response.status_code == 200

    def test_get_login_usa_template_correcto(self, client):
        """GET /accounts/login/ debe usar el template correcto."""
        url = reverse('accounts:login')
        response = client.get(url)
        assert 'accounts/login.html' in [
            t.name for t in response.templates
        ]

    def test_post_login_valido_redirige(
        self, client, usuario_estandar
    ):
        """POST con credenciales válidas debe redirigir."""
        url = reverse('accounts:login')
        response = client.post(url, {
            'username': 'estandar01',
            'password': 'Password123!',
        })
        assert response.status_code == 302

    def test_post_login_invalido_retorna_200(self, client, db):
        """POST con credenciales incorrectas debe retornar 200."""
        url = reverse('accounts:login')
        response = client.post(url, {
            'username': 'noexiste',
            'password': 'clavemal',
        })
        assert response.status_code == 200

    def test_usuario_autenticado_en_login_recibe_js(
        self, client, usuario_estandar
    ):
        """Usuario autenticado en /login/ recibe JS."""
        client.force_login(usuario_estandar)
        url = reverse('accounts:login')
        response = client.get(url)
        assert response.status_code == 200
        assert b'location.replace' in response.content


class TestLogoutView:

    def test_post_logout_redirige_al_login(
        self, client, usuario_estandar
    ):
        """POST /accounts/logout/ debe redirigir al login."""
        client.force_login(usuario_estandar)
        url = reverse('accounts:logout')
        response = client.post(url)
        assert response.status_code == 302

    def test_get_logout_no_cierra_sesion(
        self, client, usuario_estandar
    ):
        """GET /accounts/logout/ no debe cerrar sesión."""
        client.force_login(usuario_estandar)
        url = reverse('accounts:logout')
        response = client.get(url)
        assert response.status_code == 302
