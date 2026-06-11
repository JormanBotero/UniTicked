from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser


class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Correo electrónico')
    first_name = forms.CharField(
        max_length=30, required=True, label='Nombre'
    )
    last_name = forms.CharField(
        max_length=30, required=True, label='Apellido'
    )

    class Meta:
        model = CustomUser
        fields = (
            'username', 'first_name',
            'last_name', 'email', 'password1', 'password2'
        )

    def unique_email(self):
        email = self.cleaned_data.get('email')
        if CustomUser.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'Este correo ya está registrado.'
            )
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.rol = CustomUser.Rol.ESTANDAR
        if commit:
            user.save()
        return user


class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Usuario')
    password = forms.CharField(
        label='Contraseña', widget=forms.PasswordInput
    )
