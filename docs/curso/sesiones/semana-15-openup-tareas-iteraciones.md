# Semana 15 · OpenUP: tareas e iteraciones

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 3. Metodología ágil OpenUP | 15 de 16 | 21/06–27/06/2027 | [`semana-14`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-14) | [`semana-15`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-15) | 4 h académicas (2 h teoría + 2 h práctica) + 2 h autónomas |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Prueba a tus siervos diez días

**Lectura:** Daniel 1:8-16

**Idea central del pasaje:** Daniel pide al jefe de los eunucos una prueba de diez días con legumbres y agua, y propone comparar el resultado con el de los demás jóvenes. Al terminar el plazo, la evidencia habla por sí sola.

Daniel no pidió que le creyeran: propuso una prueba con un plazo definido, una condición clara y un criterio de comparación observable. Eso es, casi palabra por palabra, un caso de prueba: precondiciones, pasos, resultado esperado y resultado obtenido. Ejecutar casos de prueba es la forma en que un equipo deja de decir «creo que funciona» y empieza a decir «lo verificamos y esta es la evidencia». También es un acto de humildad: aceptar de antemano que el resultado puede contradecirte. Si una prueba falla, no es una derrota; es información valiosa que llegó a tiempo. La integridad de Daniel no estuvo solo en su decisión, sino en someterla a una prueba honesta y aceptar lo que mostrara. Esa misma honestidad es la que hace confiable a un informe de pruebas.

**Para dialogar:** ¿Qué afirmación sobre tu proyecto has dado por cierta sin someterla a una prueba?

**Aplicación práctica:** Para cada caso de prueba de tu equipo, escribe el resultado esperado **antes** de ejecutarlo, y registra el obtenido tal como salió.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Al terminar la sesión, tu equipo habrá **ejecutado sus casos de prueba** y dejado el producto listo para entregarse. Concretamente, dejarás en tu repositorio:

1. En `proyecto/08-pruebas/`: el **plan de pruebas** (alcance, niveles, ambiente, criterios y severidades), los **casos de prueba** en CSV y en Markdown, el **registro de defectos** y el **reporte de ejecución** con el cumplimiento de los criterios de salida.
2. En `proyecto/09-entrega/`: el **manual de usuario**, el **manual técnico** y el **registro de instalación y capacitación**.
3. La **matriz de requerimientos** con una nueva columna, *Caso de prueba*, registrada como nueva línea base.
4. La **lista de elementos de trabajo** con el estado real de cada elemento de la iteración.

> [!NOTE]
> La semana 13 planificaste la iteración de Transición y la semana 14 documentaste la arquitectura. Hoy **ejecutas** esa iteración: es la semana en la que se nota si el plan era realista. OpenUP la mira en tres capas: el **proyecto** (fases e hitos), la **iteración** (semanas) y los **micro-incrementos** (horas a días de trabajo de una o pocas personas).

## 🔥 Reto de arranque

Lee este caso (hipotético) y discútelo en grupos de tres durante **8 minutos**:

> Un equipo entrega su sistema de citas a una clínica el viernes. El lunes anterior, el Tester dice: «Probé todo y funciona». La gerente pregunta:
>
> - «¿Qué es *todo*?». El Tester no tiene una lista: probó lo que recordaba.
> - «¿Funciona en la tableta de recepción?». Nadie la usó para probar.
> - «El reporte de citas del mes, ¿cuenta las canceladas?». El Tester probó el reporte con citas de un solo día.
> - «¿Quién enseña a las recepcionistas?». «Les dejamos el sistema instalado; es intuitivo».

1. ¿Qué **documento** habría respondido la primera pregunta? ¿Y cuál habría dicho cuándo se puede considerar que «ya se probó suficiente»?
2. ¿Por qué un reporte probado con datos de **un solo día** puede pasar todas las pruebas y fallar el primer mes?
3. ¿«Instalado» es lo mismo que «entregado»? ¿Qué falta?

> [!TIP]
> Guarda tus respuestas. El Equipo Puente encontró en su ejecución **exactamente** el defecto de la tercera viñeta: un reporte por rango que, probado con ventas de un solo día, nunca había fallado.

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

**Una iteración de OpenUP tiene su propio ciclo de vida: se planifica, se gestiona y se evalúa.** En la biblioteca de OpenUP, el *Project Manager* realiza tres tareas en cada iteración (ver [fuentes verificadas](../fuentes.md)):

| Tarea (OpenUP) | En el curso | Qué produce o actualiza | En el caso guía (T1) |
|---|---|---|---|
| *Plan Iteration* | Planificar la iteración | *Iteration Plan*: objetivos, criterios de evaluación, elementos de trabajo asignados | `plan-iteracion-t1.md` (07/06): 4 objetivos, 4 criterios, 58 h de 60 h |
| *Manage Iteration* | Gestionar la iteración | Estado de la *Work Items List*, riesgos, comunicación con los interesados | `lista-elementos-trabajo.csv` actualizada cada semana |
| *Assess Results* | Evaluar los resultados | Evaluación de la iteración contra sus criterios | Se hará al cierre de T1, con el hito *Product Release* |

**Dentro de la iteración, el trabajo avanza en micro-incrementos.** Un **micro-incremento** es el resultado de unas horas a unos pocos días de trabajo de una persona o de unas pocas que colaboran: un caso de prueba diseñado, un defecto corregido, un manual revisado. Se sigue con los **elementos de trabajo** (*work items*) y debe terminar en algo verificable: código probado en un *build* o un artefacto validado. Es la escala en la que el equipo se da cuenta, a tiempo, de que algo no cabe.

