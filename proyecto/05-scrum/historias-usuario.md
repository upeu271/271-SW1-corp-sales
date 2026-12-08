# Historias de usuario

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas del Minimarket El Puente |
| Responsable | Ana (Product Owner), con los Developers |
| Fecha | 10/05/2027 (semana 9) |
| Versión | 1.2 — criterios corregidos por la [auditoría](../06-openup/auditoria-configuracion.md) (HU-09, HU-11). La 1.1 agregó HU-13 por la [SC-002](../03-configuracion/solicitudes/SC-002.md) |
| Base | Línea base LB-01.2 (13 RF, 7 RNF) · Resumen en [`historias-usuario.csv`](historias-usuario.csv) |

**Formato:** *Como* &lt;rol&gt;, *quiero* &lt;acción&gt;, *para* &lt;beneficio&gt;. Los criterios de aceptación se escriben como escenarios **Dado / Cuando / Entonces**.
La estimación y el orden de las historias están en el [Product Backlog](product-backlog.md).

## Verificación INVEST

Cada historia se revisó con los criterios INVEST (Wake, 2003): **I**ndependiente, **N**egociable, **V**aliosa, **E**stimable, pe**S**ueña (*Small*) y **T**estable.

| Historia | I | N | V | E | S | T | Observación |
|---|:---:|:---:|:---:|:---:|:---:|:---:|---|
| HU-01 a HU-03, HU-07, HU-08, HU-10, HU-12 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | — |
| HU-04 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | Se separó de HU-05: primero el total, después el stock |
| HU-05 | ◐ | ✔ | ✔ | ✔ | ✔ | ✔ | Depende de HU-04 (necesita ventas). Se acepta y se ordena después de HU-04 |
| HU-06 | ◐ | ✔ | ✔ | ✔ | ✔ | ✔ | Depende de HU-05 (reponer stock) |
| HU-09 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | La historia original "como usuario quiero un sistema seguro" se reescribió: no era estimable ni testable |
| HU-11 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | Proviene de la SC-001 |
| HU-13 | ◐ | ✔ | ✔ | ✔ | ✔ | ✔ | Proviene de la SC-002; depende de HU-05 (descuento de stock) |

✔ cumple · ◐ cumple con una dependencia aceptada

## Catálogo

### HU-01 · Registrar categorías

**Como** gerente, **quiero** registrar y editar las categorías de productos, **para** ordenar mi catálogo.
Requerimientos: RF-01.

1. **Dado** que no existe la categoría "Lácteos", **cuando** la registro, **entonces** aparece en la lista de categorías.
2. **Dado** que ya existe "Lácteos", **cuando** intento registrar otra con el mismo nombre, **entonces** el sistema lo impide y me lo indica.
3. **Dado** que "Lácteos" tiene productos, **cuando** intento eliminarla, **entonces** el sistema lo impide y explica el motivo.

### HU-02 · Registrar productos

**Como** gerente, **quiero** registrar productos con precio, stock y categoría, **para** tener el catálogo completo en el sistema.
Requerimientos: RF-02.

1. **Dado** que existe la categoría "Lácteos", **cuando** registro "Leche entera 1 L" con precio S/ 4.80 y stock 24, **entonces** aparece en el catálogo con esos datos.
2. **Dado** el formulario de producto, **cuando** ingreso un precio o un stock negativo, **entonces** el sistema no lo guarda y me indica el campo.
3. **Dado** el formulario de producto, **cuando** no elijo una categoría, **entonces** el sistema no lo guarda.

### HU-03 · Buscar productos

**Como** vendedor, **quiero** buscar un producto por nombre o categoría, **para** agregarlo rápido a la venta.
Requerimientos: RF-03.

1. **Dado** que existen "Leche entera 1 L" y "Leche evaporada", **cuando** escribo "lec", **entonces** veo ambos productos.
2. **Dado** que elijo la categoría "Lácteos", **cuando** filtro, **entonces** veo solo los productos de esa categoría.

## Ventas

### HU-04 · Registrar una venta

**Como** vendedor, **quiero** registrar una venta con varios productos y ver el total calculado, **para** cobrar sin errores de cálculo.
Requerimientos: RF-04, RNF-03, RNF-04.

1. **Dado** que agrego 2 "Leche entera 1 L" (S/ 4.80) y 1 "Pan de molde" (S/ 7.50), **cuando** reviso la venta, **entonces** el total es **S/ 17.10**.
2. **Dado** una venta con productos, **cuando** cambio una cantidad, **entonces** el subtotal y el total se recalculan al instante.
3. **Dado** una venta de 3 productos, **cuando** la registra un vendedor capacitado 15 minutos, **entonces** tarda 2 minutos o menos.

### HU-05 · Descontar el stock

**Como** gerente, **quiero** que el stock se descuente al vender y que no se venda lo que no hay, **para** conocer mi stock real.
Requerimientos: RF-05, RNF-05.

1. **Dado** "Leche entera 1 L" con stock 24, **cuando** se registra una venta de 2, **entonces** el stock queda en 22.
2. **Dado** "Pan de molde" con stock 2, **cuando** intento vender 3, **entonces** la venta se rechaza y el stock sigue en 2.
3. **Dado** una venta de dos productos en la que falla el descuento del segundo, **cuando** se intenta registrar, **entonces** no se guarda la venta ni cambia ningún stock.

### HU-06 · Anular una venta

**Como** supervisora, **quiero** anular una venta indicando el motivo, **para** corregir errores sin perder el registro.
Requerimientos: RF-06.

