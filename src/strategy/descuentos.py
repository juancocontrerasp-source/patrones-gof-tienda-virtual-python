"""Implementacion del patron Strategy.

La calculadora de precios no contiene condicionales para cada promocion.
Recibe una estrategia que encapsula el algoritmo de descuento.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from decimal import Decimal, ROUND_HALF_UP


def _money(value: int | float | str | Decimal) -> Decimal:
    return Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


class EstrategiaDescuento(ABC):
    """Estrategia abstracta para descuentos."""

    @abstractmethod
    def calcular_descuento(self, monto: Decimal) -> Decimal:
        """Calcula cuanto dinero se descuenta."""


class SinDescuento(EstrategiaDescuento):
    """Estrategia nula para clientes sin promocion."""

    def calcular_descuento(self, monto: Decimal) -> Decimal:
        return Decimal("0.00")


class DescuentoPorcentaje(EstrategiaDescuento):
    """Descuento porcentual con limite maximo de 80%."""

    def __init__(self, porcentaje: int | float | str | Decimal) -> None:
        porcentaje_decimal = Decimal(str(porcentaje))
        if porcentaje_decimal < 0 or porcentaje_decimal > Decimal("0.80"):
            raise ValueError("El porcentaje debe estar entre 0 y 0.80.")
        self.porcentaje = porcentaje_decimal

    def calcular_descuento(self, monto: Decimal) -> Decimal:
        return _money(monto * self.porcentaje)


class DescuentoClienteFrecuente(DescuentoPorcentaje):
    """Descuento fijo para clientes frecuentes."""

    def __init__(self) -> None:
        super().__init__(Decimal("0.12"))


class DescuentoCuponFijo(EstrategiaDescuento):
    """Descuento por cupon con monto fijo."""

    def __init__(self, valor: int | float | str | Decimal) -> None:
        valor_decimal = _money(valor)
        if valor_decimal < 0:
            raise ValueError("El valor del cupon no puede ser negativo.")
        self.valor = valor_decimal

    def calcular_descuento(self, monto: Decimal) -> Decimal:
        return min(self.valor, monto)


class CalculadoraPrecios:
    """Contexto que usa una estrategia de descuento intercambiable."""

    def __init__(self, estrategia: EstrategiaDescuento | None = None) -> None:
        self._estrategia = estrategia or SinDescuento()

    def establecer_estrategia(self, estrategia: EstrategiaDescuento) -> None:
        """Cambia el algoritmo de descuento en tiempo de ejecucion."""
        self._estrategia = estrategia

    def total_con_descuento(self, monto: int | float | str | Decimal) -> Decimal:
        """Calcula el total final despues de aplicar la estrategia."""
        monto_decimal = _money(monto)
        if monto_decimal < 0:
            raise ValueError("El monto no puede ser negativo.")
        descuento = self._estrategia.calcular_descuento(monto_decimal)
        return _money(monto_decimal - descuento)

