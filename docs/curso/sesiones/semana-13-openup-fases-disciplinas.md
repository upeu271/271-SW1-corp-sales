# Semana 13 · OpenUP: fases y disciplinas

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 3. Metodología ágil OpenUP | 13 de 16 | 07/06–13/06/2027 | [`semana-12`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-12) | [`semana-13`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-13) | 4 h académicas (2 h teoría + 2 h práctica) + 2 h autónomas |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Nehemías recorre los muros

**Lectura:** Nehemías 2:11-18

**Idea central del pasaje:** Antes de convocar al pueblo para reconstruir Jerusalén, Nehemías recorre de noche los muros caídos y observa con sus propios ojos el estado real de la ciudad. Con un diagnóstico claro, presenta el plan y el pueblo decide levantarse a edificar.

El seguimiento y control de un proyecto empieza igual: mirar el estado real antes de hablar. Los formatos de OpenUP —el plan de iteración, la lista de elementos de trabajo, la lista de riesgos y la evaluación de la iteración— son el recorrido nocturno de Nehemías: permiten ver qué muro está en pie, cuál se cayó y cuál está a medio levantar. Un jefe de proyecto que solo pregunta «¿cómo vamos?» y acepta un «bien» no está haciendo seguimiento. Nehemías no se quedó con rumores: midió. Y luego hizo algo igual de importante: compartió el diagnóstico con el pueblo y lo invitó a trabajar. Los formatos de seguimiento no son para vigilar, sino para que todo el equipo vea la misma realidad y decida junto cómo avanzar.

**Para dialogar:** ¿Qué parte de tu proyecto «crees» que está bien, pero todavía no has verificado con datos?

**Aplicación práctica:** Actualiza la lista de elementos de trabajo de tu equipo con el estado real de cada tarea, aunque el resultado no sea el que esperabas.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Al terminar la sesión, tu equipo sabrá **en qué fase de OpenUP está su proyecto**, qué disciplinas pesan más en esa fase y cómo se **sigue y controla** una iteración con los formatos de gestión. Dejarás en tu repositorio, dentro de `proyecto/06-openup/`:

1. El **plan del proyecto** (*Project Plan*): fases, iteraciones, hitos y su relación con los hitos del Charter.
2. La **evaluación de la iteración** que acaba de cerrar, con sus criterios y resultados.
3. El **plan de la iteración** siguiente (*Iteration Plan*): objetivos, criterios de evaluación, elementos de trabajo con su estimación, capacidad y riesgos.
4. La **lista de elementos de trabajo** (*Work Items List*) en CSV.
5. Una **auditoría de la configuración** con sus hallazgos y las líneas base que se registran por ella.

> [!NOTE]
> La semana pasada adaptaste tu proceso al **ciclo de vida** de OpenUP (`proceso-openup.md`): ubicaste cada iteración en una fase y asignaste los roles. Hoy pasas del mapa al **tablero de control**: con qué documentos se planifica, se sigue y se evalúa cada iteración, y cómo se comprueba que lo que está en el repositorio es lo que dicen las líneas base.

## 🔥 Reto de arranque

Lee este caso (hipotético, pero muy frecuente al final de un semestre) y discútelo en grupos de tres durante **8 minutos**:

> Es lunes 7 de junio. Un equipo acaba de cerrar su último Sprint: todas las historias están terminadas. Faltan tres semanas para la entrega.
>
> - El jueves anterior, la clienta pidió «una cosita más»: imprimir un comprobante para el cliente. «Son cinco puntos, lo sacamos en un Sprint», dice el que más programa.
> - Nadie escribió el documento de arquitectura: «el código ya existe, ¿para qué?».
> - El plan de pruebas «se hace la última semana».
> - Al revisar el repositorio para el informe final, descubren que un caso de uso no tiene requerimiento, que un requerimiento no tiene caso de uso y que el Charter firmado dice cosas que ya no son ciertas.

1. ¿En qué **fase** está este equipo? ¿Qué objetivo tiene esa fase y qué pregunta debe responder su hito?
2. ¿Qué harías con el pedido del comprobante? ¿Cambiaría tu respuesta si llegara en la tercera semana de la Construcción?
3. ¿Qué documento les habría avisado antes de que faltaba la arquitectura y las pruebas? ¿Y cuál habría encontrado los errores del repositorio?

> [!TIP]
> Guarda tus respuestas: al final de la sesión las vas a contrastar con lo que hizo el Equipo Puente, que vivió **exactamente** esta situación en la rama `semana-13`.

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

**OpenUP organiza el proyecto en cuatro fases; cada una termina en un hito que responde una pregunta de negocio.** No son etapas en cascada: dentro de cada fase hay una o más **iteraciones**, y en cada iteración se hace un poco de todo (requerimientos, diseño, código, pruebas). Lo que cambia de una fase a otra es el **objetivo** y, por lo tanto, **dónde se pone el esfuerzo**. Los nombres oficiales de los hitos vienen de la biblioteca de OpenUP 1.5.1.5 (ver [fuentes verificadas](../fuentes.md)):

| Fase (en el curso) | Fase (OpenUP) | Objetivo de la fase | Hito | Pregunta que responde el hito |
|---|---|---|---|---|
| **Inicio** | *Inception* | Acordar con los interesados qué se construye, para quién, con qué alcance y con qué riesgos principales | *Lifecycle Objectives* | ¿Estamos de acuerdo en qué construir y por qué? |
| **Elaboración** | *Elaboration* | Estabilizar una arquitectura que soporte los requerimientos de mayor riesgo, probándola con código | *Lifecycle Architecture* | ¿La arquitectura soporta lo más riesgoso? |
| **Construcción** | *Construction* | Completar la funcionalidad en incrementos, con la arquitectura ya estable | *Initial Operational Capability* | ¿El producto puede operar con usuarios reales? |
| **Transición** | *Transition* | Asegurar que el producto está listo para entregarse: pruebas finales, corrección de defectos, capacitación e instalación | *Product Release* | ¿El producto está listo para entregarse? |

