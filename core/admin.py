from django.contrib import admin

# Register your models here.
from .models import Usuario, Carro

admin.site.register(Usuario)
admin.site.register(Carro)