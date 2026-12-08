# Semana 16 · Evaluación de la Unidad III y sustentación del proyecto integrador

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 3. Metodología ágil OpenUP | 16 de 16 | 28/06–04/07/2027 | [`semana-15`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-15) | [`semana-16`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-16) | 4 h académicas (2 h teoría + 2 h práctica) + 2 h autónomas |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Un espíritu superior

**Lectura:** Daniel 6:3-4

**Idea central del pasaje:** Daniel se distinguía entre los gobernantes del reino por un espíritu superior, y quienes buscaron una falta en su trabajo no la encontraron, porque era fiel. Su excelencia era visible en lo profesional y en lo personal.

Llegas al final del semestre con un proyecto integrador: un Charter, un proceso Scrum con evidencias, su adaptación a OpenUP, un documento de arquitectura, casos de prueba ejecutados y un informe en formato APA. En la sustentación, otros revisarán tu trabajo buscando sus puntos débiles, como hicieron con Daniel. La excelencia que se espera de ti no es la perfección, sino la fidelidad: artefactos coherentes entre sí, decisiones justificadas, evidencias reales y la honestidad de reconocer lo que falta. Daniel sirvió con excelencia en un reino ajeno, sin dejar de ser quien era. Tú también llevarás a tu vida profesional lo que practicaste aquí. Que tu trabajo hable bien de ti, de tu equipo y de Aquel a quien sirves.

**Para dialogar:** Mirando todo el semestre, ¿de qué parte de tu trabajo te sientes más satisfecho, y qué harías distinto?

**Aplicación práctica:** Antes de sustentar, revisa con tu equipo la coherencia entre el Charter, el backlog, la arquitectura y las pruebas: que el mismo requerimiento se pueda seguir de principio a fin.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Hoy cierras el curso. Al terminar la sesión, tu equipo habrá:

1. Resuelto la **evaluación práctica de un caso** de la Unidad III (ciclo de vida, fases, hitos, roles y productos de trabajo de OpenUP; documento de arquitectura; casos de prueba y trazabilidad).
2. **Sustentado el proyecto integrador** en 15 minutos más 10 de preguntas, con el informe final en formato APA 7 y el repositorio abierto.
3. Demostrado, con un hilo concreto, que cada **necesidad** del negocio llegó hasta un **caso de prueba ejecutado** y hasta un **objetivo medido** del Charter.
4. Registrado las observaciones del jurado para levantarlas en la actividad autónoma.

El producto de la Unidad III es el **proyecto integrador sustentado (Scrum adaptado a OpenUP)** y vale el **30 %** de la nota final; las sesiones de la unidad suman otro **10 %**. Debe **consolidar** el Charter y los artefactos Scrum, **evidenciar** las tareas e iteraciones bajo OpenUP e **incorporar** el documento de arquitectura y los casos de prueba ejecutados, todo entregado como **informe APA 7**.

> [!NOTE]
> Hoy también es el hito ***Product Release*** del caso guía: el Equipo Puente sustentó el 28/06/2027, un día después de que Rosa firmara el [acta de aceptación](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/10-integrador/acta-aceptacion.md). Lo que pase con el sistema **después** de la entrega (soporte, mantenimiento, evolución) queda **fuera del alcance** del proyecto y del curso (Charter §12).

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

En 16 semanas pasaste de **mapear las áreas del SWEBOK** a **entregar un sistema aceptado por su patrocinadora**. Cada semana dejó un artefacto que la siguiente necesitó. La rama [`semana-16`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-16/proyecto) los tiene todos, en su última versión.

