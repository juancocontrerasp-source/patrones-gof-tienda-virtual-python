import unittest
from decimal import Decimal

from src.facade import Inventario, ItemCarrito, SinStockError, TiendaVirtualFacade


class TestFacade(unittest.TestCase):
    def test_realiza_compra_completa(self):
        inventario = Inventario({"Laptop": 3, "Mouse": 10})
        facade = TiendaVirtualFacade(inventario)
        carrito = [ItemCarrito("Laptop", "1200", 1), ItemCarrito("Mouse", "50", 2)]

        resumen = facade.realizar_compra(
            cliente_email="cliente@example.com",
            carrito=carrito,
            metodo_pago="tarjeta",
            direccion="Calle 1 # 2-3",
        )

        self.assertEqual(resumen.total, Decimal("1300.00"))
        self.assertTrue(resumen.codigo_pago.startswith("PAGO-TARJETA"))
        self.assertEqual(inventario.stock_disponible("Laptop"), 2)
        self.assertEqual(inventario.stock_disponible("Mouse"), 8)

    def test_rechaza_compra_sin_stock(self):
        inventario = Inventario({"Laptop": 1})
        facade = TiendaVirtualFacade(inventario)
        carrito = [ItemCarrito("Laptop", "1200", 2)]

        with self.assertRaises(SinStockError):
            facade.realizar_compra(
                "cliente@example.com",
                carrito,
                "tarjeta",
                "Calle 1 # 2-3",
            )

    def test_rechaza_carrito_vacio(self):
        facade = TiendaVirtualFacade(Inventario({}))

        with self.assertRaises(ValueError):
            facade.realizar_compra("cliente@example.com", [], "tarjeta", "Calle 1")


if __name__ == "__main__":
    unittest.main()

