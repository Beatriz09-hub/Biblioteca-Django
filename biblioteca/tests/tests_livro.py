from biblioteca.models import Autor, Editora, Livro
from django.test import TestCase


class LivroTest(TestCase):
    
    def test_dados_validos_deve_criar_livro(self):
    
        ## Act + Arrange
        livro = Livro( titulo = 'O Pequeno Príncipe', 
                      paginas = 96, 
                      genero = 'Infantil', 
                      autor = Autor(nome = 'Machado de Assis'),
                        editora = Editora( nome = 'Editora'))     
  
        ## Assert
        self.assertEqual(livro.titulo, 'O Pequeno Príncipe')
        self.assertEqual(livro.paginas, 96)
        self.assertEqual(livro.genero, 'Infantil')
        self.assertEqual(livro.autor.nome, 'Machado de Assis')
        self.assertEqual(livro.editora.nome, 'Editora') 