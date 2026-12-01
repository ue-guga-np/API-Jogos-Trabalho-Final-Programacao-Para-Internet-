from email.policy import default
from django.db import models

class Jogo(models.Model):
    nome = models.CharField(max_length=100)
    desenvolvedora = models.CharField(max_length=100)
    ano = models.IntegerField()
    preco_pago = models.IntegerField()
    porcentagem_completo = models.IntegerField(default=0)
    conquistas_total = models.IntegerField(default=0)
    conquistas_realizadas = models.IntegerField(default=0)
    zerado = models.BooleanField(default=False)
    platinado = models.BooleanField(default=False)

    def __str__(self):
        return self.nome
