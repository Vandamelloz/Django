from django.contrib import admin

# Register your models here.
from .models import Pessoa

@admin.register(Pessoa)

class TarefaPessoa(admin.ModelAdmin):
    list_display=("nome", "email", "telefone")

