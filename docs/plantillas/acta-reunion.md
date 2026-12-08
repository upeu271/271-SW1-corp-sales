# Plantilla · Acta de reunión

> **Cómo usarla.** Copia este archivo a `proyecto/00-equipo/actas/<aaaa-mm-dd>-<tema>.md` en el repositorio de tu equipo (por ejemplo, `2027-04-14-firma-charter.md`) y reemplaza cada texto entre `< >`.
> Se usa por primera vez en la **semana 5**, para registrar la revisión del Project Charter con el patrocinador, y luego en **cualquier reunión** que tome decisiones: con el patrocinador, del comité de control de cambios o del equipo.
> Un acta registra **decisiones y compromisos**, no una transcripción: si nadie decide nada ni se compromete a nada, quizá no hacía falta la reunión.
> Fuentes del ejemplo lleno: [observaciones de la evaluación U1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-05/proyecto/04-charter/observaciones-u1.md) y [Project Charter v1.1, §14 y §15](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-05/proyecto/04-charter/project-charter.md) del caso guía.

| Campo | Valor |
|---|---|
| Proyecto | `<nombre del sistema y organización>` |
| Reunión | `<tipo: revisión con el patrocinador · comité de control de cambios · reunión de equipo…>` |
| Fecha y hora | `<dd/mm/aaaa · hh:mm–hh:mm>` |
| Lugar o medio | `<presencial en… · videollamada por…>` |
| Convocada por | `<nombre y rol>` |
| Redactada por | `<nombre>` |
| Versión del acta | 1.0 |

## 1. Asistentes

| Nombre | Rol en el proyecto | Asistió |
|---|---|:---:|
| `<nombre>` | `<patrocinador · coordinador · enlace…>` | `<✔ / ✘ (motivo)>` |

## 2. Objetivo de la reunión

`<Una oración: qué se tenía que decidir o revisar. Ejemplo: "Revisar el levantamiento de observaciones del Charter y obtener la firma del patrocinador".>`

## 3. Artefactos revisados

| Artefacto | Versión | Enlace |
|---|---|---|
| `<Project Charter>` | `<1.1>` | `<proyecto/04-charter/project-charter.md>` |

## 4. Temas tratados y decisiones

| # | Tema | Decisión | ¿Cambia el alcance? |
|:---:|---|---|:---:|
| 1 | `<qué se discutió>` | `<qué se decidió, en una frase verificable>` | `<No · Sí → SC-xxx>` |

> Si una decisión agrega o quita requerimientos, entregables o fechas comprometidas, no se aplica directamente: se registra una **solicitud de cambio** y se lleva al comité.

## 5. Compromisos

| # | Compromiso (acción concreta) | Responsable | Fecha límite | Estado |
|:---:|---|---|---|---|
| 1 | `<verbo + resultado verificable>` | `<nombre>` | `<dd/mm/aaaa>` | `<Pendiente · Cumplido>` |

## 6. Temas pendientes

- `<lo que quedó sin decidir y cuándo se retoma, o "Ninguno">`

## 7. Próxima reunión

`<fecha o regla del plan de comunicación (por ejemplo, "semanal, los jueves")>`

## 8. Conformidad

| Nombre | Rol | Conforme | Fecha |
|---|---|:---:|---|
| `<nombre>` | `<rol>` | `<✔>` | `<dd/mm/aaaa>` |

## Ejemplo del caso guía

Acta de la reunión en la que Rosa firmó el Charter v1.1. Todos los datos salen de la rama `semana-05`; los que el caso guía **no registra** (hora, lugar, quién convocó y quién redactó) quedan como «—» en lugar de inventarse.

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas del Minimarket El Puente |
| Reunión | Revisión del Project Charter con la patrocinadora |
| Fecha y hora | 14/04/2027 · — |
| Lugar o medio | — |
| Convocada por | — |
| Redactada por | — |
| Versión del acta | 1.0 |

**1. Asistentes**

| Nombre | Rol en el proyecto | Asistió |
|---|---|:---:|
| Rosa | Patrocinadora (gerente y propietaria) | ✔ |
| Bruno | Coordinador del equipo y responsable del levantamiento | ✔ |

**2. Objetivo:** revisar el levantamiento de las observaciones de la evaluación de la Unidad 1 (12/04/2027) y obtener la firma del Project Charter (hito H1).

**3. Artefactos revisados**

| Artefacto | Versión | Enlace |
|---|---|---|
| Project Charter | 1.1 | `proyecto/04-charter/project-charter.md` |
| Observaciones de la evaluación U1 | — | `proyecto/04-charter/observaciones-u1.md` |
| Registro de riesgos | — | `proyecto/04-charter/riesgos.csv` |

**4. Temas tratados y decisiones**

| # | Tema | Decisión | ¿Cambia el alcance? |
|:---:|---|---|:---:|
| 1 | OB-01: indicador de OE-3 | OE-3 se mide con el cierre de caja: ≤ 10 min (hoy 40 min) | No |
| 2 | OB-02 y OB-05: hitos y estimación | Cada hito tiene responsable; las 390 h se reparten por entregable de la EDT | No |
| 3 | OB-03: respuesta al riesgo R-05 | Se reemplaza «verificar en S7» por una medición con fecha y un umbral para el plan B | No |
| 4 | OB-04: comunicación con la patrocinadora | Se agrega la §15, *Plan de comunicación* | No |
| 5 | Línea base | Ninguna observación agrega o quita requerimientos, entregables ni fechas comprometidas: la línea base sigue siendo **LB-01.1** | No |
| 6 | Aprobación | Rosa y Bruno firman el Charter v1.1: **H1 · Charter aprobado** | No |

**5. Compromisos**

| # | Compromiso (acción concreta) | Responsable | Fecha límite | Estado |
|:---:|---|---|---|---|
| 1 | Medir la conexión en caja 3 días seguidos; si falla más de 2 veces al día, activar el plan B (servidor en la red local) | Carla | 26/04/2027 | Pendiente |
| 2 | Sustentar el Charter con los roles, artefactos y eventos de Scrum (versión 1.2) | Bruno | 19/04/2027 (H2) | Pendiente |

**6. Temas pendientes:** ninguno.

**7. Próxima reunión:** según el plan de comunicación (§15): avance del proyecto con la patrocinadora, semanal, los jueves, 20 minutos.

**8. Conformidad**

| Nombre | Rol | Conforme | Fecha |
|---|---|:---:|---|
| Rosa | Patrocinadora | ✔ | 14/04/2027 |
| Bruno | Coordinador del equipo | ✔ | 14/04/2027 |

## Lista de verificación

- [ ] El nombre del archivo empieza con la fecha (`aaaa-mm-dd`) y el acta está en `proyecto/00-equipo/actas/`.
- [ ] Figuran todos los asistentes y los ausentes con su motivo.
- [ ] Cada decisión es una frase verificable y dice si cambia el alcance; si lo cambia, enlaza la SC.
- [ ] Cada compromiso tiene acción concreta, responsable y fecha límite.
- [ ] Los artefactos revisados tienen versión y enlace.
- [ ] No se inventan datos: lo que no se registró queda como «—».
- [ ] Los asistentes dieron su conformidad y el acta llegó a `main` por un pull request.
