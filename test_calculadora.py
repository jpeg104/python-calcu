import unittest
from calculadora import sumar, restar, multiplicar, dividir

class TestCalculadora(unittest.TestCase):
    
    # --- PRUEBAS POSITIVAS ---
    def test_sumar(self):
        self.assertEqual(sumar(5, 3), 8)

    def test_restar(self):
        self.assertEqual(restar(10, 4), 6)

    def test_multiplicar(self):
        self.assertEqual(multiplicar(3, 4), 12)

    def test_dividir_positiva(self):
        self.assertEqual(dividir(10, 2), 5.0)

    # --- PRUEBAS NEGATIVAS ---
    # Comprobamos que el programa lance un ValueError si intentamos dividir por cero
    def test_dividir_negativa(self):
        with self.assertRaises(ValueError):
            dividir(10, 0)

if __name__ == '__main__':
    unittest.main()