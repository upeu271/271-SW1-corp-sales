# Proceso adaptado al ciclo de vida de OpenUP

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas del Minimarket El Puente |
| Responsable | Bruno, con todo el equipo |
| Fecha | 31/05/2027 (semana 12) |
| Versión | 1.0 |
| Fuente | OpenUP 1.5.1.5, Eclipse Process Framework · Kroll y MacIsaac (2006) |

## 1. Por qué adaptar Scrum a OpenUP

Scrum organiza muy bien el trabajo **dentro** de cada Sprint, pero no dice cuándo debe estar estable la arquitectura ni cuándo el producto está listo para entregarse.
OpenUP agrega esa mirada de **ciclo de vida completo**: cuatro fases, cada una con un hito que responde una pregunta de negocio.
El equipo **conserva los eventos de Scrum** dentro de cada iteración (micro-incrementos y Daily Scrum) y usa OpenUP para ubicar cada iteración en el ciclo de vida.

## 2. Ciclo de vida del proyecto

```mermaid
flowchart LR
    subgraph I["Inicio"]
        I1["I1<br/>15/03 – 25/04"]
    end
    subgraph E["Elaboración"]
        E1["E1<br/>26/04 – 09/05"]
    end
    subgraph C["Construcción"]
        C1["C1<br/>10/05 – 23/05<br/>Sprints 1 y 2"]
        C2["C2<br/>24/05 – 06/06<br/>Sprints 3 y 4"]
    end
    subgraph T["Transición"]
        T1["T1<br/>07/06 – 27/06"]
    end
    I1 -->|"Hito: Objetivos del ciclo de vida"| E1
    E1 -->|"Hito: Arquitectura del ciclo de vida"| C1
    C1 --> C2
    C2 -->|"Hito: Capacidad operativa inicial"| T1
    T1 -->|"Hito: Liberación del producto"| F(["Entrega 28/06"])
```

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

## 3. Roles de OpenUP en el equipo

| Rol OpenUP | Integrante | Equivalente en Scrum |
|---|---|---|
| Stakeholder | Rosa (patrocinadora), supervisora y vendedores | Interesados (*stakeholders*) |
| Analyst | Ana | Parte de la responsabilidad del Product Owner |
| Project Manager | Bruno | No existe en Scrum: el Scrum Master facilita, no dirige; en OpenUP Bruno además planifica las iteraciones |
| Architect | Carla | Developer con decisiones de arquitectura |
| Developer | Carla y Diego | Developers |
| Tester | Elena | Developer especializada en pruebas |

## 4. Cómo conviven Scrum y OpenUP en el equipo

| Nivel | Qué se usa | Artefacto |
|---|---|---|
| Proyecto | Fases e hitos de OpenUP | Plan del proyecto (semana 13) |
| Iteración (2 semanas) | Plan de iteración de OpenUP que agrupa **dos Sprints** de una semana | Plan de iteración |
| Sprint (1 semana) | Eventos y artefactos de Scrum | Sprint Backlog, Daily, Review, Retrospective |
| Trabajo pendiente | Product Backlog de Scrum = *Work Items List* de OpenUP, que además incluye trabajo que no es historia (documentos, pruebas, capacitación) | Lista de elementos de trabajo (semana 13) |

Ver la [comparación detallada](comparativa-openup-scrum.md).
