# Semana 6 · Sustentación del Project Charter: roles, artefactos y eventos Scrum

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 1. Cuerpo de Conocimiento de Ingeniería de Software | 6 de 16 | 19/04–25/04/2027 | [`semana-05`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-05) | [`semana-06`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-06) | 4 h académicas (2 h teoría + 2 h práctica) + 2 h autónomas |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · En la multitud de consejeros

**Lectura:** Proverbios 15:22

**Idea central del pasaje:** El proverbio observa que los planes fracasan cuando no se consulta a nadie y prosperan cuando se escucha a muchos consejeros. Pedir consejo no es debilidad: es la forma de afirmar un plan.

Esta semana sustentas de nuevo tu Charter, ahora con las observaciones de la evaluación levantadas y con una mirada nueva: quiénes serán el Product Owner, el Scrum Master y los Developers, y qué artefactos y eventos usarán. Las observaciones del docente y de tus compañeros son esos «consejeros». Es natural sentir que una observación es una crítica personal, pero el proverbio invita a verla como un regalo: alguien dedicó su tiempo a mirar tu plan y a señalar dónde podría caerse. Los equipos maduros no esconden las observaciones; las registran, las corrigen y muestran el antes y el después. Scrum mismo está construido sobre esta idea: inspeccionar con otros para adaptar a tiempo. Un plan consultado no es un plan débil; es un plan que ya resistió preguntas.

**Para dialogar:** ¿Qué observación recibida en la semana 5 te costó más aceptar? ¿Qué mejoró tu Charter gracias a ella?

**Aplicación práctica:** Registra cada observación recibida en una tabla con «observación, corrección realizada y evidencia», y preséntala al inicio de tu sustentación.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Hoy **sustentas** el producto de la Unidad 1 ante el jurado: el **Project Charter v1.2** de tu equipo, que ya levantó las observaciones de la semana 5 y suma una sección nueva, la **16 · Marco de trabajo Scrum previsto**.

Al terminar la sesión, tu equipo habrá:

1. **Expuesto** el Charter en 10 minutos, con un guion en el que habla cada integrante.
2. **Respondido** las preguntas del jurado durante 5 minutos, con evidencias del repositorio.
3. **Definido** quién asume cada responsabilidad de Scrum (Product Owner, Scrum Master, Developers), qué artefactos usará con sus compromisos y qué eventos tendrá su Sprint, con duraciones máximas justificadas.
4. **Registrado** las observaciones de la sustentación para subsanarlas.

> [!NOTE]
> Es la primera vez que Scrum entra formalmente en tu proyecto. En la semana 6 solo lo **prevés** en el Charter: quién, con qué artefactos y con qué ritmo. Desde la semana 7 (Unidad 2) lo estudiarás a fondo y diseñarás tu proceso; el primer Sprint del caso guía empieza el 10/05/2027.

## 🗺️ Ruta de la sesión

<!-- gen:ruta -->
| Bloque | Duración | Reloj |
|---|:---:|:---:|
| Meditación | 5 min | 0:00 – 0:05 |
| Repaso integrador | 25 min | 0:05 – 0:30 |
| Verificación del producto | 20 min | 0:30 – 0:50 |
| Evaluación escrita o caso práctico | 70 min | 0:50 – 2:00 |
| Exposiciones y sustentación | 100 min | 2:00 – 3:40 |
| Retroalimentación y cierre | 20 min | 3:40 – 4:00 |
<!-- /gen:ruta -->

## 🔁 Repaso integrador

### Lo que sustentas: del Charter v1.0 al v1.2

| Versión | Semana | Qué cambió | Evidencia en el caso guía |
|---|:---:|---|---|
| 1.0 | 4 | Primer borrador: 14 secciones, EDT y registro de riesgos | [`semana-04`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-04/proyecto/04-charter) |
| 1.1 | 5 | Levanta cinco observaciones (OB-01 a OB-05) y agrega la sección 15, *Plan de comunicación*. Firma de Rosa el 14/04/2027 (hito H1) | [Observaciones U1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-06/proyecto/04-charter/observaciones-u1.md) |
| 1.2 | 6 | Agrega la sección 16, *Marco de trabajo Scrum previsto*, y prepara el guion de sustentación | [Project Charter v1.2](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-06/proyecto/04-charter/project-charter.md) · [Guion](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-06/proyecto/04-charter/guion-sustentacion-u1.md) |

