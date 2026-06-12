from django.db import models

class Autor(models.Model):
    nome = models.CharField(
        max_length = 30,
        null = False,
        blank =  False 
    )
    def __str__(self):
        return self.nome

class Editora(models.Model):
    nome = models.CharField(
        max_length = 50,
        null = False,
        blank =  False
    )
    def __str__(self):
        return self.nome

class Livro(models.Model):
    titulo = models.CharField(
        max_length = 100,
        null = False,
        blank =  False
    )
    paginas = models.CharField(
        null = False,
        blank =  False
    )
    genero = models.CharField(
        null = False,
        blank =  False
    )
    autor = models.ForeignKey( Autor, on_delete=models.CASCADE, related_name='livros'   
    )
    editora = models.ForeignKey( Editora, on_delete=models.CASCADE, related_name='livros'     
    )

    def __str__(self):
        return self.titulo
# Create your models here.