| Semanas | Unidad | Idea que debes dominar | Artefacto del caso guía (rama `semana-16`) |
|:---:|---|---|---|
| 1 | I · SWEBOK | 18 áreas de conocimiento de la v4.0; el equipo se organiza por fortalezas | [Acta de equipo](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/00-equipo/acta-equipo.md) · [Mapa SWEBOK](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/01-swebok/mapa-swebok.md) |
| 2 | I | Problema → necesidades → requerimientos con criterio verificable | [Problema N-01…N-05](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/problema.md) · [Matriz v1.4](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/matriz-requerimientos.md) |
| 3 | I | Línea base y control de cambios | [Plan GCS](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/03-configuracion/plan-gcs.md) · [Líneas base](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/03-configuracion/lineas-base.md) · SC-001, SC-002, SC-003 |
| 4–6 | I | Objetivos SMART trazados a necesidades; EDT, riesgos, hitos; marco Scrum previsto | [Project Charter v1.3](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/04-charter/project-charter.md) · [EDT](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/04-charter/edt.md) · [Riesgos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/04-charter/riesgos.csv) |
| 7–9 | II · Scrum | Proceso y Definición de Terminado; historias con INVEST; Product Backlog estimado | [Proceso Scrum](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/05-scrum/proceso-scrum.md) · [Historias HU-01…HU-13](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/05-scrum/historias-usuario.md) · [Product Backlog](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/05-scrum/product-backlog.md) |
| 10–11 | II | Eventos con evidencia, burndown, velocidad y mejora continua | [Sprint 1](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-16/proyecto/05-scrum/sprint-01) · [Sprint 2](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-16/proyecto/05-scrum/sprint-02) · [Reporte de avance U2](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/05-scrum/reporte-avance-u2.md) |
| 12 | III · OpenUP | Cuatro fases, cada una con un hito; Scrum vive **dentro** de las iteraciones | [Proceso OpenUP](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/06-openup/proceso-openup.md) · [Comparación OpenUP–Scrum](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/06-openup/comparativa-openup-scrum.md) |
| 13 | III | Plan del proyecto, plan y evaluación de iteración, lista de elementos de trabajo, auditoría | [Plan del proyecto v1.1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/06-openup/plan-proyecto.md) · [Elementos de trabajo](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/06-openup/lista-elementos-trabajo.csv) · [Auditoría](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/06-openup/auditoria-configuracion.md) |
| 14 | III | Roles y productos de trabajo; decisiones de arquitectura con su porqué | [Documento de arquitectura](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/07-arquitectura/documento-arquitectura.md) (DA-01…DA-06) · [Roles y entregables](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/06-openup/roles-entregables.md) |
| 15 | III | Plan, casos, ejecución y defectos; manuales y capacitación | [Casos CP-01…CP-19](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/08-pruebas/casos-prueba.md) · [Reporte de ejecución](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/08-pruebas/reporte-ejecucion.md) · [Entrega](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-16/proyecto/09-entrega) |
| 16 | III | Evaluación de T1, aceptación, lecciones y sustentación | [Índice del integrador](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/10-integrador/README.md) · [Evaluación de T1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/06-openup/evaluacion-iteracion-t1.md) |

### El hilo que lo une todo: N-03 → RF-07 → HU-07 → CP-08 → DF-02

El guion de sustentación del Equipo Puente dedica dos minutos a una sola frase: *«trazabilidad de punta a punta»*. Así se lee en el caso guía:

| Eslabón | Semana | Qué dice el artefacto real |
|---|:---:|---|
| **N-03** (necesidad) | 2 | «Saber cuánto se vende por día y qué productos se venden más». Evidencia: pedido explícito de la gerente para decidir compras |
| **RF-07** (requerimiento, *Must*) | 2 | «Consultar las ventas de un rango de fechas con su total». Criterio: *las ventas anuladas no suman al total del rango* |
| **HU-07** (historia, 2 pts) | 8–13 | «Como supervisora, quiero consultar las ventas de un rango de fechas con su total, para cerrar caja rápido». Se construyó en la iteración C2 (WI-08) |
| **CP-08** (caso de prueba) | 15 | Tres ventas el 21/06 (una anulada) y dos el 22/06; reporte del 21/06 al 22/06; esperado: total de 4 ventas sin la anulada. **Ejecución 1: falló. Ejecución 2: pasó** |
| **DF-02** (defecto, severidad Alta) | 15 | «El reporte por rango omite las ventas del último día después de las 00:00». Causa: el filtro comparaba la fecha final a las 00:00. Corrección: hasta las 23:59:59. Cerrado el 23/06 por Carla, con regresión de CP-04 y CP-05 |
| **OE-3** (objetivo del Charter) | 16 | Meta: cierre de caja con el reporte del día en **≤ 10 min** (antes, 40 min). Medición del acta: **9 min el 26/06** ✅ |

Fíjate por qué este hilo es el que se sustenta: **DF-02 no apareció en los Sprints** porque allí se probó con ventas de un solo día (lección aprendida 4). Si el caso de prueba no hubiera tenido dos días de datos, la gerente habría recibido reportes incompletos para decidir sus compras: justo lo contrario de N-03. Los datos de prueba con valores límite (fin de día, rangos) son parte de la calidad, no un detalle.

### Scrum dentro de OpenUP: dónde cayó cada Sprint

