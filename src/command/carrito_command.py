"""Implementacion del patron Command.

Cada accion del carrito se encapsula como objeto. Esto permite ejecutar,
registrar y deshacer operaciones sin que el invocador conozca los detalles del
receptor.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from copy import deepcopy


class CarritoCompras:
    """Receiver: objeto real que contiene la logica del carrito."""

    def __init__(self) -> None:
        self._items: dict[str, int] = {}

    def agregar_producto(self, nombre: str, cantidad: int = 1) -> None:
        nombre_limpio = nombre.strip()
        if not nombre_limpio:
            raise ValueError("El producto debe tener nombre.")
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero.")
        self._items[nombre_limpio] = self._items.get(nombre_limpio, 0) + cantidad

    def eliminar_producto(self, nombre: str, cantidad: int = 1) -> None:
        nombre_limpio = nombre.strip()
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero.")
        disponible = self._items.get(nombre_limpio, 0)
        if disponible < cantidad:
            raise ValueError("No hay suficientes unidades para eliminar.")
        restante = disponible - cantidad
        if restante == 0:
            del self._items[nombre_limpio]
        else:
            self._items[nombre_limpio] = restante

    def vaciar(self) -> None:
        self._items.clear()

    def restaurar(self, estado: dict[str, int]) -> None:
        self._items = deepcopy(estado)

    def items(self) -> dict[str, int]:
        """Devuelve copia para proteger el estado interno."""
        return dict(self._items)

    def total_items(self) -> int:
        return sum(self._items.values())


class Comando(ABC):
    """Interfaz comun para todos los comandos."""

    @abstractmethod
    def ejecutar(self) -> None:
        """Ejecuta la accion."""

    @abstractmethod
    def deshacer(self) -> None:
        """Revierte la accion ejecutada."""


class AgregarProductoCommand(Comando):
    """Comando para agregar productos al carrito."""

    def __init__(self, carrito: CarritoCompras, producto: str, cantidad: int = 1) -> None:
        self._carrito = carrito
        self._producto = producto
        self._cantidad = cantidad

    def ejecutar(self) -> None:
        self._carrito.agregar_producto(self._producto, self._cantidad)

    def deshacer(self) -> None:
        self._carrito.eliminar_producto(self._producto, self._cantidad)


class EliminarProductoCommand(Comando):
    """Comando para eliminar productos del carrito."""

    def __init__(self, carrito: CarritoCompras, producto: str, cantidad: int = 1) -> None:
        self._carrito = carrito
        self._producto = producto
        self._cantidad = cantidad

    def ejecutar(self) -> None:
        self._carrito.eliminar_producto(self._producto, self._cantidad)

    def deshacer(self) -> None:
        self._carrito.agregar_producto(self._producto, self._cantidad)


class VaciarCarritoCommand(Comando):
    """Comando para vaciar el carrito y restaurarlo si se deshace."""

    def __init__(self, carrito: CarritoCompras) -> None:
        self._carrito = carrito
        self._estado_anterior: dict[str, int] | None = None

    def ejecutar(self) -> None:
        self._estado_anterior = self._carrito.items()
        self._carrito.vaciar()

    def deshacer(self) -> None:
        if self._estado_anterior is None:
            raise RuntimeError("El comando no ha sido ejecutado.")
        self._carrito.restaurar(self._estado_anterior)


class HistorialComandos:
    """Invoker: ejecuta comandos y mantiene historial para deshacer."""

    def __init__(self) -> None:
        self._historial: list[Comando] = []

    def ejecutar(self, comando: Comando) -> None:
        comando.ejecutar()
        self._historial.append(comando)

    def deshacer_ultimo(self) -> bool:
        """Deshace el ultimo comando. Devuelve False si no hay historial."""
        if not self._historial:
            return False
        comando = self._historial.pop()
        comando.deshacer()
        return True

    def cantidad_comandos(self) -> int:
        return len(self._historial)

