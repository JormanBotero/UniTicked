from django.urls import path
from . import views

app_name = 'tickets'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('nuevo/', views.crear_ticket, name='crear'),
    path('<int:pk>/', views.detalle_ticket, name='detalle'),
]
