"""Implementacion del patron Decorator.

El pedido base se puede envolver con servicios adicionales sin modificar su
clase original. Cada decorador conserva la misma interfaz del componente.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP


def _money(value: int | float | str | Decimal) -> Decimal:
    return Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


class ServicioPedido(ABC):
    """Componente abstracto."""

    @abstractmethod
    def descripcion(self) -> str:
        """Describe el pedido o servicio acumulado."""

    @abstractmethod
    def costo(self) -> Decimal:
        """Devuelve el costo acumulado."""


@dataclass
class PedidoBase(ServicioPedido):
    """Componente concreto que representa el pedido sin servicios extra."""

    subtotal: Decimal

    def __init__(self, subtotal: int | float | str | Decimal) -> None:
        subtotal_decimal = _money(subtotal)
        if subtotal_decimal < 0:
            raise ValueError("El subtotal no puede ser negativo.")
        self.subtotal = subtotal_decimal

    def descripcion(self) -> str:
        return "Pedido base"

    def costo(self) -> Decimal:
        return self.subtotal


class PedidoDecorator(ServicioPedido):
    """Decorador base que delega al servicio envuelto."""

    def __init__(self, servicio: ServicioPedido) -> None:
        self._servicio = servicio

    def descripcion(self) -> str:
        return self._servicio.descripcion()

    def costo(self) -> Decimal:
        return self._servicio.costo()


class EnvolturaRegalo(PedidoDecorator):
    """Agrega empaque de regalo al pedido."""

    def descripcion(self) -> str:
        return f"{self._servicio.descripcion()} + envoltura de regalo"

    def costo(self) -> Decimal:
        return _money(self._servicio.costo() + Decimal("7.50"))


class SeguroEnvio(PedidoDecorator):
    """Agrega seguro de envio equivalente al 2% del valor protegido."""

    def descripcion(self) -> str:
        return f"{self._servicio.descripcion()} + seguro de envio"

    def costo(self) -> Decimal:
        return _money(self._servicio.costo() * Decimal("1.02"))


class EntregaPrioritaria(PedidoDecorator):
    """Agrega prioridad logistica al pedido."""

    def descripcion(self) -> str:
        return f"{self._servicio.descripcion()} + entrega prioritaria"

    def costo(self) -> Decimal:
        return _money(self._servicio.costo() + Decimal("18.00"))

