# Plantilla · Proceso adaptado al ciclo de vida de OpenUP

> **Cómo usarla.** Copia este archivo a `proyecto/06-openup/proceso-openup.md` en el repositorio de tu equipo y reemplaza cada texto entre `< >`.
> Se llena en la **semana 12**, a partir de tu Charter, tus líneas base y tu proceso Scrum (`proyecto/05-scrum/proceso-scrum.md`); se revisa en la semana 13, cuando llegan el plan del proyecto y el plan de iteración.
> No reemplaza tu proceso Scrum: lo **ubica** dentro de las fases de OpenUP. Acompáñalo con `proyecto/06-openup/comparativa-openup-scrum.md`.
> Ejemplos llenos: [proceso adaptado del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-12/proyecto/06-openup/proceso-openup.md) y su [comparación OpenUP–Scrum](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-12/proyecto/06-openup/comparativa-openup-scrum.md).

| Campo | Valor |
|---|---|
| Proyecto | `<nombre del sistema y organización>` |
| Responsable | `<nombre> (Project Manager), con todo el equipo` |
| Fecha | `<dd/mm/aaaa> (semana 12)` |
| Versión | 1.0 |
| Fuente | OpenUP 1.5.1.5, Eclipse Process Framework · Kroll y MacIsaac (2006) · `<proceso Scrum vX.Y>` |

## 1. Por qué adaptar Scrum a OpenUP

`<Dos o tres oraciones con razones de TU proyecto: qué no te resolvía Scrum (¿cuándo estabilizar la arquitectura?, ¿cuándo está listo para entregar?, ¿qué riesgo técnico es crítico?) y qué conservas de Scrum dentro de cada iteración.>`

## 2. Ciclo de vida del proyecto

> Ajusta los nombres de las iteraciones, las fechas y cuántas iteraciones tiene cada fase. Mantén los **cuatro hitos** con su nombre oficial.

```mermaid
flowchart LR
    subgraph I["Inicio"]
        I1["I1<br/>«dd/mm – dd/mm»"]
    end
    subgraph E["Elaboración"]
        E1["E1<br/>«dd/mm – dd/mm»"]
    end
    subgraph C["Construcción"]
        C1["C1<br/>«dd/mm – dd/mm»<br/>«Sprints»"]
        C2["C2<br/>«dd/mm – dd/mm»<br/>«Sprints»"]
    end
    subgraph T["Transición"]
        T1["T1<br/>«dd/mm – dd/mm»"]
    end
    I1 -->|"Hito: Objetivos del ciclo de vida"| E1
    E1 -->|"Hito: Arquitectura del ciclo de vida"| C1
    C1 --> C2
    C2 -->|"Hito: Capacidad operativa inicial"| T1
    T1 -->|"Hito: Liberación del producto"| F(["Entrega «dd/mm»"])
```

| Fase | Iteración | Fechas | Pregunta que responde el hito | Hito (nombre OpenUP) | Evidencia del caso | Estado |
|---|---|---|---|---|---|---|
| Inicio (*Inception*) | `<I1>` | `<dd/mm – dd/mm/aaaa>` | `<¿Estamos de acuerdo en qué construir y por qué?>` | *Lifecycle Objectives* | `<enlaces: Charter, línea base de requerimientos, riesgos>` | `<✔ / ◐ / 🕓 / ✘>` |
| Elaboración (*Elaboration*) | `<E1>` | `<…>` | `<¿La arquitectura soporta los requerimientos de mayor riesgo?>` | *Lifecycle Architecture* | `<historia de mayor riesgo validada, decisiones técnicas, documento de arquitectura>` | `<…>` |
| Construcción (*Construction*) | `<C1>` | `<…>` | — | — | `<Sprints y puntos terminados>` | `<…>` |
| | `<C2>` | `<…>` | `<¿El producto puede operar con usuarios reales?>` | *Initial Operational Capability* | `<…>` | `<…>` |
| Transición (*Transition*) | `<T1>` | `<…>` | `<¿El producto está listo para entregarse?>` | *Product Release* | `<pruebas, capacitación, acta de aceptación>` | `<…>` |

> Estados: ✔ cumplido con evidencia · ◐ cumplido con una deuda anotada · 🕓 planificado · ✘ sin evidencia.
> **Regla:** la fecha de cada evidencia debe caer **dentro o antes** del cierre de su fase. Si no, el hito no estaba cumplido en esa fecha.

### Adaptación honesta

> `<¿Qué parte del proceso no siguió OpenUP al pie de la letra y por qué? Ejemplo: "la arquitectura ya existía", "Inicio duró 6 semanas porque coincidió con la Unidad 1". Nombra la deuda, su responsable y su fecha.>`

## 3. Roles de OpenUP en el equipo

