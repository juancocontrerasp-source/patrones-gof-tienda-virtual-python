import unittest

from src.command import (
    AgregarProductoCommand,
    CarritoCompras,
    EliminarProductoCommand,
    HistorialComandos,
    VaciarCarritoCommand,
)


class TestCommand(unittest.TestCase):
    def test_ejecuta_y_deshace_comando_agregar(self):
        carrito = CarritoCompras()
        historial = HistorialComandos()

        historial.ejecutar(AgregarProductoCommand(carrito, "Teclado", 2))
        self.assertEqual(carrito.items(), {"Teclado": 2})

        deshizo = historial.deshacer_ultimo()
        self.assertTrue(deshizo)
        self.assertEqual(carrito.items(), {})

    def test_vaciar_carrito_es_reversible(self):
        carrito = CarritoCompras()
        historial = HistorialComandos()

        historial.ejecutar(AgregarProductoCommand(carrito, "Mouse", 1))
        historial.ejecutar(AgregarProductoCommand(carrito, "Monitor", 1))
        historial.ejecutar(VaciarCarritoCommand(carrito))

        self.assertEqual(carrito.total_items(), 0)
        historial.deshacer_ultimo()
        self.assertEqual(carrito.items(), {"Mouse": 1, "Monitor": 1})

    def test_deshacer_sin_historial_devuelve_false(self):
        historial = HistorialComandos()

        self.assertFalse(historial.deshacer_ultimo())

    def test_eliminar_mas_unidades_de_las_existentes_falla(self):
        carrito = CarritoCompras()
        carrito.agregar_producto("Mouse", 1)

        with self.assertRaises(ValueError):
            EliminarProductoCommand(carrito, "Mouse", 2).ejecutar()


if __name__ == "__main__":
    unittest.main()