Para ver exactamente qué cambió esta semana en el caso guía:

```bash
git diff semana-05 semana-06 -- proyecto
```

Verás tres archivos: el Charter (fecha, versión, nota de la sección 7 y la sección 16 completa), el nuevo `guion-sustentacion-u1.md` y el `README.md` de `proyecto/`.

### Scrum en una página

**Scrum es un marco de trabajo liviano** para que un equipo genere valor en entregas pequeñas y frecuentes. Lo definen Ken Schwaber y Jeff Sutherland en *La Guía de Scrum* (2020), cuya traducción oficial al español mantiene **en inglés** los nombres de responsabilidades, eventos y artefactos. Úsalos así en tu Charter. No es lo mismo que el SWEBOK: el SWEBOK dice *qué conocimiento* necesita la profesión y Scrum dice *cómo organizar* el trabajo del equipo.

**Se apoya en el empirismo**, con tres pilares: **Transparencia**, **Inspección** y **Adaptación**. Y en cinco valores: **Compromiso, Foco, Franqueza, Respeto y Coraje** (la terminología verificada está en [fuentes del curso](../fuentes.md)).

**Tres responsabilidades** (*accountabilities*) forman el **Scrum Team**:

| Responsabilidad | En pocas palabras | En el Equipo Puente (§16.1) |
|---|---|---|
| **Product Owner** | Una sola persona que maximiza el valor del producto y gestiona y ordena el Product Backlog | **Ana**: ordena el backlog según el valor para el minimarket y se reúne con Rosa cada semana |
| **Scrum Master** | Hace que Scrum se entienda y se aplique; ayuda al equipo a ser efectivo y a eliminar impedimentos | **Bruno**: facilita los eventos y protege al equipo de interrupciones |
| **Developers** | Las personas que crean cada Sprint un Increment utilizable; se autogestionan | **Carla, Diego y Elena** |

> [!IMPORTANT]
> **Rosa no es parte del Scrum Team.** Es la patrocinadora y principal interesada (*stakeholder*): participa en la Sprint Review y aprueba cambios, pero no ordena el backlog del día a día. Por eso el Charter la deja fuera de la tabla 16.1. En el curso, además, el **Product Owner y el Scrum Master deben ser personas distintas**: uno defiende *qué* conviene construir y el otro cuida *cómo* trabaja el equipo.

**Cinco eventos**, todos con una duración máxima (*timebox*). La Guía fija los máximos para un Sprint de **un mes** y dice que, en Sprints más cortos, los eventos suelen ser más cortos. El Equipo Puente eligió Sprints de **una semana** y redujo los máximos en proporción (1 semana ≈ ¼ de mes), salvo la Daily Scrum, que dura 15 minutos con cualquier largo de Sprint:

| Evento | Para qué sirve | Máximo (Sprint de 1 mes) | Proporción a 1 semana | Charter §16.3 |
|---|---|:---:|:---:|---|
| **Sprint** | Contenedor de todos los demás eventos; ritmo fijo | 1 mes | 1 semana | Lunes a domingo |
| **Sprint Planning** | Inicia el Sprint: por qué, qué y cómo; define el **Objetivo del Sprint** | 8 h | 8 h ÷ 4 = **2 h** | Lunes, 2 h |
| **Daily Scrum** | Los Developers inspeccionan el avance hacia el Objetivo del Sprint y ajustan el plan | 15 min | **15 min** | Martes a viernes, 21:00, 15 min |
| **Sprint Review** | Se inspecciona el Increment con los interesados y se adapta el Product Backlog | 4 h | 4 h ÷ 4 = **1 h** | Domingo o lunes, 1 h, con Rosa |
| **Sprint Retrospective** | El equipo inspecciona cómo trabajó y planifica mejoras | 3 h | 3 h ÷ 4 = **45 min** | Después de la Review, 45 min |

**Tres artefactos**, cada uno con un **compromiso** que le da transparencia y foco:

