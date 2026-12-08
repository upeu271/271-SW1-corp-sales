# Plantilla · Acta de Sprint Review y Sprint Retrospective

> **Cómo usarla.** Esta plantilla tiene **dos partes** que se guardan en archivos separados en el repositorio de tu equipo:
> la parte 1 en `proyecto/05-scrum/sprint-NN/sprint-review.md` y la parte 2 en `proyecto/05-scrum/sprint-NN/retrospectiva.md`. Reemplaza cada texto entre `< >`.
> Se usa desde la **semana 10**, al cierre de **cada Sprint**: primero la Review (con los interesados) y después la Retrospective (solo el Scrum Team), que **cierra** el Sprint.
> Ejemplos llenos: [Sprint Review](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-10/proyecto/05-scrum/sprint-01/sprint-review.md) y [retrospectiva](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-10/proyecto/05-scrum/sprint-01/retrospectiva.md) del Sprint 1 del Equipo Puente.

> [!NOTE]
> **Sprint Review:** inspecciona el resultado del Sprint con los interesados y decide las adaptaciones futuras; es una sesión de trabajo, no una presentación. Lo que no cumple la Definición de Terminado **no se presenta** como terminado: vuelve al Product Backlog.
> **Sprint Retrospective:** planifica formas de aumentar la calidad y la efectividad; inspecciona personas, interacciones, procesos, herramientas y la Definición de Terminado (Schwaber y Sutherland, 2020).

---

## Parte 1 · `sprint-review.md`

# Sprint Review · Sprint `<n>`

| Campo | Valor |
|---|---|
| Fecha | `<día dd/mm/aaaa, hh:mm>`, `<duración real>` min |
| Asistentes | `<Scrum Team completo y nombres de los interesados (patrocinador, usuarios)>` |
| Objetivo del Sprint | `<copiado del Sprint Backlog>` |
| Resultado | `<✅ Objetivo cumplido / ❌ Objetivo no cumplido>` — `<n>` de `<n>` historias terminadas |

### Increment presentado

> Una fila por historia del Sprint Backlog. **Evidencia** = dato verificable: valor esperado obtenido, tiempo medido, pull request aprobado, enlace a la prueba.

| Historia | Pts | ¿Terminada? | Evidencia |
|---|:---:|:---:|---|
| `<HU-nn Título>` | `<n>` | `<✅ / ❌>` | `<criterios verificados y cómo; si ❌: qué falta y qué punto de la Definición de Terminado no se cumple>` |

> `<Una o dos oraciones: por qué el objetivo se cumplió (o no) y cómo se trató lo no terminado.>`

### Retroalimentación de los interesados

| Comentario | Tipo | Acción |
|---|---|---|
| `<"cita breve">` | `<Mejora dentro de una historia / Idea nueva / Validación / Defecto>` | `<qué se hará: tarea del siguiente Sprint, idea para el Product Backlog, solicitud de cambio, ninguna>` |

> Una **idea nueva** no entra al Sprint en curso ni a la línea base por sí sola: el Product Owner la anota y, si cambia lo aprobado, se tramita una **solicitud de cambio**.

### Product Backlog actualizado

- `<Historias no terminadas: a qué posición vuelven y con cuánto trabajo pendiente. Conservan sus puntos originales.>`
- `<Cambios de orden y por qué.>`
- Puntos pendientes: **`<n>`** (`<total>` − `<terminados>` terminados).

---

## Parte 2 · `retrospectiva.md`

# Sprint Retrospective · Sprint `<n>`

| Campo | Valor |
|---|---|
| Fecha | `<día dd/mm/aaaa, hh:mm>`, `<duración real>` min |
| Participan | Scrum Team (`<sin / con>` interesados) |
| Facilita | `<nombre (Scrum Master)>` |
| Técnica | `<Tablero Mantener / Mejorar / Probar con votación por puntos (u otra)>` |
| Datos de entrada | `<enlaces a metricas.md y dailies.md>` |
| Acciones del Sprint anterior | `<AM-nn: cumplida / no cumplida y por qué · "Primer Sprint: no hay" >` |

### Tablero

> Cada tarjeta es un **hecho observable** sobre el proceso, no un juicio sobre una persona. Anota los votos: cada participante reparte el mismo número de puntos.

| 👍 Mantener | 🔧 Mejorar | 🧪 Probar |
|---|---|---|
| `<lo que funcionó> (<n> votos)` | `<lo que falló o costó> (<n> votos)` | `<experimento para el siguiente Sprint> (<n> votos)` |

### Análisis de la causa (5 porqués) del problema más votado

> Sigue preguntando hasta llegar a una causa que el equipo **pueda cambiar**. Si la respuesta es «porque alguien se enfermó» o «porque el cliente cambió de idea», pregunta por qué el equipo no pudo reaccionar.