```mermaid
flowchart LR
    I["Inicio<br/>I1 · 15/03–25/04"] -->|"Lifecycle Objectives"| E["Elaboración<br/>E1 · 26/04–09/05"]
    E -->|"Lifecycle Architecture"| C["Construcción<br/>C1 y C2 · 10/05–06/06"]
    C -->|"Initial Operational Capability"| T["Transición<br/>T1 · 07/06–27/06"]
    T -->|"Product Release"| F(["Entrega 28/06"])
    PP[("Plan del proyecto")] -.-> I
    PP -.-> E
    PP -.-> C
    PP -.-> T
```

Las fechas del diagrama son las del Equipo Puente ([plan del proyecto](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/06-openup/plan-proyecto.md)). Hoy, 07/06/2027, el equipo **cruzó el hito *Initial Operational Capability*** y entra a la Transición.

**Las disciplinas son las categorías de tareas de OpenUP.** La biblioteca agrupa sus tareas en siete categorías. Cada una tiene un rol principal y unos productos de trabajo típicos:

| Disciplina (OpenUP) | En el curso | Qué incluye | Rol principal | Ejemplo en el caso guía |
|---|---|---|---|---|
| **Requirements** | Requerimientos | Entender y acordar qué debe hacer el sistema | Analyst | Matriz de requerimientos, casos de uso, historias de usuario |
| **Architecture** | Arquitectura | Decidir la estructura del sistema y documentarla (*Architecture Notebook*) | Architect | WI-14 Documento de arquitectura |
| **Development** | Desarrollo | Diseñar, implementar, hacer pruebas de desarrollador e integrar (*Build*) | Developer | WI-01 a WI-13 (historias) y WI-17 Corrección de defectos |
| **Test** | Pruebas | Diseñar y ejecutar pruebas (*Test Case*, *Test Script*, *Test Log*) | Tester | WI-15 Plan y casos de prueba, WI-16 Ejecución |
| **Project Management** | Gestión del proyecto | Planificar, seguir y evaluar (*Project Plan*, *Iteration Plan*, *Work Items List*, *Risk List*) | Project Manager | WI-21 Informe final y acta, WI-22 Horas por persona |
| **Deployment** | Despliegue | Preparar la entrega: instalación, materiales de usuario y capacitación | (varios roles) | WI-18 Manual, WI-19 Capacitación, WI-20 Instalación |
| **Environment** | Entorno | Adaptar el proceso y las herramientas al equipo | (cualquier rol) | `proceso-openup.md`, plan de gestión de la configuración, repositorio |

**El esfuerzo de cada disciplina varía por fase.** Todas las disciplinas pueden aparecer en cualquier fase, pero no con la misma intensidad. La tabla siguiente es una **referencia orientativa del curso** (0 = casi nada, 3 = mucho), útil para razonar, **no una tabla oficial de OpenUP**: cada proyecto tiene su propia forma.

| Disciplina | Inicio | Elaboración | Construcción | Transición | Por qué |
|---|:---:|:---:|:---:|:---:|---|
| Requirements | ●●● | ●● | ● | — | Se acuerda temprano; después solo se refina |
| Architecture | ● | ●●● | ● | — | La Elaboración existe para estabilizarla |
| Development | — | ●● | ●●● | ● | En Elaboración se programa lo más riesgoso; en Transición, solo correcciones |
| Test | — | ●● | ●●● | ●● | Se prueba en cada iteración; en Transición, las pruebas de sistema y aceptación |
| Project Management | ●● | ●● | ●● | ●● | Planificar, seguir y evaluar no se detiene nunca |
| Deployment | — | — | ● | ●●● | La entrega se prepara al final |
| Environment | ●● | ● | ● | ● | El proceso y las herramientas se montan al inicio y se ajustan |

> [!WARNING]
> **Adaptación honesta del Equipo Puente.** En su Transición, *Architecture* no está en cero: WI-14 (8 h) documenta la arquitectura que nunca se escribió en la Elaboración. Es una **deuda** reconocida (acción AM-04 de la retrospectiva del Sprint 2), no lo que OpenUP recomienda. Leer la diferencia entre la referencia y tu proyecto es justo lo que te enseña el simulador de esta semana.

**El seguimiento y control se hace con cuatro productos de trabajo de gestión, más la evaluación de cada iteración:**

| Producto de trabajo | Horizonte | Responde | En el caso guía |
|---|---|---|---|
| **Project Plan** (plan del proyecto) | Todo el proyecto | ¿Qué fases e iteraciones hay, con qué fechas e hitos y quién hace qué? | `plan-proyecto.md` |
| **Iteration Plan** (plan de iteración) | Una iteración | ¿Qué objetivos tiene esta iteración, cómo sabremos si los cumplimos y qué trabajo entra? | `plan-iteracion-t1.md` |
| **Work Items List** (lista de elementos de trabajo) | Todo el proyecto | ¿Qué trabajo queda, de qué tipo, quién lo hace, cuánto cuesta y en qué estado está? | `lista-elementos-trabajo.csv` |
| **Risk List** (lista de riesgos) | Todo el proyecto | ¿Qué puede salir mal y qué hacemos al respecto? | `04-charter/riesgos.csv` |
| **Evaluación de la iteración** | Al cierre de cada iteración | ¿Se cumplieron los criterios del plan? ¿Se alcanzó el hito? ¿Qué aprendimos? | `evaluacion-iteracion-c2.md` |