| Artefacto | Compromiso | En el Equipo Puente (§16.2) |
|---|---|---|
| **Product Backlog** | **Objetivo del Producto** | "Que el Minimarket El Puente registre cada venta con su stock actualizado al instante y decida sus compras con datos, antes de abrir nuevas cajas en 2028". Primera versión en la semana 9 |
| **Sprint Backlog** | **Objetivo del Sprint** | Se define en cada Sprint Planning. Sprint 1 (10/05–16/05/2027): "Catálogo y venta básica" (tentativo) |
| **Increment** | **Definición de Terminado** | Preliminar: PR aprobado por otro integrante, criterios de aceptación verificados, documentación actualizada y sin defectos críticos abiertos |

> [!TIP]
> Compara el **Objetivo del Producto** con la sección 1 del Charter (*Propósito*): dicen casi lo mismo. No es casualidad. El Charter explica por qué existe el proyecto; el Objetivo del Producto convierte ese propósito en la meta hacia la que se ordena el Product Backlog.

### Cómo se conecta todo

```mermaid
flowchart LR
    subgraph U1["Unidad 1 · semanas 1 a 5"]
        AC["Acta de equipo (S1)<br/>fortalezas de cada integrante"]
        MA["Matriz RF y RNF<br/>línea base LB-01.1 (S2–S3)"]
        CH["Charter v1.1<br/>propósito, OE-1 a OE-5,<br/>hitos H1–H8 (S4–S5)"]
    end
    subgraph S16["Charter v1.2 · sección 16 (S6)"]
        R["16.1 Scrum Team<br/>PO Ana · SM Bruno<br/>Developers Carla, Diego, Elena"]
        A["16.2 Artefactos<br/>Product Backlog · Sprint Backlog · Increment"]
        E["16.3 Eventos<br/>Sprint de 1 semana:<br/>Planning 2 h · Daily 15 min<br/>Review 1 h · Retro 45 min"]
        K["16.4 Calendario<br/>Sprint 1: 10/05–16/05/2027"]
    end
    AC -->|"quién asume cada responsabilidad"| R
    CH -->|"propósito → Objetivo del Producto"| A
    MA -->|"historias de usuario (S8)<br/>→ Product Backlog (S9)"| A
    CH -->|"hitos H3 y H4"| K
    E --> K
    A -->|"Definición de Terminado preliminar<br/>OB-06 → revisar en S7"| U2["Unidad 2<br/>proceso Scrum (S7)"]
    K --> U2
```

**Las preguntas que todo jurado hace sobre la sección 16** (y dónde está la respuesta en el caso guía):

