from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.pagina_login, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('registro/', views.registro_view, name='registro'),
    path('', views.home, name='home')
]