> [!NOTE]
> OpenUP pide **evaluar cada iteración contra los criterios de su plan** antes de planificar la siguiente. El Equipo Puente guarda esa evaluación en un archivo propio (*Iteration Assessment*) para que se vea separada del plan; es una decisión de formato del equipo.

```mermaid
flowchart LR
    PP[("Project Plan<br/>fases e hitos")] --> IP["Iteration Plan<br/>objetivos y criterios"]
    WIL[("Work Items List")] --> IP
    RL[("Risk List")] --> IP
    IP --> S["Seguimiento<br/>Sprints, Daily, tablero"]
    S --> EV["Evaluación de la iteración<br/>criterios vs. resultados"]
    EV -->|"actualiza"| PP
    EV -->|"actualiza"| WIL
    EV -->|"actualiza"| RL
    EV -->|"lecciones"| IP2["Siguiente Iteration Plan"]
```

**El Product Backlog y la Work Items List conviven.** El Product Backlog del caso tiene solo historias de usuario y quedó **completo** (49 de 49 puntos) al cierre de C2. La Work Items List las incluye (WI-01 a WI-13) y agrega el trabajo que **no es una historia**: documentar, probar, capacitar, instalar, informar (WI-14 a WI-22). Por eso, en la Transición, el seguimiento pasa del burndown de puntos al de **horas** contra la **capacidad** de la iteración.

**La auditoría de la configuración comprueba que el repositorio dice la verdad.** En el área *Software Configuration Management* del SWEBOK, auditar la configuración significa verificar de forma independiente que los elementos de configuración y sus líneas base **son lo que dicen los documentos** y **cumplen lo que se pidió**. Una auditoría produce **hallazgos** con identificador, origen, corrección y una decisión clave: **¿cambia el alcance?** Si no lo cambia, las correcciones se aprueban y se registra una nueva versión de la línea base; si lo cambia, hace falta una solicitud de cambio.

| Situación | Instrumento | Ejemplo del caso |
|---|---|---|
| Alguien pide algo **nuevo** o distinto | Solicitud de cambio + comité | SC-003 · Comprobante imprimible (diferida) |
| Lo aprobado está **mal escrito o mal trazado** | Hallazgo de auditoría + nueva versión de la línea base | AC-01 · RF-10 no cubría CU-08 → LB-01.3 |