| Pregunta | Dónde se responde |
|---|---|
| ¿Por qué esa persona es Product Owner? | Acta S1 (Ana: "conoce el negocio", quiere aprender a "priorizar requerimientos") y §7 (enlace con la patrocinadora) |
| ¿Por qué Sprints de una semana? | §16.3 y guion: una sesión de clase por semana, retroalimentación frecuente con 6 h/semana por integrante |
| ¿De dónde salen las duraciones? | Máximos de la Guía para un mes, reducidos en proporción (tabla de arriba) |
| ¿Cuándo empieza el primer Sprint? | §16.4 y hito H3: hace falta un Product Backlog listo (10/05/2027) |
| ¿Qué falta por definir? | OB-06 del guion: la Definición de Terminado es preliminar |

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 6:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-06/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-06/index.html`](../../interactivo/semana-06/index.html).
<!-- /gen:enlaces -->

## ✅ Lista de verificación del producto

Revisa tu repositorio **antes** de exponer. Cada casilla dice qué archivo la evidencia. Los grupos coinciden con los criterios de la rúbrica (más abajo).

**1. Charter fundamentado en SWEBOK (secciones 1–15)**

- [ ] Propósito, problema y objetivo general con fecha · `proyecto/04-charter/project-charter.md` §1–3
- [ ] Cada objetivo específico es SMART y está trazado a una necesidad y a requerimientos de la línea base vigente · §3 + `proyecto/02-requerimientos/matriz-requerimientos.md`
- [ ] Alcance con columna *Fuera del alcance* que incluye mantenimiento y evolución · §4 y §12
- [ ] EDT con diccionario y estimación distribuida por entregable · `proyecto/04-charter/edt.md` + §9
- [ ] Riesgos calificados con P × I y respuestas concretas · `proyecto/04-charter/riesgos.csv` + §10
- [ ] Hitos con responsable y plan de comunicación · §6 y §15

**2. Observaciones de la Unidad 1 levantadas**

- [ ] Tabla de observaciones con corrección, responsable y estado · `proyecto/04-charter/observaciones-u1.md`
- [ ] Para cada observación, decidiste si cambia el alcance (si cambia, hay una solicitud de cambio en `proyecto/03-configuracion/solicitudes/`)
- [ ] La versión y la fecha del Charter se actualizaron, y hay firma del patrocinador · encabezado y §14

**3. Marco Scrum previsto (sección 16)**

- [ ] **16.1** Tabla con Product Owner, Scrum Master y Developers, cada uno con su integrante y qué hará; PO y SM son personas distintas; el patrocinador figura como *stakeholder*, fuera del Scrum Team
- [ ] **16.2** Los tres artefactos con su compromiso: el **Objetivo del Producto** redactado, el **Objetivo del Sprint** (cuándo se define) y una **Definición de Terminado** preliminar verificable
- [ ] **16.3** Los cinco eventos con cuándo, duración máxima y participantes; las duraciones no superan la proporción de los máximos de la Guía
- [ ] **16.4** Calendario previsto de Sprints, coherente con los hitos de la §6
- [ ] La §7 remite a la §16.1 (las responsabilidades del proyecto se mantienen)
- [ ] Los nombres de responsabilidades, eventos y artefactos están en inglés, como en la Guía 2020

**4. Exposición preparada**

- [ ] Guion minuto a minuto con quién, qué muestra y mensaje clave · `proyecto/04-charter/guion-sustentacion-u1.md`
- [ ] Al menos cinco preguntas probables con respuesta preparada y responsable
- [ ] Todo enlazado desde `proyecto/README.md` y subido con un pull request aprobado

**Ejemplo de cumplimiento.** En el caso guía, la sección 16.1 dice:

| Responsabilidad (Guía 2020) | Integrante | Qué hará en este proyecto |
|---|---|---|
| **Product Owner** | Ana | Ordena el Product Backlog según el valor para el minimarket; es la única voz que prioriza; se reúne con Rosa cada semana |
| **Scrum Master** | Bruno | Facilita los eventos, protege al equipo de interrupciones y ayuda a eliminar impedimentos |
| **Developers** | Carla, Diego, Elena | Crean el Increment de cada Sprint y se autogestionan para cumplir el Objetivo del Sprint |

Ábrelo completo en la rama [`semana-06`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-06/proyecto/04-charter/project-charter.md#16-marco-de-trabajo-scrum-previsto).

> [!WARNING]
> La [plantilla del Charter](../../plantillas/project-charter.md) termina en la sección de aprobación. La sección 16 la agregas tú, con las cuatro subsecciones del caso guía (16.1 a 16.4). No copies los integrantes ni las fechas del Equipo Puente: justifica las tuyas.

## 🎤 Guion de exposición

**Formato:** 10 minutos de exposición + 5 minutos de preguntas del jurado. Este es el guion del Equipo Puente ([`guion-sustentacion-u1.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-06/proyecto/04-charter/guion-sustentacion-u1.md)), con la evidencia que muestra cada bloque. Adáptalo a tu equipo.

| Min | Quién | Qué muestra | Evidencia en pantalla |
|:---:|---|---|---|
| 0:00 – 1:30 | Bruno | Problema y propósito (§1–2): "Un cierre de caja de 40 minutos y productos agotados sin aviso" | `project-charter.md` §1–2 y `problema.md` |
| 1:30 – 3:00 | Ana | Objetivos SMART y trazabilidad (§3 + matriz v1.1) | Tabla de OE-1 a OE-5 y `matriz-requerimientos.md` |
| 3:00 – 4:30 | Carla | Alcance, EDT y control de cambios (§4–5, SC-001): el cliente en la venta entró por una solicitud aprobada | `edt.md`, `SC-001.md`, `registro-cambios.csv` |
| 4:30 – 6:00 | Elena | Estimación, presupuesto y riesgos (§9–10): R-05 tiene una acción con fecha | §9 y `riesgos.csv` |
| 6:00 – 7:00 | Diego | Hitos y plan de comunicación (§6 y §15): ocho hitos con responsable | §6 y §15 |
| 7:00 – 9:00 | Ana y Bruno | Marco Scrum previsto (§16): PO, SM y Developers; Sprints de una semana | §16.1 a §16.4 |
| 9:00 – 10:00 | Bruno | Observaciones levantadas: cinco, ninguna cambió el alcance | `observaciones-u1.md` |
| 10:00 – 15:00 | Todos | Preguntas del jurado | Responde quien figura en la tabla de preguntas preparadas |