| Fase OpenUP | Iteración | Fechas (2027) | Qué pasó | Hito | Fecha real |
|---|---|---|---|---|---|
| Inicio | I1 | 15/03 – 25/04 | Problema, matriz, SC-001, Charter firmado y sustentado | *Lifecycle Objectives* | 25/04 ✅ |
| Elaboración | E1 | 26/04 – 09/05 | Proceso Scrum, historias, Product Backlog; arquitectura de LP2 **validada** con HU-04 y HU-05 | *Lifecycle Architecture* | 09/05 ✅ |
| Construcción | C1 | 10/05 – 23/05 | Sprints 1 y 2: 13 + 12 puntos | — | — |
| Construcción | C2 | 24/05 – 06/06 | Sprints 3 y 4: 11 + 13 puntos; auditoría; SC-003 diferida | *Initial Operational Capability* | 06/06 ✅ |
| Transición | T1 | 07/06 – 27/06 | WI-14 a WI-22: arquitectura, pruebas, defectos, manuales, capacitación, instalación, informe | *Product Release* | 28/06 ✅ |

Los 49 puntos del Product Backlog se terminaron en 4 Sprints (velocidad promedio **12.25**). En la Transición ya no hubo Sprints de historias: el trabajo se gestionó como **elementos de trabajo** (WI-14 a WI-22) con un plan y una evaluación de iteración.

### El recorrido completo, en un diagrama

```mermaid
flowchart TB
    subgraph U1["Unidad I · SWEBOK (S1–S6)"]
        A1["S1 · Acta de equipo<br/>mapa SWEBOK"] --> A2["S2 · Problema N-01…N-05<br/>matriz RF y RNF · LB-01"]
        A2 --> A3["S3 · Plan GCS · SC-001<br/>LB-01.1"]
        A3 --> A4["S4–S6 · Project Charter<br/>OE-1…OE-5 · H1–H8 · §16 Scrum"]
    end
    subgraph U2["Unidad II · Scrum (S7–S11)"]
        B1["S7 · Proceso Scrum<br/>Definición de Terminado"] --> B2["S8 · Historias HU-01…HU-13"]
        B2 --> B3["S9 · Product Backlog<br/>49 pts · SC-002"]
        B3 --> B4["S10–S11 · Sprints 1 y 2<br/>velocidad 13 y 12"]
    end
    subgraph U3["Unidad III · OpenUP (S12–S16)"]
        C1["S12 · Proceso OpenUP<br/>I1 · E1 · C1 · C2 · T1"] --> C2["S13 · Plan del proyecto<br/>auditoría AC-01…AC-16 · SC-003"]
        C2 --> C3["S14 · Documento de arquitectura<br/>DA-01…DA-06"]
        C3 --> C4["S15 · CP-01…CP-19<br/>DF-01…DF-03 · manuales"]
        C4 --> C5["S16 · Acta de aceptación<br/>Product Release 28/06"]
    end
    A4 --> B1
    B4 --> C1
    subgraph HILO["Hilo de trazabilidad"]
        N3["N-03<br/>saber cuánto se vende"] --> R7["RF-07<br/>ventas por rango"]
        R7 --> H7["HU-07<br/>cerrar caja rápido"]
        H7 --> P8["CP-08<br/>falló · pasó"]
        P8 --> D2["DF-02<br/>Alta · cerrado 23/06"]
        D2 --> O3["OE-3<br/>cierre en 9 min"]
    end
    A2 -.-> N3
    A2 -.-> R7
    B2 -.-> H7
    C4 -.-> P8
    C4 -.-> D2
    C5 -.-> O3
```

### Las cifras del cierre (para tenerlas en la punta de la lengua)

| Indicador | Valor del caso guía | Dónde está |
|---|---|---|
| Requerimientos | 13 RF y 7 RNF; 12 *Must* | Matriz v1.4 (LB-01.4) |
| Casos de prueba | 19 de 19 pasan; 12 de 12 *Must* | Reporte de ejecución |
| Defectos | DF-01 (Media) y DF-02 (Alta) cerrados; DF-03 (Baja) aceptado y documentado en el manual | `registro-defectos.csv` |
| Cambios | SC-001 y SC-002 aprobadas; SC-003 **diferida** por la fase de Transición | `03-configuracion/solicitudes/` |
| Objetivos del Charter | OE-1 a OE-5 cumplidos (52 s · 0 ventas sin stock · 9 min · 2 de 2 anulaciones · 352 productos) | Acta de aceptación §2.1 |
| Riesgos | R-01 a R-08 cerrados | `riesgos.csv` |
| Esfuerzo | 388 horas-persona reales frente a 390 estimadas; T1: 60 h frente a 58 h | Horas por persona · evaluación de T1 |

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 16:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-16/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-16/index.html`](../../interactivo/semana-16/index.html).
<!-- /gen:enlaces -->

## ✅ Lista de verificación del producto

Revisa tu repositorio **antes** de sustentar. Los grupos siguen el índice de evidencias del caso guía ([`proyecto/10-integrador/README.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/10-integrador/README.md)) y coinciden con los criterios de la rúbrica. Cada casilla dice qué archivo la evidencia.