1. ¿Por qué `<problema>`? Porque `<respuesta 1>`.
2. ¿Por qué `<respuesta 1>`? Porque `<respuesta 2>`.
3. ¿Por qué `<respuesta 2>`? Porque `<respuesta 3>`.
4. ¿Por qué `<respuesta 3>`? Porque `<respuesta 4>`.
5. ¿Por qué `<respuesta 4>`? Porque `<causa raíz>`.

### Acciones de mejora para el Sprint `<n + 1>`

> De **una a tres** acciones. Cada una: específica, medible, alcanzable, relevante y con plazo (SMART), con **un** responsable y una forma de verificarla con datos que el equipo ya produce.

| ID | Acción | Responsable | Cómo se verificará |
|---|---|---|---|
| `<AM-nn>` | `<qué cambia exactamente>` | `<nombre>` | `<dato o artefacto del siguiente Sprint que mostrará si se cumplió>` |

---

## Ejemplo del caso guía

Extracto real del Sprint 1 del Equipo Puente (rama `semana-10`).

**Sprint Review (lunes 17/05/2027, 50 min, con Rosa)** · Resultado: ✅ **Objetivo cumplido** — 3 de 4 historias terminadas.

| Historia | Pts | ¿Terminada? | Evidencia |
|---|:---:|:---:|---|
| HU-04 Registrar una venta | 8 | ✅ | Venta de 2 "Leche entera 1 L" + 1 "Pan de molde" = S/ 17.10; prueba de usabilidad del 16/05: 1 min 50 s |
| HU-03 Buscar productos | 2 | ❌ | Búsqueda por nombre lista; **el filtro por categoría (T08) no se terminó** y la historia no cumple la Definición de Terminado |

| Comentario | Tipo | Acción |
|---|---|---|
| "El total debería verse más grande: el vendedor lo dicta en voz alta" | Mejora dentro de HU-04 (RF-04) | Se agrega al Sprint 2 como tarea de ajuste; no cambia el alcance |
| "¿Puede calcular el vuelto?" | Idea nueva | Ana la anota como idea; Rosa decide no pedirla por ahora |

- **HU-03** vuelve al Product Backlog en el **primer lugar**, con 1.5 h de trabajo pendiente (T08 y T09); se mantiene en 2 puntos.
- Puntos pendientes: **36** (49 − 13 terminados).

**Sprint Retrospective (lunes 17/05/2027, 40 min, facilita Bruno)**

| 👍 Mantener | 🔧 Mejorar | 🧪 Probar |
|---|---|---|
| La programación en pareja en T12 evitó errores en el cálculo del total (3 votos) | El acuerdo de ayuda se aplicó un día tarde cuando Diego enfermó (4 votos) | Revisar el burndown al inicio de cada Daily (2 votos) |
| Las preguntas a Rosa se resolvieron en menos de un día (2 votos) | Las tareas de verificación quedaron todas para el final del Sprint (3 votos) | Verificar cada criterio apenas termina su tarea, no al final (3 votos) |

1. ¿Por qué HU-03 no se terminó? Porque T08 quedó detenida dos días.
2. ¿Por qué quedó detenida? Porque Diego enfermó y nadie la tomó.
3. ¿Por qué nadie la tomó el jueves? Porque se decidió esperar al viernes.
4. ¿Por qué se esperó? Porque el acuerdo de ayuda no decía **quién** decide la pareja de apoyo.
5. ¿Por qué no lo decía? Porque se escribió sin un caso real.

| ID | Acción | Responsable | Cómo se verificará |
|---|---|---|---|
| AM-02 | Cada tarea de implementación tiene su verificación inmediatamente después en el tablero | Elena | En el burndown del Sprint 2 no se acumulan horas de verificación al final |
| AM-03 | El pronóstico del Sprint 2 no supera la velocidad del Sprint 1 (13 puntos) | Ana y Developers | Sprint Backlog del Sprint 2 |

Observa: la evidencia de HU-04 son **los datos de sus criterios** (S/ 17.10 y menos de 2 minutos); HU-03 **no** se presenta como terminada; y cada acción se verifica con un artefacto del Sprint siguiente.

## Lista de verificación

**Sprint Review**

- [ ] Asistieron los interesados clave (o se explica cómo se recogió su retroalimentación).
- [ ] Cada historia tiene evidencia verificable; ninguna historia incompleta aparece como terminada.
- [ ] La retroalimentación está clasificada y cada comentario tiene una acción (o «—»).
- [ ] El Product Backlog (`.csv` y `.md`) se actualizó en el mismo pull request, con su nueva versión.

**Sprint Retrospective**

- [ ] Se revisaron las acciones de la retrospectiva anterior.
- [ ] El tablero tiene votos y ninguna tarjeta culpa a una persona.
- [ ] Los 5 porqués llegan a una causa que el equipo puede cambiar.
- [ ] Hay de una a tres acciones, cada una con responsable y forma de verificación.
- [ ] Las acciones aparecen en el Sprint Backlog o en el proceso del siguiente Sprint.
