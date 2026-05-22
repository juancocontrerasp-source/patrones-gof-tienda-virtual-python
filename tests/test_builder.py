import unittest
from decimal import Decimal

from src.builder import KitTecnologiaDirector, ProductoBuilder


class TestBuilder(unittest.TestCase):
    def test_construye_producto_personalizado_con_total_correcto(self):
        producto = (
            ProductoBuilder("Laptop Pro", "1000")
            .agregar_componente("RAM 32GB", "150")
            .agregar_componente("SSD 1TB", "200")
            .con_garantia_extendida("50")
            .con_empaque_regalo("10")
            .con_descuento("0.10")
            .build()
        )

        self.assertEqual(producto.nombre, "Laptop Pro")
        self.assertEqual(producto.subtotal, Decimal("1410.00"))
        self.assertEqual(producto.total, Decimal("1269.00"))
        self.assertIn("RAM 32GB", producto.componentes)

    def test_rechaza_descuento_fuera_del_rango(self):
        with self.assertRaises(ValueError):
            ProductoBuilder("Monitor", "300").con_descuento("0.95")

    def test_director_crea_kit_gamer(self):
        producto = KitTecnologiaDirector.crear_kit_gamer()

        self.assertEqual(producto.nombre, "Kit Gamer")
        self.assertTrue(producto.garantia_extendida)
        self.assertGreater(producto.total, Decimal("0.00"))


if __name__ == "__main__":
    unittest.main()

