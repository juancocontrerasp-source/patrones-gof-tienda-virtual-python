"""Implementacion del patron Singleton.

La configuracion de la tienda debe ser unica para evitar estados globales
contradictorios, por ejemplo monedas o impuestos distintos en la misma sesion.
"""

from __future__ import annotations

from threading import Lock
from typing import Any


class ConfiguracionTienda:
    """Singleton thread-safe para parametros generales de la tienda."""

    _instancia: "ConfiguracionTienda | None" = None
    _lock = Lock()

    def __new__(cls) -> "ConfiguracionTienda":
        if cls._instancia is None:
            with cls._lock:
                if cls._instancia is None:
                    cls._instancia = super().__new__(cls)
                    cls._instancia._valores = {
                        "moneda": "USD",
                        "iva": 0.19,
                        "nombre_tienda": "Tienda Virtual GoF",
                    }
        return cls._instancia

    def configurar(self, clave: str, valor: Any) -> None:
        """Actualiza una clave de configuracion con validaciones basicas."""
        clave_normalizada = clave.strip()
        if not clave_normalizada:
            raise ValueError("La clave de configuracion no puede estar vacia.")
        if clave_normalizada == "iva" and not 0 <= float(valor) <= 1:
            raise ValueError("El IVA debe estar entre 0 y 1.")
        self._valores[clave_normalizada] = valor

    def obtener(self, clave: str, predeterminado: Any = None) -> Any:
        """Obtiene un valor o devuelve un valor predeterminado."""
        return self._valores.get(clave, predeterminado)

    def como_diccionario(self) -> dict[str, Any]:
        """Devuelve una copia para evitar mutaciones externas accidentales."""
        return dict(self._valores)

    @classmethod
    def reiniciar_para_pruebas(cls) -> None:
        """Permite aislar pruebas sin exponer reinicio en codigo productivo real."""
        with cls._lock:
            cls._instancia = None