```mermaid
flowchart LR
    P["Plan Iteration<br/>plan de iteración T1<br/>07/06"] --> M["Manage Iteration<br/>lista de elementos de trabajo"]
    M --> MI(["Micro-incrementos<br/>horas a días<br/>WI-14 … WI-22"])
    MI -->|"estado y riesgos"| M
    M --> A["Assess Results<br/>criterios vs. resultados"]
    A -->|"lecciones"| P2["Siguiente plan<br/>o hito de fase"]
```

**La disciplina de pruebas tiene tres tareas.** Las realiza el rol **Tester** (en el caso, Elena) con ayuda del *Analyst* y de los *Developers*:

| Tarea (OpenUP) | En el curso | Pregunta que responde | Producto de trabajo | En el caso guía |
|---|---|---|---|---|
| *Create Test Cases* | Crear los casos de prueba | ¿Qué condiciones demuestran que un requerimiento se cumple? | *Test Case* | 19 casos (CP-01 a CP-19) trazados a la matriz v1.4 |
| *Implement Tests* | Implementar las pruebas | ¿Con qué pasos, datos y ambiente se ejecuta cada caso? | *Test Script* | Precondición, pasos y datos de cada fila de `casos-prueba.csv`; ambiente con 40 productos y 3 usuarios |
| *Run Tests* | Ejecutar las pruebas | ¿Qué pasó realmente? | *Test Log* | Columnas *Ejecución 1* y *Ejecución 2* + `registro-defectos.csv` |

OpenUP recomienda ejecutar las pruebas **con la mayor frecuencia posible**, idealmente con cada *build* que llega al ambiente de pruebas. Por eso, cuando una corrección toca un módulo, se repiten también los casos que ya pasaban en ese módulo: es la **prueba de regresión**.

**Las pruebas se organizan por niveles.** El vocabulario general de las pruebas está normalizado en la ISO/IEC/IEEE 29119-1:2022 (*Software testing — Part 1: General concepts*, ver [fuentes](../fuentes.md)). Cada nivel prueba un objeto distinto, con un responsable distinto:

| Nivel | Qué prueba | Quién, en el caso | Casos del Equipo Puente |
|---|---|---|---|
| **Unidad** (componente) | Una clase o método aislado | Developers, durante los Sprints (parte de la Definición de Terminado) | En el código; fuera del plan |
| **Integración** | Que las partes funcionen juntas | Elena y Carla | CP-06: venta + stock + base de datos son atómicos |
| **Sistema** | El sistema completo contra cada requerimiento | Elena y Diego | 16 casos, por ejemplo CP-05 y CP-08 |
| **Aceptación** | Que el usuario real pueda hacer su trabajo | Rosa y un vendedor | CP-15 (venta con y sin cliente) y CP-19 (usabilidad) |

```mermaid
flowchart TB
    U["Unidad<br/>Developers · en cada Sprint"] --> I["Integración<br/>CP-06"]
    I --> S["Sistema<br/>CP-01 a CP-18 (excepto CP-06 y CP-15)"]
    S --> AC["Aceptación<br/>CP-15 y CP-19 · con Rosa y un vendedor"]
    AC --> PR(["Product Release"])
```

**Un plan de pruebas define cuándo empezar, cuándo detenerse y cuándo terminar.** Sin criterios, «terminamos de probar» significa «se acabó el tiempo». El plan del caso fija tres:

| Criterio | Pregunta | Regla del Equipo Puente |
|---|---|---|
| **Entrada** | ¿Tiene sentido empezar a probar? | Product Backlog terminado (hito *Initial Operational Capability*) y ambiente listo |
| **Suspensión** | ¿Cuándo dejamos de probar porque no vale la pena seguir? | Un defecto crítico que impida registrar ventas |
| **Salida** | ¿Cuándo podemos decir que terminamos? | 100 % de los requerimientos *Must* con al menos un caso que pasa y 0 defectos críticos o altos abiertos |

> [!NOTE]
> Fíjate en que el criterio de salida no dice «todos los casos pasan»: dice qué cobertura y qué defectos son **aceptables**. Un defecto *Bajo* puede quedar abierto si la patrocinadora lo acepta por escrito. Eso fue lo que pasó con DF-03.

**La severidad mide el impacto del defecto, no la urgencia de corregirlo.** La escala la define cada proyecto en su plan; no hay una única escala oficial. La del caso tiene cuatro niveles y cada uno se ancla en algo verificable:

| Severidad | Significado en el plan del caso | Defecto real |
|---|---|---|
| Crítica | Impide vender o corrompe datos | — (ninguno) |
| Alta | Un requerimiento *Must* no se cumple | DF-02: el reporte por rango omite las ventas del último día (RF-07, *Must*) |
| Media | Un requerimiento se cumple con dificultad o falla en un dispositivo | DF-01: la tabla del reporte obliga a desplazarse en la tableta (RNF-06) |
| Baja | Detalle visual o de comodidad | DF-03: la lista de alertas no se actualiza hasta recargar |

La **prioridad**, en cambio, la decide quien gestiona: cuándo se corrige. Un defecto de severidad baja puede tener prioridad alta (un error en el nombre del minimarket en la pantalla de ingreso) y viceversa.

**El despliegue convierte un sistema probado en un sistema que la organización usa.** En OpenUP, este trabajo pertenece a la categoría *Deployment*. En el curso se concreta en tres productos:

