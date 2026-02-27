from django.db import models

class Pessoa(models.Model):
    nome = models.CharField(max_length=100)                  # Nome completo
    sobrenome = models.CharField(max_length=100, blank=True) # Sobrenome opcional
    idade = models.PositiveIntegerField(null=True, blank=True)  # Idade, apenas valores positivos
    data_nascimento = models.DateField(null=True, blank=True)   # Data de nascimento
    email = models.EmailField(max_length=100, unique=True)      # Email único
    telefone = models.CharField(max_length=20, blank=True)      # Número de telefone
    endereco = models.TextField(blank=True)                     # Endereço completo
    cpf = models.CharField(max_length=14, unique=True)          # CPF ou documento único
    criado_em = models.DateTimeField(auto_now_add=True)         # Data e hora de criação do registro
    atualizado_em = models.DateTimeField(auto_now=True)         # Última atualização

    def __str__(self):
        return f"{self.nome} ({self.email})"