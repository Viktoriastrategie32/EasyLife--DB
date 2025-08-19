from django.db import models

class Usuario(models.Model):
    user = models.CharFiel(max_length=100)
    def __str__(self):
        return self.user


class Plano(models.Model):
    nome = models.CharField(max_length=100)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    prazo = models.DateTimeField()
    data_assinatura = models.DateTimeField()

    def __str__(self):
        return self.nome


class Perfil(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='perfis')
    plano = models.ForeignKey(Plano, on_delete=models.SET_NULL, null=True)
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome


class Empresa(models.Model):
    nome = models.CharField(max_length=100)
    servico = models.CharField(max_length=100)
    endereco = models.CharField(max_length=100)
    numero_celular = models.DecimalField(max_digits=12, decimal_places=0)

    def __str__(self):
        return self.nome


class Categoria(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome


class Servico(models.Model):
    tipo_servico = models.CharField(max_length=100)
    
    def __str__(self):
        return self.tipo_servico


class Conta(models.Model):
    empresa = models.ForeignKey(Empresa, on_delete=models.CASCADE, related_name='contas')
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='contas')
    servico = models.ForeignKey(Servico, on_delete=models.SET_NULL, null=True, blank=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True)
    descricao = models.CharField(max_length=100)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    tipo = models.CharField(max_length=50)
    data_vencimento = models.DateTimeField()
    data_pagamento = models.DateTimeField()
    resultado = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.descricao} - {self.usuario.email}"