| Producto | Para quién | Qué contiene | En el caso guía |
|---|---|---|---|
| **Manual de usuario** | Vendedores, supervisora y gerente | Tareas por rol, paso a paso, y preguntas frecuentes; los defectos aceptados se documentan | `manual-usuario.md` (WI-18), con la nota de DF-03 |
| **Manual técnico** | Quien instale y opere el sistema | Requisitos, instalación, respaldo y restauración, ambientes | `manual-tecnico.md` (WI-20) |
| **Registro de instalación y capacitación** | La patrocinadora y el equipo | Qué se verificó al instalar y qué tarea práctica hizo cada persona capacitada | `capacitacion.md` (WI-19 y WI-20) |

**Todo esto cierra la trazabilidad de punta a punta.** Con la columna *Caso de prueba*, la matriz conecta cada **necesidad** con su **requerimiento**, su **historia** y el **caso** que demuestra que se cumple. Si un requerimiento no tiene caso, no se puede afirmar que el sistema lo cumple; si un caso no tiene requerimiento, se está probando algo que nadie pidió.

Fuentes y terminología: [fuentes verificadas del curso](../fuentes.md).

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 15:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-15/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-15/index.html`](../../interactivo/semana-15/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

El Equipo Puente ejecutó la semana 15 de su iteración T1 en la rama `semana-15`. Primero mira qué cambió:

```bash
git switch semana-15
git diff --stat semana-14 semana-15 -- proyecto
git log --oneline semana-14..semana-15
```

Verás tres commits, del más antiguo al más reciente: *Planifica las pruebas y traza cada requerimiento a sus casos (LB-01.4)*, *Ejecuta las pruebas: 17 de 19 pasan y se registran tres defectos* y *Prepara la entrega: manuales, instalación y capacitación*. Cambian 13 archivos; 8 son nuevos, en las carpetas `08-pruebas/` y `09-entrega/`.

### Bloque A · La iteración en marcha: elementos de trabajo y capacidad

Abre el [plan de iteración T1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/06-openup/plan-iteracion-t1.md) y la [lista de elementos de trabajo](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/06-openup/lista-elementos-trabajo.csv).

- [ ] Compara el estado de los elementos de T1 entre las ramas `semana-14` y `semana-15`:

  ```bash
  git diff semana-14 semana-15 -- proyecto/06-openup/lista-elementos-trabajo.csv
  ```

  | Elemento | Responsable | Estimación | Semana 14 | Semana 15 |
  |---|---|:---:|:---:|:---:|
  | WI-15 Plan de pruebas y casos de prueba | Elena | 8 h | En curso | Terminado |
  | WI-16 Ejecución de casos de prueba y registro de defectos | Elena y Diego | 10 h | Por hacer | Terminado |
  | WI-17 Corrección de defectos encontrados | Carla y Diego | 6 h | Por hacer | Terminado |
  | WI-18 Manual de usuario | Elena | 6 h | Por hacer | Terminado |
  | WI-19 Capacitación de vendedores (15 min c/u) | Ana | 3 h | Por hacer | Terminado |
  | WI-20 Instalación en el minimarket | Carla | 4 h | Por hacer | Terminado |
  | WI-21 Informe final APA 7 y acta de aceptación | Bruno y Elena | 12 h | Por hacer | En curso |
  | WI-22 Distribución de horas por persona (OB-07) | Bruno | 1 h | Por hacer | Por hacer |

- [ ] Fíjate en la columna `tipo`: **Pruebas**, **Desarrollo**, **Despliegue** y **Gestión**. Cada elemento pertenece a una disciplina de OpenUP, y cada uno es un **micro-incremento** (de 1 h a 12 h) con un responsable.
- [ ] Suma las horas por semana del plan de iteración. La capacidad total es 3 × 5 × 4 = **60 h**, es decir, **20 h por semana**:

  | Semana del plan | Elementos | Horas |
  |---|---|:---:|
  | S14 (14–20/06) | WI-14, WI-15 | 16 |
  | S15 (21–27/06) | WI-16, WI-17, WI-18, WI-19, WI-20 | **29** |
  | S16 (28/06) | WI-21, WI-22 | 13 |

  El total (58 h) cabe en la capacidad de la iteración, pero la semana S15 tiene 9 h más de lo que el equipo puede dar en una semana. El plan solo controla el **total**. Por eso *Manage Iteration* existe: el Project Manager mira el avance semana a semana y no solo al final.

- [ ] Ubica también las **dependencias**: no se ejecuta sin casos (WI-15 → WI-16), no se corrige sin ejecutar (WI-16 → WI-17), no se capacita sin instalar (WI-20 → WI-19) y el informe y el acta (WI-21) van al final.
- [ ] Prueba a repartir los elementos en el **planificador de iteraciones** de la explicación interactiva: ¿existe un reparto que respete las 20 h por semana y todas las dependencias?

> [!IMPORTANT]
> **Punto de control A.** Sabes explicar la diferencia entre las tres capas de OpenUP con un ejemplo del caso: el **proyecto** (fase de Transición, hito *Product Release*), la **iteración** (T1, 3 semanas, 60 h) y un **micro-incremento** (WI-17, 6 h de Carla y Diego para corregir defectos). Y sabes detectar una semana sobrecargada aunque el total de la iteración quepa.

### Bloque B · El plan de pruebas: alcance, niveles, criterios y severidad

Abre el [plan de pruebas](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/08-pruebas/plan-pruebas.md). Lo firma Elena con su rol de OpenUP: **Tester**.

- [ ] Lee el **alcance**. Lo excluido también se escribe:

  | Incluido | Excluido |
  |---|---|
  | Los 13 RF y 7 RNF de la línea base LB-01.4 | Funciones diferidas (SC-003: comprobante imprimible) |
  | Pruebas de sistema, integración y aceptación | Pruebas unitarias: las hizo cada Developer al construir (Definición de Terminado) |
  | PC de caja y tableta de la supervisora | Pruebas de carga más allá de 5 usuarios simultáneos |

- [ ] Ubica la tabla de **niveles y enfoque**: quién prueba cada nivel y qué casos le tocan. Observa que en **aceptación** prueban Rosa y un vendedor, no el equipo.
- [ ] Lee el **ambiente**: un mini PC con la misma configuración del servidor del minimarket (decisión DA-05 del documento de arquitectura), 40 productos y 3 usuarios, uno por rol. **No se usan datos reales de clientes**: es la respuesta al riesgo R-06 y a RNF-07.
- [ ] Lee los **criterios** de entrada, suspensión y salida y la tabla de **severidad**. Compáralos con los criterios de evaluación del plan de iteración T1: «100 % de los requerimientos *Must* con al menos un caso» y «0 defectos críticos abiertos». El plan de pruebas los **concreta**.
- [ ] Revisa el **cronograma**: diseño del 14 al 18/06, primera ejecución el 21/06, corrección el 22 y 23/06, re-ejecución y regresión el 24/06.

> [!IMPORTANT]
> **Punto de control B.** Puedes decir, sin mirar el plan, qué haría el Equipo Puente si el 21/06 descubre que **ninguna venta se puede registrar** (suspender las pruebas: es un defecto crítico) y qué dos condiciones deben cumplirse para terminar.

### Bloque C · Los casos de prueba y la matriz v1.4

Abre los [casos de prueba](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/08-pruebas/casos-prueba.md) y su [CSV](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/08-pruebas/casos-prueba.csv). Esta es la tarea *Create Test Cases* (más *Implement Tests*: precondición, pasos y datos).

- [ ] Lee el caso completo **CP-05** y comprueba que nace del **criterio de aceptación** de RF-05:

  | Elemento | Contenido |
  |---|---|
  | Requerimiento | RF-05 · criterio: *«Con stock 2 y una venta de 3 unidades, la venta se rechaza y el stock sigue en 2»* |
  | Historia | HU-05 |
  | Precondición | Yogur 1 L con stock 2 |
  | Pasos | 1) Vender 3 unidades |
  | Datos de entrada | 3 unidades |
  | Resultado esperado | Venta rechazada y stock sigue en 2 |

- [ ] Ahora mira cómo se prueba un **no funcional**. RNF-03 pide 2 s o menos en el percentil 95 con 5 cajas; el caso **CP-04** lo mide con 5 usuarios que registran 10 ventas cada uno (50 confirmaciones):

  ```csv
  CP-04,Total de la venta y tiempo de respuesta,RF-04; RNF-03,HU-04,Sistema,5 usuarios en 5 navegadores,1) Cada uno registra 10 ventas de 2 productos 2) Medir el tiempo de confirmación,2 × Leche entera 1 L + 1 × Pan de molde,Total S/ 17.10 y 95 % de confirmaciones en 2 s o menos,Pasó (48 de 50 en ≤ 2 s: 96 %),—
  ```

- [ ] Observa el truco de **CP-10**: para probar que la sesión expira a los 30 minutos, se configuró la expiración en **1 minuto solo para la prueba**. Un buen caso es repetible y también **económico** de ejecutar.
- [ ] Abre la [matriz de requerimientos v1.4](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/02-requerimientos/matriz-requerimientos.md). Tiene una columna nueva, **Caso de prueba**:

  | ID | Requerimiento (resumen) | Prioridad | HU | Caso de prueba |
  |---|---|:---:|:---:|:---:|
  | RF-07 | Consultar las ventas de un rango de fechas con su total | Must | HU-07 | CP-08 |
  | RNF-03 | Registrar una venta en 2 s o menos (p95) con 5 cajas | Must | HU-04 | CP-04 |
  | RNF-06 | Chrome y Edge desde 1366 px y tabletas de 10 pulgadas | Could | — | CP-12 |

- [ ] Lee la nota de la línea base **LB-01.4**: agrega la columna y corrige el criterio de **RF-11**, que todavía mencionaba el comprobante diferido por la SC-003 (ahora dice *«con cliente, la venta registrada muestra su nombre y documento»*). Al diseñar el caso CP-15, Elena no podía probar un comprobante que no existe: **diseñar casos encuentra defectos en los requerimientos** antes de ejecutar nada. Verifica el registro en [`lineas-base.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/03-configuracion/lineas-base.md).
- [ ] Cuenta los requerimientos *Must*: **12** (RF-01, 02, 03, 04, 05, 07, 09, 10 y RNF-01, 03, 05, 07). Cada uno tiene al menos un caso.

