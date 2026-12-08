# Semana 5 · Evaluación de la Unidad I

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 1. Cuerpo de Conocimiento de Ingeniería de Software | 5 de 16 | 12/04–18/04/2027 | [`semana-04`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-04) | [`semana-05`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-05) | 4 h académicas (2 h teoría + 2 h práctica) + 2 h autónomas |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Preparados para presentar defensa

**Lectura:** 1 Pedro 3:15

**Idea central del pasaje:** Pedro anima a los creyentes a estar siempre listos para explicar las razones de su esperanza, y a hacerlo con mansedumbre y respeto. Tener razones claras no autoriza la arrogancia: se explican con humildad.

Hoy expones tu Project Charter y respondes preguntas. Una buena exposición no se improvisa: se prepara conociendo las razones de cada decisión. ¿Por qué ese objetivo y no otro? ¿Por qué ese requerimiento es «Must»? ¿Por qué ese riesgo tiene impacto alto? Si sabes el porqué, las preguntas del jurado dejan de ser una amenaza y se vuelven una oportunidad de mostrar lo que aprendiste. Pedro añade un detalle importante: hacerlo con mansedumbre y respeto. Defender tu trabajo no es atacar al que pregunta, ni esconder lo que falta. Reconocer «eso no lo consideramos; lo vamos a revisar» también es una respuesta profesional. La evaluación no mide solo cuánto sabes: muestra cómo te comportas cuando te examinan. Prepárate con el mismo cuidado con que te gustaría que otros revisaran tu trabajo.

**Para dialogar:** ¿Qué diferencia hay entre defender una idea y defenderse a uno mismo? ¿Cómo se nota en una exposición?

**Aplicación práctica:** Antes de exponer, escribe tres preguntas difíciles que te podrían hacer sobre tu Charter y prepara la razón de cada respuesta.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Hoy cierras la Unidad I. Al terminar la sesión, tu equipo habrá:

1. Rendido el **examen teórico** de la unidad (SWEBOK, requerimientos, gestión de la configuración y Project Charter).
2. **Expuesto su Project Charter v1.0** en 10 minutos y respondido las preguntas del jurado.
3. Registrado **todas las observaciones recibidas** en `proyecto/04-charter/observaciones-u1.md`, con un responsable para cada una.

El producto de la Unidad I es el **Project Charter fundamentado en las áreas de SWEBOK** y vale el **20 %** de la nota final. No se evalúa un documento aislado: se evalúa que el Charter se apoye en todo lo que construiste desde la semana 1 (acta, mapa SWEBOK, matriz de requerimientos, línea base, enunciado del trabajo, EDT y riesgos).

> [!NOTE]
> Recibir observaciones **no es reprobar**. El Charter del caso guía recibió cinco y las levantó en dos días. Lo que sí se evalúa en la semana 6 es cómo las levantaste.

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

En cuatro semanas recorriste un camino que va del **conocimiento** (SWEBOK) al **acuerdo formal** (el Charter firmado). Cada semana dejó artefactos que la siguiente usó como materia prima.

| Semana | Área SWEBOK (KA) | Idea que debes dominar | Artefacto del caso guía |
|:---:|---|---|---|
| 1 | Las 18 KA · KA 14 Práctica profesional | El SWEBOK es un **cuerpo de conocimiento**, no una metodología; cada área aplicable se evidencia con un artefacto | [Acta de equipo](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-05/proyecto/00-equipo/acta-equipo.md) · [Mapa SWEBOK](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-05/proyecto/01-swebok/mapa-swebok.md) |
| 2 | KA 1 Requerimientos · KA 2 Arquitectura · KA 3 Diseño | Necesidad → requerimiento → criterio de aceptación; RF y RNF trazados; MoSCoW | [Problema](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-05/proyecto/02-requerimientos/problema.md) (N-01 a N-05) · [Matriz v1.1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-05/proyecto/02-requerimientos/matriz-requerimientos.md) |
| 3 | KA 4 Construcción · KA 5 Pruebas · KA 8 Gestión de la configuración | Elemento de configuración, **línea base**, solicitud de cambio, comité, ramas y pull requests | [Plan GCS](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-05/proyecto/03-configuracion/plan-gcs.md) · [Líneas base](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-05/proyecto/03-configuracion/lineas-base.md) · [SC-001](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-05/proyecto/03-configuracion/solicitudes/SC-001.md) · [Enunciado del trabajo](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-05/proyecto/02-requerimientos/enunciado-trabajo.md) |
| 4 | KA 6 Operaciones · KA 7 Mantenimiento · KA 9 Gestión · KA 15 Economía | Objetivos SMART trazados, alcance con exclusiones, EDT de entregables, P × I, presupuesto con contingencia | [Charter v1.0](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-04/proyecto/04-charter/project-charter.md) · [EDT](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-05/proyecto/04-charter/edt.md) · [Riesgos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-05/proyecto/04-charter/riesgos.csv) |
| 5 | Todas las anteriores | Revisar, observar y **levantar observaciones** sin romper la línea base | [Observaciones U1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-05/proyecto/04-charter/observaciones-u1.md) · [Charter v1.1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-05/proyecto/04-charter/project-charter.md) |

