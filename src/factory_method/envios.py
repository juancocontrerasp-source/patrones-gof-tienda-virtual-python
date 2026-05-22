"""Implementacion del patron Factory Method.

El ejemplo crea distintos servicios de envio sin acoplar al cliente con las
clases concretas. Cada creador decide que transportista construir.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP


def _money(value: int | float | str | Decimal) -> Decimal:
    return Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


@dataclass(frozen=True)
class GuiaEnvio:
    """Resultado de procesar un envio."""

    transportista: str
    costo: Decimal
    tiempo_estimado: str
    codigo_seguimiento: str


class Transportista(ABC):
    """Producto abstracto del Factory Method."""

    nombre: str
    tiempo_estimado: str

    @abstractmethod
    def calcular_costo(self, peso_kg: Decimal, distancia_km: Decimal) -> Decimal:
        """Calcula el costo del envio."""

    def crear_guia(self, pedido_id: str, peso_kg: Decimal, distancia_km: Decimal) -> GuiaEnvio:
        """Genera una guia usando el algoritmo de cada transportista."""
        if not pedido_id.strip():
            raise ValueError("El pedido debe tener identificador.")
        costo = self.calcular_costo(peso_kg, distancia_km)
        codigo = f"{self.nombre[:3].upper()}-{pedido_id.strip().upper()}"
        return GuiaEnvio(self.nombre, costo, self.tiempo_estimado, codigo)


class EnvioEstandar(Transportista):
    """Envio economico para compras no urgentes."""

    nombre = "Envio Estandar"
    tiempo_estimado = "3 a 5 dias habiles"

    def calcular_costo(self, peso_kg: Decimal, distancia_km: Decimal) -> Decimal:
        if peso_kg <= 0 or distancia_km < 0:
            raise ValueError("Peso y distancia deben ser validos.")
        return _money(Decimal("5.00") + peso_kg * Decimal("1.20") + distancia_km * Decimal("0.03"))


class EnvioExpress(Transportista):
    """Envio rapido con tarifa mayor."""

    nombre = "Envio Express"
    tiempo_estimado = "24 a 48 horas"

    def calcular_costo(self, peso_kg: Decimal, distancia_km: Decimal) -> Decimal:
        if peso_kg <= 0 or distancia_km < 0:
            raise ValueError("Peso y distancia deben ser validos.")
        return _money(Decimal("15.00") + peso_kg * Decimal("2.50") + distancia_km * Decimal("0.08"))


class RetiroEnTienda(Transportista):
    """Entrega sin costo cuando el cliente retira en tienda."""

    nombre = "Retiro en Tienda"
    tiempo_estimado = "Disponible hoy"

    def calcular_costo(self, peso_kg: Decimal, distancia_km: Decimal) -> Decimal:
        if peso_kg <= 0:
            raise ValueError("El peso debe ser mayor que cero.")
        return Decimal("0.00")


class CreadorEnvio(ABC):
    """Creador abstracto.

    Define la operacion de negocio y delega la creacion del producto concreto
    al metodo fabrica.
    """

    @abstractmethod
    def crear_transportista(self) -> Transportista:
        """Factory Method que las subclases deben implementar."""

    def procesar_envio(
        self,
        pedido_id: str,
        peso_kg: int | float | str | Decimal,
        distancia_km: int | float | str | Decimal,
    ) -> GuiaEnvio:
        """Operacion comun que usa el producto creado por el metodo fabrica."""
        transportista = self.crear_transportista()
        return transportista.crear_guia(
            pedido_id=pedido_id,
            peso_kg=_money(peso_kg),
            distancia_km=_money(distancia_km),
        )


class CreadorEnvioEstandar(CreadorEnvio):
    """Creador concreto para envio estandar."""

    def crear_transportista(self) -> Transportista:
        return EnvioEstandar()


class CreadorEnvioExpress(CreadorEnvio):
    """Creador concreto para envio express."""

    def crear_transportista(self) -> Transportista:
        return EnvioExpress()


class CreadorRetiroEnTienda(CreadorEnvio):
    """Creador concreto para retiro en tienda."""

    def crear_transportista(self) -> Transportista:
        return RetiroEnTienda()


def obtener_creador_envio(tipo: str) -> CreadorEnvio:
    """Resuelve el creador segun un tipo externo de configuracion."""
    creadores: dict[str, type[CreadorEnvio]] = {
        "estandar": CreadorEnvioEstandar,
        "express": CreadorEnvioExpress,
        "retiro": CreadorRetiroEnTienda,
    }
    try:
        return creadores[tipo.strip().lower()]()
    except KeyError as exc:
        raise ValueError(f"Tipo de envio no soportado: {tipo}") from exc