**Criterio 1 · Charter y artefactos Scrum consolidados**

- [ ] Charter en su **versión final**, con historial de versiones y firma de la patrocinadora · `proyecto/04-charter/project-charter.md`
- [ ] Cada objetivo específico tiene indicador, meta y la necesidad que lo justifica · Charter §3
- [ ] Riesgos con su **estado final** (cerrado, materializado o aceptado) y una frase de evidencia · `proyecto/04-charter/riesgos.csv`
- [ ] Product Backlog completo, con estado de cada historia · `proyecto/05-scrum/product-backlog.md`
- [ ] Sprints con Sprint Backlog, eventos, burndown y métricas · `proyecto/05-scrum/sprint-NN/`
- [ ] Reporte de avance de la Unidad II con sus observaciones levantadas · `proyecto/05-scrum/reporte-avance-u2.md`

**Criterio 2 · Tareas e iteraciones bajo OpenUP**

- [ ] Proceso adaptado: por qué Scrum dentro de OpenUP y qué rol de OpenUP asume cada integrante · `proyecto/06-openup/proceso-openup.md`
- [ ] Plan del proyecto con fases, iteraciones, hitos **previstos y reales** · `proyecto/06-openup/plan-proyecto.md`
- [ ] Al menos un plan de iteración y una **evaluación** por iteración evaluada (criterios, esfuerzo estimado y real, riesgos) · `plan-iteracion-*.md` y `evaluacion-iteracion-*.md`
- [ ] Lista de elementos de trabajo con origen, iteración, responsable, estimación y estado final · `proyecto/06-openup/lista-elementos-trabajo.csv`
- [ ] Auditoría de la configuración y líneas base al día · `auditoria-configuracion.md` y `proyecto/03-configuracion/lineas-base.md`

**Criterio 3 · Documento de arquitectura**

- [ ] Objetivos y restricciones de arquitectura trazados a RNF y riesgos · `proyecto/07-arquitectura/documento-arquitectura.md` §1
- [ ] Decisiones con **alternativas, porqué y consecuencias** (no solo «usamos Angular») · §2
- [ ] Vistas con sus diagramas enlazados y para quién es cada una · §3 y `proyecto/diagramas/`
- [ ] Cada atributo de calidad dice con qué **caso de prueba** se verifica · §4

**Criterio 4 · Casos de prueba ejecutados y trazabilidad**

- [ ] Plan de pruebas con criterios de salida · `proyecto/08-pruebas/plan-pruebas.md`
- [ ] Un caso por requerimiento *Must* como mínimo, con datos y resultado esperado concretos · `casos-prueba.md` y `.csv`
- [ ] Reporte de ejecución con **cada ejecución** (también las que fallaron) y su lectura · `reporte-ejecucion.md`
- [ ] Registro de defectos con severidad, causa, corrección y estado · `registro-defectos.csv`
- [ ] La matriz tiene la columna **Caso de prueba**: puedes recorrer necesidad → requerimiento → historia → caso · `proyecto/02-requerimientos/matriz-requerimientos.md`

**Criterio 5 · Entrega y aceptación**

- [ ] Acta de aceptación con entregables, **medición de cada objetivo** y firma · `proyecto/10-integrador/acta-aceptacion.md`
- [ ] Manual de usuario, manual técnico y registro de capacitación · `proyecto/09-entrega/`
- [ ] Pendientes aceptados por escrito (defectos de baja severidad, cambios diferidos) · acta §3

**Criterio 6 · Informe final APA 7 y sustentación**

- [ ] Informe en Word y PDF hecho con la [plantilla del informe APA 7](../../plantillas/informe/README.md)
- [ ] Guion minuto a minuto con quién, qué muestra y qué evidencia, y preguntas preparadas · `proyecto/10-integrador/guion-sustentacion-final.md`
- [ ] Lecciones aprendidas con «qué haríamos distinto» · `lecciones-aprendidas.md`
- [ ] Distribución de horas por persona · `horas-por-persona.md`
- [ ] Índice de evidencias que enlaza todo lo anterior · `proyecto/10-integrador/README.md`

> [!TIP]
> **Ejemplo de cumplimiento.** El [acta de aceptación del caso guía](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/10-integrador/acta-aceptacion.md) cumple el criterio 5 porque no dice «el sistema funciona»: **mide** cada objetivo con datos del uso real (OE-1: 52 s en promedio sobre 5 ventas; OE-3: 9 min el 26/06) y deja por escrito lo que **no** se entrega (DF-03 aceptado, SC-003 diferida, soporte fuera del alcance). Ve todo lo que cambió esta semana con
> `git diff semana-15 semana-16 -- proyecto`.

### El informe final en formato APA 7

