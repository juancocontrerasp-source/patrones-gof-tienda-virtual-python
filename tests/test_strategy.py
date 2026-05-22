import unittest
from decimal import Decimal

from src.strategy import CalculadoraPrecios, DescuentoCuponFijo, DescuentoPorcentaje


class TestStrategy(unittest.TestCase):
    def test_aplica_descuento_porcentual(self):
        calculadora = CalculadoraPrecios(DescuentoPorcentaje("0.25"))

        self.assertEqual(calculadora.total_con_descuento("200"), Decimal("150.00"))

    def test_cupon_mayor_al_monto_deja_total_en_cero(self):
        calculadora = CalculadoraPrecios(DescuentoCuponFijo("150"))

        self.assertEqual(calculadora.total_con_descuento("100"), Decimal("0.00"))

    def test_rechaza_monto_negativo(self):
        calculadora = CalculadoraPrecios()

        with self.assertRaises(ValueError):
            calculadora.total_con_descuento("-10")


if __name__ == "__main__":
    unittest.main()