1. **Dado** una venta registrada de 2 "Leche entera 1 L", **cuando** la anulo con el motivo "cobro duplicado", **entonces** su estado es ANULADA, el stock se repone en 2 y quedan registrados mi usuario y el motivo.
2. **Dado** que soy VENDEDOR, **cuando** busco la opción de anular, **entonces** no la veo.
3. **Dado** una venta ya anulada, **cuando** intento anularla otra vez, **entonces** el sistema lo impide.

### HU-11 · Registrar al cliente en la venta

**Como** vendedor, **quiero** registrar al cliente con su DNI o RUC en la venta, **para** emitir su comprobante a su nombre.
Requerimientos: RF-11, RNF-07. Origen: SC-001.

1. **Dado** una venta sin cliente, **cuando** la registro, **entonces** se registra sin pedir datos del cliente y en 2 minutos o menos, como exige RNF-04.
2. **Dado** un cliente con RUC registrado, **cuando** lo elijo en la venta, **entonces** la venta registrada muestra su nombre y su RUC.
3. **Dado** que no inicié sesión, **cuando** consulto clientes, **entonces** no obtengo ningún dato.

### HU-13 · Alerta de stock mínimo

**Como** gerente, **quiero** recibir una alerta cuando un producto llegue a su stock mínimo, **para** pedirlo al proveedor a tiempo.
Requerimientos: RF-13. Origen: SC-002.

1. **Dado** "Aceite vegetal 1 L" con stock mínimo 5 y stock 6, **cuando** se vende 1 unidad, **entonces** aparece en la lista de alertas de stock.
2. **Dado** un producto sin stock mínimo configurado, **cuando** se registra, **entonces** su stock mínimo es 5.

## Reportes

### HU-07 · Ventas por rango de fechas

**Como** supervisora, **quiero** consultar las ventas de un rango de fechas con su total, **para** cerrar caja rápido.
Requerimientos: RF-07.

1. **Dado** tres ventas registradas y una anulada el 10/05/2027, **cuando** consulto el 10/05/2027, **entonces** veo las cuatro y el total suma solo las tres registradas.
2. **Dado** un rango sin ventas, **cuando** lo consulto, **entonces** veo el mensaje "No hay ventas en este rango" y total S/ 0.00.

### HU-08 · Productos más vendidos

**Como** gerente, **quiero** ver los productos más vendidos de un periodo, **para** decidir mis compras con datos.
Requerimientos: RF-08.

1. **Dado** las ventas de mayo, **cuando** consulto los más vendidos de mayo, **entonces** veo la lista ordenada por cantidad vendida, de mayor a menor.
2. **Dado** una venta anulada, **cuando** consulto el reporte, **entonces** sus productos no se cuentan.

### HU-12 · Ventas por cliente

**Como** gerente, **quiero** ver cuánto me compra cada cliente en un periodo, **para** ofrecer promociones a los clientes frecuentes.
Requerimientos: RF-12. Origen: SC-001.

1. **Dado** dos ventas registradas a "Bodega San Martín", **cuando** consulto mayo, **entonces** veo su total de compras.
2. **Dado** una venta anulada de ese cliente, **cuando** consulto, **entonces** no se suma.

## Seguridad

### HU-09 · Iniciar sesión

**Como** vendedor, **quiero** iniciar sesión con mi usuario y contraseña, **para** que nadie más registre ventas a mi nombre.
Requerimientos: RF-09, RNF-01, RNF-02.

1. **Dado** un usuario activo, **cuando** ingreso sus credenciales correctas, **entonces** entro al sistema con las opciones de mi rol.
2. **Dado** una contraseña incorrecta, **cuando** intento ingresar, **entonces** veo "Usuario o contraseña incorrectos", sin indicar cuál falló.
3. **Dado** que pasé 30 minutos sin actividad, **cuando** hago cualquier acción, **entonces** el sistema me pide iniciar sesión otra vez.
4. **Dado** que inicié sesión, **cuando** elijo «Cerrar sesión», **entonces** vuelvo a la pantalla de ingreso y ninguna opción queda accesible sin ingresar otra vez.

### HU-10 · Asignar roles

**Como** gerente, **quiero** asignar un rol a cada usuario, **para** que cada quien haga solo lo que le corresponde.
Requerimientos: RF-10.

1. **Dado** un usuario con rol VENDEDOR, **cuando** ingresa, **entonces** no ve las opciones de anular ventas ni de editar precios.
2. **Dado** que cambio el rol de un usuario a SUPERVISOR, **cuando** vuelve a iniciar sesión, **entonces** ve la opción de anular ventas.

## Cobertura de la matriz

| Requerimiento | Historias |
|---|---|
| RF-01 · RF-02 · RF-03 | HU-01 · HU-02 · HU-03 |
| RF-04 · RF-05 · RF-06 | HU-04 · HU-05 · HU-06 |
| RF-07 · RF-08 | HU-07 · HU-08 |
| RF-09 · RF-10 | HU-09 · HU-10 |
| RF-11 · RF-12 | HU-11 · HU-12 |
| RF-13 | HU-13 |
| RNF-01 · RNF-02 | HU-09 (criterios) |
| RNF-03 · RNF-04 | HU-04 (criterio 3) |
| RNF-05 | HU-05 (criterio 3) |
| RNF-07 | HU-11 (criterio 3) |
| RNF-06 (compatibilidad) | Sin historia: se verifica en las pruebas de sistema (semana 15) |