**El hilo conductor es la trazabilidad.** En el caso guía puedes seguir una sola necesidad de punta a punta: **N-03** («saber cuánto se vende por día y qué productos se venden más») → **RF-07, RF-08, RF-11, RF-12** en la matriz → **OE-3** del Charter → paquete **1.4.3 Módulo Reportes** de la EDT → hito **H7** (pruebas *Must* aprobadas). Si en la exposición te preguntan «¿de dónde sale este objetivo?», la respuesta siempre es una necesidad con evidencia.

**La configuración protege lo acordado.** La línea base **LB-01** (10 RF, 6 RNF) se aprobó el 25/03/2027. Cuando Rosa pidió registrar clientes, el cambio no entró «por WhatsApp»: pasó por la **SC-001**, el análisis de impacto y el comité, y produjo la **LB-01.1** (12 RF, 7 RNF). El Charter declara que su base es la LB-01.1.

**Una observación no siempre es un cambio de alcance.** Esta es la idea nueva de la semana. Las cinco observaciones que recibió el Equipo Puente mejoran la **calidad** del Charter (cómo se mide, quién responde, cómo se comunica, de dónde sale la estimación), pero no agregan ni quitan requerimientos ni entregables. Por eso se corrigieron con un pull request revisado y la línea base siguió siendo LB-01.1. Si alguien hubiera pedido «agreguen facturación electrónica», eso sí habría requerido una SC y el comité.

```mermaid
flowchart LR
    S["SWEBOK v4.0<br/>18 KA (S1)"] --> MS["Mapa SWEBOK<br/>7 Alta · 6 Media (S1)"]
    MS --> P["Problema de negocio<br/>N-01 … N-05 (S2)"]
    P --> M["Matriz de requerimientos<br/>LB-01: 10 RF · 6 RNF (S2)"]
    M --> SC["SC-001 + comité<br/>(S3)"]
    SC --> LB["LB-01.1<br/>12 RF · 7 RNF (S3)"]
    P --> EN["Enunciado del trabajo<br/>(S3)"]
    LB --> CH["Project Charter v1.0<br/>14 secciones · EDT · riesgos (S4)"]
    EN --> CH
    CH --> EV["Evaluación U1<br/>12/04/2027 (S5)"]
    EV --> OB["Observaciones<br/>OB-01 … OB-05"]
    OB -->|"¿cambia el alcance?"| D{"Decisión"}
    D -->|"No: pull request"| V["Charter v1.1<br/>firmado 14/04/2027 (H1)"]
    D -->|"Sí"| SC
```

**Conceptos que entran en el examen teórico** (repásalos con la terminología de las [fuentes del curso](../fuentes.md)):