> [!IMPORTANT]
> **Punto de control C.** Puedes recorrer la trazabilidad completa de una fila: **N-03** (decidir compras con datos) → **RF-07** → **HU-07** → **CP-08**. Y sabes por qué un cambio en la matriz por diseñar casos (RF-11) va a una nueva línea base y no a una solicitud de cambio: no cambia el alcance.

### Bloque D · La ejecución: defectos, re-ejecución y criterios de salida

Abre el [registro de defectos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/08-pruebas/registro-defectos.csv) y el [reporte de ejecución](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/08-pruebas/reporte-ejecucion.md). Esta es la tarea *Run Tests*.

- [ ] Lee el resumen de las dos ejecuciones:

  | Indicador | Ejecución 1 (21/06) | Ejecución 2 (24/06) |
  |---|:---:|:---:|
  | Casos ejecutados | 19 | 2 (los fallidos) + regresión de la venta (CP-04, CP-05) |
  | Pasaron | 17 | 19 de 19 |
  | Fallaron | 2 (CP-08, CP-12) | 0 |
  | Defectos nuevos | 3 (DF-01, DF-02, DF-03) | 0 |

  Ojo con la lectura: en la ejecución 2 se ejecutaron **4** casos; el «19 de 19» es el resultado **acumulado** (15 casos que pasaron el 21/06 y no se tocaron + los 4 re-ejecutados).

