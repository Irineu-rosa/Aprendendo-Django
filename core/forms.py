from django import forms
from .models import Usuario, Carro

class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario 
        fields = ["nome", "idade"]        

class CarroForm(forms.ModelForm):
    class Meta:
        model = Carro
        fields = ["modelo", "ano", "placa", "pessoa"]
        