El informe es el **documento base** de la sustentación: el jurado lo tiene abierto mientras expones. Usa la [plantilla del informe APA 7](../../plantillas/informe/README.md); sus capítulos siguen el orden del curso (introducción, marco de trabajo, organización, gestión, requerimientos, análisis y diseño, prototipos, construcción, gestión ágil, adaptación a OpenUP, pruebas, despliegue y entrega, conclusiones), con referencias y apéndices para los manuales, las actas y las evidencias. El informe **resume y enlaza** el repositorio: no copies archivos completos, elige la tabla o el diagrama que sostiene cada afirmación.

**Errores frecuentes** (contrástalos con las normas de las [fuentes del curso](../fuentes.md)):

| Error | Cómo debe ser |
|---|---|
| Encabezado corto (*running head*) en cada página | Los trabajos de estudiantes no lo llevan; solo el número de página arriba a la derecha, desde la portada |
| Título de la tabla o figura **debajo** | Encima: número en **negrita** («Tabla 3») y título en *cursiva* en la línea siguiente; la *Nota.* va debajo |
| Tablas y figuras que aparecen sin mencionarse | Menciónalas en el texto antes de que aparezcan («como muestra la Tabla 3») |
| Un título «Introducción» al inicio del cuerpo | El cuerpo empieza con el título del trabajo; la introducción no lleva rótulo |
| Referencias sin sangría francesa, o citas sin entrada en la lista | Sangría francesa de 1.27 cm; cada cita del texto tiene su referencia y viceversa |
| Interlineado sencillo o márgenes distintos | Doble espacio en todo el documento; márgenes de 2.54 cm |
| Cifras del informe distintas a las del repositorio | Copia los números de la última versión de cada artefacto (19 de 19, 388 h, LB-01.4) y revisa al final con el índice de evidencias |
| «Dueño del producto», «Maestro Scrum» | Los nombres de responsabilidades, eventos y artefactos van en inglés, como en la Guía de Scrum 2020 |
| Capturas de diagramas ilegibles | Exporta el diagrama con buena resolución o redibújalo; si no se lee impreso, no sirve como evidencia |

## 🎤 Guion de exposición

**Formato:** 15 minutos de exposición + 10 minutos de preguntas del jurado. Documento base: el informe APA 7. Este es el [guion real del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/10-integrador/guion-sustentacion-final.md); adáptalo a tu equipo.

| Min | Quién | Qué muestra | Evidencia en pantalla |
|:---:|---|---|---|
| 0:00 – 1:30 | Bruno | Problema, objetivos y resultado en una frase | Charter v1.3 §2–3 · acta de aceptación |
| 1:30 – 3:30 | Ana | Requerimientos y trazabilidad de punta a punta | Matriz v1.4: N-03 → RF-07 → HU-07 → CP-08 |
| 3:30 – 5:00 | Carla | Control de cambios y auditoría | SC-001, SC-002, SC-003 · auditoría · líneas base |
| 5:00 – 7:00 | Bruno | Scrum: Sprints, métricas y mejora continua | Reporte de avance U2 · burndown del Sprint 1 |
| 7:00 – 8:30 | Bruno | OpenUP: fases, hitos e iteraciones | Plan del proyecto · evaluación de T1 |
| 8:30 – 10:00 | Carla | Arquitectura: dos decisiones y su porqué | DA-03 y DA-05 del documento de arquitectura |
| 10:00 – 11:30 | Elena | Pruebas: el defecto que importó | Reporte de ejecución · DF-02 |
| 11:30 – 13:30 | Diego | Demostración: una venta, una anulación y un reporte | Sistema instalado |
| 13:30 – 15:00 | Elena | Lecciones aprendidas y cierre | `lecciones-aprendidas.md` |
| 15:00 – 25:00 | Todos | Preguntas del jurado | Responde quien figura en la tabla de preguntas preparadas |

**Las preguntas que el Equipo Puente preparó** (del mismo guion):

| Pregunta | Quién responde | Idea central |
|---|---|---|
| ¿Por qué combinaron Scrum y OpenUP? | Bruno | Scrum organiza cada Sprint; OpenUP dice cuándo estabilizar la arquitectura y cuándo entregar |
| ¿Cómo saben que el sistema cumple? | Elena | Cada requerimiento *Must* tiene un caso de prueba que pasa |
| ¿Qué cambio de alcance rechazaron y por qué? | Carla | Ninguno se rechazó: la SC-003 se difirió por la fase de Transición |
| ¿Qué harían distinto? | Ana | Revisión cruzada antes de cada línea base (lección 1) |

**Reglas de tiempo:**