- [ ] Lee cada defecto con sus diez columnas. El más importante:

  ```csv
  DF-02,2027-06-21,CP-08,El reporte por rango omite las ventas del último día después de las 00:00,Alta,Carla,El filtro comparaba la fecha final a las 00:00 en lugar de incluir todo el día,La fecha final se toma hasta las 23:59:59,2027-06-23,Cerrado
  ```

  Un defecto bien registrado dice **qué** se observó (no «el reporte falla»), en **qué caso**, con qué **severidad**, quién lo corrige, la **causa** y la **corrección**.

- [ ] Observa que **DF-03** no viene de un caso: la columna `caso` dice *Exploratoria*. Elena lo vio mientras ejecutaba otros casos. Se registró igual, con severidad Baja, y Rosa lo **aceptó** el 24/06: se documenta en el manual de usuario en lugar de corregirse.
- [ ] Lee la lectura de resultados: DF-02 no lo detectaron las pruebas de los Sprints **porque se probó con ventas de un solo día** (tu reto de arranque), y la regresión de CP-04 y CP-05 se repitió porque la corrección de DF-02 tocó el módulo de ventas.
- [ ] Verifica el **cumplimiento de los criterios de salida**:

  | Criterio | Resultado | ¿Cumple? |
  |---|---|:---:|
  | 100 % de los requerimientos *Must* con un caso que pasa | 12 de 12 (8 RF y 4 RNF) | ✅ |
  | 0 defectos críticos o altos abiertos | DF-02 (Alta) cerrado el 23/06 | ✅ |
  | Defectos abiertos | DF-03 (Baja), aceptado por Rosa el 24/06 | ✅ |

- [ ] Ejecuta tú mismo los 19 casos en el **ejecutor de casos de prueba** de la explicación interactiva: decide si cada caso pasó o falló a partir de lo observado, registra los defectos y compara con DF-01, DF-02 y DF-03.

> [!IMPORTANT]
> **Punto de control D (clave).** Sabes explicar por qué el 21/06 el sistema **no** cumplía los criterios de salida (DF-02, de severidad Alta, estaba abierto y RF-07 no tenía un caso que pasara) y por qué el 24/06 **sí** los cumple aunque DF-03 siga abierto.

### Bloque E · El despliegue: manuales, instalación y capacitación

Abre los tres archivos de [`09-entrega/`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-15/proyecto/09-entrega).

- [ ] En el [manual de usuario](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/09-entrega/manual-usuario.md), fíjate en que está organizado **por rol y por tarea** (vendedor: registrar una venta; supervisora: anular; gerente: reportes), no por pantallas. Cada paso empieza con un verbo y nombra el botón en **negrita**.
- [ ] Ubica la nota **«Conocido (DF-03)»**: un defecto aceptado no se esconde, se explica al usuario con la forma de evitarlo (recargar con F5).
- [ ] Lee las preguntas frecuentes. La primera (*«Se fue el internet, ¿puedo vender?»*) responde al riesgo **R-05**, y la instalación lo verificó.
- [ ] En el [manual técnico](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/09-entrega/manual-tecnico.md), revisa la instalación en seis pasos: las contraseñas de producción son **nuevas** y el archivo de variables de entorno **no se sube al repositorio**. Revisa también el respaldo diario y la prueba de restauración.
- [ ] En el [registro de capacitación e instalación](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/09-entrega/capacitacion.md), observa que cada persona capacitada hizo una **tarea práctica** medida en tiempo y sin ayuda:

  | Participante | Rol | Tarea práctica | Tiempo | ¿Sin ayuda? |
  |---|---|---|---|:---:|
  | Vendedor 1 | VENDEDOR | Registrar una venta de 3 productos | 1 min 40 s | ✅ |
  | Vendedor 2 | VENDEDOR | Registrar una venta con cliente | 2 min 05 s | ✅ |
  | Supervisora | SUPERVISOR | Anular una venta con motivo y ver el reporte del día | 2 min 30 s | ✅ |

- [ ] Lee las dos notas finales: los vendedores se registran **sin nombre** (protección de datos de personas) y el tiempo de 2 min 05 s **no** incumple RNF-04, porque ese requerimiento se mide sin cliente (CP-19).
- [ ] Compara el registro con el criterio del plan de iteración T1 *«Vendedores capacitados: 3 de 3»*. ¿Cuántos vendedores aparecen? Anótalo como pregunta para la evaluación de T1.