| Concepto | En una línea | Dónde lo viste |
|---|---|---|
| Cuerpo de conocimiento | SWEBOK v4.0 (IEEE Computer Society, 2024): 18 KA; nuevas: Arquitectura, Operaciones y Seguridad | [Semana 1](semana-01-introduccion-swebok.md) |
| Requerimiento funcional / no funcional | Qué hace el sistema / cómo debe hacerlo (rendimiento, seguridad, usabilidad…) | [Semana 2](semana-02-requerimientos-arquitectura-diseno.md) |
| Criterio de aceptación | Condición verificable que dice cuándo un requerimiento se cumple | Semana 2 |
| Priorización MoSCoW | Must, Should, Could, Won't | Semana 2 |
| Elemento de configuración y línea base | Artefacto cuyo cambio se controla / conjunto aprobado que solo cambia por control de cambios | [Semana 3](semana-03-construccion-pruebas-configuracion.md) |
| Solicitud de cambio y comité | Registro, análisis de impacto y decisión (aprobada, rechazada o diferida) | Semana 3 |
| Operaciones y mantenimiento | Poner y mantener el software funcionando / modificarlo después de la entrega (correctivo, adaptativo, perfectivo, preventivo) | [Semana 4](semana-04-operaciones-mantenimiento-charter.md) |
| Project Charter, EDT, P × I | Documento que da origen formal al proyecto / descomposición en entregables / probabilidad por impacto | Semana 4 |