1. **Habla cada integrante** y nadie pasa de 2 minutos seguidos (Bruno encadena dos bloques porque es Scrum Master y Project Manager; en tu equipo, repártelo si puedes).
2. **Se muestra el repositorio y el informe**, no diapositivas que los copien. Abre las pestañas en el orden del guion antes de empezar.
3. **La demostración tiene plan B**: si el sistema falla, muestra las capturas del apéndice de evidencias del informe y sigue. Ensáyala con datos de prueba, nunca con datos personales reales.
4. **A los 13 minutos** el jurado avisa; **a los 15** se corta la exposición, aunque falte contenido.
5. **Cada respuesta dura máximo 1 minuto** y cita un archivo o una sección («está en el CP-08 del reporte»). Si no sabes algo, dilo y anótalo como observación.

## ❓ Preguntas de práctica

<details>
<summary><b>1. ¿Por qué combinaron Scrum y OpenUP? ¿No bastaba con Scrum?</b></summary>

Scrum organiza muy bien el trabajo **dentro** de cada Sprint, pero no dice cuándo debe estar estable la arquitectura ni cuándo el producto está listo para entregarse. OpenUP aporta el **ciclo de vida completo**: cuatro fases (Inicio, Elaboración, Construcción, Transición), cada una cerrada por un hito que responde una pregunta de negocio. El Equipo Puente conservó los eventos de Scrum dentro de las iteraciones C1 y C2 y usó OpenUP para ubicarlas (`proceso-openup.md` §1).
</details>

<details>
<summary><b>2. Recorran el hilo de una necesidad hasta su prueba.</b></summary>

**N-03** (saber cuánto se vende) → **RF-07** (ventas por rango, criterio: las anuladas no suman) → **HU-07** (la supervisora cierra caja rápido) → **CP-08** (5 ventas en dos días, una anulada; esperado: 4) → falló en la primera ejecución por **DF-02** (el filtro cortaba el último día a las 00:00), se corrigió el 23/06 y pasó en la segunda → **OE-3** medido en el acta: cierre de caja en 9 min (meta ≤ 10). Toda la cadena está en la matriz v1.4, que desde la LB-01.4 tiene la columna *Caso de prueba*.
</details>

<details>
<summary><b>3. ¿Cómo saben que el sistema cumple?</b></summary>

Por los criterios de salida del plan de pruebas y los criterios de éxito del Charter (§13): **19 de 19** casos pasan, **12 de 12** requerimientos *Must* tienen un caso que pasa, **0** defectos críticos o altos abiertos (DF-02 se cerró), los cinco objetivos específicos alcanzaron su meta medida en la semana 16 y Rosa **firmó el acta** el 27/06.
</details>

<details>
<summary><b>4. ¿Qué hitos de OpenUP alcanzaron y qué pregunta responde cada uno?</b></summary>

*Lifecycle Objectives* (25/04): ¿estamos de acuerdo en qué construir y por qué? *Lifecycle Architecture* (09/05): ¿la arquitectura soporta los requerimientos de mayor riesgo? *Initial Operational Capability* (06/06): ¿el producto puede operar con usuarios reales? (Rosa registró 10 de 10 ventas sin ayuda). *Product Release* (28/06): ¿está listo para entregarse? Los cuatro se alcanzaron (`plan-proyecto.md` §1).
</details>

<details>
<summary><b>5. ¿Por qué la Elaboración duró solo dos semanas?</b></summary>

Porque la arquitectura ya existía: el sistema se construyó en el curso de LP2. En la Elaboración no se diseñó desde cero, se **validó** con las historias de mayor riesgo, HU-04 (venta) y HU-05 (stock). Es una adaptación honesta del proceso y está escrita así en `proceso-openup.md`.
</details>

<details>
<summary><b>6. Si la arquitectura estaba validada, ¿por qué el documento llegó recién en la semana 14?</b></summary>

Porque nunca se había **documentado**: era una deuda reconocida por el propio equipo (acción AM-04 de la retrospectiva del Sprint 2). Por eso WI-14 fue el primer elemento de trabajo de la Transición. La lección 3 lo resume: «la deuda de documentación también es deuda»; lo que harían distinto es registrar las decisiones el mismo día.
</details>

<details>
<summary><b>7. Expliquen DA-03 y DA-05: ¿qué decidieron y por qué?</b></summary>

**DA-03:** la venta y el descuento de stock se registran en **una sola transacción**; la alternativa era descontar el stock en un proceso posterior. Cumple RNF-05 (atomicidad) y se verifica con CP-06 (fallo simulado). **DA-05:** **servidor local** en el minimarket, con respaldo diario a disco externo, en lugar de la nube, por el riesgo R-05: si el servidor estuviera en la nube, una caída de internet impediría vender. R-05 se cerró al probar la venta sin internet en el local (25/06).
</details>

