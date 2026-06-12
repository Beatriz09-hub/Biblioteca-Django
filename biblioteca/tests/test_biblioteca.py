from django.test import SimpleTestCase
from django.urls import reverse
# O simpleTestCase é utilizado para testes que não envolvem o banco de dados, 
# ou seja, testes mais simples que não requerem a criação de objetos no banco. 
# Ele é mais rápido do que o TestCase, que é utilizado para testes que envolvem o banco de dados. 

class BibliotecaTest(SimpleTestCase):

    def test_index_deve_estar_disponivel(self):
        resultado = self.client.get('/')
        self.assertEqual(resultado.status_code, 200)

    def test_template_index_correto(self):
        resultado = self.client.get(reverse('index')) 
        # O reverse é utilizado para gerar a URL associada ao nome da rota 'index'.
        self.assertTemplateUsed(resultado, 'biblioteca/index.html')

    def test_template_index_boasvindas(self): 
        # O assertContains é utilizado para verificar se a resposta contém um determinado texto.
        resultado = self.client.get(reverse('index'))
        self.assertContains(resultado, '<h1>Bem-vindo à Biblioteca!</h1>')