# Proceso de desarrollo con Scrum

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas del Minimarket El Puente |
| Responsable | Bruno (Scrum Master), con todo el Scrum Team |
| Fecha | 26/04/2027 (semana 7) |
| Versión | 1.0 |
| Base | *La Guía de Scrum* (Schwaber y Sutherland, 2020) · [Charter v1.2, sección 16](../04-charter/project-charter.md#16-marco-de-trabajo-scrum-previsto) · [Comparación Scrum, Kanban y XP](comparativa-scrum-kanban-xp.md) |

## 1. Por qué Scrum

El proyecto tiene requerimientos que ya cambiaron (SC-001), una patrocinadora que quiere ver avances frecuentes y un equipo con pocas horas por semana.
Scrum aporta **ciclos cortos con revisión** y **roles claros**; de XP se adoptan dos prácticas técnicas y de Kanban la visualización con límite de trabajo en curso
(ver la [comparación](comparativa-scrum-kanban-xp.md)).

## 2. Flujo del Sprint

```mermaid
flowchart LR
    PB[("Product Backlog<br/>Objetivo del Producto")] --> SP["Sprint Planning<br/>lunes · máx. 2 h"]
    SP --> SB[("Sprint Backlog<br/>Objetivo del Sprint")]
    SB --> D["Trabajo diario<br/>Daily Scrum 15 min (mar–vie)"]
    D --> D
    D --> I[("Increment<br/>Definición de Terminado")]
    I --> SR["Sprint Review<br/>con Rosa · máx. 1 h"]
    SR --> RE["Sprint Retrospective<br/>máx. 45 min"]
    RE -->|"mejoras"| SP
    SR -->|"retroalimentación"| PB
```

## 3. Pilares y valores en la práctica

| Pilar (Guía 2020) | Cómo lo aplica el Equipo Puente |
|---|---|
| Transparencia | Backlogs y tablero públicos en el repositorio; burndown actualizado cada día |
| Inspección | Daily Scrum, Sprint Review con la patrocinadora y revisión de cada pull request |
| Adaptación | Cada retrospectiva produce al menos una mejora que entra en el siguiente Sprint Backlog |

Valores: **compromiso, foco, franqueza, respeto y coraje**. El acuerdo de franqueza del equipo: "si una tarea está bloqueada más de un día, se dice en la Daily".

## 4. Responsabilidades

| Responsabilidad | Integrante | Decide | No hace |
|---|---|---|---|
| Product Owner | Ana | El orden del Product Backlog y si un elemento del Increment se acepta | Asignar tareas a los Developers |
| Scrum Master | Bruno | Cómo facilitar los eventos y a quién escalar un impedimento | Decidir el alcance ni dar órdenes técnicas |
| Developers | Carla, Diego, Elena | Cómo convertir el Sprint Backlog en un Increment terminado | Cambiar el Objetivo del Sprint sin hablar con el PO |

## 5. Eventos y calendario semanal

| Día | Evento | Hora | Duración máxima | Entrada | Salida |
|---|---|---|---|---|---|
| Lunes | Sprint Review del Sprint anterior | 19:00 | 1 h | Increment terminado | Product Backlog actualizado |
| Lunes | Sprint Retrospective | 20:00 | 45 min | Datos del Sprint (burndown, impedimentos) | Una o dos mejoras concretas |
| Lunes | Sprint Planning | 20:45 | 2 h | Product Backlog ordenado, velocidad, capacidad | Sprint Backlog con Objetivo del Sprint |
| Mar–vie | Daily Scrum | 21:00 | 15 min | Avance hacia el Objetivo del Sprint | Plan para las siguientes 24 h; impedimentos visibles |

> Durante el curso, la Review, la Retrospective y la Planning se hacen en la sesión de clase del lunes.

## 6. Artefactos

| Artefacto | Dónde vive | Compromiso |
|---|---|---|
| Product Backlog | `proyecto/05-scrum/product-backlog.csv` (desde la semana 9) | Objetivo del Producto (Charter, sección 16.2) |
| Sprint Backlog | `proyecto/05-scrum/sprint-NN/sprint-backlog.md` | Objetivo del Sprint |
| Increment | Versión del sistema en el repositorio de código | Definición de Terminado (sección 7) |

## 7. Definición de Terminado (v1.0)

Levanta la observación **OB-06** de la sustentación: la versión preliminar del Charter era demasiado general. Un elemento del Product Backlog está **terminado** cuando:

- [ ] Todos sus criterios de aceptación se verificaron y la evidencia está en el repositorio.
- [ ] El cambio entró a `main` por un pull request aprobado por otro integrante.
- [ ] La matriz de requerimientos y los diagramas afectados están actualizados.
- [ ] No hay defectos críticos ni altos abiertos asociados.
- [ ] El Product Owner lo revisó en la Sprint Review.

## 8. Prácticas adoptadas de XP y Kanban

| Práctica | Origen | Cómo se aplica |
|---|---|---|
| Programación en pareja para tareas de riesgo alto | XP | Las tareas de la venta (stock, anulación) se hacen en pareja |
| Integración continua | XP | Cada pull request ejecuta las pruebas automáticas del repositorio de código |
| Tablero visible con límite de trabajo en curso | Kanban | Columna *En curso* con límite de **3** tarjetas (una por Developer) |

## 9. Tablero del equipo

| Por hacer | En curso (máx. 3) | En revisión | Terminado |
|---|---|---|---|
| Tareas del Sprint Backlog | Una tarjeta por Developer | Pull request abierto | Cumple la Definición de Terminado |

## 10. Acuerdo de ayuda

Si una tarea está bloqueada **más de un día**, quien la tiene lo dice en la Daily; el Scrum Master asigna a una pareja de apoyo ese mismo día.
