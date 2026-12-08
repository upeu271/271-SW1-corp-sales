# Plantilla · Acta de Daily Scrum

> **Cómo usarla.** Copia este archivo a `proyecto/05-scrum/sprint-NN/daily/AAAA-MM-DD.md` en el repositorio de tu equipo (una por cada Daily), o resume todas las Daily del Sprint en una tabla en `sprint-NN/dailies.md`, como hace el caso guía desde la semana 10 y reemplaza cada texto entre `< >`.
> Se presenta en la **semana 8** y se usa en **cada Daily Scrum** desde que empieza tu primer Sprint. Llenarla toma 2 minutos al terminar la reunión; no alargues la Daily para escribirla.
> El proceso del caso guía (días, hora y duración de la Daily) está en el [proceso Scrum del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-08/proyecto/05-scrum/proceso-scrum.md).

> [!NOTE]
> La Daily Scrum es un evento de **15 minutos** para los **Developers**: inspeccionan el avance hacia el **Objetivo del Sprint** y adaptan el Sprint Backlog (Schwaber y Sutherland, 2020).
> La Guía 2020 **no exige** una estructura fija. Las tres preguntas de la sección 3 son una opción; tu equipo puede usar otra, siempre que se enfoque en el Objetivo del Sprint.
> Los problemas que necesitan discusión larga se anotan y se tratan **después** de la Daily, solo con quienes hagan falta.

| Campo | Valor |
|---|---|
| Proyecto | `<nombre del sistema>` |
| Sprint | `<Sprint n>` (`<dd/mm>` – `<dd/mm/aaaa>`) |
| Objetivo del Sprint | `<copiado del Sprint Backlog>` |
| Fecha y hora | `<dd/mm/aaaa hh:mm>` |
| Modalidad | `<presencial / virtual (herramienta)>` |
| Duración real | `<n>` min (máximo 15) |
| Facilita | `<nombre>` |

## 1. Asistencia

| Integrante | Responsabilidad | Asistió |
|---|---|:---:|
| `<nombre>` | Developer | `<✔ / ✘ (avisó)>` |
| `<nombre>` | Product Owner (solo si trabaja en el Sprint Backlog) | `<✔ / —>` |
| `<nombre>` | Scrum Master (si hace falta) | `<✔ / —>` |

## 2. ¿Vamos hacia el Objetivo del Sprint?

`<En una oración: sí / en riesgo / no, y por qué. Ejemplo: "En riesgo: quedan 3 de 6 tareas y la más grande sigue bloqueada".>`

## 3. Avance por Developer (formato opcional)

| Developer | Lo que hice desde la última Daily | Lo que haré hasta la próxima | Impedimentos |
|---|---|---|---|
| `<nombre>` | `<tarea del Sprint Backlog y su estado>` | `<tarea>` | `<ninguno / descripción>` |

## 4. Impedimentos y acuerdos

| ID | Impedimento | Desde | Quién ayuda | Acuerdo | Estado |
|---|---|---|---|---|---|
| `<IMP-01>` | `<descripción concreta>` | `<dd/mm>` | `<nombre>` | `<qué se hará y cuándo>` | `<Abierto / Resuelto>` |

## 5. Cambios al Sprint Backlog

- `<Tarea agregada, dividida o reasignada, y por qué. "Sin cambios" si no hubo.>`

## Ejemplo ilustrativo

> [!WARNING]
> Este ejemplo es **hipotético**: lo escribimos solo para mostrar cómo se llena el acta. **No** es un artefacto del caso guía. El Equipo Puente registrará sus propias Dailies cuando su Sprint esté en marcha.

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas (ejemplo) |
| Sprint | Sprint n (ejemplo) |
| Objetivo del Sprint | «Que el vendedor registre una venta con su total calculado» (ejemplo) |
| Duración real | 12 min |

**¿Vamos hacia el Objetivo del Sprint?** En riesgo: el cálculo del total está terminado, pero la pantalla de la venta espera una revisión de código desde ayer.

| Developer | Lo que hice | Lo que haré | Impedimentos |
|---|---|---|---|
| Developer 1 | Cálculo de subtotales y total (en revisión) | Pruebas del criterio «total S/ 17.10» | Ninguno |
| Developer 2 | Pantalla de la venta | Ajustes de la revisión | El pull request lleva más de un día sin revisor |
| Developer 3 | Datos de prueba del catálogo | Revisar el pull request de Developer 2 hoy | Ninguno |

| ID | Impedimento | Desde | Quién ayuda | Acuerdo | Estado |
|---|---|---|---|---|---|
| IMP-01 | Pull request sin revisor por más de un día | Día anterior | Developer 3 | Lo revisa antes de las 12:00 del día siguiente | Abierto |

Observa: el estado del Objetivo del Sprint va **primero**; los impedimentos tienen dueño y un acuerdo concreto; y la discusión técnica de la revisión **no** se hace dentro de la Daily.

## Lista de verificación

- [ ] La Daily duró 15 minutos o menos y se hizo a la misma hora y en el mismo lugar acordados.
- [ ] El acta menciona el Objetivo del Sprint y si el equipo va hacia él.
- [ ] Cada impedimento tiene responsable, acuerdo y estado.
- [ ] Los cambios al Sprint Backlog quedaron anotados.
- [ ] El acta se subió al repositorio el mismo día.
