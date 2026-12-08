# Plantilla · Proceso de desarrollo con Scrum

> **Cómo usarla.** Copia este archivo a `proyecto/05-scrum/proceso-scrum.md` en el repositorio de tu equipo y reemplaza cada texto entre `< >`.
> Se llena en la **semana 7**, después de comparar Scrum, Kanban y XP en `proyecto/05-scrum/comparativa-scrum-kanban-xp.md`, y se revisa en cada retrospectiva.
> Parte de la sección de Scrum de tu Project Charter: no la contradigas; **detállala**.
> Ejemplos llenos: [proceso del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-07/proyecto/05-scrum/proceso-scrum.md) y su [comparación de Scrum, Kanban y XP](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-07/proyecto/05-scrum/comparativa-scrum-kanban-xp.md).

| Campo | Valor |
|---|---|
| Proyecto | `<nombre del sistema y organización>` |
| Responsable | `<nombre> (Scrum Master), con todo el Scrum Team` |
| Fecha | `<dd/mm/aaaa> (semana 7)` |
| Versión | 1.0 |
| Base | *La Guía de Scrum* (Schwaber y Sutherland, 2020) · `<Charter vX.Y, sección de Scrum>` · Comparación Scrum, Kanban y XP (`comparativa-scrum-kanban-xp.md`) |

## 1. Por qué Scrum

`<Dos o tres oraciones con razones de TU proyecto (cambios de requerimientos, disponibilidad del cliente, horas del equipo, riesgos). Cita el resultado de la comparación: puntajes y qué prácticas tomas de Kanban y de XP.>`

## 2. Flujo del Sprint

> Ajusta los días, las duraciones y los nombres. Mantén las dos flechas de vuelta: son la adaptación.

```mermaid
flowchart LR
    PB[("Product Backlog<br/>Objetivo del Producto")] --> SP["Sprint Planning<br/>«día» · máx. «duración»"]
    SP --> SB[("Sprint Backlog<br/>Objetivo del Sprint")]
    SB --> D["Trabajo diario<br/>Daily Scrum 15 min"]
    D --> D
    D --> I[("Increment<br/>Definición de Terminado")]
    I --> SR["Sprint Review<br/>con «interesado» · máx. «duración»"]
    SR --> RE["Sprint Retrospective<br/>máx. «duración»"]
    RE -->|"mejoras"| SP
    SR -->|"retroalimentación"| PB
```

## 3. Pilares y valores en la práctica

| Pilar (Guía 2020) | Cómo lo aplica el equipo (práctica observable en el repositorio o en los eventos) |
|---|---|
| Transparencia | `<dónde se ve el trabajo y el progreso>` |
| Inspección | `<qué se revisa, cuándo y quién>` |
| Adaptación | `<cómo un hallazgo se convierte en un cambio concreto>` |

Valores: **compromiso, foco, franqueza, respeto y coraje**. Acuerdo verificable que nace de un valor:
`<"si una tarea está bloqueada más de X, se dice en la Daily">`

## 4. Responsabilidades

| Responsabilidad | Integrante | Decide | No hace |
|---|---|---|---|
| Product Owner | `<nombre>` | `<orden del Product Backlog; aceptación del Increment>` | `<asignar tareas…>` |
| Scrum Master | `<nombre>` | `<cómo facilitar; a quién escalar un impedimento>` | `<decidir el alcance…>` |
| Developers | `<nombres>` | `<cómo convertir el Sprint Backlog en un Increment terminado>` | `<cambiar el Objetivo del Sprint sin el PO…>` |

Interesado principal que participa en la Sprint Review (no es parte del Scrum Team): `<nombre y cargo>`.

## 5. Eventos y calendario semanal

Duración del Sprint: `<una semana / dos semanas>`. Las duraciones máximas son proporcionales a las de la Guía para un Sprint de un mes (Planning 8 h, Review 4 h, Retrospective 3 h; la Daily siempre 15 min).

| Día | Evento | Hora | Duración máxima | Entrada | Salida |
|---|---|---|---|---|---|
| `<día>` | Sprint Review del Sprint anterior | `<hh:mm>` | `<…>` | Increment terminado | Product Backlog actualizado |
| `<día>` | Sprint Retrospective | `<hh:mm>` | `<…>` | `<datos del Sprint>` | `<una o dos mejoras concretas>` |
| `<día>` | Sprint Planning | `<hh:mm>` | `<…>` | Product Backlog ordenado, capacidad | Sprint Backlog con Objetivo del Sprint |
| `<días>` | Daily Scrum | `<hh:mm>` | 15 min | Avance hacia el Objetivo del Sprint | Plan para las siguientes 24 h; impedimentos visibles |

## 6. Artefactos

| Artefacto | Dónde vive | Compromiso |
|---|---|---|
| Product Backlog | `<proyecto/05-scrum/product-backlog.csv (desde la semana 9)>` | Objetivo del Producto: `<cítalo o enlázalo>` |
| Sprint Backlog | `<proyecto/05-scrum/sprint-NN/sprint-backlog.md>` | Objetivo del Sprint |
| Increment | `<repositorio o ambiente donde se ve el sistema>` | Definición de Terminado (sección 7) |

