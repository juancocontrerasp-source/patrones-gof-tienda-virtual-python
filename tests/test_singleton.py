import unittest

from src.singleton import ConfiguracionTienda


class TestSingleton(unittest.TestCase):
    def setUp(self):
        ConfiguracionTienda.reiniciar_para_pruebas()

    def test_mantiene_una_unica_instancia(self):
        config_a = ConfiguracionTienda()
        config_b = ConfiguracionTienda()

        config_a.configurar("moneda", "COP")

        self.assertIs(config_a, config_b)
        self.assertEqual(config_b.obtener("moneda"), "COP")

    def test_rechaza_iva_invalido(self):
        config = ConfiguracionTienda()

        with self.assertRaises(ValueError):
            config.configurar("iva", 1.5)

    def test_obtener_valor_predeterminado(self):
        config = ConfiguracionTienda()

        self.assertEqual(config.obtener("idioma", "es"), "es")


if __name__ == "__main__":
    unittest.main()

