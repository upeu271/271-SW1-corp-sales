# Plantilla · Historias de usuario

> **Cómo usarla.** Copia este archivo a `proyecto/05-scrum/historias-usuario.md` en el repositorio de tu equipo y reemplaza cada texto entre `< >`.
> Se llena en la **semana 8**, a partir de la matriz de requerimientos en línea base; en la semana 9 las historias se estiman y se ordenan en el Product Backlog.
> Escribe **una historia por cada requerimiento funcional** como mínimo y lleva los no funcionales a los criterios de aceptación.
> Ejemplo lleno: [historias de usuario del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-08/proyecto/05-scrum/historias-usuario.md) y su [CSV](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-08/proyecto/05-scrum/historias-usuario.csv).

| Campo | Valor |
|---|---|
| Proyecto | `<nombre del sistema y organización>` |
| Responsable | `<Product Owner>`, con los Developers |
| Fecha | `<dd/mm/aaaa>` (semana 8) |
| Versión | 1.0 |
| Base | Línea base `<LB-xx>` (`<n>` RF, `<n>` RNF) · Resumen en `historias-usuario.csv` |

**Formato:** *Como* &lt;rol&gt;, *quiero* &lt;acción&gt;, *para* &lt;beneficio&gt;. Los criterios de aceptación se escriben como escenarios **Dado / Cuando / Entonces**.
Las historias todavía **no tienen estimación ni orden**: eso se hace en la semana 9, al formar el Product Backlog.

## Verificación INVEST

Cada historia se revisó con los criterios INVEST (Wake, 2003): **I**ndependiente, **N**egociable, **V**aliosa, **E**stimable, pe**S**ueña (*Small*) y **T**estable.

| Historia | I | N | V | E | S | T | Observación |
|---|:---:|:---:|:---:|:---:|:---:|:---:|---|
| `<HU-01>` | `<✔ / ◐>` | `<✔>` | `<✔>` | `<✔>` | `<✔>` | `<✔>` | `<dependencia aceptada, división o reescritura; — si no hay>` |

✔ cumple · ◐ cumple con una dependencia aceptada

## `<Módulo 1>`

### `<HU-01>` · `<Título corto con verbo>`

**Como** `<rol real de la organización>`, **quiero** `<acción, sin detalles técnicos>`, **para** `<beneficio para el negocio o el usuario>`.
Requerimientos: `<RF-xx, RNF-xx>`. `<Origen: SC-xxx, si proviene de una solicitud de cambio>`

1. **Dado** `<contexto con datos concretos>`, **cuando** `<acción>`, **entonces** `<resultado observable>`.
2. **Dado** `<contexto>`, **cuando** `<acción que debe fallar>`, **entonces** `<el sistema lo impide y lo indica>`.
3. **Dado** `<contexto>`, **cuando** `<acción>`, **entonces** `<resultado con número y unidad si viene de un RNF>`.

### `<HU-02>` · `<Título>`

**Como** `<rol>`, **quiero** `<acción>`, **para** `<beneficio>`.
Requerimientos: `<RF-xx>`.

1. **Dado** `<…>`, **cuando** `<…>`, **entonces** `<…>`.
2. **Dado** `<…>`, **cuando** `<…>`, **entonces** `<…>`.

## Cobertura de la matriz

| Requerimiento | Historias |
|---|---|
| `<RF-01>` | `<HU-01>` |
| `<RNF-01>` | `<HU-xx (criterio n)>` |
| `<RNF-xx>` | `<Sin historia: se verifica en … (semana …)>` |

## CSV de resumen

Crea también `proyecto/05-scrum/historias-usuario.csv` con una fila por historia. Los requerimientos múltiples se separan con `;` y la última columna es el **número** de criterios:

```csv
id,rol,quiero,para,requerimientos,criterios
<HU-01>,<rol>,<acción>,<beneficio>,<RF-01;RNF-02>,<3>
```

Y agrega la columna `historia` al final de `proyecto/02-requerimientos/matriz-requerimientos.csv` (columna **HU** en la vista `.md`).

## Ejemplo del caso guía

Extracto real de la rama [`semana-08`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-08/proyecto/05-scrum/historias-usuario.md):

> ### HU-04 · Registrar una venta
>
> **Como** vendedor, **quiero** registrar una venta con varios productos y ver el total calculado, **para** cobrar sin errores de cálculo.
> Requerimientos: RF-04, RNF-03, RNF-04.
>
> 1. **Dado** que agrego 2 "Leche entera 1 L" (S/ 4.80) y 1 "Pan de molde" (S/ 7.50), **cuando** reviso la venta, **entonces** el total es **S/ 17.10**.
> 2. **Dado** una venta con productos, **cuando** cambio una cantidad, **entonces** el subtotal y el total se recalculan al instante.
> 3. **Dado** una venta de 3 productos, **cuando** la registra un vendedor capacitado 15 minutos, **entonces** tarda 2 minutos o menos.

Su fila en la tabla INVEST y en el CSV:

| Historia | I | N | V | E | S | T | Observación |
|---|:---:|:---:|:---:|:---:|:---:|:---:|---|
| HU-04 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | Se separó de HU-05: primero el total, después el stock |

```csv
HU-04,vendedor,registrar una venta con varios productos y ver el total calculado,cobrar sin errores de cálculo,RF-04;RNF-03;RNF-04,3
```

Observa: el rol es un usuario real; el beneficio responde «¿para qué?»; el criterio 1 tiene datos que permiten rehacer la cuenta (2 × 4.80 + 7.50 = 17.10); y el criterio 3 lleva el RNF-04 a la historia con un número verificable.

## Lista de verificación

- [ ] Cada requerimiento funcional de la línea base tiene al menos una historia, y cada historia indica sus requerimientos.
- [ ] Ningún rol es técnico («desarrollador», «base de datos») ni genérico («usuario») sin necesidad.
- [ ] Cada historia tiene un beneficio que no repite la acción.
- [ ] Cada historia tiene de 2 a 4 criterios Dado / Cuando / Entonces con datos concretos y verificables con sí o no.
- [ ] Los RNF aparecen como criterios o tienen anotado cómo se verificarán.
- [ ] La tabla INVEST está completa y cada ◐ tiene su observación.
- [ ] El CSV y la columna de historia de la matriz coinciden con el Markdown.