**Reglas de tiempo:**

1. **Habla cada integrante.** Ninguna parte dura más de 2 minutos por persona.
2. **Se muestra el repositorio**, no diapositivas que lo copien: el jurado evalúa los artefactos reales.
3. **A los 9 minutos** el moderador del jurado avisa; **a los 10** se corta la exposición y empiezan las preguntas.
4. **Cada respuesta dura máximo 1 minuto** y cita una sección o un archivo ("está en la §16.3").
5. Si no sabes algo, dilo y anótalo como observación: es mejor que inventar.

## ❓ Preguntas de práctica

<details>
<summary><b>1. ¿Qué es Scrum y en qué se diferencia del SWEBOK?</b></summary>

Scrum es un **marco de trabajo** liviano para organizar a un equipo que entrega valor en Sprints cortos. El SWEBOK es un **cuerpo de conocimiento** que describe lo que la profesión sabe, en 18 áreas. Scrum se ubica dentro del área *Software Engineering Models and Methods* y aporta a *Software Engineering Management* (planificación y seguimiento).
</details>

<details>
<summary><b>2. Nombren las tres responsabilidades de Scrum y quién las asume en su equipo.</b></summary>

**Product Owner**, **Scrum Master** y **Developers**. En el caso guía: Ana es PO, Bruno es SM y Carla, Diego y Elena son Developers (§16.1). Juntos forman el **Scrum Team**.
</details>

<details>
<summary><b>3. ¿Por qué la patrocinadora no es la Product Owner?</b></summary>

Porque el PO debe estar disponible para el equipo y ordenar el Product Backlog semana a semana, y Rosa no tiene ese tiempo. Ana la representa: conoce el negocio, ya era el enlace con la patrocinadora (§7) y valida con ella cada semana. Rosa es la principal **stakeholder** y participa en la Sprint Review (respuesta preparada del guion).
</details>

<details>
<summary><b>4. ¿Puede Bruno ser Scrum Master y Product Owner a la vez?</b></summary>

En el curso, no. Las dos responsabilidades tiran en direcciones distintas: el PO decide *qué* conviene construir y el SM cuida *cómo* trabaja el equipo y que Scrum se aplique. Si la misma persona prioriza y además facilita, nadie equilibra sus decisiones. Por eso el caso las separa en Ana y Bruno.
</details>

<details>
<summary><b>5. ¿Por qué el Sprint es un evento y no solo un periodo de tiempo?</b></summary>

Porque es el **contenedor** de los otros cuatro eventos (Sprint Planning, Daily Scrum, Sprint Review y Sprint Retrospective) y tiene duración fija. Cuando un Sprint termina, empieza el siguiente: el ritmo constante es lo que permite inspeccionar y adaptar con regularidad.
</details>

<details>
<summary><b>6. ¿De dónde salen las duraciones de los eventos de su Charter?</b></summary>

De los máximos de la Guía de Scrum para un Sprint de un mes (Planning 8 h, Daily 15 min, Review 4 h, Retrospective 3 h), reducidos en proporción a un Sprint de una semana: 2 h, 15 min, 1 h y 45 min. La Daily Scrum no se reduce: dura 15 minutos con cualquier largo de Sprint. Son **máximos**, no duraciones obligatorias.
</details>

<details>
<summary><b>7. ¿Qué compromiso acompaña a cada artefacto?</b></summary>

Product Backlog → **Objetivo del Producto**; Sprint Backlog → **Objetivo del Sprint**; Increment → **Definición de Terminado**. El compromiso le da al artefacto un criterio para medir el avance: sin Objetivo del Sprint, el Sprint Backlog es solo una lista de tareas.
</details>

