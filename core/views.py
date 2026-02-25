from django.shortcuts import render, redirect, get_object_or_404

# Create your views here.

from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import *
from .forms import *

@login_required
def home(request):
    usuarios = Usuario.objects.all()
    return render(request
        , 'core/home.html',{
        "usuarios": usuarios
    }
    )

def sobre(request):
    return render(request, 'core/sobre.html')

@login_required
def lista_usuarios(request):
    usuarios = Usuario.objects.all()
    return render(request, "core/lista_usuarios.html", {
        "usuarios": usuarios
    })

@login_required
def criar_usuario(request):
    if request.method == "POST":
        form = UsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save(commit=False)
            usuario.dono = request.user
            usuario.save()
            return redirect("listausuario")
    else:
        form = UsuarioForm()
    
    return render(request, "core/form_usuario.html", {"form": form})

@login_required
def editar_usuario(request, pk):
    usuario = get_object_or_404(Usuario, pk=pk)

    if request.method == "POST":
        form = UsuarioForm(request.POST, instance=usuario)
        if form.is_valid():
            form.save()
            return redirect("listausuario")
    else:
        form = UsuarioForm(instance=usuario)
    
    return render(request, "core/form_usuario.html", {"form": form})

@login_required
def deletar_usuario(request,pk):
    usuario = get_object_or_404(Usuario, pk=pk)
    if request.method == "POST":
        usuario.delete()
        return redirect("listausuario")
    return render(request, "core/confirmar_delete.html", {"usuario": usuario})

def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()

    return render(request, "registration/signup.html", {"form": form})

#carro
@login_required
def criar_carro(request):
    if request.method == "POST":
        form = CarroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("novocarro")
    else:
        form = CarroForm()
    
    return render(request, "core/form_carro.html", {"form": form})

@login_required
def lista_carros(request):
    carros = Carro.objects.all()
    return render(request, "core/lista_carros.html", {
        "carros": carros
    })

@login_required
def editar_carro(request, pk):
    carro = get_object_or_404(Carro, pk=pk)

    if request.method == "POST":
        form = CarroForm(request.POST, instance=carro)
        if form.is_valid():
            form.save()
            return redirect("listacarros")
    else:
        form = CarroForm(instance=carro)
    
    return render(request, "core/form_carro.html", {"form": form})

@login_required
def deletar_carro(request,pk):
    carro = get_object_or_404(Carro, pk=pk)
    if request.method == "POST":
        carro.delete()
        return redirect("listacarros")