<details>
<summary><b>8. ¿Por qué DF-02 no apareció durante los Sprints?</b></summary>

Porque en los Sprints se probó con ventas de **un solo día**; el error solo aparece cuando el rango incluye ventas del último día después de las 00:00. CP-08 usó datos de dos días y lo encontró. La lección 4 propone incluir **valores límite** (fin de día, rangos) en los criterios de aceptación desde que se escribe la historia.
</details>

<details>
<summary><b>9. ¿Rechazaron algún cambio de alcance?</b></summary>

Ninguno se rechazó. SC-001 (clientes) y SC-002 (alerta de stock mínimo) se aprobaron; **SC-003** (comprobante imprimible) llegó el 03/06, a días del hito *Initial Operational Capability*, y el comité la **difirió** el 07/06: en Transición el objetivo es estabilizar y entregar. Para controlar ese riesgo se creó R-08, que se cerró sin que entrara funcionalidad nueva.
</details>

<details>
<summary><b>10. Bruno es Scrum Master y Project Manager. ¿No es contradictorio?</b></summary>

Son responsabilidades distintas en marcos distintos. Como **Scrum Master** facilita los eventos y ayuda a eliminar impedimentos; no dirige. Como **Project Manager** de OpenUP planifica las iteraciones, hace el seguimiento y evalúa cada iteración (por ejemplo, la evaluación de T1). El Product Owner sigue siendo Ana, otra persona, y es quien ordena el trabajo de producto.
</details>

<details>
<summary><b>11. ¿Cómo midieron los objetivos del Charter?</b></summary>

Con el sistema en uso real, el 26 y 27/06 (acta §2.1): OE-1, venta de 6 productos en 52 s de promedio (meta ≤ 1 min); OE-2, 0 ventas con stock insuficiente en 2 días; OE-3, cierre de caja en 9 min; OE-4, 2 de 2 anulaciones con usuario y motivo; OE-5, 352 productos cargados (meta 350). Medir sobre el uso real, y no solo en las pruebas, es lo que convierte un requerimiento cumplido en un **objetivo** cumplido.
</details>

<details>
<summary><b>12. ¿Qué pasa con el sistema después de hoy?</b></summary>

La operación diaria la asume el minimarket con el manual de usuario. El mantenimiento y la evolución están **fuera del alcance** (Charter §4 y §12): si Rosa los necesita, se formularán como un proyecto nuevo, igual que el comprobante de la SC-003. DF-03 se entrega aceptado y documentado en el manual.
</details>

## 📊 Rúbrica

Producto evaluado: **proyecto integrador sustentado (Scrum adaptado a OpenUP)**, entregado como informe APA 7. Total: **20 puntos**.

| Criterio | Excelente | Bueno | En proceso | Inicial |
|---|---|---|---|---|
| **1. Charter y artefactos Scrum consolidados** | **3:** Charter en versión final con firma; riesgos con estado final; Product Backlog, Sprints y métricas completos y coherentes con el informe | **2:** completos, con una cifra o versión desactualizada | **1:** faltan Sprints o métricas, o el Charter no refleja los cambios aprobados | **0:** artefactos sueltos o ausentes |
| **2. Tareas e iteraciones bajo OpenUP** | **4:** fases, iteraciones e hitos previstos y reales; plan y evaluación de iteración con esfuerzo estimado y real; elementos de trabajo con estado final; roles OpenUP asignados | **3:** completo, sin comparar lo previsto con lo real | **2:** hay fases e hitos, pero sin planes ni evaluaciones de iteración | **0–1:** OpenUP solo nombrado, sin evidencia |
| **3. Documento de arquitectura** | **3:** objetivos y restricciones trazados a RNF y riesgos; decisiones con alternativas, porqué y consecuencias; vistas con diagramas; tácticas verificadas con casos de prueba | **2:** decisiones sin alternativas o vistas sin destinatario | **1:** solo diagramas, sin decisiones | **0:** no existe |
| **4. Casos de prueba ejecutados y trazabilidad** | **4:** todos los *Must* con caso que pasa; ejecuciones y defectos registrados con causa y corrección; trazabilidad completa necesidad → requerimiento → historia → caso | **3:** completo, con un eslabón de trazabilidad roto | **2:** casos diseñados pero ejecución sin evidencia, o sin registro de defectos | **0–1:** sin casos ejecutados |
| **5. Informe APA 7** | **3:** sigue la plantilla; formato APA 7 correcto (portada, tablas, figuras, referencias); cifras iguales a las del repositorio | **2:** hasta tres errores de formato o una cifra distinta | **1:** errores de formato frecuentes o capítulos vacíos | **0:** no se entrega |
| **6. Sustentación** | **3:** 15 min exactos; todos hablan; se muestra el repositorio, el hilo de trazabilidad y la demostración; respuestas breves con evidencia | **2:** se excede hasta 1 min, o las respuestas no citan evidencia | **1:** desordenada, leída o con un integrante ausente del guion | **0:** no sustenta |