> [!IMPORTANT]
> **Punto de control E.** Puedes explicar por qué la instalación (WI-20) va **antes** de la capacitación (WI-19), qué verifica una instalación antes de darla por buena (contenedores, acceso desde cada dispositivo, restauración del respaldo y venta sin internet) y qué diferencia hay entre el manual de usuario y el manual técnico.

## 🚀 Ahora tu proyecto

Repite el taller con el proyecto de tu equipo. Tus insumos son la matriz de requerimientos vigente, las historias de usuario, el plan de iteración de la semana 13 y el documento de arquitectura de la semana 14. Usa las plantillas de [caso de prueba](../../plantillas/caso-prueba.md), [reporte de ejecución](../../plantillas/reporte-ejecucion.md) y [manual de usuario](../../plantillas/manual-usuario.md).

- [ ] **1. Plan de pruebas.** Crea `proyecto/08-pruebas/plan-pruebas.md` con objetivo, alcance (incluido y excluido), niveles con responsables, ambiente (sin datos reales de personas), criterios de entrada, suspensión y salida, escala de severidad y cronograma.
- [ ] **2. Casos de prueba.** Crea `casos-prueba.csv` con **al menos un caso por requerimiento** (todos los *Must* obligatoriamente). Cada caso nace del criterio de aceptación: precondición, pasos, datos y resultado esperado **observable**.
- [ ] **3. Matriz con casos.** Agrega la columna `caso_prueba` a tu matriz (CSV y Markdown). Si al diseñar los casos encuentras un criterio que no se puede probar, corrígelo y registra la nueva versión de la línea base.
- [ ] **4. Ejecuta.** Ejecuta todos los casos en un ambiente de pruebas y anota el resultado real en la columna `ejecucion_1`. **Un integrante que no diseñó el caso lo ejecuta** (ver la dinámica).
- [ ] **5. Registra los defectos** en `registro-defectos.csv` con las diez columnas del caso guía y una severidad de tu escala. Incluye los hallazgos exploratorios.
- [ ] **6. Corrige y re-ejecuta.** Re-ejecuta los casos fallidos y los de regresión del módulo tocado (`ejecucion_2`).
- [ ] **7. Reporte de ejecución.** En `reporte-ejecucion.md`, resume las ejecuciones, verifica **cada criterio de salida** con evidencia y escribe una conclusión: ¿se puede pasar al despliegue?
- [ ] **8. Entrega.** Crea `proyecto/09-entrega/` con el manual de usuario (por rol y tarea, con los defectos aceptados), el manual técnico y el registro de instalación y capacitación.
- [ ] **9. Actualiza** el estado de tu `lista-elementos-trabajo.csv` y el `proyecto/README.md`.

> [!TIP]
> Antes de ejecutar, verifica la **cobertura**: filtra tu matriz por prioridad *Must* y comprueba que ninguna fila tenga la columna `caso_prueba` vacía. Es la misma cuenta que hace el ejecutor de la explicación interactiva.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo |
|---|---|
| `proyecto/08-pruebas/plan-pruebas.md` | Alcance, niveles, ambiente, criterios de entrada, suspensión y salida, severidades y cronograma |
| `proyecto/08-pruebas/casos-prueba.csv` y `.md` | Un caso o más por requerimiento, con trazabilidad a requerimiento e historia y resultado de cada ejecución |
| `proyecto/08-pruebas/registro-defectos.csv` | Cada defecto con caso, descripción observable, severidad, responsable, causa, corrección y estado |
| `proyecto/08-pruebas/reporte-ejecucion.md` | Resumen por ejecución, criterios de salida verificados y conclusión |
| `proyecto/02-requerimientos/matriz-requerimientos.*` | Columna de caso de prueba y nueva versión de la línea base |
| `proyecto/09-entrega/manual-usuario.md` | Tareas por rol, defectos aceptados y preguntas frecuentes |
| `proyecto/09-entrega/manual-tecnico.md` | Requisitos, instalación, respaldo y ambientes |
| `proyecto/09-entrega/capacitacion.md` | Verificación de la instalación y tarea práctica de cada persona capacitada |
| `proyecto/06-openup/lista-elementos-trabajo.csv` | Estado real de los elementos de la iteración |

## 🤝 Dinámica de equipo: "Ejecución cruzada" (25 min)

**Objetivo:** comprobar que los casos de tu equipo son **repetibles**: que otra persona, con la misma precondición y los mismos datos, obtiene el mismo resultado.

| Rol | Quién | Qué hace |
|---|---|---|
| Diseñadores | 2 integrantes | Entregan 4 casos de prueba escritos, **sin explicar nada en voz alta** |
| Ejecutores | 2 integrantes que no diseñaron esos casos | Ejecutan los casos tal como están escritos y anotan el resultado real |
| Registrador | 1 integrante (el Tester) | Registra cada defecto y cada «defecto del caso» (pasos ambiguos, datos que faltan) |

1. **(3 min)** Los diseñadores eligen 4 casos de requerimientos *Must*, incluido al menos uno **no funcional**.
2. **(12 min)** Los ejecutores los ejecutan en el sistema (o, si aún no está instalado, en un recorrido de las pantallas). Cada vez que dudan qué hacer, levantan la mano y el registrador lo anota sin que el diseñador responda.
3. **(5 min)** El registrador lee las anotaciones. Para cada una, el equipo decide: ¿es un **defecto del sistema** (va a `registro-defectos.csv` con severidad) o un **defecto del caso** (se corrige el caso)?
4. **(5 min)** Clasifican la severidad de cada defecto con la escala del plan y deciden cuáles impiden cumplir los criterios de salida.

