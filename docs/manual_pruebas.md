# Manual de pruebas

Este manual describe como ejecutar y sustentar las pruebas unitarias del
proyecto. Todas las pruebas usan `unittest`, por lo que no se requieren
dependencias externas.

## Requisitos previos

- Python 3.10 o superior.
- Terminal ubicada en la carpeta raiz del proyecto `patrones-gof`.

## Instalacion

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

En Linux o macOS, la activacion del entorno seria:

```bash
source .venv/bin/activate
```

## Ejecucion de todas las pruebas

```bash
python -m unittest discover -s tests -v
```

Resultado esperado:

```text
Ran 22 tests in ...s
OK
```

## Ejecucion por patron

| Patron | Comando | Que valida |
|---|---|---|
| Builder | `python -m unittest tests.test_builder -v` | Construccion de productos, director y descuentos invalidos. |
| Factory Method | `python -m unittest tests.test_factory -v` | Creacion de guias, retiro gratis y tipo de envio desconocido. |
| Singleton | `python -m unittest tests.test_singleton -v` | Instancia unica, persistencia de estado e IVA invalido. |
| Decorator | `python -m unittest tests.test_decorator -v` | Servicios apilados, subtotal negativo y pedido de valor cero. |
| Strategy | `python -m unittest tests.test_strategy -v` | Descuento porcentual, cupon mayor al monto y monto negativo. |
| Facade | `python -m unittest tests.test_facade -v` | Compra completa, carrito vacio y stock insuficiente. |
| Command | `python -m unittest tests.test_command -v` | Ejecutar/deshacer, vaciar reversible, historial vacio y eliminacion invalida. |

## Casos de prueba principales

### Builder

- Construye un producto `Laptop Pro` con componentes, garantia, empaque y 10%
  de descuento.
- Verifica que el subtotal y el total final sean exactos usando `Decimal`.
- Valida que un descuento superior al 80% sea rechazado.
- Valida que el `Director` pueda crear un kit gamer completo.

### Factory Method

- Usa `CreadorEnvioExpress` para generar una guia sin conocer la clase concreta
  del transportista.
- Verifica que el selector de creadores rechace tipos de envio no soportados.
- Comprueba que el retiro en tienda tenga costo cero.

### Singleton

- Crea dos objetos `ConfiguracionTienda` y confirma que son la misma instancia.
- Cambia la moneda en una referencia y verifica que la otra vea el cambio.
- Rechaza un IVA fuera del rango valido.
- Devuelve valores predeterminados cuando una clave no existe.

### Decorator

- Combina envoltura de regalo, seguro y entrega prioritaria sobre un pedido base.
- Verifica que la descripcion conserve el orden de decoracion.
- Rechaza un subtotal negativo.
- Acepta un pedido base de valor cero como caso limite valido.

### Strategy

- Aplica una estrategia de descuento porcentual.
- Aplica un cupon fijo mayor al total y evita totales negativos.
- Rechaza montos negativos en la calculadora.

### Facade

- Realiza una compra completa coordinando inventario, pagos, envios y
  notificaciones.
- Descuenta stock despues de una compra correcta.
- Rechaza carritos vacios.
- Rechaza compras con inventario insuficiente.

### Command

- Ejecuta y deshace un comando de agregar producto.
- Vacia el carrito y restaura su estado anterior al deshacer.
- Devuelve `False` cuando no hay historial para deshacer.
- Rechaza eliminar mas unidades de las existentes.

## Criterios de aprobacion

El proyecto se considera correcto si:

- Todas las pruebas finalizan con `OK`.
- Cada patron tiene minimo dos pruebas.
- Los casos limite fallan de forma controlada con excepciones claras.
- No se requieren servicios externos ni bases de datos.

