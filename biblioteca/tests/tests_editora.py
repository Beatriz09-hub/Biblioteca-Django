from django.db import IntegrityError

from biblioteca.models import Editora
from django.core.exceptions import ValidationError
from django.test import TestCase


class EditoraTest(TestCase):

    def test_deve_criar_editora(self):
        nome = 'Arqueiro'
        Editora.objects.create(nome = nome)
        editoras = Editora.objects.all()
        self.assertEqual(editoras.count(), 1) 
        # O self.assertEqual é utilizado para comparar o resultado esperado com o resultado obtido.

    def test_editora_deve_ser_removida(self):
        nome = 'Anna Carey'
        Editora.objects.create(nome = nome)
        editora = Editora.objects.all()
        self.assertEqual(editora.count(), 1)
        editora = Editora.objects.get(nome = 'Anna Carey')
        editora.delete()
        editora = Editora.objects.all()
        self.assertEqual(Editora.objects.count(), 0)



    def test_dados_validos_deve_criar_editora(self):
        ## Arrange
        nome = 'Abril'

        ## Act
        editora = Editora()
        editora.nome = nome

        ## Assert
        self.assertEqual(editora.nome, 'Abril')

    def test_editora_nome_none_deve_falhar_full_clean(self):
        editora = Editora(nome = None)
        with self.assertRaises(ValidationError):
            editora.full_clean()
    
    def test_editora_nome_vazio_deve_falhar_full_clean(self):
        editora = Editora(nome = '')
        with self.assertRaises(ValidationError):
            editora.full_clean()

    def test_editora_50Caracteres_não_deve_criar_editora(self):
        Nomegrande = 'a' * 51
        editora = Editora (nome = Nomegrande)
        with self.assertRaises(ValidationError):
            editora.full_clean()

    def test_editora_deve_ser_atualizada(self):
        nome = 'Eureka'
        Editora.objects.create(nome = nome)
        editora = Editora.objects.get(nome = 'Eureka')
        editora.nome = 'Eureka Editora'
        editora.save()
        editora = Editora.objects.get( nome = 'Eureka Editora')
        self.assertEqual(editora.nome, 'Eureka Editora')
        self.assertEqual(Editora.objects.count(), 1)

    def test_criar_editora_com_mais_50_caracteres_nao_deve_persistir(self):
        nome = None
        editora = Editora(nome = nome)
        with self.assertRaises(IntegrityError):
            editora.save()