## 7. Definición de Terminado (v1.0)

`<Si levanta una observación de la sustentación, cita su ID.>` Un elemento del Product Backlog está **terminado** cuando:

- [ ] `<condición verificable 1: criterios de aceptación y evidencia>`
- [ ] `<condición verificable 2: revisión por pull request>`
- [ ] `<condición verificable 3: qué artefactos se actualizan>`
- [ ] `<condición verificable 4: defectos abiertos permitidos>`
- [ ] `<condición verificable 5: revisión del Product Owner>`

## 8. Prácticas adoptadas de XP y Kanban

| Práctica | Origen | Cómo se aplica en el proyecto |
|---|---|---|
| `<programación en pareja, integración continua, prueba primero…>` | XP | `<en qué tareas, con qué regla>` |
| `<tablero visible con límite WIP>` | Kanban | `<columna y límite>` |

## 9. Tablero del equipo

Herramienta: `<GitHub Projects, Trello, papel con foto en el repositorio…>`

| Por hacer | En curso (máx. `<n>`) | En revisión (máx. `<n>`) | Terminado |
|---|---|---|---|
| `<qué entra aquí>` | `<regla>` | `<regla>` | Cumple la Definición de Terminado |

Políticas explícitas del tablero: `<por ejemplo, cómo cuenta una tarjeta trabajada en pareja>`

## 10. Acuerdo de ayuda

`<Qué pasa cuando una tarea se bloquea: quién lo dice, cuándo, quién asigna apoyo y en qué plazo.>`

## Ejemplo del caso guía

Extracto real del [proceso del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-07/proyecto/05-scrum/proceso-scrum.md) (rama `semana-07`):

| Responsabilidad | Integrante | Decide | No hace |
|---|---|---|---|
| Product Owner | Ana | El orden del Product Backlog y si un elemento del Increment se acepta | Asignar tareas a los Developers |
| Scrum Master | Bruno | Cómo facilitar los eventos y a quién escalar un impedimento | Decidir el alcance ni dar órdenes técnicas |
| Developers | Carla, Diego, Elena | Cómo convertir el Sprint Backlog en un Increment terminado | Cambiar el Objetivo del Sprint sin hablar con el PO |

> **7. Definición de Terminado (v1.0).** Levanta la observación **OB-06** de la sustentación: la versión preliminar del Charter era demasiado general. Un elemento del Product Backlog está **terminado** cuando:
>
> - Todos sus criterios de aceptación se verificaron y la evidencia está en el repositorio.
> - El cambio entró a `main` por un pull request aprobado por otro integrante.
> - La matriz de requerimientos y los diagramas afectados están actualizados.
> - No hay defectos críticos ni altos abiertos asociados.
> - El Product Owner lo revisó en la Sprint Review.

| Práctica | Origen | Cómo se aplica |
|---|---|---|
| Programación en pareja para tareas de riesgo alto | XP | Las tareas de la venta (stock, anulación) se hacen en pareja |
| Integración continua | XP | Cada pull request ejecuta las pruebas automáticas del repositorio de código |
| Tablero visible con límite de trabajo en curso | Kanban | Columna *En curso* con límite de **3** tarjetas (una por Developer) |

Y la evaluación que justificó esa decisión, de su [comparación](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-07/proyecto/05-scrum/comparativa-scrum-kanban-xp.md) (1 = bajo, 5 = alto):

| Necesidad del proyecto | Peso | Scrum | Kanban | XP |
|---|:---:|:---:|:---:|:---:|
| Revisar avances con la patrocinadora en fechas fijas | 3 | 5 | 2 | 4 |
| Roles claros para un equipo de estudiantes | 3 | 5 | 2 | 3 |
| Pocas horas por semana y tareas que se bloquean | 2 | 3 | 5 | 3 |
| Calidad técnica en las operaciones de venta | 2 | 2 | 2 | 5 |
| Evidencias para la evaluación del curso | 2 | 5 | 3 | 3 |
| **Puntaje ponderado** | | **48** | **32** | **43** |

Fíjate en tres cosas: la columna **No hace** evita conflictos antes de que aparezcan; cada condición de la DoD dice **qué revisar**; y cada práctica adoptada responde a una necesidad en la que Scrum **no** fue el mejor (Kanban en tareas que se bloquean, XP en calidad técnica).

## Lista de verificación

- [ ] La sección 1 da razones del proyecto y cita los puntajes de la comparación.
- [ ] El diagrama del flujo del Sprint renderiza en GitHub y tiene las dos flechas de vuelta.
- [ ] Cada pilar tiene una práctica observable, y hay al menos un acuerdo verificable que nace de un valor.
- [ ] PO, SM y Developers tienen nombre, qué deciden y qué no hacen; el interesado principal no aparece como miembro del Scrum Team.
- [ ] Las duraciones de los eventos son coherentes con la duración del Sprint.
- [ ] La Definición de Terminado tiene al menos 5 condiciones verificables.
- [ ] Hay al menos una práctica de XP y una de Kanban con su forma de aplicación.
- [ ] El tablero tiene límites WIP y al menos una política explícita.
- [ ] El documento no contradice la sección de Scrum del Project Charter.
