from django.contrib import admin
from biblioteca.models import Autor, Editora, Livro

@admin.register(Editora)
class EditoraAdmin(admin.ModelAdmin):
    list_display = ['nome']
    search_fields = ['nome']

@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ['nome']
    search_fields = ['nome']

@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'paginas', 'genero', 'autor', 'editora']
    list_filter = ['titulo', 'autor', 'editora', 'genero']
    search_fields = ['titulo']