**Las cinco observaciones del caso guía y cómo se levantaron** (detalle en [`observaciones-u1.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-05/proyecto/04-charter/observaciones-u1.md)):

| ID | Observación recibida | Sección | Corrección en la v1.1 | Responsable |
|---|---|---|---|---|
| OB-01 | El indicador de OE-3 ("reporte en ≤ 5 s") mide la tecnología, no el beneficio para el negocio | 3. Objetivos | OE-3 se mide con el cierre de caja: **≤ 10 min** (hoy 40 min) | Ana |
| OB-02 | Los hitos no tienen responsable | 6. Hitos | Se agrega la columna *Responsable* | Bruno |
| OB-03 | La respuesta al riesgo R-05 no es una acción concreta ni tiene fecha | 10. Riesgos | Medir la conexión en caja 3 días seguidos antes del 26/04/2027; si falla más de 2 veces al día, plan B | Carla |
| OB-04 | No se indica cómo y con qué frecuencia se informará a la patrocinadora | Nueva | Sección 15, *Plan de comunicación* | Bruno |
| OB-05 | La estimación de 390 horas no explica cómo se obtuvo por paquete de trabajo | 9. Estimación | Distribución de horas por entregable de la EDT | Elena |

Fíjate en OB-01: el indicador «reporte en ≤ 5 s» ya está cubierto por un RNF de rendimiento; un **objetivo del proyecto** debe medir lo que gana el negocio. Por eso la v1.1 usa el dato que ya estaba en la justificación: el cierre de caja de 40 minutos.

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 5:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-05/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-05/index.html`](../../interactivo/semana-05/index.html).
<!-- /gen:enlaces -->

## ✅ Lista de verificación del producto

Revisa tu repositorio **antes** de exponer. Cada casilla dice qué archivo la evidencia. Los criterios son los mismos de la rúbrica que aparece más abajo.

**Criterio 1 · Problema y objetivos SMART trazados (KA 1)**

- [ ] `proyecto/02-requerimientos/problema.md` tiene necesidades con ID (N-xx) y una evidencia para cada una.
- [ ] `proyecto/04-charter/project-charter.md` §1 justifica el proyecto con al menos un dato medible de la organización.
- [ ] §3: el objetivo general tiene fecha y **cada** objetivo específico tiene indicador numérico, valor actual («hoy…»), necesidad y requerimientos.
- [ ] Cada indicador mide un **beneficio para el negocio**, no una característica técnica (ese es trabajo de los RNF).
- [ ] Cada RF y RNF de la línea base vigente aparece en al menos un objetivo específico.

**Criterio 2 · Alcance, EDT e hitos (KA 9)**

- [ ] §4 tiene la columna *Fuera del alcance* con al menos cuatro exclusiones, incluida *Mantenimiento y evolución después de la entrega*.
- [ ] `proyecto/04-charter/edt.md` tiene el diagrama y el diccionario; todos los paquetes son sustantivos y la §5 del Charter cita la misma cantidad.
- [ ] §6: cada hito tiene fecha del calendario del curso, **criterio verificable y responsable**.

**Criterio 3 · Estimación, presupuesto y riesgos (KA 15 y KA 9)**

- [ ] §9 declara el método de estimación y **cómo se reparte** el esfuerzo entre los entregables de la EDT.
- [ ] El presupuesto cuadra aritméticamente y tiene reserva de contingencia.
- [ ] `proyecto/04-charter/riesgos.csv` tiene al menos 6 riesgos «Si…, entonces…» con P, I, nivel, respuesta y responsable.
- [ ] La §10 lista exactamente los riesgos de nivel Alto y cada respuesta es una **acción concreta con fecha**.

**Criterio 4 · Fundamentación SWEBOK y gestión de la configuración (KA 8)**

- [ ] `proyecto/01-swebok/mapa-swebok.md` clasifica las 18 áreas y puedes señalar en qué sección del Charter aparece cada área *Alta* que ya trabajaste.
- [ ] `proyecto/03-configuracion/lineas-base.md` registra tu línea base vigente y el Charter la cita en su tabla inicial.
- [ ] Si hubo cambios de requerimientos, hay una `SC-xxx.md` aprobada y una fila en `registro-cambios.csv`.
- [ ] El Charter tiene versión y fecha; cada versión llegó a `main` por un pull request aprobado.

**Criterio 5 · Interesados, comunicación y aprobación**

- [ ] §8 lista a los interesados con su interés y una estrategia.
- [ ] Hay un **plan de comunicación**: qué se informa, a quién, cómo, con qué frecuencia y quién lo hace.
- [ ] §12 dice quién opera el sistema y deja el mantenimiento fuera del alcance.
- [ ] §14 tiene la firma del coordinador; la del patrocinador queda *Pendiente* hasta que se levanten las observaciones.

> [!TIP]
> **Ejemplo de cumplimiento.** Compara la §6 del Charter [v1.0 (rama `semana-04`)](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-04/proyecto/04-charter/project-charter.md#6-hitos) con la [v1.1 (rama `semana-05`)](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-05/proyecto/04-charter/project-charter.md#6-hitos): la v1.1 cumple el criterio 2 porque cada hito tiene responsable (H1, H2, H5 y H8: Bruno; H3 y H4: Ana; H6: Carla; H7: Elena). Ve todos los cambios con
> `git diff semana-04 semana-05 -- proyecto/04-charter/project-charter.md`.

## 🎤 Guion de exposición

Tienes **10 minutos** de exposición y hasta **5 minutos** de preguntas. Todos los integrantes hablan; nadie lee diapositivas llenas de texto: se muestra el **repositorio**.

| Minuto | Quién (ejemplo del Equipo Puente) | Qué muestra | Evidencia en el repositorio |
|:---:|---|---|---|
| 0:00 – 1:00 | Coordinador (Bruno) | Equipo, organización y problema en una frase | `00-equipo/acta-equipo.md` · `02-requerimientos/problema.md` |
| 1:00 – 2:00 | Responsable de documentación (Elena) | Mapa SWEBOK: qué áreas son *Alta* y dónde aparecen en el Charter | `01-swebok/mapa-swebok.md` |
| 2:00 – 4:00 | Enlace con el patrocinador (Ana) | Justificación con datos, objetivos SMART y trazabilidad de **una** necesidad de punta a punta | Charter §1–§3 · `matriz-requerimientos.md` |
| 4:00 – 5:30 | Diagramas (Diego) | Alcance (dentro/fuera) y EDT con un paquete del diccionario | Charter §4–§5 · `04-charter/edt.md` |
| 5:30 – 7:00 | Coordinador (Bruno) | Hitos, equipo, interesados, estimación y presupuesto | Charter §6–§9 |
| 7:00 – 8:30 | Gestión de la configuración (Carla) | Riesgos altos y la línea base vigente; cómo entró un cambio (SC) | Charter §10–§11 · `riesgos.csv` · `lineas-base.md` · `SC-001.md` |
| 8:30 – 9:30 | Responsable de documentación (Elena) | Después de la entrega, criterios de éxito y estado de la aprobación | Charter §12–§14 |
| 9:30 – 10:00 | Coordinador (Bruno) | Cierre: qué pedimos al patrocinador hoy (aprobación o fecha de firma) | — |
| 10:00 – 15:00 | Todos | Preguntas del jurado; el relator anota cada observación literal | Borrador de `observaciones-u1.md` |

**Reglas de tiempo:**

- A los 8 minutos el docente muestra una tarjeta; a los 10 minutos se corta la exposición, aunque falte contenido.
- Cada integrante tiene un bloque asignado; si alguien falta, su bloque lo cubre el compañero que hizo la revisión cruzada de ese artefacto.
- Las preguntas las responde quien expuso esa sección; el coordinador solo complementa.
- El relator escribe **la observación tal como la dijo el jurado**, sin defenderse ni discutirla: el análisis se hace después.

## ❓ Preguntas de práctica

Así pregunta un jurado. Responde en voz alta antes de abrir la respuesta modelo.

<details>
<summary><b>1. ¿Por qué dicen que su Charter está "fundamentado en SWEBOK" si SWEBOK no tiene una plantilla de Charter?</b></summary>

Porque SWEBOK no es una plantilla ni una metodología: es un cuerpo de conocimiento. El Charter usa lo que describen varias áreas: la iniciación y definición del alcance de *Software Engineering Management* (KA 9), los requerimientos trazados de *Software Requirements* (KA 1), la estimación de *Software Engineering Economics* (KA 15) y la línea base de *Software Configuration Management* (KA 8). El mapa SWEBOK del equipo dice qué área se evidencia en qué artefacto.
</details>

<details>
<summary><b>2. ¿Qué diferencia hay entre un objetivo del proyecto y un requerimiento no funcional?</b></summary>

El RNF describe una cualidad del **software** («registrar una venta responde en 2 s o menos», RNF-03). El objetivo describe un **resultado para la organización** («venta de 6 productos en ≤ 1 min, hoy 3 min 40 s», OE-1). Por eso OB-01 observó el OE-3 de la v1.0: «reporte en ≤ 5 s» medía la tecnología, no el beneficio.
</details>

<details>
<summary><b>3. Muéstrenme la trazabilidad de un objetivo hasta la EDT.</b></summary>

En el caso guía: OE-2 «0 ventas registradas con stock insuficiente» → necesidad N-02 → RF-02, RF-05, RF-06 y RNF-05 → paquetes 1.4.1 *Módulo Catálogo* (RF-02) y 1.4.2 *Módulo Ventas* (RF-05, RF-06) → hito H7, cuando todos los casos *Must* están aprobados.
</details>

<details>
<summary><b>4. ¿Qué es una línea base y cuál es la vigente en su proyecto?</b></summary>

Un conjunto de elementos de configuración revisados y aprobados formalmente, que solo cambia mediante el control de cambios. En el caso guía, la vigente es **LB-01.1** (matriz v1.1, 12 RF y 7 RNF, aprobada por el comité el 31/03/2027 tras la SC-001).
</details>

<details>
<summary><b>5. La patrocinadora les pide hoy, en la exposición, que agreguen facturación electrónica. ¿La anotan como observación y la corrigen?</b></summary>

No directamente. Agregar facturación electrónica **cambia el alcance** (está en *Fuera del alcance* del Charter), así que se registra una solicitud de cambio, se analiza su impacto y la decide el comité. Las observaciones de calidad se corrigen con un pull request; los cambios de alcance pasan por una SC.
</details>

<details>
<summary><b>6. ¿Cómo obtuvieron las 390 horas-persona?</b></summary>

Por juicio de expertos sobre la EDT: 5 integrantes × 6 h/semana × 13 semanas (S4 a S16). En la v1.1 se agregó cómo se reparten por entregable: 70 h gestión, 60 requerimientos, 60 arquitectura y diseño, 90 sistema construido, 60 pruebas y 50 entrega (OB-05).
</details>

<details>
<summary><b>7. ¿Por qué R-05 es el riesgo más alto y qué harán exactamente?</b></summary>

Probabilidad 3 × impacto 5 = 15: si internet falla, no se pueden registrar ventas. La respuesta de la v1.0 («verificar en S7») no era una acción con fecha; la v1.1 dice: medir la conexión en caja 3 días seguidos antes del 26/04/2027 y, si falla más de 2 veces al día, activar el plan B (servidor en la red local). Responsable: Carla.
</details>

<details>
<summary><b>8. ¿Quién mantendrá el sistema después del 28/06/2027?</b></summary>

Nadie del equipo dentro de este proyecto. La §12 dice que la **operación** la asume el minimarket con el manual de usuario y que el **mantenimiento** y la evolución quedan fuera del alcance; si la patrocinadora los necesita, se formula un proyecto nuevo.
</details>

<details>
<summary><b>9. ¿Por qué la EDT dice "Matriz de requerimientos" y no "Levantar requerimientos"?</b></summary>

Porque un paquete de trabajo es un **entregable** (un sustantivo que se puede revisar y aceptar), no una actividad. La EDT también cumple la regla del 100 %: la suma de los hijos es todo el trabajo del padre.
</details>

<details>
<summary><b>10. ¿Qué áreas de SWEBOK v4.0 son nuevas y cómo aparecen en su proyecto?</b></summary>

*Software Architecture*, *Software Engineering Operations* y *Software Security*. En el caso guía, Arquitectura es *Alta* (documento de arquitectura, semana 14), Operaciones es *Conceptual* (la §12 del Charter) y Seguridad es *Media* (RF-09, RF-10, RNF-01, RNF-02, RNF-07 en la matriz).
</details>

<details>
<summary><b>11. ¿Cómo sabrá la patrocinadora en qué va el proyecto?</b></summary>

Con el plan de comunicación (§15 de la v1.1, agregado por OB-04): reunión semanal de 20 minutos los jueves con Bruno, solicitudes de cambio al comité cuando las haya, y demostración de los entregables en cada hito a cargo de Ana.
</details>

<details>
<summary><b>12. Si el Charter recibió observaciones, ¿por qué no lo rehicieron como versión 2.0?</b></summary>

Porque según el plan de gestión de la configuración, la versión **menor** cambia con un cambio aprobado (1.0 → 1.1) y la **mayor** con una nueva línea base de todo el documento. Las observaciones corrigen secciones puntuales: por eso el resultado es la **v1.1**, con un enlace a `observaciones-u1.md` que explica qué cambió.
</details>

## 📊 Rúbrica

Producto de la Unidad I: **Project Charter fundamentado en las áreas de SWEBOK** (20 % de la nota final). La rúbrica se califica sobre **20 puntos**.

| Criterio | Excelente | Bueno | En proceso | Inicial |
|---|---|---|---|---|
| **1. Problema y objetivos SMART trazados** (KA 1) · 4 pts | **4** · Justificación con datos; todos los OE con indicador de negocio, valor actual y meta; todos los RF/RNF trazados | **3** · Un OE con indicador técnico o sin valor actual; trazabilidad completa | **2** · Varios OE sin número o requerimientos sin trazar | **0–1** · Objetivos vagos («mejorar», «agilizar») sin trazabilidad |
| **2. Alcance, EDT e hitos** (KA 9) · 4 pts | **4** · Exclusiones explícitas; EDT de entregables con diccionario; hitos con fecha, criterio y responsable | **3** · Falta un elemento (p. ej., hitos sin responsable) | **2** · EDT con actividades o alcance sin exclusiones | **0–1** · Sin EDT o sin hitos |
| **3. Estimación, presupuesto y riesgos** (KA 15 y KA 9) · 4 pts | **4** · Método declarado y reparto por entregable; presupuesto cuadra con contingencia; riesgos altos con acción concreta y fecha | **3** · Estimación sin reparto o una respuesta a riesgo vaga | **2** · Presupuesto que no cuadra o riesgos sin P × I | **0–1** · Sin estimación o sin riesgos |
| **4. Fundamentación SWEBOK y gestión de la configuración** (KA 8) · 3 pts | **3** · Mapa de 18 áreas enlazado al Charter; línea base citada; cambios por SC y pull request | **2** · Mapa y línea base presentes pero no conectados al Charter | **1** · Sin línea base o cambios sin registro | **0** · Sin mapa SWEBOK |
| **5. Interesados, comunicación y aprobación** · 2 pts | **2** · Interesados con estrategia, plan de comunicación, §12 y estado de la firma claros | **1.5** · Falta el plan de comunicación | **1** · Interesados sin estrategia | **0** · Sin interesados ni aprobación |
| **6. Exposición y respuestas** · 3 pts | **3** · En tiempo, todos exponen mostrando el repositorio y responden con evidencia | **2** · Se pasan del tiempo o un integrante no expone | **1** · Leen diapositivas; respuestas sin evidencia | **0** · No exponen |
| **Total** | **20** | | | |

> [!NOTE]
> El **examen teórico** se rinde en el bloque «Evaluación escrita o caso práctico» de la sesión. Cómo se combina con esta rúbrica dentro de la nota de la unidad lo indica el docente según el sílabo (PENDIENTE: confirmar la ponderación examen/exposición con el sílabo oficial).

## 🆘 ¿Te atascaste?

<details>
<summary><b>El jurado nos hizo una observación con la que no estamos de acuerdo</b></summary>

Anótala igual, literal. En `observaciones-u1.md` puedes registrarla con estado *No procede* y una justificación con evidencia (un enlace al artefacto que ya la cumple). Discutir durante la exposición consume tu tiempo y no cambia la nota.
</details>

<details>
<summary><b>No sabemos si una observación cambia el alcance</b></summary>

Pregúntate: ¿agrega o quita un requerimiento, un entregable de la EDT o una fecha comprometida con el patrocinador? Si la respuesta es sí, registra una SC. Si solo mejora cómo está escrito, medido o explicado, corrígela con un pull request y anótala en `observaciones-u1.md`.
</details>

<details>
<summary><b>Nuestro objetivo mide la tecnología y no sabemos qué indicador de negocio usar</b></summary>

Vuelve a la justificación y al problema: ahí están los números de la organización (en el caso guía, «cierre de caja de 40 minutos»). Un buen indicador de objetivo responde «¿qué cambia para el patrocinador cuando el sistema funcione?».
</details>

<details>
<summary><b>El patrocinador no puede firmar esta semana</b></summary>

Deja la firma *Pendiente*, registra en un acta de reunión la fecha comprometida para la firma y menciónalo en la sustentación de la semana 6. Ese es justamente el riesgo R-01 del caso guía (patrocinadora no disponible) y su respuesta es una reunión fija.
</details>

## 🏠 Actividad autónoma (2 h)

**Levantamiento de observaciones.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/04-charter/observaciones-u1.md` con **todas** las observaciones recibidas: ID (OB-xx), texto literal, sección, corrección realizada, responsable y estado.
- [ ] Una decisión explícita, en el mismo archivo: ¿alguna observación cambia el alcance? Si alguna lo cambia, la `SC-xxx.md` correspondiente.
- [ ] `proyecto/04-charter/project-charter.md` en **versión 1.1**, con la fecha y un enlace a `observaciones-u1.md` en su tabla inicial.
- [ ] Un acta de la reunión de revisión con el patrocinador, con la [plantilla de acta de reunión](../../plantillas/acta-reunion.md), en `proyecto/00-equipo/actas/`.
- [ ] La firma del patrocinador en la §14 (o, si no fue posible, la fecha comprometida registrada en el acta).
- [ ] Un **pull request** por observación o uno solo que las agrupe, revisado por un integrante distinto del responsable.

> [!TIP]
> Practica antes con el **Revisor de Charter** de la [explicación interactiva de la semana 5](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-05/): evalúas extractos del Charter v1.0 del caso guía con esta rúbrica y comparas tus observaciones con las cinco reales.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Explicar cómo cada semana de la Unidad I aporta un artefacto al Project Charter.
- [ ] Defender la trazabilidad necesidad → requerimiento → objetivo → EDT → hito.
- [ ] Exponer un Charter en 10 minutos mostrando evidencias del repositorio.
- [ ] Distinguir una observación de calidad de un cambio de alcance.
- [ ] Registrar y levantar observaciones con responsable, versión y pull request.

**Guarda tu avance:**

```bash
git switch -c semana-05-observaciones
git add proyecto/04-charter/ proyecto/00-equipo/actas/ proyecto/README.md
git commit -m "Levanta las observaciones de la evaluación U1 y publica el Charter v1.1"
git push -u origin semana-05-observaciones   # luego abre el pull request en GitHub
```

Compara con el caso guía: `git diff origin/semana-04 origin/semana-05 -- proyecto/` desde el repositorio del curso.

**La próxima semana:** sustentarás el Charter considerando los **roles, artefactos y eventos de Scrum** (Product Owner, Scrum Master y Developers; Product Backlog; Sprint y sus eventos). Llega con las observaciones de hoy ya levantadas.