> [!TIP]
> Si el ejecutor tuvo que preguntar «¿qué producto uso?» o «¿cuánto debía salir?», el caso no tenía **datos** o **resultado esperado** concretos. Un caso que solo su autor puede ejecutar no es un caso de prueba: es un recordatorio.

## 🆘 ¿Te atascaste?

<details>
<summary><b>No sabemos qué escribir como resultado esperado de un requerimiento no funcional</b></summary>

Vuelve al criterio de aceptación: debe tener un número o una condición observable. Si RNF dice «rápido», primero corrige el requerimiento (como hizo el Equipo Puente con RNF-03 y RNF-04) y después diseña el caso con una medición: cuántos usuarios, cuántas operaciones y qué porcentaje debe cumplir el tiempo. CP-04 y CP-19 son buenos modelos.
</details>

<details>
<summary><b>Nuestro sistema todavía no está terminado: ¿cómo ejecutamos?</b></summary>

Ejecuta lo que existe y registra lo demás como **No ejecutado**, con el motivo. No marques como «Pasó» un caso que no ejecutaste. El reporte debe decir la verdad: si los requerimientos *Must* no tienen un caso que pase, **no** cumples el criterio de salida y la conclusión lo dice. Es mejor un reporte honesto que un 100 % inventado.
</details>

<details>
<summary><b>¿Cuál es la diferencia entre un caso que falla y un defecto?</b></summary>

El **caso** es la condición que se prueba; el **defecto** es la diferencia entre lo esperado y lo observado en el producto. Un caso que falla genera uno o más defectos (CP-08 → DF-02). Además, puede haber defectos sin caso, encontrados al explorar (DF-03). Y a veces el caso falla porque **el caso** está mal (datos que no existen, resultado esperado equivocado): eso se corrige en el caso, no en el registro de defectos.
</details>

<details>
<summary><b>No estamos de acuerdo con la severidad de un defecto</b></summary>

Usa la escala de **tu plan**, no la opinión de quien lo encontró. Pregunta: ¿impide vender o corrompe datos? (Crítica) ¿Hace que un *Must* no se cumpla? (Alta) ¿Se cumple con dificultad o en un dispositivo falla? (Media) ¿Es un detalle? (Baja). Si la escala no te alcanza para decidir, la escala es ambigua: mejórala en el plan.
</details>

<details>
<summary><b>La organización no puede recibirnos para capacitar ni instalar</b></summary>

Haz la instalación en un ambiente equivalente (otra PC con la misma configuración) y la capacitación con personas que no conozcan el sistema (compañeros de otro equipo), anotando claramente que **no** son los usuarios reales. Registra el riesgo y coordina con la organización una fecha antes de la sustentación. No inventes participantes.
</details>

<details>
<summary><b>¿Podemos poner los nombres de los vendedores en el registro de capacitación?</b></summary>

Mejor no. El Equipo Puente los registra como «Vendedor 1» y «Vendedor 2» porque el informe y el repositorio son públicos. Si necesitas evidencia, guarda la lista firmada fuera del repositorio y menciona en el registro que existe.
</details>

## 🏆 Retos por niveles

### 🥉 Básico · Un caso para cada criterio

Escribe un caso de prueba completo (precondición, pasos, datos, resultado esperado) para **RF-06** que pruebe lo que CP-07 **no** prueba: que, después de anular, la venta queda en estado ANULADA y el stock repuesto es exactamente el que se había descontado. Usa datos concretos del catálogo de prueba.

<details>
<summary>Pista</summary>

Parte del criterio de aceptación de RF-06 y del requerimiento completo («reponiendo el stock y guardando quién la anuló»). Precondición con números: un producto con stock 10, una venta de 3 unidades. ¿Qué tres cosas verificas al final?
</details>

### 🥈 Intermedio · Replanificar la semana sobrecargada

El plan de iteración T1 deja **29 h** en la semana S15 con una capacidad de 20 h por semana. Propón un reparto de WI-14 a WI-22 en S14, S15 y S16 que respete la capacidad semanal y estas dependencias: WI-15 antes que WI-16, WI-16 antes que WI-17, WI-20 antes que WI-19 y WI-21 al final. Justifica qué riesgo introduce tu reparto y compruébalo en el planificador de la explicación interactiva.

<details>
<summary>Pista</summary>

S16 solo tiene 13 h comprometidas: tienes 7 h libres ahí. ¿Qué elemento de S15 tiene menos dependencias hacia atrás y puede ir al final sin romper un criterio de evaluación? ¿Y qué elemento podría adelantarse a S14 sin depender de las pruebas?
</details>

### 🥇 Avanzado · Auditar las pruebas

Revisa con lupa los ocho archivos nuevos de la rama `semana-15` y compáralos con el plan de iteración T1, la matriz v1.4 y el calendario de semanas. Busca al menos **tres** inconsistencias (conteos, fechas, semanas, criterios cumplidos o no) y escribe cada una como un hallazgo de auditoría (ID, hallazgo, desde, corrección, ¿cambia el alcance?).

<details>
<summary>Pista</summary>

