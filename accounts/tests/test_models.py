import pytest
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


class TestCustomUserModelo:

    def test_rol_por_defecto_es_estandar(self, db):
        """Un usuario creado sin rol explícito debe ser Estándar."""
        usuario = CustomUser.objects.create_user(
            username='nuevo',
            email='nuevo@test.com',
            password='Password123!',
        )
        assert usuario.rol == CustomUser.Rol.ESTANDAR

    def test_usuario_estandar_se_crea_correctamente(
        self, usuario_estandar
    ):
        """El usuario Estándar debe tener todos sus campos."""
        assert usuario_estandar.username == 'estandar01'
        assert usuario_estandar.email == 'estandar@test.com'
        assert usuario_estandar.first_name == 'Juan'
        assert usuario_estandar.last_name == 'Pérez'
        assert usuario_estandar.rol == CustomUser.Rol.ESTANDAR

    def test_usuario_tecnico_se_crea_correctamente(
        self, usuario_tecnico
    ):
        """El usuario Técnico debe tener rol técnico."""
        assert usuario_tecnico.rol == CustomUser.Rol.TECNICO

    def test_es_tecnico_retorna_true_para_tecnico(
        self, usuario_tecnico
    ):
        """es_tecnico() debe retornar True si el rol es Técnico."""
        assert usuario_tecnico.es_tecnico() is True

    def test_es_tecnico_retorna_false_para_estandar(
        self, usuario_estandar
    ):
        """es_tecnico() debe retornar False si el rol es Estándar."""
        assert usuario_estandar.es_tecnico() is False

    def test_es_estandar_retorna_true_para_estandar(
        self, usuario_estandar
    ):
        """es_estandar() debe retornar True si el rol es Estándar."""
        assert usuario_estandar.es_estandar() is True

    def test_es_estandar_retorna_false_para_tecnico(
        self, usuario_tecnico
    ):
        """es_estandar() debe retornar False si el rol es Técnico."""
        assert usuario_tecnico.es_estandar() is False

    def test_str_muestra_username_y_rol(self, usuario_estandar):
        """__str__ debe mostrar username y rol entre paréntesis."""
        assert str(usuario_estandar) == (
            'estandar01 (Usuario Estándar)'
        )

    def test_str_tecnico_muestra_rol_correcto(self, usuario_tecnico):
        """__str__ del técnico debe mostrar rol Técnico."""
        assert str(usuario_tecnico) == 'tecnico01 (Técnico)'

    def test_email_unico(self, usuario_estandar, db):
        """No se deben poder crear dos usuarios con el mismo email."""
        with pytest.raises(Exception):
            CustomUser.objects.create_user(
                username='otro',
                email='estandar@test.com',
                password='Password123!',
            )
