from django.shortcuts import redirect
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView
from django.contrib import messages
from django.http import HttpResponse
from django.urls import reverse, reverse_lazy
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from django.views.generic import CreateView
from .forms import RegistroForm, LoginForm
from .models import CustomUser


def _js_redirect(url):
    return HttpResponse(
        f'<script>window.location.replace("{url}");</script>'
    )


@method_decorator(never_cache, name='dispatch')
class RegistroView(CreateView):
    model = CustomUser
    form_class = RegistroForm
    template_name = 'accounts/registro.html'
    success_url = reverse_lazy('tickets:dashboard')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        messages.success(self.request, f'¡Bienvenido, {user.first_name}!')
        return redirect(self.success_url)

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            if request.user.is_staff:
                url = '/admin/'
            else:
                url = reverse('tickets:dashboard')
            return _js_redirect(url)
        return super().dispatch(request, *args, **kwargs)


@method_decorator(never_cache, name='dispatch')
class CustomLoginView(LoginView):
    form_class = LoginForm
    template_name = 'accounts/login.html'

    def get_success_url(self):
        if self.request.user.is_staff:
            return '/admin/'
        return reverse_lazy('tickets:dashboard')

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            if request.user.is_staff:
                url = '/admin/'
            else:
                url = reverse('tickets:dashboard')
            return _js_redirect(url)
        return super().dispatch(request, *args, **kwargs)


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.info(request, 'Sesión cerrada correctamente.')
    return redirect('accounts:login')