<details>
<summary><b>8. Su Definición de Terminado dice "preliminar". ¿No está incompleta?</b></summary>

Es intencional y está registrado: la observación **OB-06** del guion dice que la Definición de Terminado se revisará al definir el proceso Scrum, en la semana 7. Ya es verificable (PR aprobado, criterios de aceptación verificados, documentación actualizada, sin defectos críticos) y se aplicará desde el primer Increment (semana 10).
</details>

<details>
<summary><b>9. ¿Por qué el primer Sprint empieza el 10/05 y no esta semana?</b></summary>

Porque un Sprint necesita un **Product Backlog** ordenado con un Objetivo del Producto, y ese backlog se construye con las historias de usuario de la semana 8. El hito **H3 · Product Backlog listo** es el 10/05/2027, el mismo día que empieza el Sprint 1 (§16.4).
</details>

<details>
<summary><b>10. ¿Las observaciones de la semana 5 cambiaron el alcance?</b></summary>

No. Las cinco (OB-01 a OB-05) mejoraron la calidad del Charter (medición de OE-3, responsables de hitos, acción de R-05, plan de comunicación, detalle de la estimación), pero no agregaron ni quitaron requerimientos, entregables ni fechas. Por eso no requirieron solicitud de cambio y la línea base sigue siendo **LB-01.1**.
</details>

<details>
<summary><b>11. ¿Cómo sabrán que OE-3 se cumplió?</b></summary>

Midiendo el cierre de caja con el reporte del día: hoy toma **40 minutos** y la meta es **≤ 10 minutos**. Antes de la observación OB-01 el indicador era "reporte en ≤ 5 s", que medía la tecnología y no el beneficio para el negocio.
</details>

<details>
<summary><b>12. ¿Dónde está el mantenimiento del sistema en su Charter?</b></summary>

Fuera del alcance (§4 y §12). La operación diaria la asume el minimarket con el manual de usuario; si la patrocinadora necesita mantenimiento o evolución, se formulará como un proyecto nuevo.
</details>

## 📊 Rúbrica

Producto evaluado: **Project Charter fundamentado en las áreas de SWEBOK**, sustentado con los roles, artefactos y eventos de Scrum. Total: **20 puntos**.

| Criterio | Excelente | Bueno | En proceso | Inicial |
|---|---|---|---|---|
| **1. Charter fundamentado en SWEBOK** (§1–15) | **5:** objetivos SMART trazados a necesidades y requerimientos; alcance con exclusiones; EDT, estimación y riesgos coherentes entre sí | **4:** completo, con una inconsistencia menor de trazabilidad o de cifras | **2–3:** faltan secciones o hay objetivos no medibles | **0–1:** Charter incompleto o sin relación con los requerimientos |
| **2. Observaciones levantadas** | **3:** todas registradas con corrección, responsable y estado; se justifica si cambian el alcance; versión y firma al día | **2:** levantadas, pero sin decisión sobre el alcance o sin actualizar la versión | **1:** levantadas solo en parte | **0:** no se levantaron |
| **3. Marco Scrum previsto** (§16) | **5:** tres responsabilidades bien asignadas y justificadas; patrocinador fuera del Scrum Team; tres artefactos con su compromiso; cinco eventos con duraciones proporcionales y calendario coherente con los hitos | **4:** completo, con un error menor (una duración sin justificar o un compromiso vago) | **2–3:** falta un artefacto, un evento o un compromiso, o PO y SM son la misma persona | **0–1:** sin sección 16 o con roles y eventos inventados |
| **4. Exposición** | **4:** 10 min exactos, todos hablan, se muestra el repositorio y cada bloque tiene un mensaje claro | **3:** se excede hasta 1 min o un integrante casi no participa | **2:** desordenada o leída de diapositivas | **0–1:** sin guion o expone una sola persona |
| **5. Respuestas al jurado** | **3:** precisas, breves y con evidencia (sección o archivo); terminología de la Guía correcta | **2:** correctas, sin citar la evidencia | **1:** imprecisas o con términos confundidos (por ejemplo, confundir el Sprint Backlog con el Product Backlog) | **0:** no responden |

