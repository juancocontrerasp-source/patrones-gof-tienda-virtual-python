import unittest
from decimal import Decimal

from src.decorator import EntregaPrioritaria, EnvolturaRegalo, PedidoBase, SeguroEnvio


class TestDecorator(unittest.TestCase):
    def test_apila_servicios_sobre_pedido(self):
        pedido = EntregaPrioritaria(SeguroEnvio(EnvolturaRegalo(PedidoBase("100"))))

        self.assertEqual(
            pedido.descripcion(),
            "Pedido base + envoltura de regalo + seguro de envio + entrega prioritaria",
        )
        self.assertEqual(pedido.costo(), Decimal("127.65"))

    def test_rechaza_subtotal_negativo(self):
        with self.assertRaises(ValueError):
            PedidoBase("-1")

    def test_pedido_base_puede_ser_cero(self):
        pedido = PedidoBase("0")

        self.assertEqual(pedido.costo(), Decimal("0.00"))


if __name__ == "__main__":
    unittest.main()

