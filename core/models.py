from django.contrib.auth.models import User
from django.db import models

class Usuario(models.Model):
    nome = models.CharField(max_length=100)
    idade = models.IntegerField()
    # dono = models.ForeignKey(
    #     User,
    #     on_delete=models.CASCADE,
    #     null=True,
    #     blank=True
    # )
    
    def __str__(self):
        return self.nome
    

class Carro(models.Model):
    modelo = models.CharField(max_length=100)
    ano = models.IntegerField()
    placa = models.CharField(max_length=10)
    pessoa = models.ForeignKey(
        Usuario, 
        on_delete=models.CASCADE,
        null= True,
        blank=True
    )

    def __str__(self):
        return f"{self.modelo} - {self.placa}"
    