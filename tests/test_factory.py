import unittest
from decimal import Decimal

from src.factory_method import CreadorEnvioExpress, obtener_creador_envio


class TestFactoryMethod(unittest.TestCase):
    def test_creador_express_genera_guia(self):
        creador = CreadorEnvioExpress()
        guia = creador.procesar_envio("ped-100", peso_kg="2", distancia_km="50")

        self.assertEqual(guia.transportista, "Envio Express")
        self.assertEqual(guia.costo, Decimal("24.00"))
        self.assertEqual(guia.codigo_seguimiento, "ENV-PED-100")

    def test_selector_rechaza_tipo_desconocido(self):
        with self.assertRaises(ValueError):
            obtener_creador_envio("dron")

    def test_retiro_en_tienda_no_tiene_costo(self):
        creador = obtener_creador_envio("retiro")
        guia = creador.procesar_envio("ped-101", peso_kg="1", distancia_km="0")

        self.assertEqual(guia.costo, Decimal("0.00"))
        self.assertEqual(guia.tiempo_estimado, "Disponible hoy")


if __name__ == "__main__":
    unittest.main()

