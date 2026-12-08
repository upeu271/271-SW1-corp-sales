# Semana 12 · Ciclo de vida OpenUP

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 3. Metodología ágil OpenUP | 12 de 16 | 31/05–06/06/2027 | [`semana-11`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-11) | [`semana-12`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-12) | 4 h académicas (2 h teoría + 2 h práctica) + 2 h autónomas |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Todo tiene su tiempo

**Lectura:** Eclesiastés 3:1-8

**Idea central del pasaje:** El Predicador enumera los tiempos de la vida —sembrar y cosechar, derribar y edificar, callar y hablar— para mostrar que cada acción tiene su momento oportuno. La sabiduría consiste en reconocer en qué tiempo estamos.

OpenUP organiza el proyecto en cuatro fases: Inicio, Elaboración, Construcción y Transición. Cada una tiene su propósito y termina con un hito: primero se acuerdan los objetivos, luego se estabiliza la arquitectura, después se construye la capacidad operativa y, al final, se entrega el producto. Intentar construir todo en la fase de Inicio, o seguir discutiendo los objetivos en plena Transición, es no reconocer el tiempo en que se está. Scrum, en cambio, repite el mismo ciclo una y otra vez. Comparar ambos marcos te enseña que el desarrollo iterativo no elimina las etapas: las vive en ciclos cortos, pero con un sentido de dirección. Saber en qué tiempo está tu proyecto —y en cuál estás tú— es una forma de sabiduría práctica.

**Para dialogar:** ¿En qué «tiempo» está tu proyecto hoy: sembrar, edificar, corregir o cosechar? ¿Y tu vida académica?

**Aplicación práctica:** Ubica cada artefacto que ya tiene tu proyecto en la fase de OpenUP a la que corresponde, y anota qué hito te falta alcanzar.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Al terminar la sesión, tu equipo sabrá **en qué momento del proyecto está** y qué pregunta debe poder responder antes de avanzar. Dejarás en tu repositorio:

1. El **proceso adaptado al ciclo de vida de OpenUP** (`proyecto/06-openup/proceso-openup.md`): tus iteraciones repartidas en las cuatro fases, con fechas, el hito que cierra cada fase, la pregunta que responde y la evidencia que la respalda.
2. La **asignación de los roles de OpenUP** a los integrantes, con su equivalente en Scrum.
3. La **comparación OpenUP–Scrum** (`proyecto/06-openup/comparativa-openup-scrum.md`): en qué se parecen, en qué se diferencian y qué toma tu equipo de cada uno.

> [!NOTE]
> En la Unidad 2 organizaste el trabajo **dentro** de cada Sprint: Product Backlog, Sprint Backlog, Dailies, Review, Retrospective y métricas. Scrum responde muy bien «¿qué hacemos esta semana?», pero no dice **cuándo** debe estar estable la arquitectura ni **cuándo** el producto está listo para entregarse. Hoy subes un piso y miras el proyecto entero con el ciclo de vida de **OpenUP**. No tiras Scrum a la basura: lo **ubicas** dentro de algo más grande.

## 🔥 Reto de arranque

Lee este caso (hipotético, pero muy frecuente en proyectos de curso y en empresas pequeñas) y discútelo en grupos de tres durante **8 minutos**:

> Un equipo lleva seis Sprints impecables: velocidad estable, burndown que llega a cero, Reviews con el cliente cada semana. En el Sprint 7 conectan por fin las cinco cajas del negocio al mismo tiempo y el sistema se bloquea: la base de datos no soporta ventas simultáneas con descuento de stock. Rehacer la capa de datos cuesta tres Sprints. La entrega era en dos.
>
> El cliente pregunta: «¿No se suponía que cada Sprint entregaba algo terminado?». El equipo responde: «Sí, cada historia cumplía la Definición de Terminado».

1. ¿Qué **riesgo** debió atacarse primero y por qué nadie lo vio en las Reviews?
2. ¿En qué **momento** del proyecto alguien debió preguntar: «¿la arquitectura aguanta los requerimientos más difíciles?»?
3. ¿Hay algún evento o artefacto de Scrum que **obligue** a hacerse esa pregunta? ¿Cuál es el problema de que dependa de la buena voluntad del equipo?

> [!TIP]
> Guarda tus respuestas. Al final de la teoría vas a ver que OpenUP pone esa pregunta en un lugar fijo del calendario: el hito *Lifecycle Architecture*, al cierre de la fase de Elaboración. Y en el caso guía vas a descubrir que el Equipo Puente la respondió de una forma muy particular.

## 🗺️ Ruta de la sesión

<!-- gen:ruta -->
| Bloque | Duración | Reloj |
|---|:---:|:---:|
| Meditación y reto de arranque | 15 min | 0:00 – 0:15 |
| Teoría en corto + explicación interactiva | 60 min | 0:15 – 1:15 |
| Taller guiado sobre el caso | 60 min | 1:15 – 2:15 |
| Ahora tu proyecto | 50 min | 2:15 – 3:05 |
| Dinámica de equipo | 25 min | 3:05 – 3:30 |
| Retos por niveles | 15 min | 3:30 – 3:45 |
| Autoevaluación y cierre | 15 min | 3:45 – 4:00 |
<!-- /gen:ruta -->

## 📚 Teoría en corto

