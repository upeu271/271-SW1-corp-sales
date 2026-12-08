# Plantilla · Sprint Backlog

> **Cómo usarla.** Copia este archivo a `proyecto/05-scrum/sprint-NN/sprint-backlog.md` en el repositorio de tu equipo (una carpeta por Sprint: `sprint-01`, `sprint-02`…) y reemplaza cada texto entre `< >`.
> Se llena en la **Sprint Planning** de cada Sprint; la primera vez, en la **semana 9**. Es el plan **de los Developers**: lo actualizan durante todo el Sprint.
> Antes de llenarla necesitas el [Product Backlog](product-backlog.md) ordenado y estimado, y la capacidad del equipo.
> Ejemplo lleno: [Sprint Backlog del Sprint 1 del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-09/proyecto/05-scrum/sprint-01/sprint-backlog.md).

| Campo | Valor |
|---|---|
| Sprint | `<n>` · del `<día dd/mm>` al `<día dd/mm/aaaa>` |
| Sprint Planning | `<dd/mm/aaaa>` (`<lugar>`), `<duración real>` |
| Capacidad | `<n>` Developers × `<h>` h = **`<total>` h** `<descuenta ausencias conocidas>` |
| Pronóstico | `<n>` historias · **`<n>` puntos** · `<n>` h de tareas |

## Objetivo del Sprint

> **`<Una oración: quién podrá hacer qué al final del Sprint. Debe poder verificarse en la Sprint Review.>`**

## Por qué estas historias

`<Explica en dos o tres líneas: por qué estas historias (orden del Product Backlog, dependencias), por qué juntas cumplen el Objetivo del Sprint y cómo se comprobó que caben (velocidad anterior o, en el primer Sprint, capacidad en horas).>`

## Elementos y tareas

> Cada tarea dura **2 h o menos** (un día o menos) y tiene **un** responsable (o una pareja, si es de riesgo alto). Cada historia termina con una tarea que **verifica sus criterios de aceptación**.

| Historia | Pts | Tarea | Responsable | Horas |
|---|:---:|---|---|:---:|
| `<HU-xx título>` | `<n>` | `<T01 verbo + objeto>` | `<nombre>` | `<h>` |
| | | `<T02 …>` | `<nombre>` | `<h>` |
| | | `<T03 Verificar los n criterios de aceptación>` | `<nombre>` | `<h>` |
| | | **Total** | | **`<h>`** |

## Carga por persona

> Una tarea en pareja consume horas de **las dos** personas.

| Developer | Horas asignadas | Capacidad | ¿Cabe? |
|---|:---:|:---:|:---:|
| `<nombre>` | `<h>` | `<h>` | `<✔ / ✘>` |

## Tablero inicial

| Por hacer | En curso (máx. `<WIP>`) | En revisión | Terminado |
|---|---|---|---|
| `<T01 a Tnn>` | — | — | — |

`<Dónde vive el tablero: esta tabla, GitHub Projects (enlace) o una foto en el repositorio.>`

## Riesgos del Sprint

- `<Tarea o supuesto que puede fallar>`. Plan B: `<qué harán si ocurre>`.

## Ejemplo del caso guía

Extracto del Sprint Backlog del Sprint 1 del Equipo Puente (rama `semana-09`):

| Campo | Valor |
|---|---|
| Sprint | 1 · del lunes 10/05 al domingo 16/05/2027 |
| Sprint Planning | 10/05/2027 (sesión de clase), 1 h 40 min |
| Capacidad | 3 Developers × 6 h = **18 h** |
| Pronóstico | 4 historias · **15 puntos** · 17 h de tareas |

> **Objetivo del Sprint:** Que un vendedor pueda registrar una venta con productos del catálogo y ver su total calculado.

| Historia | Pts | Tarea | Responsable | Horas |
|---|:---:|---|---|:---:|
| HU-04 Registrar una venta | 8 | T10 Diseñar la pantalla de venta | Diego | 1.5 |
| | | T11 Calcular subtotales y total en pantalla | Carla | 2 |
| | | T12 Registrar la venta cabecera–detalle (en pareja) | Carla y Elena | 2 |
| | | T13 Prueba de usabilidad con un vendedor (RNF-04) | Elena | 1 |
| | | T14 Verificar los 3 criterios de aceptación | Elena | 1 |

Riesgo del Sprint: *T13 depende de que un vendedor del minimarket pueda venir el sábado 15/05. Plan B: un compañero de otro equipo que no conozca el sistema.*

> La sección **Carga por persona** no está en el ejemplo del caso: la agrega esta plantilla para que compruebes la capacidad de cada Developer, no solo la del equipo.

## Lista de verificación

- [ ] El Objetivo del Sprint es una sola oración, concreta y verificable en la Sprint Review.
- [ ] Las historias se tomaron **en el orden** del Product Backlog (o se explica por qué se saltó alguna).
- [ ] Juntas, las historias seleccionadas cumplen el Objetivo del Sprint; ninguna sobra.
- [ ] Toda tarea dura 2 h o menos y tiene responsable.
- [ ] Cada historia tiene una tarea que verifica sus criterios de aceptación.
- [ ] Las horas no superan la capacidad, **ni en total ni por persona** (las tareas en pareja cuentan para las dos).
- [ ] El tablero tiene todas las tareas en *Por hacer* y el límite WIP de tu proceso Scrum.
- [ ] El estado de las historias seleccionadas está actualizado en `product-backlog.csv`.