## 🆘 ¿Te atascaste?

<details>
<summary><b>Nuestra matriz no tiene la columna de casos de prueba</b></summary>

Agrégala ahora: por cada fila, el ID del caso que verifica su criterio de aceptación. Si un requerimiento *Must* no tiene caso, diséñalo y ejecútalo antes de sustentar; si uno *Could* no lo tiene, dilo en el reporte. Como cambia un elemento de configuración, regístralo como nueva línea base (el caso guía lo hizo en la LB-01.4, sin cambio de alcance).
</details>

<details>
<summary><b>Un caso de prueba falló y no alcanzamos a corregirlo</b></summary>

No lo escondas: regístralo como defecto con severidad, causa y estado. Si es de severidad baja, pide a tu patrocinador que lo **acepte por escrito** y documéntalo en el manual, como DF-03 en el caso guía. Si es crítico o alto, el criterio de salida no se cumple: dilo en la sustentación y muestra el plan para cerrarlo.
</details>

<details>
<summary><b>Nuestro patrocinador no puede firmar el acta a tiempo</b></summary>

Presenta el acta con las mediciones hechas y la firma pendiente, y adjunta la evidencia de que se la enviaste (correo o mensaje con fecha). Anótalo como observación propia. Lo que no puedes hacer es firmar por él.
</details>

<details>
<summary><b>No nos alcanza el tiempo en el ensayo</b></summary>

Ensaya con el **ensayo de sustentación** de la explicación interactiva: tiene el cronómetro de 15 minutos con los bloques del guion y un sorteo de preguntas del jurado que no se repiten. Si un bloque se pasa siempre, recórtale contenido, no velocidad. La demostración es el bloque que más se alarga: ensaya exactamente qué venta, qué anulación y qué reporte mostrarás.
</details>

<details>
<summary><b>El informe y el repositorio dicen cosas distintas</b></summary>

Manda el repositorio: es el que tiene historial. Haz una última pasada con el índice de evidencias en una mano y el informe en la otra, cifra por cifra (versiones, puntos, casos, horas). Corrige el informe y regenera el PDF.
</details>

## 🏠 Actividad autónoma (2 h)

**Preparación de la sustentación y levantamiento de observaciones.**

Entrega en el repositorio de tu equipo:

- [ ] El guion final con la duración ensayada de cada bloque y el plan B de la demostración · `proyecto/10-integrador/guion-sustentacion-final.md`
- [ ] Las observaciones del jurado registradas literalmente, con ID, acción, responsable y estado (al final del guion o en un archivo `observaciones-u3.md` en la misma carpeta).
- [ ] Para cada observación, la decisión escrita: ¿cambia el alcance? Si cambia, una solicitud de cambio en `proyecto/03-configuracion/solicitudes/`.
- [ ] Las correcciones aplicadas en los artefactos y en el informe APA 7 (Word y PDF), con la nueva versión en el encabezado de cada archivo tocado.
- [ ] Un **pull request** revisado por otro integrante que cite las observaciones levantadas en su descripción.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Recorrer un hilo de trazabilidad de una necesidad a su caso de prueba, su defecto y el objetivo que mide.
- [ ] Explicar cómo Scrum organiza los Sprints dentro de las iteraciones de OpenUP y qué pregunta responde cada hito.
- [ ] Justificar una decisión de arquitectura con sus alternativas y consecuencias.
- [ ] Leer un reporte de ejecución de pruebas y decidir si se cumplen los criterios de salida.
- [ ] Entregar un informe en formato APA 7 coherente con el repositorio y sustentarlo en 15 minutos.

**Guarda tu avance:**

```bash
git switch -c semana-16-sustentacion
git add proyecto/   # y el informe APA 7 (Word y PDF) donde tu equipo lo guarde
git commit -m "Consolida el proyecto integrador y levanta las observaciones de la sustentación final"
git push -u origin semana-16-sustentacion   # luego abre el pull request en GitHub
```

Compara con el caso guía: `git diff origin/semana-15 origin/semana-16 -- proyecto/` desde el repositorio del curso.

**La próxima semana:** no hay semana 17: el curso termina hoy. Lo que queda es levantar las observaciones del jurado y dejar el repositorio y el informe en su versión final. Mira la rama [`semana-01`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-01/proyecto) y compárala con la [`semana-16`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-16/proyecto): esa distancia es lo que aprendiste a hacer.