**OpenUP es un Proceso Unificado ligero.** La biblioteca oficial (OpenUP 1.5.1.5, publicada por el Eclipse Process Framework) lo define como *«a lean Unified Process that applies iterative and incremental approaches within a structured lifecycle»*: un proceso iterativo e incremental **dentro de un ciclo de vida estructurado**, de poca ceremonia, independiente de las herramientas y pensado para equipos pequeños. Es la versión abierta y liviana del RUP; el libro de referencia es *Agility and discipline made easy* (Kroll y MacIsaac, 2006).

**Cuatro principios** sostienen todo lo demás. Estos son los nombres oficiales y su traducción de trabajo en el curso:

| Principio (OpenUP 1.5.1.5) | En el curso | Qué cambia en tu proyecto |
|---|---|---|
| *Balance competing priorities to maximize stakeholder value* | Equilibrar prioridades en conflicto para maximizar el valor | Alcance, tiempo y calidad compiten: se negocian con los interesados, no se esconden |
| *Collaborate to align interests and share understanding* | Colaborar para alinear intereses y compartir entendimiento | El equipo y los interesados comparten la misma visión; nadie trabaja aislado |
| *Focus on the architecture early to minimize risks and organize development* | Enfocarse temprano en la arquitectura para reducir riesgos y organizar el desarrollo | Lo técnicamente difícil se prueba **primero**, no en el último Sprint |
| *Evolve to continuously obtain feedback and improve* | Evolucionar para obtener retroalimentación continua y mejorar | Se entrega por partes para recibir retroalimentación temprana y frecuente |

Fíjate en que tres de los cuatro principios suenan muy parecidos a Scrum y al Manifiesto Ágil. El que **marca la diferencia** es el tercero: la arquitectura temprana. Es la respuesta al reto de arranque.

**OpenUP se organiza en tres capas**, de la más pequeña a la más grande (*OpenUP layers: micro-increments, iteration lifecycle and project lifecycle*):

| Capa | Duración típica | Qué produce | Quién la mira | En el Equipo Puente |
|---|---|---|---|---|
| **Micro-incremento** (*micro-increment*) | Horas a pocos días | Un avance pequeño y medible, registrado como un elemento de trabajo | Quien lo hace y su equipo | Una tarea del Sprint Backlog, como **T20** *Guardar contraseñas con hash (RNF-01)*, 1.5 h |
| **Ciclo de vida de la iteración** (*iteration lifecycle*) | Semanas | Un *build* demostrable o entregable, según un plan de iteración | El equipo y los interesados | Una iteración de **2 semanas** que agrupa **dos Sprints** de una semana |
| **Ciclo de vida del proyecto** (*project lifecycle*) | Todo el proyecto | Una aplicación liberada, según un plan del proyecto | Los interesados, que deciden «seguir o no seguir» | Cuatro fases, del 15/03 al 28/06/2027 |

Dentro de una iteración, OpenUP describe un ritmo: unas horas de **planificación** al inicio, uno o dos días de planificación y arquitectura, la mayor parte del tiempo **ejecutando micro-incrementos** con *builds* estables cada semana, y los últimos días enfocados en **estabilizar, demostrar y evaluar** la iteración. Si ya pasaste por un Sprint, todo esto te suena: es la misma idea a otra escala.

**El ciclo de vida del proyecto tiene cuatro fases, y cada una termina en un hito.** Cada fase puede tener una o varias iteraciones. Cada hito es una **pregunta para los interesados**: si la respuesta es «sí», el proyecto pasa a la siguiente fase; si es «no», la fase se alarga (normalmente con una iteración más) o el proyecto se cancela.

| Fase | Se enfoca en | Hito (nombre oficial) | Pregunta del hito (OpenUP 1.5.1.5, traducida) |
|---|---|---|---|
| **Inicio** (*Inception*) | Entender qué construir, identificar la funcionalidad clave, encontrar al menos una solución posible y estimar costo, cronograma y riesgos | *Lifecycle Objectives* (objetivos del ciclo de vida) | ¿Estamos de acuerdo en el alcance y los objetivos, y en si el proyecto debe continuar? |
| **Elaboración** (*Elaboration*) | Detallar los requerimientos críticos, diseñar, implementar y validar la **arquitectura ejecutable**, y mitigar los riesgos esenciales | *Lifecycle Architecture* (arquitectura del ciclo de vida) | ¿Estamos de acuerdo en la arquitectura ejecutable, y el valor entregado y el riesgo restante son aceptables? |
| **Construcción** (*Construction*) | Desarrollar de forma iterativa un producto completo, listo para pasar a sus usuarios; suele ser la fase con más iteraciones | *Initial Operational Capability* (capacidad operativa inicial) | ¿La aplicación está tan cerca de liberarse que conviene cambiar el foco a afinar, pulir y asegurar el despliegue? |
| **Transición** (*Transition*) | Probar con usuarios (beta), lograr que los interesados acepten el despliegue y recoger lecciones aprendidas | *Product Release* (liberación del producto) | ¿La aplicación está lista para liberarse? |

```mermaid
flowchart LR
    subgraph P["Ciclo de vida del proyecto"]
        direction LR
        I["Inicio"] -->|"Lifecycle Objectives"| E["Elaboración"]
        E -->|"Lifecycle Architecture"| C["Construcción"]
        C -->|"Initial Operational Capability"| T["Transición"]
        T -->|"Product Release"| F(["Producto liberado"])
    end
    subgraph IT["Ciclo de vida de una iteración"]
        direction LR
        PL["Planificar la iteración<br/>(Iteration Plan)"] --> MI["Ejecutar micro-incrementos<br/>build estable cada semana"]
        MI --> EV["Estabilizar, demostrar<br/>y evaluar la iteración"]
        EV -->|"siguiente iteración"| PL
    end
    C -.->|"cada fase tiene<br/>1 o más iteraciones"| PL
    MI -.->|"horas a pocos días"| WI[("Micro-incremento<br/>Work Items List")]
```

