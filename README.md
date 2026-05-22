# Sistema de tienda virtual con patrones GoF

Proyecto universitario en Python que demuestra patrones de diseno GoF dentro
de un mismo dominio: una tienda virtual. El objetivo es mostrar codigo limpio,
orientado a objetos, con responsabilidades separadas, pruebas unitarias y
documentacion lista para sustentar.

## Introduccion

Los patrones GoF son soluciones reutilizables para problemas frecuentes de
diseno orientado a objetos. Este proyecto incluye:

- Documentacion teorica de los 23 patrones GoF en `docs/patrones_gof.md`.
- Implementacion funcional de 7 patrones aplicados a una tienda virtual.
- Pruebas unitarias con `unittest`, incluyendo casos limite.
- Manual de pruebas en `docs/manual_pruebas.md`.

## Instalacion

Desde la carpeta raiz del proyecto:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

En Linux o macOS:

```bash
source .venv/bin/activate
```

El archivo `requirements.txt` no instala paquetes externos porque el proyecto
usa solamente la biblioteca estandar de Python.

## Ejecucion

Los ejemplos estan disenados para ejecutarse desde pruebas unitarias o desde
una consola interactiva. Ejemplo rapido:

```python
from src.builder import ProductoBuilder

producto = (
    ProductoBuilder("Laptop Pro", "1000")
    .agregar_componente("RAM 32GB", "150")
    .con_garantia_extendida("50")
    .con_descuento("0.10")
    .build()
)

print(producto.total)
```

## Pruebas

Ejecutar todas las pruebas:

```bash
python -m unittest discover -s tests -v
```

Ejecutar un patron especifico:

```bash
python -m unittest tests.test_builder -v
```

La guia completa esta en `docs/manual_pruebas.md`.

## Estructura

```text
patrones-gof/
|
+-- docs/
|   +-- patrones_gof.md
|   +-- manual_pruebas.md
|
+-- src/
|   +-- builder/
|   +-- factory_method/
|   +-- singleton/
|   +-- decorator/
|   +-- strategy/
|   +-- facade/
|   +-- command/
|
+-- tests/
|   +-- test_builder.py
|   +-- test_factory.py
|   +-- test_singleton.py
|   +-- test_decorator.py
|   +-- test_strategy.py
|   +-- test_facade.py
|   +-- test_command.py
|
+-- README.md
+-- requirements.txt
```

## Explicacion de patrones implementados

### Builder

Archivo: `src/builder/producto_builder.py`

- `ProductoConfigurado`: producto final inmutable. Expone `subtotal` y `total`
  como propiedades calculadas.
- `ProductoBuilder`: construye un producto paso a paso. Valida nombre, precio,
  componentes, garantia, empaque y descuento.
- `KitTecnologiaDirector`: representa una receta de construccion frecuente para
  crear un kit gamer.

Uso en la tienda: permite armar productos personalizados sin constructores con
demasiados parametros.

### Factory Method

Archivo: `src/factory_method/envios.py`

- `GuiaEnvio`: objeto de resultado con transportista, costo, tiempo estimado y
  codigo de seguimiento.
- `Transportista`: producto abstracto para todos los envios.
- `EnvioEstandar`, `EnvioExpress`, `RetiroEnTienda`: productos concretos con
  formulas de costo distintas.
- `CreadorEnvio`: creador abstracto que define `crear_transportista`.
- `CreadorEnvioEstandar`, `CreadorEnvioExpress`, `CreadorRetiroEnTienda`:
  creadores concretos.
- `obtener_creador_envio`: funcion auxiliar para resolver el creador desde un
  valor externo.

Uso en la tienda: permite agregar metodos de envio sin modificar el codigo que
procesa guias.

### Singleton

Archivo: `src/singleton/configuracion.py`

- `ConfiguracionTienda`: instancia unica y thread-safe para parametros globales
  como moneda, IVA y nombre de tienda.

Uso en la tienda: mantiene configuracion consistente en toda la aplicacion.

### Decorator

Archivo: `src/decorator/servicios_pedido.py`

- `ServicioPedido`: interfaz comun para el pedido base y los decoradores.
- `PedidoBase`: pedido sin servicios extra.
- `PedidoDecorator`: clase base que envuelve otro `ServicioPedido`.
- `EnvolturaRegalo`: agrega costo y descripcion de empaque.
- `SeguroEnvio`: agrega seguro calculado como porcentaje.
- `EntregaPrioritaria`: agrega prioridad logistica.

Uso en la tienda: permite combinar extras de pedido sin modificar `PedidoBase`.

### Strategy

Archivo: `src/strategy/descuentos.py`

- `EstrategiaDescuento`: interfaz de algoritmos de descuento.
- `SinDescuento`: estrategia por defecto.
- `DescuentoPorcentaje`: descuento configurable por porcentaje.
- `DescuentoClienteFrecuente`: variante fija para clientes frecuentes.
- `DescuentoCuponFijo`: descuento por monto fijo, sin permitir total negativo.
- `CalculadoraPrecios`: contexto que usa la estrategia seleccionada.

Uso en la tienda: cambia politicas de promocion sin condicionales extensos.

### Facade

Archivo: `src/facade/tienda_facade.py`

- `ItemCarrito`: producto comprado con precio unitario y cantidad.
- `ResumenCompra`: resultado final de la compra.
- `SinStockError`: excepcion de dominio para inventario insuficiente.
- `Inventario`: reserva y consulta stock.
- `Pagos`: valida metodo de pago y genera codigo de transaccion.
- `Envios`: programa el envio y genera codigo logistico.
- `Notificador`: envia confirmacion simulada al cliente.
- `TiendaVirtualFacade`: coordina todo el flujo con `realizar_compra`.

Uso en la tienda: el cliente ejecuta una compra completa con una sola llamada.

### Command

Archivo: `src/command/carrito_command.py`

- `CarritoCompras`: receptor que contiene las operaciones reales del carrito.
- `Comando`: interfaz comun con `ejecutar` y `deshacer`.
- `AgregarProductoCommand`: encapsula agregar productos.
- `EliminarProductoCommand`: encapsula eliminar productos.
- `VaciarCarritoCommand`: guarda el estado anterior y permite restaurarlo.
- `HistorialComandos`: invocador que ejecuta comandos y mantiene historial.

Uso en la tienda: permite registrar y deshacer acciones del carrito.

## Explicacion de archivos

- `docs/patrones_gof.md`: tabla teorica con los 23 patrones GoF, categorias,
  problemas, diagramas Mermaid, casos de uso, ventajas, desventajas y patrones
  relacionados.
- `docs/manual_pruebas.md`: instrucciones para ejecutar pruebas y explicar que
  valida cada caso.
- `src/__init__.py`: marca `src` como paquete importable.
- `src/*/__init__.py`: exporta las clases principales de cada patron.
- `tests/test_builder.py`: pruebas del Builder.
- `tests/test_factory.py`: pruebas del Factory Method.
- `tests/test_singleton.py`: pruebas del Singleton.
- `tests/test_decorator.py`: pruebas del Decorator.
- `tests/test_strategy.py`: pruebas del Strategy.
- `tests/test_facade.py`: pruebas del Facade.
- `tests/test_command.py`: pruebas del Command.
- `requirements.txt`: dependencias del proyecto.

## Buenas practicas aplicadas

- Uso de clases abstractas para contratos.
- Uso de `dataclass` para objetos de datos.
- Validaciones explicitas en entradas invalidas.
- Uso de `Decimal` para valores monetarios.
- Separacion por paquetes segun patron.
- Pruebas unitarias independientes y repetibles.