Compara: el criterio «Vendedores capacitados: 3 de 3» con las filas del registro de capacitación; la fecha y la semana que dice la cabecera de la matriz v1.4 con las fechas de la semana 14; la lista de casos que el plan asigna al nivel de sistema con la que asigna al nivel de integración; y los «tres dispositivos» de CP-12 con su precondición.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Cuáles son las tres tareas del ciclo de vida de una iteración en OpenUP y quién las realiza?</b></summary>

*Plan Iteration* (planificar: objetivos, criterios y elementos de trabajo), *Manage Iteration* (gestionar: seguir los elementos de trabajo, los riesgos y comunicar el estado) y *Assess Results* (evaluar los resultados contra los criterios del plan). Las realiza el **Project Manager** con el equipo; en el caso, Bruno.
</details>

<details>
<summary><b>2. ¿Qué es un micro-incremento y por qué importa en una iteración de tres semanas?</b></summary>

Es el resultado de unas horas a unos pocos días de trabajo de una o pocas personas, que termina en algo verificable (código probado o un artefacto validado) y se sigue como un elemento de trabajo. Importa porque permite ver los problemas **dentro** de la iteración: si WI-16 no termina el 21/06, WI-17 y la re-ejecución del 24/06 se mueven, y el Project Manager lo sabe a tiempo.
</details>

<details>
<summary><b>3. ¿En qué nivel de prueba está CP-06 y por qué no es una prueba de sistema?</b></summary>

En **integración**. CP-06 no verifica un requerimiento visto por el usuario, sino que la venta, el descuento de stock y la base de datos funcionen juntos de forma **atómica** (RNF-05), forzando una falla en una de las partes. La prueba de sistema mira el sistema completo contra un requerimiento; la de integración, la colaboración entre las partes.
</details>

<details>
<summary><b>4. El 21/06 pasaron 17 de 19 casos (89 %). ¿Se cumplían los criterios de salida?</b></summary>

No. El criterio no es un porcentaje de casos: pide 100 % de los *Must* con un caso que pasa y 0 defectos críticos o altos abiertos. CP-08 (RF-07, *Must*) había fallado y DF-02 (Alta) estaba abierto. El 24/06, tras corregir y re-ejecutar, sí se cumplen, aunque DF-03 (Baja) siga abierto con la aceptación de Rosa.
</details>

<details>
<summary><b>5. ¿Por qué se re-ejecutaron CP-04 y CP-05 si habían pasado?</b></summary>

Porque la corrección de DF-02 tocó el módulo de ventas, y un cambio puede romper lo que ya funcionaba. Repetir los casos que pasaban en el módulo modificado es la **prueba de regresión**. OpenUP recomienda ejecutar las pruebas con la mayor frecuencia posible, idealmente con cada *build*.
</details>

## 🏠 Actividad autónoma (2 h)

**Desarrollo del proyecto del semestre: ejecución de los casos de prueba y preparación de la entrega.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/08-pruebas/plan-pruebas.md` con criterios de entrada, suspensión y salida y escala de severidad.
- [ ] `proyecto/08-pruebas/casos-prueba.csv` y `.md` con al menos un caso por requerimiento, **ejecutados** (resultado real en cada fila).
- [ ] `proyecto/08-pruebas/registro-defectos.csv` con los defectos de la ejecución y de la «Ejecución cruzada».
- [ ] `proyecto/08-pruebas/reporte-ejecucion.md` con la verificación de cada criterio de salida y su conclusión.
- [ ] La matriz de requerimientos con la columna de caso de prueba y su nueva línea base en `lineas-base.md`.
- [ ] `proyecto/09-entrega/` con el manual de usuario, el manual técnico y el registro de instalación y capacitación (o el plan con fecha, si la organización aún no los recibe).
- [ ] La `lista-elementos-trabajo.csv` actualizada y un **pull request** revisado por otro integrante, con el resumen del reporte de ejecución en la descripción.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Explicar el ciclo de vida de una iteración de OpenUP: planificar, gestionar y evaluar.
- [ ] Reconocer un micro-incremento y seguirlo como un elemento de trabajo.
- [ ] Detectar una semana sobrecargada y respetar las dependencias al repartir el trabajo de una iteración.
- [ ] Crear, implementar y ejecutar casos de prueba trazados a los requerimientos.
- [ ] Distinguir los niveles de prueba: unidad, integración, sistema y aceptación.
- [ ] Escribir criterios de entrada, suspensión y salida, y verificarlos con evidencia.
- [ ] Registrar defectos con una severidad justificada y distinguirla de la prioridad.
- [ ] Preparar el despliegue: manual de usuario, manual técnico, instalación y capacitación.

**Guarda tu avance:**

```bash
git switch -c semana-15-pruebas
git add proyecto/08-pruebas/ proyecto/09-entrega/ proyecto/02-requerimientos/ proyecto/03-configuracion/lineas-base.md proyecto/06-openup/lista-elementos-trabajo.csv proyecto/README.md
git commit -m "Ejecuta los casos de prueba, registra los defectos y prepara la entrega"
git push -u origin semana-15-pruebas   # luego abre el pull request en GitHub
```

Compara con el caso guía: `git diff origin/semana-14 origin/semana-15 -- proyecto/` desde el repositorio del curso.

**La próxima semana:** es la **evaluación de la Unidad 3**. Cerrarás la iteración de Transición evaluándola contra sus criterios (*Assess Results*), buscarás el hito *Product Release* con la aceptación de la patrocinadora y sustentarás el proyecto integrador con las evidencias de Scrum y de su adaptación a OpenUP. Lleva tu reporte de ejecución: es la prueba de que el producto está listo.