Fuentes y terminología: [fuentes verificadas del curso](../fuentes.md).

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 13:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-13/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-13/index.html`](../../interactivo/semana-13/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

El Equipo Puente llenó sus formatos de OpenUP en la rama `semana-13`. Primero mira qué cambió respecto de la semana anterior:

```bash
git switch semana-13
git diff --stat semana-12 semana-13 -- proyecto
git log --oneline semana-12..semana-13
```

Verás cinco commits, del más antiguo al más reciente: *Difiere la SC-003: en la Transición no entra funcionalidad nueva*, *Audita la configuración y corrige ocho defectos de trazabilidad (LB-01.3)*, *Cierra el Product Backlog y abre la lista de elementos de trabajo de OpenUP*, *Llena el plan del proyecto, la evaluación de C2 y el plan de iteración T1* y *Amplía la auditoría: Charter v1.3, línea base LB-02 e historias v1.2*. Cambian 20 archivos; cinco son nuevos en `proyecto/06-openup/`.

### Bloque A · El plan del proyecto: dónde estamos

Abre el [plan del proyecto](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/06-openup/plan-proyecto.md). Lo elaboró Bruno como **Project Manager** (rol de OpenUP), no como Scrum Master.

- [ ] Lee la tabla de fases e iteraciones:

  | Fase | Iteración | Fechas | Objetivo de la iteración | Hito | Estado |
  |---|---|---|---|---|:---:|
  | Inicio | I1 | 15/03 – 25/04/2027 | Acordar visión, alcance, riesgos y Charter | *Lifecycle Objectives* (25/04) | ✅ |
  | Elaboración | E1 | 26/04 – 09/05/2027 | Definir el proceso, las historias y validar la arquitectura con la venta y el stock | *Lifecycle Architecture* (09/05) | ✅ |
  | Construcción | C1 | 10/05 – 23/05/2027 | Venta, catálogo, stock y acceso (Sprints 1–2) | — | ✅ |
  | Construcción | C2 | 24/05 – 06/06/2027 | Roles, anulación, reportes, clientes y alerta (Sprints 3–4) | *Initial Operational Capability* (06/06) | ✅ |
  | Transición | T1 | 07/06 – 27/06/2027 | Documentar la arquitectura, probar, capacitar e instalar | *Product Release* (28/06) | 🔄 |

- [ ] Fíjate en que **C1 no tiene hito**: una fase puede tener varias iteraciones, y el hito se evalúa al final de la **última**.
- [ ] Ubica la sección 3, *Organización*: cada rol de OpenUP tiene una **responsabilidad principal en T1** (Carla como Architect hace WI-14; Elena como Tester, el plan y la ejecución de pruebas; Rosa como Stakeholder firma el acta).
- [ ] Lee la sección 4, *Seguimiento*: cada iteración tiene su plan y su evaluación; el trabajo pendiente vive en la lista de elementos de trabajo; los riesgos se revisan en cada plan de iteración.
- [ ] Recorre las fases en la **explicación interactiva** y, en la matriz de fases × disciplinas, marca qué disciplina pesó más en cada iteración del caso.

> [!IMPORTANT]
> **Punto de control A.** Sabes decir en qué fase está el Equipo Puente el 07/06/2027 (**Transición**, iteración T1), qué hito cruzó (*Initial Operational Capability*) y qué pregunta debe responder el próximo (*Product Release*: ¿el producto está listo para entregarse?).

### Bloque B · La evaluación de la iteración C2

Abre la [evaluación de C2](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/06-openup/evaluacion-iteracion-c2.md). La evaluó Bruno con todo el equipo y con Rosa, el mismo 07/06.

- [ ] Compara cada **objetivo** con su **criterio** y su **resultado**:

  | Objetivo de la iteración | Criterio de evaluación | Resultado |
  |---|---|:---:|
  | Terminar las historias pendientes del Product Backlog | 24 puntos con la Definición de Terminado | ✅ 24/24 (Sprint 3: 11; Sprint 4: 13) |
  | Proteger las funciones por rol | HU-10 verificada con los tres roles | ✅ |
  | Alcanzar la capacidad operativa inicial | Rosa registra 10 ventas de prueba sin ayuda | ✅ 10 de 10 (07/06) |

- [ ] Observa que el tercer criterio **no lo verifica el equipo**: lo verifica la usuaria. Así se demuestra *Initial Operational Capability* («el sistema puede usarse con usuarios reales»).
- [ ] Rehaz la cuenta de la velocidad: (13 + 12 + 11 + 13) / 4 = 49 / 4 = **12.25 puntos por Sprint**. Coincide con los 49 puntos del Product Backlog.
- [ ] Lee la sección *Cambios y riesgos*: SC-003 diferida, nuevo riesgo **R-08**, cierre de **R-01** y **R-04**, y la auditoría de la configuración.
- [ ] Lee las **lecciones para la Transición**: la arquitectura nunca se documentó (→ WI-14 es lo primero de T1) y la auditoría encontró errores de la semana 2 (→ revisión cruzada antes de cada línea base). Una evaluación sin lecciones que entren al siguiente plan es solo un informe.

> [!IMPORTANT]
> **Punto de control B.** Puedes explicar la diferencia entre una **Sprint Review** (inspecciona un Increment cada semana) y una **evaluación de iteración** (compara los criterios del plan de iteración con los resultados y decide si se cruzó el hito de la fase).

### Bloque C · El plan de iteración T1: objetivos, criterios y capacidad

Abre el [plan de iteración T1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/06-openup/plan-iteracion-t1.md).

- [ ] Lee los **cuatro objetivos**: documentar la arquitectura (deuda de E1), ejecutar las pruebas de sistema y corregir los defectos críticos, capacitar e instalar, y obtener el acta de aceptación.
- [ ] Lee los **criterios de evaluación**. Son los que se usarán en la evaluación de T1:

  | Criterio | Meta |
  |---|---|
  | Casos de prueba ejecutados | 100 % de los requerimientos *Must* con al menos un caso |
  | Defectos críticos abiertos | 0 |
  | Vendedores capacitados | 3 de 3 |
  | Acta de aceptación | Firmada antes del 28/06 |

- [ ] Comprueba la **capacidad**: 3 semanas × 5 personas × 4 h = **60 h**. Suma las estimaciones de WI-14 a WI-22: 8 + 8 + 10 + 6 + 6 + 3 + 4 + 12 + 1 = **58 h**. La **holgura** es de **2 h**.
- [ ] Lee los **riesgos que vigila la iteración**: R-07 *Carga académica de fin de ciclo* (Alto; holgura de 2 h y el informe se escribe en paralelo desde S14), R-08 *Cambios durante la Transición* (Alto; solo se aprueban correcciones de defectos) y R-06 *Datos personales de clientes* (Medio; casos de prueba de RNF-07).
- [ ] **Para pensar.** Con 2 h de holgura, ¿qué pasa si R-07 se activa y el equipo pierde, por ejemplo, una tarde de trabajo? Pruébalo en el **tablero de seguimiento de T1** de la explicación interactiva.

> [!IMPORTANT]
> **Punto de control C.** Sabes calcular la capacidad de una iteración, compararla con la suma de estimaciones y explicar por qué un plan con holgura de 2 h sobre 60 h (3 %) es **frágil** si un riesgo Alto se activa.

### Bloque D · La lista de elementos de trabajo

Abre la [lista de elementos de trabajo](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/06-openup/lista-elementos-trabajo.csv). Tiene nueve columnas: `id, elemento, tipo, origen, fase, iteracion, responsable, estimacion, estado`.

- [ ] **WI-01 a WI-13** son las 13 historias del Product Backlog, en el orden en que se hicieron (C1 y C2), estimadas en **puntos** y en estado *Terminado*.
- [ ] **WI-14 a WI-22** son el trabajo de la Transición, estimado en **horas** y en estado *Por hacer*. Algunas filas:

  | id | elemento | tipo | origen | responsable | estimacion |
  |---|---|---|---|---|:---:|
  | WI-14 | Documento de arquitectura (Architecture Notebook) | Arquitectura | AM-04 y proceso OpenUP | Carla | 8 h |
  | WI-16 | Ejecución de casos de prueba y registro de defectos | Pruebas | EDT 1.5.2 | Elena y Diego | 10 h |
  | WI-19 | Capacitación de vendedores (15 min c/u) | Despliegue | EDT 1.6.2 | Ana | 3 h |
  | WI-21 | Informe final APA 7 y acta de aceptación | Gestión | EDT 1.6.3 | Bruno y Elena | 12 h |

- [ ] Fíjate en la columna **origen**: cada elemento se traza a algo aprobado (una historia, un entregable de la EDT, una acción de retrospectiva). Ningún trabajo aparece «porque sí».
- [ ] Relaciona la columna **tipo** con las disciplinas: Arquitectura → *Architecture*; Pruebas → *Test*; Desarrollo → *Development*; Despliegue → *Deployment*; Gestión → *Project Management*. Suma las horas de T1 por disciplina: Test 18 h, Deployment 13 h, Project Management 13 h, Architecture 8 h, Development 6 h. ¿Coincide con lo que esperarías en una Transición?
- [ ] **Para pensar.** No hay ningún elemento de *Requirements* ni de *Environment* en T1. ¿Es correcto? ¿Dónde quedó el trabajo de *Environment* (proceso, repositorio, herramientas) en las fases anteriores?

> [!IMPORTANT]
> **Punto de control D.** Sabes explicar por qué el Product Backlog quedó «completo» pero el proyecto no está terminado: la Work Items List contiene trabajo que **no** es una historia de usuario y que también hay que planificar, estimar y seguir.

### Bloque E · SC-003: el control de cambios en la Transición

Abre la [SC-003](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/03-configuracion/solicitudes/SC-003.md), el [registro de cambios](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/03-configuracion/registro-cambios.csv) y el [registro de riesgos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/04-charter/riesgos.csv).

- [ ] Lee la solicitud: Rosa pidió el 03/06 *«imprimir un comprobante simple de la venta, con los productos y el total, para entregárselo al cliente»*, a **4 días** del hito *Initial Operational Capability*.
- [ ] Lee el **análisis de impacto** (Carla y Bruno, 04/06): +1 RF y +1 RNF (impresora térmica de modelo aún no definido), 5 puntos más pruebas con la impresora, y un cronograma en riesgo para el *Product Release* del 28/06.
- [ ] Lee la **decisión del comité** (07/06): *«Diferida por unanimidad. En la fase de Transición el objetivo es estabilizar y entregar, no agregar funcionalidad»*. La línea base **LB-01.2 no cambia** por la SC-003.
- [ ] Compara con las dos solicitudes anteriores, ambas **aprobadas**: SC-001 (31/03, durante el Inicio) y SC-002 (06/05, durante la Elaboración). La diferencia no es la solicitud: es la **fase**.
- [ ] Ubica en `riesgos.csv` el riesgo nuevo:

  | id | riesgo | prob. | imp. | puntaje | nivel | respuesta | acción |
  |---|---|:---:|:---:|:---:|---|---|---|
  | R-08 | Si se aceptan cambios de alcance durante la Transición, no se llega a la entrega del 28/06 | 3 | 4 | 12 | Alto | Evitar | En Transición el comité solo aprueba correcciones de defectos; las mejoras se difieren (SC-003) |

- [ ] Observa que **R-01** y **R-04** pasaron a *Cerrado* con su motivo entre paréntesis: un riesgo se cierra con evidencia, no se borra.
- [ ] Toma la decisión tú mismo en el **simulador del comité** de la explicación interactiva: cambia la fase y mira cómo cambia la recomendación.

> [!IMPORTANT]
> **Punto de control E.** Puedes justificar por qué *diferir* no es *rechazar*: la necesidad de Rosa es legítima y queda registrada para una versión posterior, pero **no entra** en esta fase porque pone en riesgo el hito.

### Bloque F · La auditoría de la configuración

Abre la [auditoría de la configuración](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/06-openup/auditoria-configuracion.md) y las [líneas base](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/03-configuracion/lineas-base.md). La hizo Carla (gestión de la configuración), con revisión de Elena, el 07/06.

- [ ] Lee el encabezado: **alcance** (LB-01.2, diagramas, mapa SWEBOK, Charter, historias y proceso Scrum) y **referencia** (plan de gestión de la configuración, sección 8). Una auditoría sin alcance definido no se puede repetir.
- [ ] Recorre los **ocho hallazgos sobre requerimientos y diagramas** (AC-01 a AC-08). Algunos:

  | ID | Hallazgo | Desde | Corrección |
  |---|---|:---:|---|
  | AC-01 | CU-08 *Gestionar usuarios y roles* no tenía un RF: RF-10 solo decía «restringir las funciones según el rol» | S2 | RF-10 pasa a «Gestionar usuarios y asignarles un rol…» |
  | AC-03 | Todos los roles inician sesión (RF-09), pero CU-01 solo se conectaba al Vendedor | S2 | Se conectan la Supervisora y el Gerente a CU-01 |
  | AC-06 | RF-12 (ventas por cliente, SC-001) no tenía caso de uso | S3 | Se agrega CU-10 *Consultar ventas por cliente* |

- [ ] Recorre los **ocho hallazgos sobre el Charter, las historias y el proceso** (AC-09 a AC-16). El más llamativo es **AC-09**: el Charter aprobado el 14/04 **nunca se registró como línea base**, y la auditoría prevista para la semana 5 no se hizo.
- [ ] Comprueba la columna **Cambia el alcance**: los dieciséis hallazgos dicen **No**. Por eso no hizo falta una solicitud de cambio, sino nuevas versiones de las líneas base:

  | Línea base | Elementos | Fecha |
  |---|---|---|
  | **LB-01.3** Requerimientos | Matriz de requerimientos 1.3 (13 RF, 7 RNF; redacción de RF-10 y RNF-07 y fuente de RNF-06 corregidas) · casos de uso con actores corregidos y CU-10 | 07/06/2027 |
  | **LB-02** Gestión del proyecto | Project Charter v1.1 · enunciado de trabajo (registrada tarde, AC-09) | 14/04/2027 |
  | **LB-02.1** Gestión del proyecto | Project Charter v1.3 | 07/06/2027 |

- [ ] Abre el [Charter v1.3](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/04-charter/project-charter.md) y busca tres correcciones: porcentajes con un decimal que suman 100.0 % (AC-11), el Sprint que va de la Planning del lunes a la Retrospective del lunes siguiente (AC-12) y la nueva firma de Rosa del 07/06/2027 (AC-13).
- [ ] Mira un cambio concreto en Git:

  ```bash
  git diff semana-12 semana-13 -- proyecto/02-requerimientos/matriz-requerimientos.csv
  ```

- [ ] Lee la **lección** del final: *«estos errores existían desde la semana 2 y nadie los vio hasta que se auditó»*.

> [!IMPORTANT]
> **Punto de control F (clave).** Sabes distinguir los dos caminos para cambiar algo que está en línea base: una **solicitud de cambio** cuando cambia el alcance (SC-003) y un **hallazgo de auditoría** cuando solo se corrige la redacción o la trazabilidad de lo ya aprobado (AC-01 → LB-01.3). En ambos casos queda **registro** y **aprobación**.

## 🚀 Ahora tu proyecto

Repite el taller con el proyecto de tu equipo. Tus insumos son el `proceso-openup.md` de la semana 12, el Product Backlog con sus Sprints, el Charter, la EDT y el registro de riesgos. Usa la plantilla de [formatos de OpenUP](../../plantillas/formatos-openup.md).

- [ ] **1. Ubica tu fase.** Con tu `proceso-openup.md`, decide en qué fase e iteración está tu proyecto hoy y qué hito acabas de cruzar (o no).
- [ ] **2. Plan del proyecto.** Crea `proyecto/06-openup/plan-proyecto.md` con la tabla de fases, iteraciones, fechas, objetivos, hitos y estado; relaciona cada hito de tu Charter con una iteración (fecha prevista y real) y asigna una responsabilidad principal a cada rol de OpenUP.
- [ ] **3. Evalúa la iteración que cerró.** En `evaluacion-iteracion-<id>.md`, compara cada objetivo con su criterio y su resultado; registra las métricas (pronóstico vs. terminado por Sprint, velocidad), los cambios y riesgos de la iteración, y al menos dos **lecciones** con su acción.
- [ ] **4. Lista de elementos de trabajo.** Crea `lista-elementos-trabajo.csv` con las columnas del caso guía: tus historias (con su estado real) y el trabajo que **no** es historia (arquitectura, pruebas, manual, capacitación, instalación, informe), cada uno con su **origen** trazable.
- [ ] **5. Plan de la siguiente iteración.** En `plan-iteracion-<id>.md`: objetivos, criterios de evaluación **verificables**, elementos de trabajo con responsable y estimación en horas, **capacidad** calculada y holgura, y los riesgos que vigila.
- [ ] **6. Riesgos.** Actualiza `riesgos.csv`: cierra con motivo los que ya no aplican y agrega los de tu fase (por ejemplo, el equivalente a R-08 si estás en Transición).
- [ ] **7. Audita tu configuración.** Con la sección 8 de tu plan de gestión de la configuración ([plantilla](../../plantillas/plan-gcs.md)), revisa matriz, casos de uso, historias, Charter y líneas base. Registra cada hallazgo en `auditoria-configuracion.md` con ID, desde qué semana existe, corrección y si **cambia el alcance**.
- [ ] **8. Registra las líneas base** que resulten de la auditoría en `lineas-base.md` y, si algún hallazgo cambia el alcance, abre una [solicitud de cambio](../../plantillas/solicitud-cambio.md).
- [ ] **9. Actualiza** `proyecto/README.md` con una fila para los artefactos de la semana 13.

> [!TIP]
> Antes de subir, carga tus elementos de trabajo en el **tablero de seguimiento** de la explicación interactiva (o al menos súmalos a mano): si tu holgura es menor que el 5 % de la capacidad y tienes un riesgo Alto de cronograma, tu plan necesita una decisión **antes** de empezar, no después.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo |
|---|---|
| `proyecto/06-openup/plan-proyecto.md` | Fases, iteraciones, fechas, objetivos, hitos y estado; relación con los hitos del Charter; organización por rol |
| `proyecto/06-openup/evaluacion-iteracion-<id>.md` | Objetivos, criterios y resultados; métricas; cambios y riesgos; lecciones con acción |
| `proyecto/06-openup/plan-iteracion-<id>.md` | Objetivos, criterios verificables, elementos asignados, capacidad, holgura y riesgos |
| `proyecto/06-openup/lista-elementos-trabajo.csv` | Una fila por elemento con las nueve columnas; origen trazable en cada fila |
| `proyecto/06-openup/auditoria-configuracion.md` | Alcance, referencia, hallazgos con «cambia el alcance» y conclusión |
| `proyecto/03-configuracion/lineas-base.md` | Las nuevas versiones de línea base que salen de la auditoría |
| `proyecto/04-charter/riesgos.csv` | Riesgos cerrados con motivo y riesgos nuevos de la fase |

## 🤝 Dinámica de equipo: "Auditores cruzados" (25 min)

**Objetivo:** que el repositorio de tu equipo lo audite alguien que no lo escribió, con el mismo método que usó Carla.

| Rol | Quién | Qué hace |
|---|---|---|
| Auditor líder | Quien tenga la gestión de la configuración en el **otro** equipo | Dirige la revisión y redacta los hallazgos |
| Auditores | 2 integrantes del otro equipo | Comparan documentos entre sí: matriz ↔ casos de uso ↔ historias ↔ Charter ↔ líneas base |
| Equipo auditado | Todo tu equipo | Responde preguntas y muestra dónde está cada cosa en el repositorio, **sin corregir en vivo** |
| Comité | Project Manager y Analyst del equipo auditado | Clasifica cada hallazgo: ¿cambia el alcance? |

1. **(3 min)** El auditor líder lee la sección 8 del plan de gestión de la configuración del equipo auditado y fija el **alcance** (qué archivos y qué línea base).
2. **(12 min)** Los auditores buscan al menos **cinco hallazgos** con estas preguntas: ¿cada RF tiene caso de uso e historia? ¿Cada actor del diagrama está en algún requerimiento? ¿La versión que dice `lineas-base.md` es la que tiene el archivo? ¿El Charter firmado sigue siendo cierto? ¿Cada versión nueva de la matriz tiene una SC o un hallazgo que la explique?
3. **(5 min)** El comité clasifica cada hallazgo: **No cambia el alcance** (se corrige y va a la nueva línea base) o **Sí cambia el alcance** (requiere solicitud de cambio).
4. **(5 min)** El auditor líder entrega la tabla de hallazgos (ID, hallazgo, desde, corrección, cambia el alcance) y el equipo auditado la copia en su `auditoria-configuracion.md`.

> [!TIP]
> Un hallazgo describe un **hecho verificable** («CU-08 no tiene RF»), no una opinión («la matriz está mal hecha»). Si no puedes señalar el archivo y la línea, no es un hallazgo.

## 🆘 ¿Te atascaste?

<details>
<summary><b>Nuestro proyecto no encaja en cuatro fases: todo lo hicimos con Sprints</b></summary>

Es lo normal en el curso: el Equipo Puente también hizo Sprints. Las fases de OpenUP no reemplazan los Sprints; los **agrupan**. Pregúntate en qué momento acordaron el alcance (fin del Inicio), cuándo comprobaron que la arquitectura soportaba lo más riesgoso (fin de la Elaboración) y cuándo un usuario real pudo usar el sistema sin ayuda (fin de la Construcción). Esas fechas son tus hitos.
</details>

<details>
<summary><b>No sabemos cómo calcular la capacidad de la iteración</b></summary>

Multiplica **semanas × personas × horas por persona por semana** que realmente pueden dedicar al proyecto. El caso usa 3 × 5 × 4 = 60 h. Si un integrante tiene menos disponibilidad, súmalo por separado. Luego compara con la suma de las estimaciones: la diferencia es tu **holgura**. Si es negativa, el plan no cabe y hay que decidir qué sale **antes** de empezar.
</details>

<details>
<summary><b>¿Cuál es la diferencia entre el Product Backlog y la lista de elementos de trabajo?</b></summary>

El Product Backlog del caso contiene solo historias de usuario, estimadas en puntos. La Work Items List contiene **todo** el trabajo del proyecto: las historias (WI-01 a WI-13) y lo que no es historia, como documentar, probar, capacitar o instalar (WI-14 a WI-22), estimado en horas. No dupliques la información: el Product Backlog sigue siendo la fuente del orden de las historias y la lista las referencia.
</details>

<details>
<summary><b>Nuestros criterios de evaluación son del tipo «avanzar con las pruebas»</b></summary>

Un criterio debe poder responderse con **sí o no** al cerrar la iteración. Cambia «avanzar con las pruebas» por «100 % de los requerimientos *Must* con al menos un caso ejecutado», y «capacitar a los usuarios» por «3 de 3 vendedores capacitados». Si no puedes contarlo, no puedes evaluarlo.
</details>

<details>
<summary><b>La auditoría encontró algo que sí cambia el alcance: ¿lo corregimos igual?</b></summary>

No dentro de la auditoría. Si corregir el hallazgo agrega, quita o cambia lo que el sistema debe hacer, abre una **solicitud de cambio** y deja que el comité decida, como con SC-001, SC-002 y SC-003. La auditoría solo registra el hallazgo y referencia la SC.
</details>

<details>
<summary><b>La clienta insiste en una funcionalidad nueva a dos semanas de la entrega</b></summary>

Haz lo que hizo el Equipo Puente con la SC-003: registra la solicitud, haz el análisis de impacto (requerimientos, esfuerzo, cronograma, riesgos), llévala al comité y deja la decisión por escrito. En la Transición, la opción más responsable suele ser **diferir**: la necesidad queda registrada para otra versión y el hito no se pone en riesgo.
</details>

## 🏆 Retos por niveles

### 🥉 Básico · ¿A qué disciplina pertenece?

Clasifica estos diez trabajos del Equipo Puente en una de las siete disciplinas de OpenUP y en la fase donde ocurrieron (o deberían ocurrir): (a) entrevista 01 con Rosa; (b) plan de gestión de la configuración; (c) HU-05 *Descontar el stock*; (d) WI-14 Documento de arquitectura; (e) WI-15 Plan y casos de prueba; (f) WI-19 Capacitación de vendedores; (g) registro de riesgos; (h) WI-20 Instalación en el minimarket; (i) evaluación de la iteración C2; (j) `proceso-openup.md`.

<details>
<summary>Pista</summary>

Usa la tabla de disciplinas de la Teoría y la columna `tipo` de la lista de elementos de trabajo. El plan de gestión de la configuración y el proceso adaptado son trabajo de *Environment*; la evaluación de C2 y el registro de riesgos, de *Project Management*. WI-14 pertenece a *Architecture* aunque ocurra en la Transición: ¿qué dice eso del proyecto?
</details>

### 🥈 Intermedio · Replanificar T1 con R-07 activo

Supón que en la semana 14 se activa R-07 y el equipo pierde 10 horas de capacidad (60 → 50 h). Con los elementos WI-14 a WI-22 y los criterios del plan de iteración T1, propón un **plan de iteración revisado**: qué elementos mantienes, cuáles reduces y cuáles mueves, sin romper ningún criterio de evaluación ni el hito *Product Release*. Justifica cada decisión.

<details>
<summary>Pista</summary>

Empieza por lo que sostiene los criterios: WI-15 y WI-16 (pruebas), WI-17 (defectos críticos), WI-19 (capacitación) y WI-21 (acta) no se pueden eliminar. Mira dónde hay margen: ¿el manual (WI-18) podría ser una guía rápida? ¿El informe (WI-21) podría empezar en S14, como dice la acción de R-07? Pruébalo en el tablero de seguimiento de la explicación interactiva.
</details>

### 🥇 Avanzado · Auditar al auditor

Revisa con lupa los cinco archivos nuevos de `proyecto/06-openup/` en la rama `semana-13` y compáralos entre sí y con el Charter, la EDT y las líneas base. Busca al menos **tres** inconsistencias que la auditoría del 07/06 **no** registró (fechas, versiones, números de hitos, conteos, semanas asignadas). Escribe cada una como un hallazgo con el formato del caso (ID, hallazgo, desde, corrección, cambia el alcance).

<details>
<summary>Pista</summary>

Compara: las fechas de la iteración T1 con las semanas en que el plan de iteración asigna cada elemento; la versión del Charter que cita el plan del proyecto con la que registra LB-02.1; la tabla de hitos del plan del proyecto con la sección 6 del Charter; el número de defectos que la evaluación de C2 atribuye a la auditoría con el número de hallazgos de la auditoría; y las semanas de auditoría que fija el plan de gestión de la configuración con la semana en que se hizo.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Cuáles son las cuatro fases de OpenUP y qué hito cierra cada una?</b></summary>

**Inicio** → *Lifecycle Objectives*; **Elaboración** → *Lifecycle Architecture*; **Construcción** → *Initial Operational Capability*; **Transición** → *Product Release*. Cada hito responde una pregunta: ¿acordamos qué construir?, ¿la arquitectura soporta lo más riesgoso?, ¿el producto opera con usuarios reales?, ¿está listo para entregarse?
</details>

<details>
<summary><b>2. ¿Por qué en la Transición pesan más Test y Deployment que Requirements?</b></summary>

Porque el objetivo de la fase es **estabilizar y entregar**: probar el sistema completo, corregir defectos, capacitar e instalar. Los requerimientos ya se acordaron y están en línea base; agregar o cambiar requerimientos en esta fase pone en riesgo el hito *Product Release*. En el caso, T1 tiene 18 h de pruebas, 13 h de despliegue y ninguna de requerimientos.
</details>

<details>
<summary><b>3. ¿Qué diferencia hay entre el plan del proyecto y el plan de iteración?</b></summary>

El **plan del proyecto** cubre todo el ciclo de vida: fases, iteraciones, fechas, hitos y organización. El **plan de iteración** detalla una sola iteración: sus objetivos, los **criterios de evaluación** con los que se juzgará, los elementos de trabajo asignados con su estimación, la capacidad y los riesgos que vigila. El primero dice *a dónde vamos*; el segundo, *qué hacemos en las próximas semanas y cómo sabremos si salió bien*.
</details>

<details>
<summary><b>4. ¿Por qué la SC-003 se difirió si la SC-001 y la SC-002 se aprobaron?</b></summary>

Por la **fase**. SC-001 y SC-002 llegaron en el Inicio y la Elaboración, cuando había tiempo para absorber el cambio. SC-003 llegó al final de la Construcción, con la Transición por delante: 3 semanas para pruebas, capacitación y entrega, y una holgura de 2 h. Aceptarla habría puesto en riesgo el *Product Release* del 28/06. Por eso se creó R-08 con respuesta *Evitar*.
</details>

<details>
<summary><b>5. Los dieciséis hallazgos de la auditoría se corrigieron sin solicitud de cambio. ¿Es correcto?</b></summary>

Sí, porque **ninguno cambia el alcance**: son correcciones de redacción y de trazabilidad de elementos ya aprobados. El comité de control de cambios las aprobó y se registraron nuevas versiones de las líneas base (LB-01.3 y LB-02.1). Si algún hallazgo hubiera agregado o quitado funcionalidad, habría requerido una solicitud de cambio.
</details>

## 🏠 Actividad autónoma (2 h)

**Desarrollo del proyecto del semestre: seguimiento y control con los formatos de OpenUP.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/06-openup/plan-proyecto.md` con las fases, iteraciones, hitos y su estado real.
- [ ] La **evaluación** de la iteración que cerró, con criterios, resultados, métricas y lecciones.
- [ ] El **plan** de la iteración en curso, con capacidad, holgura y criterios verificables.
- [ ] `proyecto/06-openup/lista-elementos-trabajo.csv` con las historias y el trabajo que no es historia.
- [ ] `proyecto/06-openup/auditoria-configuracion.md` con los hallazgos de «Auditores cruzados» y los propios (al menos cinco en total).
- [ ] `lineas-base.md` y `riesgos.csv` actualizados según la auditoría y la fase.
- [ ] Un **pull request** revisado por otro integrante, con la tabla de hallazgos de la auditoría en la descripción.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Nombrar las cuatro fases de OpenUP con su objetivo y su hito.
- [ ] Explicar las siete disciplinas y cómo varía su esfuerzo de una fase a otra.
- [ ] Escribir un plan del proyecto y un plan de iteración con criterios de evaluación verificables.
- [ ] Calcular la capacidad de una iteración y su holgura.
- [ ] Mantener una lista de elementos de trabajo que incluye trabajo que no es historia de usuario.
- [ ] Evaluar una iteración contra su plan y decidir si se cruzó el hito.
- [ ] Hacer una auditoría de la configuración y distinguir un hallazgo de una solicitud de cambio.

**Guarda tu avance:**

```bash
git switch -c semana-13-openup
git add proyecto/06-openup/ proyecto/03-configuracion/ proyecto/04-charter/riesgos.csv proyecto/README.md
git commit -m "Agrega el plan del proyecto, la evaluación y el plan de iteración, la lista de elementos de trabajo y la auditoría"
git push -u origin semana-13-openup   # luego abre el pull request en GitHub
```

Compara con el caso guía: `git diff origin/semana-12 origin/semana-13 -- proyecto/` desde el repositorio del curso.

**La próxima semana:** empezarás la Transición del caso guía con su primer elemento de trabajo, **WI-14**: el documento de arquitectura del sistema.
