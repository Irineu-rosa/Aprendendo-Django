from django.urls import path, include
from .views import *
from django.contrib import admin
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('sobre/', sobre, name='sobre'),
    
    #pessoa
    path('usuarios/', lista_usuarios, name='listausuario'),
    path('novousuario/', criar_usuario, name='novousuario'),
    path('editar/<int:pk>/', editar_usuario, name='editarusuario'),
    path('deletar/<int:pk>/', deletar_usuario, name='deletarusuario'),

    #carro
    path('novocarro/', criar_carro, name='novocarro'),
    path('carros/', lista_carros, name='listacarros'),  
    path('editarcarro/<int:pk>/', editar_carro, name='editarcarro'),
    path('deletarcarro/<int:pk>/', deletar_carro, name='deletarcarro'),

    path('accounts/', include("django.contrib.auth.urls")),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path("accounts/signup/", signup, name="signup"),
]