| Rol OpenUP | Integrante | Equivalente en Scrum |
|---|---|---|
| Stakeholder | `<patrocinador y usuarios>` | `<Interesados (stakeholders)>` |
| Analyst | `<nombre>` | `<…>` |
| Project Manager | `<nombre>` | `<No existe en Scrum: …>` |
| Architect | `<nombre>` | `<…>` |
| Developer | `<nombres>` | `<Developers>` |
| Tester | `<nombre>` | `<…>` |
| Any Role | Todo el equipo | `<enviar solicitudes de cambio, participar en revisiones…>` |

## 4. Cómo conviven Scrum y OpenUP en el equipo

| Nivel | Qué se usa | Artefacto |
|---|---|---|
| Proyecto | Fases e hitos de OpenUP | `<Plan del proyecto (semana 13)>` |
| Iteración (`<n>` semanas) | `<Plan de iteración que agrupa n Sprints>` | `<Plan de iteración>` |
| Sprint (`<n>` semanas) | Eventos y artefactos de Scrum | `<Sprint Backlog, Daily, Review, Retrospective>` |
| Micro-incremento | `<Tarea del Sprint Backlog: horas a pocos días>` | `<T-xx>` |
| Trabajo pendiente | `<Product Backlog = Work Items List, más trabajo que no es historia>` | `<Lista de elementos de trabajo (semana 13)>` |

Ver la comparación detallada en `comparativa-openup-scrum.md`.

## Ejemplo del caso guía

Extracto de la sección 2 del [proceso del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-12/proyecto/06-openup/proceso-openup.md) (rama `semana-12`):

| Fase | Iteración | Fechas | Pregunta que responde el hito | Hito (nombre OpenUP) | Evidencia del caso |
|---|---|---|---|---|---|
| Inicio (*Inception*) | I1 | 15/03 – 25/04/2027 | ¿Estamos de acuerdo en qué construir y por qué? | *Lifecycle Objectives* | Charter v1.2 firmado, matriz LB-01.1, SC-001 |
| Elaboración (*Elaboration*) | E1 | 26/04 – 09/05/2027 | ¿La arquitectura soporta los requerimientos de mayor riesgo? | *Lifecycle Architecture* | Proceso Scrum, historias, Product Backlog; arquitectura de LP2 validada con HU-04 y HU-05 |
| Construcción (*Construction*) | C1 | 10/05 – 23/05/2027 | — | — | Sprints 1 y 2: 25 puntos |
| | C2 | 24/05 – 06/06/2027 | ¿El producto puede operar con usuarios reales? | *Initial Operational Capability* | Sprints 3 y 4 (planificados) |
| Transición (*Transition*) | T1 | 07/06 – 27/06/2027 | ¿El producto está listo para entregarse? | *Product Release* | Pruebas, capacitación, acta de aceptación |

> **Adaptación honesta.** La arquitectura del sistema ya existía (se construyó en LP2), por eso la Elaboración fue corta: se **validó** con las historias de mayor riesgo
> (venta y stock) en lugar de diseñarla desde cero. El documento de arquitectura (*Architecture Notebook*) se formaliza en la semana 14: es una deuda de documentación
> que el equipo reconoce (acción AM-04 de la retrospectiva del Sprint 2).

| Nivel | Qué se usa | Artefacto |
|---|---|---|
| Iteración (2 semanas) | Plan de iteración de OpenUP que agrupa **dos Sprints** de una semana | Plan de iteración |
| Sprint (1 semana) | Eventos y artefactos de Scrum | Sprint Backlog, Daily, Review, Retrospective |

> Fíjate en que el caso guía **no** tiene la columna *Estado*: agrégala en tu versión. Al revisar las fechas de la evidencia de E1 contra los Sprints, verás por qué importa (es el reto avanzado de la semana 12).

## Lista de verificación

- [ ] Las cuatro fases aparecen en orden y cada una tiene al menos una iteración con fechas que no se superponen.
- [ ] Los cuatro hitos usan su nombre oficial (*Lifecycle Objectives*, *Lifecycle Architecture*, *Initial Operational Capability*, *Product Release*).
- [ ] Cada hito tiene una pregunta que los interesados pueden responder con «sí» o «no».
- [ ] Cada evidencia es un enlace a un archivo del repositorio, y su fecha cae dentro o antes del cierre de su fase (o está marcada 🕓 planificada).
- [ ] Los Sprints de Scrum están ubicados dentro de iteraciones concretas.
- [ ] La adaptación honesta nombra al menos una desviación con responsable y fecha.
- [ ] Todos los integrantes tienen al menos un rol de OpenUP, y el Stakeholder es una persona real de la organización.
- [ ] El diagrama Mermaid se ve bien en GitHub.
