"""Patron Strategy para calcular descuentos intercambiables."""

from .descuentos import (
    CalculadoraPrecios,
    DescuentoClienteFrecuente,
    DescuentoCuponFijo,
    DescuentoPorcentaje,
    EstrategiaDescuento,
    SinDescuento,
)

__all__ = [
    "CalculadoraPrecios",
    "DescuentoClienteFrecuente",
    "DescuentoCuponFijo",
    "DescuentoPorcentaje",
    "EstrategiaDescuento",
    "SinDescuento",
]

