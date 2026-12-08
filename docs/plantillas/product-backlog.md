# Plantilla · Product Backlog

> **Cómo usarla.** Copia este archivo a `proyecto/05-scrum/product-backlog.md` en el repositorio de tu equipo y reemplaza cada texto entre `< >`.
> Se llena en la **semana 9**, a partir de las historias de usuario de la semana 8 y del acta del planning poker, y se **refina** cada semana (no es un documento que se cierra).
> La fuente de datos es `proyecto/05-scrum/product-backlog.csv`; esta tabla es su vista legible. Solo el **Product Owner** cambia el orden.
> Ejemplo lleno: [Product Backlog del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-09/proyecto/05-scrum/product-backlog.md), su [CSV](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-09/proyecto/05-scrum/product-backlog.csv) y el [acta del planning poker](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-09/proyecto/05-scrum/estimacion-planning-poker.md).

| Campo | Valor |
|---|---|
| Proyecto | `<nombre del sistema y organización>` |
| Product Owner | `<nombre>` |
| Fecha | `<dd/mm/aaaa>` (semana `<n>`) |
| Versión | `<1.0>` · Fuente de datos: [`product-backlog.csv`](product-backlog.csv) |
| Línea base | `<LB-xx>` (`<n>` historias, `<n>` puntos) |

## Objetivo del Producto

> `<Copia el Objetivo del Producto del Charter: qué cambia para la organización, para quién y para cuándo. Debe poder decirse, al final, si se cumplió o no.>`

## Elementos ordenados

El orden lo decide el Product Owner según el **valor** para `<la organización>`, las **dependencias** y el **riesgo**: `<resume en una oración la lógica general del orden>`.
Las estimaciones vienen del [planning poker](estimacion-planning-poker.md).

| Orden | Historia | Título | Puntos | Valor | Requerimientos | Estado |
|:---:|---|---|:---:|---|---|---|
| 1 | `<HU-xx>` | `<título corto con verbo>` | `<1, 2, 3, 5, 8, 13, 20>` | `<Muy alto / Alto / Medio / Bajo>` | `<RF-xx, RNF-xx>` | `<Sprint 1 / Pendiente>` |
| 2 | `<HU-xx>` | `<…>` | `<…>` | `<…>` | `<…>` | `<…>` |
| | | **Total** | **`<suma>`** | | | |

## Decisiones de orden

> Mínimo tres. Cada una dice **qué** se decidió y **por qué** (valor, dependencia o riesgo).

- **`<HU-xx>` antes que `<HU-yy>`:** `<motivo>`.
- **`<HU-xx>` en el puesto `<n>`:** `<motivo>`.
- **`<HU-xx>` al final:** `<motivo>`.

## Refinamiento

El Product Backlog se refina `<cuándo y con quién>`: `<qué se hace: aclarar criterios, dividir historias grandes, reestimar, reordenar>`.

## CSV de datos (`product-backlog.csv`)

```csv
orden,id,titulo,puntos,valor,requerimientos,estado,sprint
1,<HU-xx>,<título>,<puntos>,<valor>,<RF-xx;RNF-xx>,<Seleccionada / Pendiente>,<Sprint 1 o vacío>
```

Los requerimientos múltiples se separan con `;`. Las historias del Sprint en curso tienen `estado = Seleccionada` y el nombre del Sprint en la última columna.

## Acta del planning poker (`estimacion-planning-poker.md`)

| Campo | Valor |
|---|---|
| Fecha | `<dd/mm/aaaa>` |
| Participan | `<Developers que estiman>`; `<PO>` aclara dudas; `<SM>` facilita |
| Escala | 1, 2, 3, 5, 8, 13, 20 |
| Historia de referencia | **`<HU-xx>` `<título>` = `<n>` puntos** (`<por qué todos la conocen>`) |

| Historia | Ronda 1 (`<Dev 1>` · `<Dev 2>` · `<Dev 3>`) | Discusión | Ronda 2 | Estimación |
|---|---|---|---|:---:|
| `<HU-xx>` | `<n · n · n>` | `<Consenso inmediato / quién votó distinto y qué supuesto tenía>` | `<n · n · n o —>` | **`<n>`** |

**Lecciones:** `<qué supuestos distintos salieron a la luz; qué requerimiento se había olvidado>`.

## Ejemplo del caso guía

Extracto del Product Backlog del Equipo Puente (rama `semana-09`):

> **Objetivo del Producto:** Que el Minimarket El Puente registre cada venta con su stock actualizado al instante y decida sus compras con datos, antes de abrir nuevas cajas en 2028.

| Orden | Historia | Título | Puntos | Valor | Requerimientos | Estado |
|:---:|---|---|:---:|---|---|---|
| 1 | HU-01 | Registrar categorías | 2 | Medio | RF-01 | Sprint 1 |
| 2 | HU-02 | Registrar productos | 3 | Alto | RF-02 | Sprint 1 |
| 3 | HU-03 | Buscar productos | 2 | Alto | RF-03 | Sprint 1 |
| 4 | HU-04 | Registrar una venta | 8 | Muy alto | RF-04, RNF-03, RNF-04 | Sprint 1 |
| 5 | HU-05 | Descontar el stock | 5 | Muy alto | RF-05, RNF-05 | Pendiente |
| 6 | HU-09 | Iniciar sesión | 5 | Alto | RF-09, RNF-01, RNF-02 | Pendiente |
| … | … | … | … | … | … | … |
| 10 | HU-13 | Alerta de stock mínimo | 3 | Medio | RF-13 | Pendiente |
| 13 | HU-12 | Ventas por cliente | 2 | Bajo | RF-12 | Pendiente |
| | | **Total** | **49** | | | |

Decisiones de orden:

- **HU-04 antes que HU-05:** sin ventas no hay stock que descontar (dependencia).
- **HU-09 y HU-10 en los puestos 6 y 7:** el acceso por roles protege la anulación (HU-06), que va después.
- **HU-13 (SC-002) en el puesto 10:** tiene valor, pero depende de HU-05 y no bloquea la venta.
- **HU-12 al final:** es *Could* en la matriz.

Una fila del planning poker con discusión:

| Historia | Ronda 1 (Carla · Diego · Elena) | Discusión | Ronda 2 | Estimación |
|---|---|---|---|:---:|
| HU-04 | 5 · 13 · 8 | Diego (13): cabecera–detalle y prueba de usabilidad con un vendedor; Carla (5): ya existe en LP2 | 8 · 8 · 8 | **8** |

## Lista de verificación

- [ ] El Objetivo del Producto coincide con el del Charter y se puede verificar.
- [ ] Están **todas** las historias de usuario vigentes, cada una con sus requerimientos.
- [ ] Cada historia tiene una estimación del planning poker; ninguna de 13 o más quedó sin discutir su división.
- [ ] El orden respeta las dependencias anotadas en la verificación INVEST.
- [ ] Hay al menos tres decisiones de orden con su motivo.
- [ ] El total de puntos de la tabla coincide con la suma del CSV.
- [ ] El `.md` y el `.csv` dicen lo mismo (orden, puntos, estado).
- [ ] Si entró una historia nueva por un cambio de alcance, existe su solicitud de cambio y la nueva línea base.
