"""Implementacion del patron Builder.

El ejemplo modela la construccion paso a paso de un producto configurable
de una tienda virtual. El cliente no necesita conocer todos los detalles de
creacion; usa metodos expresivos del builder y recibe un objeto final valido.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal, ROUND_HALF_UP


Money = Decimal


def _to_money(value: int | float | str | Decimal) -> Money:
    """Convierte valores numericos a Decimal con dos decimales."""
    return Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


@dataclass(frozen=True)
class ProductoConfigurado:
    """Producto final construido por el builder.

    Attributes:
        nombre: Nombre comercial del producto.
        precio_base: Precio inicial antes de extras y descuentos.
        componentes: Lista de componentes opcionales agregados.
        costo_componentes: Suma de costos de los componentes opcionales.
        garantia_extendida: Indica si incluye garantia adicional.
        costo_garantia: Costo de la garantia adicional.
        empaque_regalo: Indica si incluye empaque de regalo.
        costo_empaque: Costo del empaque de regalo.
        descuento: Porcentaje de descuento expresado entre 0 y 1.
    """

    nombre: str
    precio_base: Money
    componentes: tuple[str, ...] = field(default_factory=tuple)
    costo_componentes: Money = Decimal("0.00")
    garantia_extendida: bool = False
    costo_garantia: Money = Decimal("0.00")
    empaque_regalo: bool = False
    costo_empaque: Money = Decimal("0.00")
    descuento: Decimal = Decimal("0.00")

    @property
    def subtotal(self) -> Money:
        """Total antes de descuento."""
        return _to_money(
            self.precio_base
            + self.costo_componentes
            + self.costo_garantia
            + self.costo_empaque
        )

    @property
    def total(self) -> Money:
        """Total final despues de aplicar descuento."""
        return _to_money(self.subtotal * (Decimal("1.00") - self.descuento))


class ProductoBuilder:
    """Construye objetos ProductoConfigurado de forma incremental.

    El builder centraliza reglas de validacion, evita constructores con muchos
    parametros y permite crear variantes del mismo producto sin duplicar codigo.
    """

    DESCUENTO_MAXIMO = Decimal("0.80")

    def __init__(self, nombre: str, precio_base: int | float | str | Decimal) -> None:
        self._nombre = nombre.strip()
        self._precio_base = _to_money(precio_base)
        self._componentes: list[tuple[str, Money]] = []
        self._garantia_extendida = False
        self._costo_garantia = Decimal("0.00")
        self._empaque_regalo = False
        self._costo_empaque = Decimal("0.00")
        self._descuento = Decimal("0.00")

    def agregar_componente(
        self, nombre: str, costo: int | float | str | Decimal
    ) -> "ProductoBuilder":
        """Agrega un componente opcional al producto."""
        nombre_limpio = nombre.strip()
        costo_decimal = _to_money(costo)
        if not nombre_limpio:
            raise ValueError("El componente debe tener nombre.")
        if costo_decimal < 0:
            raise ValueError("El costo del componente no puede ser negativo.")
        self._componentes.append((nombre_limpio, costo_decimal))
        return self

    def con_garantia_extendida(
        self, costo: int | float | str | Decimal = "49.90"
    ) -> "ProductoBuilder":
        """Incluye garantia extendida."""
        costo_decimal = _to_money(costo)
        if costo_decimal < 0:
            raise ValueError("El costo de garantia no puede ser negativo.")
        self._garantia_extendida = True
        self._costo_garantia = costo_decimal
        return self

    def con_empaque_regalo(
        self, costo: int | float | str | Decimal = "9.90"
    ) -> "ProductoBuilder":
        """Incluye empaque de regalo."""
        costo_decimal = _to_money(costo)
        if costo_decimal < 0:
            raise ValueError("El costo de empaque no puede ser negativo.")
        self._empaque_regalo = True
        self._costo_empaque = costo_decimal
        return self

    def con_descuento(self, porcentaje: int | float | str | Decimal) -> "ProductoBuilder":
        """Aplica un descuento entre 0 y 80%."""
        descuento = Decimal(str(porcentaje))
        if descuento < 0 or descuento > self.DESCUENTO_MAXIMO:
            raise ValueError("El descuento debe estar entre 0 y 0.80.")
        self._descuento = descuento
        return self

    def build(self) -> ProductoConfigurado:
        """Valida la configuracion y devuelve el producto final."""
        if not self._nombre:
            raise ValueError("El producto debe tener nombre.")
        if self._precio_base <= 0:
            raise ValueError("El precio base debe ser mayor que cero.")

        nombres_componentes = tuple(nombre for nombre, _ in self._componentes)
        costo_componentes = sum(
            (costo for _, costo in self._componentes), Decimal("0.00")
        )

        return ProductoConfigurado(
            nombre=self._nombre,
            precio_base=self._precio_base,
            componentes=nombres_componentes,
            costo_componentes=_to_money(costo_componentes),
            garantia_extendida=self._garantia_extendida,
            costo_garantia=self._costo_garantia,
            empaque_regalo=self._empaque_regalo,
            costo_empaque=self._costo_empaque,
            descuento=self._descuento,
        )


class KitTecnologiaDirector:
    """Director que encapsula recetas frecuentes de construccion."""

    @staticmethod
    def crear_kit_gamer() -> ProductoConfigurado:
        """Crea una configuracion completa para un kit gamer."""
        return (
            ProductoBuilder("Kit Gamer", "1200.00")
            .agregar_componente("Mouse mecanico", "80.00")
            .agregar_componente("Teclado RGB", "150.00")
            .agregar_componente("Audifonos 7.1", "220.00")
            .con_garantia_extendida("99.90")
            .con_descuento("0.10")
            .build()
        )

