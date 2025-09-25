import unittest

def multiplica(a,b):
    return a * b

class TesteMultiplicacao(unittest.TestCase):
    def test_zero(self): # é o nome do teste(pode ser qualquer nome mas tem que começar com test_)
        self.assertEqual(multiplica(0, 5), 0)

if __name__ == '__main__': unittest.main() # metodo main pra executar a classe TesteMultiplicao