**Los roles básicos** de OpenUP son siete: *Stakeholder*, *Analyst*, *Architect*, *Developer*, *Tester*, *Project Manager* y *Any Role* (cualquier integrante puede hacer tareas generales: enviar solicitudes de cambio, participar en revisiones, ofrecerse para trabajo de una iteración). Un rol **no es una persona**: una persona puede cumplir varios roles y un rol puede repartirse entre varias personas. Tres diferencias con Scrum que conviene tener claras:

- OpenUP sí tiene un **Project Manager**: lidera la planificación del proyecto, coordina con los interesados y controla los riesgos. En Scrum no existe; el Scrum Master facilita, no dirige.
- OpenUP nombra al **Architect** y al **Tester**. En Scrum todos son *Developers*, aunque cada uno tenga su especialidad.
- El **Analyst** representa al cliente y a los usuarios para definir requerimientos. Comparte terreno con el Product Owner, pero no ordena un backlog con autoridad única.

**Cuatro errores frecuentes al adaptar un proyecto a OpenUP:**

- **Fases como cascada.** Las fases no son «primero todo el análisis, después todo el diseño». En cada iteración se hace un poco de cada disciplina; lo que cambia de fase a fase es el **énfasis** y la pregunta que hay que responder.
- **Hitos sin pregunta.** Un hito no es una fecha en el calendario: es una decisión de los interesados («¿seguimos?»). Si nadie puede responder «no», no es un hito.
- **Evidencia del futuro.** Marcar un hito como cumplido con un artefacto que se terminó en una fase posterior. La fecha del commit no miente.
- **Documentos por obligación.** OpenUP es de poca ceremonia: un *Architecture Notebook* de dos páginas que el equipo usa vale más que uno de cuarenta que nadie abre.

**OpenUP y Scrum no compiten: trabajan a escalas distintas.** Scrum es un marco deliberadamente incompleto que organiza el trabajo de un Sprint; OpenUP describe el ciclo de vida completo, con fases, hitos y productos de trabajo por disciplina (*Vision*, *Architecture Notebook*, *Project Plan*, *Iteration Plan*, *Work Items List*, *Risk List*…). Lo que harás en esta unidad es justamente lo que pide el sílabo: **Scrum adaptado a OpenUP**.

Fuentes y terminología: [fuentes verificadas del curso](../fuentes.md). Las citas en inglés se tomaron de la biblioteca publicada de OpenUP 1.5.1.5 (*Introduction to OpenUP*, *Core Principles*, *Project Lifecycle*, *Phase Milestones* y las páginas de cada fase).

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 12:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-12/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-12/index.html`](../../interactivo/semana-12/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

El Equipo Puente adaptó su proceso a OpenUP en la rama `semana-12`. Primero mira qué cambió respecto de la semana anterior:

```bash
git switch semana-12
git diff --stat semana-11 semana-12 -- proyecto
git log --oneline semana-11..semana-12
```

Verás dos commits: *Compara OpenUP y Scrum en doce criterios* y *Adapta el proceso al ciclo de vida de OpenUP*. Cambian tres archivos: dos nuevos en una carpeta nueva, `proyecto/06-openup/` ([`proceso-openup.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-12/proyecto/06-openup/proceso-openup.md) y [`comparativa-openup-scrum.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-12/proyecto/06-openup/comparativa-openup-scrum.md)), y el `README.md` del proyecto. Ningún artefacto de Scrum se borró: la carpeta `05-scrum/` sigue intacta.

### Bloque A · Por qué el equipo adapta Scrum a OpenUP

Abre [`proceso-openup.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-12/proyecto/06-openup/proceso-openup.md) y lee la sección 1.