## 🆘 ¿Te atascaste?

<details>
<summary><b>Nadie de nuestro equipo quiere ser Product Owner</b></summary>

Revisen el acta de la semana 1: busquen a quien declaró fortalezas de comunicación con usuarios o conocimiento del negocio, o a quien ya es el enlace con el patrocinador. El PO no necesita ser el mejor programador: necesita conocer el valor del producto y tener tiempo para ordenar el backlog cada semana.
</details>

<details>
<summary><b>Somos solo tres integrantes: ¿quién es Developer?</b></summary>

El PO y el SM pueden trabajar también en ítems del Sprint Backlog; en ese caso participan en la Daily Scrum como Developers. Escríbanlo en la §16.1 (por ejemplo, "Bruno, Scrum Master; también Developer en tareas de documentación"). Lo que no cambia es que PO y SM sean personas distintas.
</details>

<details>
<summary><b>Nuestro patrocinador quiere ser el Product Owner</b></summary>

Puede serlo si tiene tiempo real para estar con el equipo cada semana y ordenar el backlog. Si no, propónganle lo que hizo el Equipo Puente: un integrante es PO, valida con él en una reunión fija y el patrocinador participa en la Sprint Review. Justifiquen la decisión en la §16.1; el jurado lo preguntará.
</details>

<details>
<summary><b>No sabemos qué poner como Objetivo del Producto</b></summary>

Partan del **propósito** (§1) y de los objetivos específicos (§3): ¿qué cambio concreto tendrá la organización cuando el producto exista? Una frase, en términos del negocio, con un horizonte. Evita "desarrollar un sistema"; prefiere "que la clínica atienda cada cita sin cruces de horario antes de…".
</details>

<details>
<summary><b>Nos pusimos nerviosos y nos pasamos de tiempo en el ensayo</b></summary>

Ensayen con el **simulador de sustentación** de la explicación interactiva: tiene un cronómetro con los bloques del guion y un sorteo de preguntas con tiempo. Si un bloque se pasa siempre, recórtenle contenido, no velocidad.
</details>

## 🏠 Actividad autónoma (2 h)

**Subsanar observaciones.**

Entrega en el repositorio de tu equipo:

- [ ] Las observaciones del jurado registradas en la tabla *Observaciones de la sustentación* de `proyecto/04-charter/guion-sustentacion-u1.md`, con ID (continúa la numeración, por ejemplo OB-06), acción y estado.
- [ ] Para cada observación, la decisión escrita: ¿cambia el alcance? Si cambia, una solicitud de cambio en `proyecto/03-configuracion/solicitudes/`.
- [ ] Las correcciones aplicadas en `proyecto/04-charter/project-charter.md`, con nueva versión y fecha en el encabezado.
- [ ] La sección 16 revisada: ninguna duración supera la proporción de los máximos de la Guía y el patrocinador está fuera del Scrum Team.
- [ ] Un **pull request** revisado por otro integrante, con las observaciones citadas en la descripción.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Nombrar las tres responsabilidades, los cinco eventos y los tres artefactos de Scrum con sus compromisos, en inglés como en la Guía 2020.
- [ ] Asignar las responsabilidades de Scrum a un equipo real y justificar por qué el patrocinador es un *stakeholder*.
- [ ] Calcular duraciones máximas proporcionales para un Sprint más corto que un mes.
- [ ] Exponer un Charter en 10 minutos con evidencias del repositorio.
- [ ] Responder preguntas de un jurado citando la sección o el archivo que lo respalda.

**Guarda tu avance:**

```bash
git switch -c semana-06-sustentacion
git add proyecto/04-charter/ proyecto/README.md
git commit -m "Agrega el marco Scrum previsto al Charter y registra las observaciones de la sustentación"
git push -u origin semana-06-sustentacion   # luego abre el pull request en GitHub
```

Compara con el caso guía: `git diff origin/semana-05 origin/semana-06 -- proyecto/` desde el repositorio del curso.

**La próxima semana:** empieza la **Unidad 2**. Estudiarás los fundamentos ágiles (Scrum, Kanban y XP), diseñarás el proceso de desarrollo de tu equipo con Scrum y revisarás la Definición de Terminado preliminar (OB-06).
