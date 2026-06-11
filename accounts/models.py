from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    class Rol(models.TextChoices):
        ESTANDAR = 'estandar', 'Usuario Estándar'
        TECNICO = 'tecnico', 'Técnico'

    email = models.EmailField(unique=True, verbose_name='email address')
    rol = models.CharField(
        max_length=10,
        choices=Rol.choices,
        default=Rol.ESTANDAR,
        verbose_name='Rol',
    )

    def es_tecnico(self):
        return self.rol == self.Rol.TECNICO

    def es_estandar(self):
        return self.rol == self.Rol.ESTANDAR

    def __str__(self):
        return f"{self.username} ({self.get_rol_display()})"

    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