- [ ] Subraya la frase que justifica el cambio: *«Scrum organiza muy bien el trabajo **dentro** de cada Sprint, pero no dice cuándo debe estar estable la arquitectura ni cuándo el producto está listo para entregarse»*.
- [ ] Ubica la decisión clave: el equipo **conserva los eventos de Scrum** dentro de cada iteración y usa OpenUP para ubicar cada iteración en el ciclo de vida. No es «Scrum o OpenUP»: es Scrum **dentro** de OpenUP.
- [ ] Revisa la tabla de metadatos: responsable *Bruno, con todo el equipo*; fecha *31/05/2027 (semana 12)*; versión *1.0*; fuentes *OpenUP 1.5.1.5* y *Kroll y MacIsaac (2006)*. Un documento de proceso sin fuente es una opinión.
- [ ] Vuelve al [Charter, sección 16](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-12/proyecto/04-charter/project-charter.md#16-marco-de-trabajo-scrum-previsto). Ya anunciaba esto desde la semana 6: *«En la Unidad 3 el mismo trabajo se ubicará en el ciclo de vida de **OpenUP**»*, y la tabla 16.4 dice *«Sprints siguientes · Desde el 24/05/2027 · Se planifican dentro de las iteraciones de OpenUP»*. El cambio estaba **planificado**, no es improvisado.

> [!IMPORTANT]
> **Punto de control A.** Sabes explicar en una oración qué le **agrega** OpenUP al Equipo Puente que Scrum no le daba (fases con hitos: cuándo estabilizar la arquitectura y cuándo entregar) y qué **conserva** de Scrum (los Sprints de una semana con sus cinco eventos).

### Bloque B · El ciclo de vida del proyecto: fases, iteraciones e hitos

Lee la sección 2 de `proceso-openup.md`. Este es el corazón del documento:

| Fase | Iteración | Fechas | Pregunta que responde el hito | Hito (nombre OpenUP) | Evidencia del caso |
|---|---|---|---|---|---|
| Inicio (*Inception*) | I1 | 15/03 – 25/04/2027 | ¿Estamos de acuerdo en qué construir y por qué? | *Lifecycle Objectives* | Charter v1.2 firmado, matriz LB-01.1, SC-001 |
| Elaboración (*Elaboration*) | E1 | 26/04 – 09/05/2027 | ¿La arquitectura soporta los requerimientos de mayor riesgo? | *Lifecycle Architecture* | Proceso Scrum, historias, Product Backlog; arquitectura de LP2 validada con HU-04 y HU-05 |
| Construcción (*Construction*) | C1 | 10/05 – 23/05/2027 | — | — | Sprints 1 y 2: 25 puntos |
| | C2 | 24/05 – 06/06/2027 | ¿El producto puede operar con usuarios reales? | *Initial Operational Capability* | Sprints 3 y 4 (planificados) |
| Transición (*Transition*) | T1 | 07/06 – 27/06/2027 | ¿El producto está listo para entregarse? | *Product Release* | Pruebas, capacitación, acta de aceptación |

Así se ve la misma tabla como cronograma (los Sprints 3 y 4 todavía están en curso o planificados):

```mermaid
gantt
    title Ciclo de vida OpenUP del Equipo Puente (2027)
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section Inicio
    I1 :i1, 2027-03-15, 2027-04-26
    Lifecycle Objectives :milestone, 2027-04-25, 0d
    section Elaboración
    E1 :e1, 2027-04-26, 2027-05-10
    Lifecycle Architecture :milestone, 2027-05-09, 0d
    section Construcción
    C1 (Sprints 1 y 2) :c1, 2027-05-10, 2027-05-24
    C2 (Sprints 3 y 4) :c2, 2027-05-24, 2027-06-07
    Initial Operational Capability :milestone, 2027-06-06, 0d
    section Transición
    T1 :t1, 2027-06-07, 2027-06-28
    Product Release :milestone, 2027-06-27, 0d
```

- [ ] **Cuenta las iteraciones:** cinco (I1, E1, C1, C2, T1). Construcción es la única fase con **dos**, como recomienda OpenUP: suele ser la fase con más iteraciones.
- [ ] **Compara las duraciones:** I1 dura **6 semanas** (semanas 1 a 6 del curso), E1, C1 y C2 duran **2 semanas** y T1 **3 semanas**. OpenUP permite iteraciones de duración variable; lo que no permite es una fase sin hito.
- [ ] **Ubica el hoy:** la sesión es el **31/05/2027**. Busca en la tabla en qué iteración estás: **C2**, que empezó el 24/05 con el Sprint 3. El hito más cercano es *Initial Operational Capability* (06/06).
- [ ] **Compara las preguntas del caso con las oficiales** de la Teoría. El equipo las simplificó (por ejemplo, para Construcción: «¿El producto puede operar con usuarios reales?»). Discute: ¿qué se pierde de la pregunta oficial («¿conviene cambiar el foco a afinar, pulir y asegurar el despliegue?»)?
- [ ] **Revisa las evidencias de Inicio** en la rama: el [Charter](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-12/proyecto/04-charter/project-charter.md) (hitos H1 *Charter aprobado* 14/04 y H2 *Charter sustentado con el marco Scrum* 19/04) y las [líneas base](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-12/proyecto/03-configuracion/lineas-base.md) LB-01 (25/03) y LB-01.1 (31/03, por la SC-001). Todo eso ocurrió **antes** del 25/04: encaja en I1.
- [ ] **Para pensar (Elaboración).** La evidencia de E1 dice *«arquitectura de LP2 validada con HU-04 y HU-05»*. Abre el [Product Backlog](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-12/proyecto/05-scrum/product-backlog.md): HU-04 se terminó en el **Sprint 1** (10/05–16/05) y HU-05 en el **Sprint 2** (17/05–23/05). ¿En qué iteración cae eso según la tabla? ¿Qué dice eso sobre **cuándo** se cumplió realmente el hito *Lifecycle Architecture*? Anota tu respuesta: la usarás en el reto avanzado.
- [ ] Recorre la línea de tiempo en el **simulador del ciclo de vida** de la explicación interactiva: selecciona cada fase y cada hito para ver su pregunta, la evidencia del caso y su equivalente (o su ausencia) en Scrum.

> [!IMPORTANT]
> **Punto de control B.** Puedes decir, para cada hito del caso, **qué pregunta** responde, **en qué fecha** se evalúa y **qué evidencia** del repositorio la respalda. Si para algún hito no encuentras evidencia en la rama, dilo así: «evidencia planificada», no «cumplido».

### Bloque C · La adaptación honesta: la arquitectura que ya existía

Lee el recuadro *«Adaptación honesta»* al final de la sección 2:

> La arquitectura del sistema ya existía (se construyó en LP2), por eso la Elaboración fue corta: se **validó** con las historias de mayor riesgo (venta y stock) en lugar de diseñarla desde cero. El documento de arquitectura (*Architecture Notebook*) se formaliza en la semana 14: es una deuda de documentación que el equipo reconoce (acción AM-04 de la retrospectiva del Sprint 2).

- [ ] Relaciónalo con el principio *Focus on the architecture early*. OpenUP pide que el hito *Lifecycle Architecture* se cumpla cuando **la arquitectura está validada**. El Equipo Puente tiene una ventaja que tu equipo quizá no tenga: el sistema ya se programó en LP2.
- [ ] Busca la acción **AM-04** en los [eventos del Sprint 2](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-12/proyecto/05-scrum/sprint-02/eventos.md): *«toda decisión técnica se anota en `proyecto/` el mismo día (responsable: Carla)»*. Una retrospectiva de Scrum alimentó una decisión de OpenUP: así conviven.
- [ ] Busca el hito **H6** *Arquitectura estabilizada* en la sección 6 del Charter: **14/06/2027**, criterio *«Documento de arquitectura aprobado»*, responsable Carla. Compara esa fecha con el cierre de E1 (09/05). ¿En qué fase de OpenUP cae el 14/06?
- [ ] Mira qué riesgo técnico atacan HU-04 y HU-05: **RNF-03** (la venta responde en 2 segundos o menos con 5 cajas simultáneas) y **RNF-05** (venta y descuento de stock en una operación atómica). Son exactamente los requerimientos que, en el reto de arranque, tumbaron al equipo hipotético.

> [!IMPORTANT]
> **Punto de control C.** Sabes distinguir entre **validar** una arquitectura (comprobar con historias de alto riesgo que soporta los requerimientos críticos) y **documentarla** (escribir el *Architecture Notebook*). El Equipo Puente dice haber hecho lo primero y reconoce que debe lo segundo. Ser honesto con una desviación del proceso vale más que fingir que se siguió al pie de la letra.

### Bloque D · Las tres capas en el Equipo Puente

Lee la sección 4 de `proceso-openup.md` (*Cómo conviven Scrum y OpenUP en el equipo*):

| Nivel | Qué se usa | Artefacto |
|---|---|---|
| Proyecto | Fases e hitos de OpenUP | Plan del proyecto (semana 13) |
| Iteración (2 semanas) | Plan de iteración de OpenUP que agrupa **dos Sprints** de una semana | Plan de iteración |
| Sprint (1 semana) | Eventos y artefactos de Scrum | Sprint Backlog, Daily, Review, Retrospective |
| Trabajo pendiente | Product Backlog de Scrum = *Work Items List* de OpenUP, que además incluye trabajo que no es historia (documentos, pruebas, capacitación) | Lista de elementos de trabajo (semana 13) |

- [ ] **Micro-incremento.** Abre el [Sprint Backlog del Sprint 2](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-12/proyecto/05-scrum/sprint-02/sprint-backlog.md). Cada tarea es un micro-incremento: **T16** *Descontar el stock al registrar la venta* (Carla, 2 h), **T21** *Expirar la sesión tras 30 min (RNF-02)* (Diego, 1.5 h). Horas, una persona o dos, un resultado medible: encaja con la definición de OpenUP.
- [ ] **Iteración.** C1 = Sprint 1 + Sprint 2. Suma las velocidades: 13 + 12 = **25 puntos**, el mismo número que la evidencia de C1 en la tabla del Bloque B y que el total de *Terminados* del Product Backlog.
- [ ] **Proyecto.** Las cuatro fases del Bloque B. El *Project Plan* que las formaliza llega la semana 13.
- [ ] **Trabajo que no es historia.** En el mismo Sprint Backlog hay una fila *Documentación · T25 Actualizar la matriz y los diagramas afectados*. En Scrum vive «colgada» del Sprint; en la *Work Items List* de OpenUP es un elemento de trabajo de pleno derecho, igual que la capacitación de T1.

> [!IMPORTANT]
> **Punto de control D.** Sabes ubicar cualquier artefacto del repositorio en su capa: una tarea T-xx es un **micro-incremento**; un Sprint Backlog es la mitad de una **iteración**; el Charter, las líneas base y el futuro plan del proyecto pertenecen al **ciclo de vida del proyecto**.

### Bloque E · Roles de OpenUP y comparación con Scrum

Lee la sección 3 de `proceso-openup.md`:

| Rol OpenUP | Integrante | Equivalente en Scrum |
|---|---|---|
| Stakeholder | Rosa (patrocinadora), supervisora y vendedores | Interesados (*stakeholders*) |
| Analyst | Ana | Parte de la responsabilidad del Product Owner |
| Project Manager | Bruno | No existe en Scrum: el Scrum Master facilita, no dirige; en OpenUP Bruno además planifica las iteraciones |
| Architect | Carla | Developer con decisiones de arquitectura |
| Developer | Carla y Diego | Developers |
| Tester | Elena | Developer especializada en pruebas |

- [ ] Comprueba que **una persona puede tener varios roles**: Carla es Architect y Developer (y además sigue a cargo de la gestión de la configuración desde la semana 3).
- [ ] Busca el rol que **no** aparece en la tabla: *Any Role*. La comparativa sí lo menciona. ¿Quién del Equipo Puente lo cumple? (Todos: cualquiera puede enviar una solicitud de cambio o participar en una revisión).
- [ ] Ahora abre [`comparativa-openup-scrum.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-12/proyecto/06-openup/comparativa-openup-scrum.md). Tiene **doce criterios**. Lee con atención estos cuatro:

  | Criterio | Scrum | OpenUP |
  |---|---|---|
  | Ciclo de vida | Sprints repetidos, sin fases | Cuatro fases (Inicio, Elaboración, Construcción, Transición), cada una con iteraciones |
  | Hitos | El fin de cada Sprint | *Lifecycle Objectives*, *Lifecycle Architecture*, *Initial Operational Capability*, *Product Release* |
  | Plan de largo plazo | No prescribe (el Product Backlog y el Objetivo del Producto) | *Project Plan* con fases, iteraciones e hitos |
  | Arquitectura | No prescribe; emerge | Enfoque temprano en la arquitectura para reducir riesgos (*Architecture Notebook*) |

- [ ] Lee la tabla final *«Qué toma el Equipo Puente de cada uno»*. De Scrum: Sprints de una semana, Product Owner, velocidad y burndown, Definición de Terminado. De OpenUP: fases e hitos, Architect y documento de arquitectura, plan del proyecto y de iteración, lista de riesgos y lista de elementos de trabajo.
- [ ] Activa el conmutador **«Superponer los Sprints»** en la vista comparativa de la explicación interactiva: verás que el proceso v1.0 solo ubica Sprints en C1 y C2. Antes (I1, E1) y después (T1), es OpenUP quien da la estructura. (Ojo: la tabla 16.4 del Charter decía «Sprints siguientes… semanas 12–15»; discute si T1 debería tener Sprints).

> [!IMPORTANT]
> **Punto de control E (clave).** Sabes responder: si Rosa pregunta en la Review del Sprint 4 «¿ya puedo usar el sistema en caja?», ¿qué hito de OpenUP se está evaluando y qué evidencia necesitarías para decir que sí? (*Initial Operational Capability*: funcionalidad completa, pruebas internas hechas y un manual de usuario; la respuesta honesta depende de los 24 puntos pendientes del Product Backlog).

## 🚀 Ahora tu proyecto

Repite el taller con el proyecto de tu equipo. Tus insumos son el Charter, las líneas base, el proceso Scrum y los Sprints de la Unidad 2.

- [ ] **1. Crea la carpeta** `proyecto/06-openup/` y copia la plantilla de [proceso adaptado a OpenUP](../../plantillas/proceso-openup.md) a `proyecto/06-openup/proceso-openup.md`.
- [ ] **2. Escribe por qué** adaptas Scrum a OpenUP con razones de **tu** proyecto (riesgos técnicos, fecha de entrega, documentación exigida).
- [ ] **3. Reparte tus iteraciones** en las cuatro fases, del inicio del semestre a la sustentación de la semana 16. Ubica tus Sprints reales dentro de las iteraciones de Construcción.
- [ ] **4. Para cada hito**, escribe la pregunta que responde y la **evidencia real** con un enlace al archivo del repositorio. Si el hito es futuro, escribe «planificada» y qué archivo la probará.
- [ ] **5. Haz la adaptación honesta:** ¿tu arquitectura existía (como en LP2) o la estás definiendo? ¿Qué riesgo técnico validaste y con qué historia? Si hay una deuda, nómbrala con fecha y responsable.
- [ ] **6. Asigna los roles** de OpenUP (incluido *Stakeholder*) a personas reales y escribe el equivalente en Scrum.
- [ ] **7. Escribe la tabla de convivencia** (proyecto, iteración, Sprint, trabajo pendiente).
- [ ] **8. Crea** `proyecto/06-openup/comparativa-openup-scrum.md` con al menos **ocho criterios** y la tabla «qué tomamos de cada uno», citando *La Guía de Scrum* y OpenUP 1.5.1.5.
- [ ] **9. Actualiza** `proyecto/README.md` con la carpeta nueva y la sección *Qué viene*.

> [!TIP]
> Antes de escribir, ensaya en el modo **«¿Qué fase es?»** de la explicación interactiva: si confundes Elaboración con Construcción, tu tabla de fases también lo hará.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo |
|---|---|
| `proyecto/06-openup/proceso-openup.md` | Justificación, diagrama Mermaid del ciclo de vida, tabla de fases con iteraciones, fechas, hitos con nombre oficial, pregunta y evidencia enlazada; adaptación honesta; roles; tabla de convivencia |
| `proyecto/06-openup/comparativa-openup-scrum.md` | 8 o más criterios con fuente y la tabla «qué toma el equipo de cada uno» |
| `proyecto/README.md` | Fila nueva para `06-openup/` y *Qué viene* actualizado |

## 🤝 Dinámica de equipo: "El tribunal de los hitos" (25 min)

**Objetivo:** que cada hito de tu ciclo de vida se sostenga con evidencia real del repositorio, y no con buenas intenciones.

| Rol | Quién | Qué hace |
|---|---|---|
| Project Manager | Quien planificó las iteraciones | Presenta cada hito: fecha, pregunta y evidencia |
| Stakeholder | 1 integrante que hace de patrocinador | Hace la pregunta del hito **en voz alta** y decide: «seguimos» o «no seguimos» |
| Architect | Quien conoce mejor la parte técnica | Defiende (o reconoce que falta) la validación de la arquitectura |
| Secretario | El resto | Abre en el repositorio cada evidencia citada y comprueba que existe y que su fecha encaja en la fase |

1. **(3 min)** El Project Manager proyecta la tabla de fases de `proceso-openup.md`.
2. **(16 min)** Por cada hito (4 min cada uno): el Stakeholder lee la pregunta, el Project Manager muestra la evidencia, el Secretario la abre y revisa su fecha, y el Stakeholder da el veredicto: ✔ cumplido, ◐ cumplido con deuda anotada, 🕓 planificado, ✘ sin evidencia.
3. **(4 min)** Elijan el hito más débil y escriban en el documento la acción que lo fortalece, con responsable y fecha.
4. **(2 min)** El Secretario anota los veredictos en la descripción del pull request.

> [!TIP]
> El veredicto ◐ no es una derrota: es lo que hizo el Equipo Puente con su *Architecture Notebook*. Lo que no vale es marcar ✔ un hito cuya evidencia tiene fecha de una fase posterior.

## 🆘 ¿Te atascaste?

<details>
<summary><b>Nuestro proyecto ya empezó con Scrum: ¿tenemos que inventar una fase de Inicio?</b></summary>

No hay que inventar nada: ya la hiciste. Todo lo de la Unidad 1 (problema de negocio, matriz de requerimientos, línea base, Charter, riesgos) es trabajo típico de Inicio. Ubícalo en el tiempo, como hizo el Equipo Puente con I1 (15/03–25/04), y enlaza esos archivos como evidencia del hito *Lifecycle Objectives*.
</details>

<details>
<summary><b>No tenemos una arquitectura documentada: ¿podemos decir que pasamos la Elaboración?</b></summary>

Pregúntate primero si la **validaste**: ¿alguna historia de alto riesgo técnico (concurrencia, transacciones, seguridad) ya funciona y está probada? Si es así, el hito puede marcarse ◐ con la deuda anotada, como el Equipo Puente. Si no, dilo con honestidad: tu Elaboración todavía no terminó y tu próxima iteración debe atacar ese riesgo primero.
</details>

<details>
<summary><b>¿Una iteración de OpenUP es lo mismo que un Sprint?</b></summary>

Se parecen mucho (ambos tienen duración fija, plan y resultado demostrable), pero no tienen que coincidir. En el caso guía, una iteración de 2 semanas agrupa **dos** Sprints de una semana. Puedes hacer que cada iteración sea un Sprint, siempre que lo digas en la tabla de convivencia y que cada fase siga terminando en su hito.
</details>

<details>
<summary><b>¿Quién es el Project Manager si en Scrum no hay jefe?</b></summary>

En OpenUP, el Project Manager planifica el proyecto, coordina con los interesados y controla los riesgos; no le dice a cada Developer cómo hacer su trabajo. En el Equipo Puente lo cumple Bruno, que además es Scrum Master. Si tu Scrum Master también es Project Manager, separa sus dos sombreros: en la Daily facilita; en la revisión de un hito, responde por el plan.
</details>

<details>
<summary><b>Nuestro calendario no cuadra: el semestre termina antes de que acabe la Transición</b></summary>

Trabaja hacia atrás desde la sustentación de la semana 16: esa es tu *Product Release*. Reserva al menos dos semanas para Transición (pruebas con usuarios, capacitación, acta de aceptación) y una o dos iteraciones de Construcción antes. Lo que no quepa no se esconde: se negocia con la patrocinadora (principio *Balance competing priorities*) y queda fuera del alcance con una solicitud de cambio.
</details>

<details>
<summary><b>No sé qué nombre poner a los hitos: ¿los traduzco?</b></summary>

Usa el nombre oficial en inglés (*Lifecycle Objectives*, *Lifecycle Architecture*, *Initial Operational Capability*, *Product Release*) y, si quieres, una traducción entre paréntesis, como hace el diagrama del caso guía. Así cualquiera puede buscarlo en la biblioteca de OpenUP. Revisa la ortografía en las [fuentes verificadas](../fuentes.md).
</details>

## 🏆 Retos por niveles

### 🥉 Básico · Pon cada artefacto en su fase

Ubica en una fase de OpenUP estos artefactos del caso guía y justifica con su fecha: (a) [entrevista 01](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-12/proyecto/02-requerimientos/entrevista-01.md); (b) [SC-002](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-12/proyecto/03-configuracion/solicitudes/SC-002.md); (c) [métricas del Sprint 2](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-12/proyecto/05-scrum/sprint-02/metricas.md); (d) [proceso Scrum](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-12/proyecto/05-scrum/proceso-scrum.md); (e) el acta de aceptación del hito H8 del Charter.

<details>
<summary>Pista</summary>

Usa las fechas de la tabla de fases: I1 hasta el 25/04, E1 del 26/04 al 09/05, C1 del 10/05 al 23/05, T1 desde el 07/06. La SC-002 se aprobó con la línea base LB-01.2 el 06/05. El acta de aceptación todavía no existe: es evidencia **planificada** de T1.
</details>

### 🥈 Intermedio · Un plan alternativo de iteraciones

Imagina que el Equipo Puente **no** hubiera tenido el sistema de LP2 y tuviera que diseñar la arquitectura desde cero. Propón un nuevo reparto de iteraciones (mismas fechas de inicio y entrega) con su tabla de fases, hitos y la historia de mayor riesgo que validaría la arquitectura. ¿Qué fase crece y cuál se achica?

<details>
<summary>Pista</summary>

Elaboración necesitaría al menos dos iteraciones para implementar y probar un esqueleto ejecutable con HU-04 y HU-05 (RNF-03 y RNF-05). Ese tiempo sale de algún lado: probablemente de Inicio (que fue de 6 semanas) o de Construcción, lo que obligaría a la Product Owner a dejar historias *Could* fuera.
</details>

### 🥇 Avanzado · ¿Cuándo se cumplió realmente *Lifecycle Architecture*?

Con lo que anotaste en los bloques B y C, redacta una nota de una página para el Equipo Puente: la tabla de fases cierra E1 el 09/05 con la evidencia *«arquitectura de LP2 validada con HU-04 y HU-05»*, pero esas historias se terminaron en los Sprints 1 y 2, y el Charter pone el hito H6 *Arquitectura estabilizada* el 14/06. Propón cómo dejar el ciclo de vida coherente y di qué archivos habría que cambiar y si hace falta una solicitud de cambio.

<details>
<summary>Pista</summary>

Hay al menos dos salidas: (1) reconocer que la validación ocurrió en C1 y mover el cierre de la Elaboración (o declarar el hito ◐ con su deuda), o (2) cambiar la evidencia de E1 por algo que sí ocurrió antes del 09/05. Revisa `proceso-openup.md` §2, el Charter §6 (H6) y el plan GCS para decidir si un cambio de fecha de un hito del Charter requiere una SC.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Cuáles son las cuatro fases de OpenUP y el hito que cierra cada una?</b></summary>

Inicio → *Lifecycle Objectives*; Elaboración → *Lifecycle Architecture*; Construcción → *Initial Operational Capability*; Transición → *Product Release*. Cada hito es una pregunta para los interesados: si la respuesta es «no», la fase se alarga o el proyecto se cancela.
</details>

<details>
<summary><b>2. ¿Qué son las tres capas de OpenUP y cuánto dura cada una?</b></summary>

El **micro-incremento** (horas a pocos días de trabajo de una persona o de unas pocas), el **ciclo de vida de la iteración** (semanas, termina en un *build* demostrable) y el **ciclo de vida del proyecto** (todo el proyecto, cuatro fases, termina en una aplicación liberada). En el caso: una tarea T-xx, una iteración de dos Sprints y el proyecto del 15/03 al 28/06.
</details>

<details>
<summary><b>3. ¿Qué principio de OpenUP no tiene un equivalente directo en Scrum y por qué importa?</b></summary>

*Focus on the architecture early to minimize risks and organize development*. Scrum no prescribe la arquitectura (emerge Sprint a Sprint); OpenUP la pone en el centro de la Elaboración y exige validarla antes de construir el grueso del sistema. Así se evita descubrir en el último Sprint que la base no aguanta los requerimientos críticos.
</details>

<details>
<summary><b>4. En el Equipo Puente, ¿cómo se relacionan las iteraciones de OpenUP con los Sprints de Scrum?</b></summary>

Cada iteración de Construcción dura dos semanas y agrupa **dos Sprints** de una semana: C1 = Sprints 1 y 2 (25 puntos); C2 = Sprints 3 y 4. Dentro de cada Sprint se conservan los cinco eventos de Scrum. El proceso v1.0 no ubica Sprints en I1, E1 ni T1: Scrum empezó con el Sprint 1 el 10/05.
</details>

<details>
<summary><b>5. ¿Por qué Bruno aparece como Project Manager si en Scrum es Scrum Master?</b></summary>

Porque son roles de marcos distintos. Como Scrum Master facilita los eventos y elimina impedimentos; como Project Manager de OpenUP además planifica las iteraciones, coordina con los interesados y controla los riesgos. Scrum no tiene un rol de Project Manager; OpenUP sí lo incluye entre sus roles básicos.
</details>

## 🏠 Actividad autónoma (2 h)

**Desarrollo del proyecto del semestre: proceso adaptado a OpenUP.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/06-openup/proceso-openup.md` con la tabla de fases, iteraciones, fechas, hitos (nombre oficial), pregunta y evidencia **enlazada** de cada hito.
- [ ] Un diagrama Mermaid del ciclo de vida que se vea bien en GitHub.
- [ ] La sección de **adaptación honesta**, con al menos una desviación del proceso nombrada, su responsable y su fecha.
- [ ] La tabla de roles de OpenUP con el equivalente en Scrum de cada uno.
- [ ] `proyecto/06-openup/comparativa-openup-scrum.md` con 8 o más criterios y la tabla «qué toma el equipo de cada uno».
- [ ] Un **pull request** revisado por otro integrante, con los veredictos de «El tribunal de los hitos» en la descripción.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Explicar los cuatro principios de OpenUP y cuál lo diferencia de Scrum.
- [ ] Describir las tres capas de OpenUP: micro-incremento, ciclo de vida de la iteración y ciclo de vida del proyecto.
- [ ] Nombrar las cuatro fases con su hito oficial y la pregunta que responde cada uno.
- [ ] Repartir las iteraciones de un proyecto real en las fases y respaldar cada hito con evidencia del repositorio.
- [ ] Asignar los roles de OpenUP a un equipo que ya trabaja con Scrum.
- [ ] Comparar OpenUP y Scrum y decidir qué toma el equipo de cada uno.

**Guarda tu avance:**

```bash
git switch -c semana-12-openup
git add proyecto/06-openup/ proyecto/README.md
git commit -m "Adapta el proceso al ciclo de vida de OpenUP y lo compara con Scrum"
git push -u origin semana-12-openup   # luego abre el pull request en GitHub
```

Compara con el caso guía: `git diff origin/semana-11 origin/semana-12 -- proyecto/` desde el repositorio del curso.

**La próxima semana:** recorrerás las **disciplinas** de OpenUP fase por fase y llenarás los formatos de seguimiento y control: el plan del proyecto, el plan de iteración y la lista de elementos de trabajo.
