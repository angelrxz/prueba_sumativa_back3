from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('comic/<int:id>/', views.detalle, name='detalle'),
    path('reserva/<str:codigo>/', views.comprobante, name='comprobante'),
    path('mis-reservas/', views.mis_reservas, name='mis_reservas'),
    path('registro/', views.registro, name='registro'),
    path('entrar/', auth_views.LoginView.as_view(), name='login'),
    path('salir/', auth_views.LogoutView.as_view(), name='logout'),
]
