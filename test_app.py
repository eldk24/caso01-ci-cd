import unittest
from app import sumar, multiplicar, es_par


class TestApp(unittest.TestCase):

    def test_sumar(self):
        self.assertEqual(sumar(2, 3), 5)

    def test_multiplicar(self):
        self.assertEqual(multiplicar(4, 5), 20)

    def test_es_par(self):
        self.assertTrue(es_par(10))
        self.assertFalse(es_par(7))


if __name__ == "__main__":
    unittest.main()
