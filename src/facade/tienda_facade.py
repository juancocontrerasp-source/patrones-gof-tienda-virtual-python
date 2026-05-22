"""Implementacion del patron Facade.

La fachada ofrece una operacion simple para comprar, mientras oculta la
coordinacion entre inventario, pagos, envios y notificaciones.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP


def _money(value: int | float | str | Decimal) -> Decimal:
    return Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


class SinStockError(Exception):
    """Error de dominio cuando no existe inventario suficiente."""


@dataclass(frozen=True)
class ItemCarrito:
    """Producto incluido en una compra."""

    nombre: str
    precio_unitario: Decimal
    cantidad: int

    def __init__(
        self, nombre: str, precio_unitario: int | float | str | Decimal, cantidad: int
    ) -> None:
        nombre_limpio = nombre.strip()
        precio = _money(precio_unitario)
        if not nombre_limpio:
            raise ValueError("El item debe tener nombre.")
        if precio < 0:
            raise ValueError("El precio unitario no puede ser negativo.")
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero.")
        object.__setattr__(self, "nombre", nombre_limpio)
        object.__setattr__(self, "precio_unitario", precio)
        object.__setattr__(self, "cantidad", cantidad)

    @property
    def total(self) -> Decimal:
        return _money(self.precio_unitario * self.cantidad)


@dataclass(frozen=True)
class ResumenCompra:
    """Resultado final de una compra gestionada por la fachada."""

    cliente_email: str
    total: Decimal
    codigo_pago: str
    codigo_envio: str
    mensaje: str


class Inventario:
    """Subsistema responsable de disponibilidad y reservas."""

    def __init__(self, stock_inicial: dict[str, int]) -> None:
        self._stock = dict(stock_inicial)

    def reservar(self, item: ItemCarrito) -> None:
        """Reserva inventario para un item o falla si no hay unidades."""
        disponible = self._stock.get(item.nombre, 0)
        if disponible < item.cantidad:
            raise SinStockError(
                f"Stock insuficiente para {item.nombre}: solicitado {item.cantidad}, disponible {disponible}."
            )
        self._stock[item.nombre] = disponible - item.cantidad

    def stock_disponible(self, producto: str) -> int:
        return self._stock.get(producto, 0)


class Pagos:
    """Subsistema de pagos."""

    METODOS_SOPORTADOS = {"tarjeta", "paypal", "transferencia"}

    def cobrar(self, total: Decimal, metodo_pago: str) -> str:
        """Simula un cobro y devuelve codigo de transaccion."""
        metodo = metodo_pago.strip().lower()
        if total <= 0:
            raise ValueError("El total debe ser mayor que cero.")
        if metodo not in self.METODOS_SOPORTADOS:
            raise ValueError(f"Metodo de pago no soportado: {metodo_pago}")
        return f"PAGO-{metodo.upper()}-{int(total * 100)}"


class Envios:
    """Subsistema logistico."""

    def programar(self, direccion: str) -> str:
        direccion_limpia = direccion.strip()
        if not direccion_limpia:
            raise ValueError("La direccion de envio no puede estar vacia.")
        return f"ENV-{abs(hash(direccion_limpia)) % 100000:05d}"


class Notificador:
    """Subsistema de comunicacion con el cliente."""

    def enviar_confirmacion(self, email: str, total: Decimal) -> str:
        email_limpio = email.strip()
        if "@" not in email_limpio:
            raise ValueError("El email del cliente no es valido.")
        return f"Confirmacion enviada a {email_limpio} por total {total}."


class TiendaVirtualFacade:
    """Fachada que coordina una compra completa."""

    def __init__(
        self,
        inventario: Inventario,
        pagos: Pagos | None = None,
        envios: Envios | None = None,
        notificador: Notificador | None = None,
    ) -> None:
        self._inventario = inventario
        self._pagos = pagos or Pagos()
        self._envios = envios or Envios()
        self._notificador = notificador or Notificador()

    def realizar_compra(
        self,
        cliente_email: str,
        carrito: list[ItemCarrito],
        metodo_pago: str,
        direccion: str,
    ) -> ResumenCompra:
        """Realiza la compra completa con una unica llamada publica."""
        if not carrito:
            raise ValueError("El carrito no puede estar vacio.")

        for item in carrito:
            self._inventario.reservar(item)

        total = _money(sum((item.total for item in carrito), Decimal("0.00")))
        codigo_pago = self._pagos.cobrar(total, metodo_pago)
        codigo_envio = self._envios.programar(direccion)
        mensaje = self._notificador.enviar_confirmacion(cliente_email, total)

        return ResumenCompra(
            cliente_email=cliente_email.strip(),
            total=total,
            codigo_pago=codigo_pago,
            codigo_envio=codigo_envio,
            mensaje=mensaje,
        )

