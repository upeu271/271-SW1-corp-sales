# Semana 9 · Scrum: artefactos y herramientas

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 2. Metodología ágil Scrum | 9 de 16 | 10/05–16/05/2027 | [`semana-08`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-08) | [`semana-09`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-09) | 4 h académicas (2 h teoría + 2 h práctica) + 2 h autónomas |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Administradores de talentos

**Lectura:** Mateo 25:14-21

**Idea central del pasaje:** En la parábola de los talentos, un señor confía sus bienes a sus siervos y, al volver, les pide cuentas. Los que hicieron producir lo recibido escuchan «bien, buen siervo y fiel»; la fidelidad se mide por lo que se hace con lo que se confió.

El Product Owner es, en el fondo, un mayordomo. No es dueño del dinero ni del tiempo del equipo: se los confían la patrocinadora y los usuarios, y su tarea es ordenar el Product Backlog para que cada Sprint produzca el mayor valor posible. Priorizar es una decisión moral además de técnica: elegir qué se hace primero significa también decidir qué espera. Un backlog desordenado entierra el talento, como el siervo que lo escondió por miedo. Un backlog bien ordenado, estimado con honestidad y revisado con frecuencia hace rendir lo recibido. Y el equipo también administra: su capacidad, sus horas y su compromiso con el Objetivo del Sprint. Al final de cada Sprint hay una «rendición de cuentas» —la Sprint Review— que no busca culpables, sino mostrar con transparencia qué produjo lo que se nos confió.

**Para dialogar:** Si tu tiempo de esta semana fuera un «talento» confiado, ¿qué parte estás enterrando y qué parte estás haciendo producir?

**Aplicación práctica:** Al priorizar tu Product Backlog, escribe junto a cada uno de los cinco primeros elementos por qué aporta valor a una persona concreta.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Al terminar la sesión, tu equipo tendrá en su repositorio los **tres artefactos de Scrum** listos para empezar el Sprint 1:

1. El **Product Backlog** (`proyecto/05-scrum/product-backlog.md` y su `.csv`): el Objetivo del Producto y todas las historias **estimadas** y **ordenadas** por valor, dependencias y riesgo.
2. El **acta del planning poker** (`proyecto/05-scrum/estimacion-planning-poker.md`): la historia de referencia, las rondas y las discusiones que cambiaron una estimación.
3. El **Sprint Backlog del Sprint 1** (`proyecto/05-scrum/sprint-01/sprint-backlog.md`): el Objetivo del Sprint, las historias elegidas según la **capacidad** del equipo y su desglose en tareas con responsable y horas.

Además, sabrás qué compromiso acompaña a cada artefacto y cómo llevarlos a una herramienta como **GitHub Issues y GitHub Projects** sin perder el control de versiones.

> [!NOTE]
> La semana pasada escribiste las historias de usuario y su verificación INVEST, **sin estimación ni orden**. Hoy las conviertes en un Product Backlog y haces tu primera **Sprint Planning**. El Sprint 1 empieza hoy; su cierre (Review, Retrospective, burndown y velocidad) es tema de la semana 10.

## 🔥 Reto de arranque

Lee este caso (**hipotético**, pero frecuente en el primer Sprint de cualquier equipo) y discútelo en grupos de tres durante **8 minutos**:

> Un equipo de cinco estudiantes hace su primera Sprint Planning así:
>
> - La Product Owner dice: «Todo es *Must*, así que todo entra al Sprint 1». Ponen las 13 historias en el Sprint Backlog.
> - Nadie estima: «Ya sabemos programar, sale en la semana».
> - El Objetivo del Sprint queda como «Avanzar lo más posible».
> - Las tareas son «Hacer el backend» y «Hacer el frontend», asignadas a quien «sabe más».
> - Al final de la semana tienen 13 historias «al 70 %» y ninguna que se pueda mostrar.

1. ¿Qué **artefacto** falta o está deformado, y qué **compromiso** de Scrum (Objetivo del Producto, Objetivo del Sprint, Definición de Terminado) no se está cumpliendo?
2. ¿Qué información necesitaban para decidir **cuánto** trabajo cabía en el Sprint?
3. Si solo pudieran terminar **cuatro** historias, ¿con qué criterio elegirían cuáles?

> [!TIP]
> Guarda tus respuestas: al final de la sesión las vas a comparar con lo que hizo el Equipo Puente. Pista: el Product Backlog se **ordena** (no todo va primero), el tamaño se **estima** antes de comprometerse, el Sprint Backlog parte de la **capacidad** y de un **Objetivo del Sprint** concreto, y «al 70 %» no existe: un elemento cumple la **Definición de Terminado** o vuelve al Product Backlog.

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

**Scrum define tres artefactos, y cada uno tiene un compromiso.** *La Guía de Scrum* (Schwaber y Sutherland, 2020) dice que los artefactos representan trabajo o valor, y que están diseñados para maximizar la **transparencia**. Cada artefacto lleva un compromiso que le da foco y permite medir el avance:

| Artefacto | Qué es | Compromiso | Quién responde | Dónde vive en el caso |
|---|---|---|---|---|
| **Product Backlog** | Lista emergente y **ordenada** de lo que se necesita para mejorar el producto; es la única fuente del trabajo del Scrum Team | **Objetivo del Producto**: el objetivo de largo plazo del Scrum Team | Product Owner (contenido y orden) | `proyecto/05-scrum/product-backlog.md` y `.csv` |
| **Sprint Backlog** | El **por qué** (Objetivo del Sprint), el **qué** (elementos seleccionados) y el **cómo** (plan para entregar el Increment) | **Objetivo del Sprint**: el único objetivo del Sprint | Developers (es su plan) | `proyecto/05-scrum/sprint-NN/sprint-backlog.md` |
| **Increment** | Un paso concreto hacia el Objetivo del Producto; se suma a los anteriores y debe ser **utilizable** | **Definición de Terminado**: el estado que debe cumplir para ser Increment | Scrum Team | El sistema en el repositorio de código |

```mermaid
flowchart LR
    OP["Objetivo del Producto"] -.->|"compromiso"| PB[("Product Backlog<br/>ordenado y estimado")]
    SC["Solicitud de cambio<br/>SC-002"] -->|"nuevo elemento"| PB
    PB -->|"refinamiento continuo"| PB
    PB -->|"Sprint Planning<br/>según capacidad"| SB[("Sprint Backlog<br/>historias + tareas")]
    OS["Objetivo del Sprint"] -.->|"compromiso"| SB
    SB -->|"trabajo diario<br/>tablero"| IN[("Increment")]
    DT["Definición de Terminado"] -.->|"compromiso"| IN
    IN -->|"no cumple la DoD"| PB
```

**El Product Backlog se ordena, no solo se prioriza.** Que una historia sea *Must* en la matriz es un dato de entrada, no el orden final. Ana, la Product Owner del caso, ordena con tres criterios:

| Criterio | Pregunta | Ejemplo real del caso |
|---|---|---|
| **Valor** | ¿Cuánto acerca esta historia al Objetivo del Producto? | HU-04 *Registrar una venta* y HU-05 *Descontar el stock* tienen valor **Muy alto** |
| **Dependencias** | ¿Qué tiene que existir antes? | HU-04 antes que HU-05: «sin ventas no hay stock que descontar» |
| **Riesgo** | ¿Qué conviene aprender o proteger primero? | HU-09 y HU-10 (acceso por roles) antes que HU-06 (anular ventas), porque protegen la anulación |

Por eso HU-01 *Registrar categorías*, con valor **Medio**, va en el puesto 1: sin categorías no hay productos, y sin productos no hay venta.

**El refinamiento es continuo.** Según la Guía, refinar es dividir y detallar los elementos del Product Backlog hasta que sean más pequeños y precisos: se les agrega descripción, orden y **tamaño**. No es un evento de Scrum. Un elemento que el Scrum Team puede terminar dentro de un Sprint se considera **listo para ser seleccionado** en una Sprint Planning. El Equipo Puente refina cada jueves, en la reunión con Rosa.

**Estimar es responsabilidad de los Developers, y Scrum no dice cómo.** La Guía pide que los Developers que harán el trabajo sean responsables del **dimensionamiento**; la técnica la elige el equipo. Este curso usa dos prácticas muy difundidas en equipos ágiles que **no forman parte de la Guía de Scrum**:

- **Puntos de historia:** un número que expresa el **tamaño relativo** de una historia (esfuerzo, complejidad e incertidumbre) comparado con una **historia de referencia**. No son horas: «8 puntos» significa «bastante más grande que la referencia de 3», no «8 horas».
- **Escala de Fibonacci modificada** (1, 2, 3, 5, 8, 13, 20): los saltos crecen con el tamaño, porque cuanto más grande es una historia, menos precisa es su estimación. Una historia de 20 suele ser una señal para **dividirla**.
- **Planning poker:** cada Developer elige una carta **en secreto**, todos la revelan a la vez, y si hay diferencias explican **el más alto y el más bajo**. Después se vuelve a votar. El valor está en la conversación: una diferencia grande revela **supuestos distintos**.

```mermaid
flowchart LR
    L["El PO lee la historia<br/>y aclara dudas"] --> V["Cada Developer<br/>elige su carta en secreto"]
    V --> R["Todos revelan<br/>a la vez"]
    R --> Q{"¿Coinciden?"}
    Q -->|"sí"| E["Se registra<br/>la estimación"]
    Q -->|"no"| D["Explican el más alto<br/>y el más bajo"]
    D --> V
```

**El Sprint Backlog es el plan de los Developers.** Se arma en la Sprint Planning y responde las tres preguntas de ese evento: **por qué** es valioso el Sprint (Objetivo del Sprint), **qué** se puede terminar y **cómo** se hará. La Guía dice que el plan se arma a menudo descomponiendo los elementos en trabajos más pequeños, **de un día o menos**. El Sprint Backlog se actualiza durante todo el Sprint y debe tener suficiente detalle para que la Daily Scrum pueda inspeccionar el avance.

**¿Cuánto cabe? La capacidad.** Cuantos más datos tengan los Developers sobre su rendimiento pasado, su **capacidad** y su Definición de Terminado, más confiable será su pronóstico. En el **primer** Sprint no hay rendimiento pasado (velocidad), así que se usa la capacidad en horas:

| Dato | Equipo Puente, Sprint 1 |
|---|---|
| Developers | Carla, Diego, Elena |
| Horas por Developer y semana | 6 h (Charter, sección 7 · Equipo) |
| **Capacidad** | 3 × 6 h = **18 h** |
| Tareas planificadas | 14 tareas, **17 h** |
| Pronóstico | 4 historias, **15 puntos** |

Los puntos sirven para ordenar y pronosticar a mediano plazo; las horas de las tareas, para comprobar que el plan de **esta** semana cabe. La semana 10 medirás la **velocidad** real del Sprint 1 (puntos terminados) y la usarás para planificar el Sprint 2.

**El Increment existe solo si cumple la Definición de Terminado.** La Definición de Terminado (DoD) v1.0 del Equipo Puente está en la [sección 7 del proceso Scrum](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-09/proyecto/05-scrum/proceso-scrum.md#7-definición-de-terminado-v10): criterios de aceptación verificados con evidencia, pull request aprobado por otro integrante, matriz y diagramas actualizados, sin defectos críticos ni altos abiertos, y revisión del Product Owner en la Sprint Review. Según la Guía, si un elemento no cumple la DoD **no se puede presentar** en la Sprint Review: vuelve al Product Backlog para considerarlo más adelante. «Casi terminado» es **no terminado**.

**Las herramientas sirven a los artefactos, no al revés.** La Guía no exige ninguna herramienta. En el curso, los artefactos viven en **Markdown y CSV dentro del repositorio**, porque así quedan versionados, se revisan con pull requests y se comparan entre ramas con `git diff`. Si tu equipo usa además GitHub, esta es una correspondencia razonable:

| Necesidad | En el repositorio (fuente oficial del curso) | En GitHub (opcional, para trabajar a diario) |
|---|---|---|
| Elemento del Product Backlog | Fila de `product-backlog.csv` | Una *issue* por historia (título `HU-04 Registrar una venta`, criterios en la descripción) |
| Puntos, valor, Sprint | Columnas `puntos`, `valor`, `sprint` | Campos personalizados del proyecto (número, selección, iteración) |
| Orden del Product Backlog | Columna `orden` | Orden de las filas en la vista de tabla del proyecto |
| Tareas del Sprint | Tabla de tareas de `sprint-backlog.md` | Lista de tareas dentro de la *issue* o *issues* hijas |
| Tablero | Tabla *Tablero inicial* del Sprint Backlog | Vista de tablero (*board*) con las columnas Por hacer · En curso · En revisión · Terminado |
| Increment terminado | Pull request aprobado que cumple la DoD | El pull request enlazado a la *issue* |

> [!WARNING]
> No mantengas dos fuentes de verdad que digan cosas distintas. Si usan GitHub Projects, acuerden cuál manda (en el curso: el CSV) y quién la sincroniza, por ejemplo al cierre de cada Daily. Un tablero bonito que nadie actualiza resta transparencia en lugar de sumarla.

Fuentes y terminología: [fuentes verificadas del curso](../fuentes.md).

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 9:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-09/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-09/index.html`](../../interactivo/semana-09/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

El Equipo Puente formó su Product Backlog y planificó el Sprint 1 en la rama `semana-09`. Primero mira qué cambió respecto de la semana anterior:

```bash
git switch semana-09
git diff --stat semana-08 semana-09 -- proyecto
git log --oneline semana-08..semana-09
```

Verás cuatro commits, en este orden: *Resuelve la SC-002: alerta de stock mínimo al Product Backlog*, *Estima las historias con planning poker usando HU-02 como referencia*, *Ordena el Product Backlog por valor, dependencias y riesgo* y *Planifica el Sprint 1 con su objetivo, tareas y capacidad*. El orden de los commits cuenta la historia: **cambio aprobado → estimación → orden → plan**.

### Bloque A · Un cambio llega antes del Sprint: la SC-002

Abre la [SC-002](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-09/proyecto/03-configuracion/solicitudes/SC-002.md). El 06/05/2027, Rosa pidió: *«Cuando un producto esté por acabarse, quiero que el sistema me avise, para pedirlo al proveedor a tiempo»*.

- [ ] Lee el **análisis de impacto**: +1 requerimiento (**RF-13**, *Should*), +1 historia (**HU-13**, 3 puntos), RF-02 gana el campo *stock mínimo* (opcional, por defecto 5), sin impacto en el Sprint en curso ni en los hitos.
- [ ] Lee la decisión del comité: *«El Product Owner ubica HU-13 en el Product Backlog según su valor; **no** se agrega al Sprint 1 para no cambiar su Objetivo»*.
- [ ] Revisa la [matriz v1.2](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-09/proyecto/02-requerimientos/matriz-requerimientos.md) y compárala con la anterior:

  ```bash
  git diff semana-08 semana-09 -- proyecto/02-requerimientos/matriz-requerimientos.csv
  ```

  La única fila nueva es:

  | ID | Requerimiento | Módulo | Prioridad | Fuente | Necesidad | HU |
  |---|---|---|:---:|---|---|---|
  | RF-13 | Configurar un stock mínimo por producto y mostrar una alerta cuando el stock llegue a ese valor o menos | Catálogo | Should | SC-002 | N-02 | HU-13 |

- [ ] Confirma la nueva línea base en [`lineas-base.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-09/proyecto/03-configuracion/lineas-base.md): **LB-01.2** = matriz 1.2 (13 RF, 7 RNF) e historias de usuario 1.1 (13 HU). La cobertura de la necesidad N-02 sube de 4 a 5 requerimientos.
- [ ] Lee la HU-13 en [`historias-usuario.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-09/proyecto/05-scrum/historias-usuario.md) y su fila INVEST: **◐** en la I, porque *depende de HU-05 (descuento de stock)*.
- [ ] **Para pensar.** La SC-002 está fechada el **06/05/2027** y dice que HU-13 fue *«estimada en 3 puntos en el planning poker»*, pero el acta del planning poker es del **10/05/2027**. ¿Cómo debería registrarse un dato que se conoció **después** de aprobar la solicitud? ¿Se edita la SC o se deja constancia en otro lugar?

> [!IMPORTANT]
> **Punto de control A.** Sabes explicar las dos capas del cambio: en **Scrum**, el Product Backlog absorbe el cambio y el Product Owner decide dónde va; en **este proyecto**, además, todo cambio de **alcance** pasa por una solicitud de cambio para mantener la línea base y la trazabilidad. Una cosa no reemplaza a la otra.

### Bloque B · Estimar con planning poker

Abre el [acta del planning poker](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-09/proyecto/05-scrum/estimacion-planning-poker.md). Estiman **Carla, Diego y Elena** (Developers); Ana (PO) aclara dudas y Bruno (SM) facilita. La escala es 1, 2, 3, 5, 8, 13, 20.

- [ ] Ubica la **historia de referencia**: *HU-02 Registrar productos = 3 puntos (todos la conocen del curso de LP2)*. Cada estimación responde: «¿esta historia es más grande o más pequeña que HU-02?».
- [ ] Lee las cuatro rondas con discusión que cambiaron un voto:

  | Historia | Ronda 1 (Carla · Diego · Elena) | Qué se discutió | Ronda 2 | Estimación |
  |---|---|---|---|:---:|
  | HU-04 | 5 · 13 · 8 | Diego (13): cabecera–detalle y prueba de usabilidad con un vendedor; Carla (5): ya existe en LP2 | 8 · 8 · 8 | **8** |
  | HU-05 | 5 · 5 · 3 | Elena (3) no había considerado la operación atómica (RNF-05) | 5 · 5 · 5 | **5** |
  | HU-07 | 3 · 2 · 3 | Diego (2) no consideró las ventas anuladas en el total | 3 · 3 · 3 | **3** |
  | HU-09 | 3 · 5 · 5 | Carla (3) no contó la expiración de la sesión (RNF-02) | 5 · 5 · 5 | **5** |

- [ ] Fíjate en la HU-03: Diego votó 3 porque pensó en búsqueda por **código de barras**, que está **fuera del alcance**. La discusión no solo ajustó el número: **aclaró el alcance**.
- [ ] Cuenta los consensos inmediatos: HU-01, HU-06, HU-08, HU-11 y HU-12. Ahí no hace falta discutir.
- [ ] Suma las estimaciones: 2 + 3 + 2 + 8 + 5 + 5 + 3 + 3 + 5 + 3 + 5 + 2 + 3 = **49 puntos** (con HU-02 = 3 y HU-13 = 3).
- [ ] Lee las **lecciones** del acta: *«Las diferencias grandes (HU-04: 5 frente a 13) revelaron supuestos distintos; la discusión valió más que el número»* y *«Cuando alguien olvidó un requerimiento no funcional (HU-05, HU-09), la trazabilidad de la matriz lo hizo visible»*.
- [ ] Vota tú mismo en el **simulador de planning poker** de la explicación interactiva: compite con las cartas reales de Carla, Diego y Elena y lee la discusión antes de volver a votar.

> [!IMPORTANT]
> **Punto de control B.** Sabes responder: ¿por qué en la ronda 2 de la HU-04 nadie votó el promedio (5 + 13 + 8) / 3 ≈ 8.7? Porque el planning poker no promedia: busca **acuerdo** después de entender los supuestos, y la escala solo admite sus valores (8 o 13).

### Bloque C · El Product Backlog ordenado

Abre el [Product Backlog](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-09/proyecto/05-scrum/product-backlog.md) y su [CSV](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-09/proyecto/05-scrum/product-backlog.csv).

- [ ] Lee el encabezado: Product Owner **Ana**, fecha 10/05/2027, versión 1.0, línea base **LB-01.2 (13 historias, 49 puntos)**.
- [ ] Copia el **Objetivo del Producto**. Es el mismo del Charter (sección 16.2): *«Que el Minimarket El Puente registre cada venta con su stock actualizado al instante y decida sus compras con datos, antes de abrir nuevas cajas en 2028»*.
- [ ] Recorre la tabla ordenada:

  | Orden | Historia | Título | Puntos | Valor | Estado |
  |:---:|---|---|:---:|---|---|
  | 1 | HU-01 | Registrar categorías | 2 | Medio | Sprint 1 |
  | 2 | HU-02 | Registrar productos | 3 | Alto | Sprint 1 |
  | 3 | HU-03 | Buscar productos | 2 | Alto | Sprint 1 |
  | 4 | HU-04 | Registrar una venta | 8 | Muy alto | Sprint 1 |
  | 5 | HU-05 | Descontar el stock | 5 | Muy alto | Pendiente |
  | 6 | HU-09 | Iniciar sesión | 5 | Alto | Pendiente |
  | 7 | HU-10 | Asignar roles | 3 | Alto | Pendiente |
  | 8 | HU-07 | Ventas por rango de fechas | 3 | Alto | Pendiente |
  | 9 | HU-06 | Anular una venta | 5 | Medio | Pendiente |
  | 10 | HU-13 | Alerta de stock mínimo | 3 | Medio | Pendiente |
  | 11 | HU-08 | Productos más vendidos | 3 | Medio | Pendiente |
  | 12 | HU-11 | Registrar al cliente en la venta | 5 | Medio | Pendiente |
  | 13 | HU-12 | Ventas por cliente | 2 | Bajo | Pendiente |

- [ ] Lee las **decisiones de orden** y relaciónalas con los tres criterios de la teoría:
  - *HU-04 antes que HU-05: sin ventas no hay stock que descontar* → **dependencia**.
  - *HU-09 y HU-10 en los puestos 6 y 7: el acceso por roles protege la anulación (HU-06)* → **riesgo**.
  - *HU-13 (SC-002) en el puesto 10: tiene valor, pero depende de HU-05 y no bloquea la venta* → **valor y dependencia**.
  - *HU-12 al final: es Could en la matriz* → **valor**.
- [ ] Comprueba un patrón: las ocho historias de requerimientos **Must** (HU-01, 02, 03, 04, 05, 07, 09, 10) ocupan los puestos 1 a 8. Las *Should* y la *Could* vienen después.
- [ ] Compara el `.md` con el `.csv`: el CSV tiene las columnas `orden,id,titulo,puntos,valor,requerimientos,estado,sprint`; las seleccionadas tienen `estado = Seleccionada` y `sprint = Sprint 1`.
- [ ] Lee la sección **Refinamiento**: *«se refina cada jueves en la reunión con Rosa: se aclaran criterios, se reestiman historias si cambió algo y se reordena»*.
- [ ] Ordena tú las 13 historias en el **simulador del Product Backlog** de la explicación interactiva: te avisa si rompes una dependencia y te compara con el orden de Ana.

> [!IMPORTANT]
> **Punto de control C.** Sabes justificar por qué HU-01, con valor **Medio**, va antes que HU-05, con valor **Muy alto**. (Porque es una dependencia: sin categorías no hay productos, sin productos no hay venta y sin venta no hay stock que descontar. Ordenar solo por valor produciría un plan imposible.)

### Bloque D · La Sprint Planning del Sprint 1

Abre el [Sprint Backlog del Sprint 1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-09/proyecto/05-scrum/sprint-01/sprint-backlog.md).

- [ ] Lee el encabezado: Sprint Planning el 10/05/2027 en la sesión de clase, **1 h 40 min** (dentro del máximo de 2 h); capacidad **3 Developers × 6 h = 18 h**; pronóstico **4 historias · 15 puntos · 17 h de tareas**.
- [ ] Copia el **Objetivo del Sprint**: *«Que un vendedor pueda registrar una venta con productos del catálogo y ver su total calculado»*. Compáralo con el objetivo tentativo del Charter (sección 16.4), *«Catálogo y venta básica»*: el objetivo real es más concreto, porque dice **quién** obtiene **qué**.
- [ ] Lee **por qué estas historias**: *«Es el primer Sprint: no hay velocidad histórica. El equipo eligió las cuatro primeras historias del Product Backlog porque juntas cumplen el objetivo (no hay venta sin productos, ni productos sin categorías) y sus tareas suman 17 h, dentro de la capacidad de 18 h»*.
- [ ] Mira el desglose de la HU-04 (8 puntos):

  | Tarea | Responsable | Horas |
  |---|---|:---:|
  | T10 Diseñar la pantalla de venta | Diego | 1.5 |
  | T11 Calcular subtotales y total en pantalla | Carla | 2 |
  | T12 Registrar la venta cabecera–detalle (en pareja) | Carla y Elena | 2 |
  | T13 Prueba de usabilidad con un vendedor (RNF-04) | Elena | 1 |
  | T14 Verificar los 3 criterios de aceptación | Elena | 1 |

- [ ] Encuentra tres buenas prácticas en las tareas: (1) cada historia termina con una tarea de **verificar sus criterios de aceptación** (T03, T06, T09, T14), que alimenta la Definición de Terminado; (2) la tarea de riesgo alto se hace **en pareja** (T12), como dice la sección 8 del proceso Scrum; (3) ninguna tarea dura más de 2 h, es decir, **menos de un día**.
- [ ] Suma las horas por historia: HU-01 = 3 h, HU-02 = 4 h, HU-03 = 2.5 h, HU-04 = 7.5 h. Total **17 h**.
- [ ] Lee el **riesgo del Sprint**: T13 depende de que un vendedor del minimarket pueda venir el sábado 15/05; plan B, un compañero de otro equipo que no conozca el sistema.
- [ ] **Para pensar.** Suma ahora las horas **por persona**, contando la tarea en pareja para las dos. ¿Alguien supera sus 6 h? ¿Cuántas horas-persona consume realmente T12? Lo retomarás en el reto intermedio.
- [ ] Arma tu propio Sprint Backlog en el **simulador de Sprint Planning**: elige historias en orden, revisa las tareas y observa el medidor de capacidad.

> [!IMPORTANT]
> **Punto de control D.** Puedes explicar por qué el equipo **no** metió HU-05 (5 puntos, valor Muy alto) aunque quedaba 1 h libre: no cabe en la capacidad, y el Objetivo del Sprint ya se cumple sin ella. Un Sprint Backlog no se llena «hasta el tope»: se arma alrededor de **un** objetivo.

### Bloque E · El tablero, el Increment y las herramientas

Vuelve a la sección *Tablero inicial* del Sprint Backlog y a las secciones 7 a 9 del [proceso Scrum](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-09/proyecto/05-scrum/proceso-scrum.md).

- [ ] El tablero empieza con **T01 a T14 en Por hacer** y nada en las demás columnas. La columna **En curso** tiene un límite de **3** tarjetas (una por Developer), una práctica tomada de Kanban.
- [ ] Relaciona cada columna con un hecho verificable: *En revisión* = **pull request abierto**; *Terminado* = **cumple la Definición de Terminado**.
- [ ] Lee la Definición de Terminado v1.0 y marca qué tarea del Sprint 1 aporta a cada punto. Por ejemplo, T14 aporta a *«Todos sus criterios de aceptación se verificaron y la evidencia está en el repositorio»*.
- [ ] Revisa el [`proyecto/README.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-09/proyecto/README.md): tiene una fila nueva de la semana 9 con el Product Backlog, el planning poker y el Sprint Backlog, y la SC-002 en la fila de configuración.
- [ ] **Herramientas.** Con la tabla de la Teoría, decide cómo se verían HU-01 a HU-04 en GitHub: una *issue* por historia, los campos *Puntos* y *Sprint*, y la vista de tablero con las cuatro columnas del proceso Scrum. Anota cuál sería la fuente oficial y cuál la vista de trabajo diario.

> [!IMPORTANT]
> **Punto de control E (clave).** Puedes nombrar los tres artefactos del Equipo Puente, su **compromiso** y el **archivo** donde vive cada uno: Product Backlog → Objetivo del Producto → `product-backlog.md`; Sprint Backlog → Objetivo del Sprint → `sprint-01/sprint-backlog.md`; Increment → Definición de Terminado → el sistema en el repositorio de código, verificado con la DoD del `proceso-scrum.md`.

## 🚀 Ahora tu proyecto

Repite el taller con el proyecto de tu equipo. Tus insumos son las historias de usuario de la semana 8, la matriz en línea base, el proceso Scrum de la semana 7 y las horas por integrante de tu Charter.

- [ ] **1. Cambios pendientes.** Si durante la semana apareció un pedido nuevo de tu organización, regístralo como solicitud de cambio, actualiza la matriz y la línea base, y escribe la historia nueva antes de estimar.
- [ ] **2. Historia de referencia.** Elijan una historia que **todos** entiendan bien (idealmente algo que ya construyeron en LP2) y asígnenle 2 o 3 puntos.
- [ ] **3. Planning poker.** Estimen todas las historias con la escala 1, 2, 3, 5, 8, 13, 20. Registren la ronda 1, la discusión y la ronda 2 cuando haya diferencias. Toda historia de 13 o más se discute para dividirla.
- [ ] **4. Copia la plantilla** de [Product Backlog](../../plantillas/product-backlog.md) a `proyecto/05-scrum/product-backlog.md` y crea `product-backlog.csv` con las columnas `orden,id,titulo,puntos,valor,requerimientos,estado,sprint`.
- [ ] **5. Objetivo del Producto.** Cópialo de tu Charter. Si no es claro o no se puede verificar, corrígelo primero en el Charter.
- [ ] **6. Ordena** el Product Backlog por valor, dependencias y riesgo, y escribe al menos **tres decisiones de orden** con su justificación.
- [ ] **7. Capacidad.** Calcula: Developers × horas por semana. Si alguien tiene una semana cargada (exámenes, trabajo), descuéntalo **antes** de seleccionar.
- [ ] **8. Copia la plantilla** de [Sprint Backlog](../../plantillas/sprint-backlog.md) a `proyecto/05-scrum/sprint-01/sprint-backlog.md`. Escriban el **Objetivo del Sprint**, elijan las historias en orden y descompónganlas en tareas de 2 h o menos, con responsable. Cada historia termina con una tarea de verificación de sus criterios.
- [ ] **9. Comprueba** que las horas de tareas no superan la capacidad, **ni en total ni por persona**.
- [ ] **10. Tablero.** Créalo con las columnas y el límite WIP de tu proceso Scrum (en el repositorio, en GitHub Projects o en papel con foto en el repositorio), con todas las tareas en *Por hacer*.

> [!TIP]
> Antes de subir, prueben su plan en la explicación interactiva: el **simulador del Product Backlog** muestra cómo se comprueban las dependencias, y el de **Sprint Planning** muestra el medidor de capacidad y las alertas de un objetivo incoherente. Úsenlos como lista de chequeo para su propio backlog.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo |
|---|---|
| `proyecto/05-scrum/product-backlog.md` y `.csv` | Objetivo del Producto; todas las historias con orden, puntos, valor, requerimientos y estado; tres o más decisiones de orden; cómo se refina |
| `proyecto/05-scrum/estimacion-planning-poker.md` | Escala, historia de referencia, ronda 1, discusión y ronda 2 de cada historia; lecciones |
| `proyecto/05-scrum/sprint-01/sprint-backlog.md` | Fechas, capacidad, pronóstico, Objetivo del Sprint, justificación, tareas con responsable y horas, tablero inicial, riesgos |
| `proyecto/05-scrum/historias-usuario.md` y `.csv` | Actualizadas si hubo historias nuevas o divididas |
| `proyecto/03-configuracion/` | Solicitud de cambio, línea base y registro de cambios, si hubo un cambio de alcance |
| `proyecto/README.md` | Fila nueva para los artefactos de la semana 9 |

## 🤝 Dinámica de equipo: "Planning poker en vivo" (25 min)

**Objetivo:** que el equipo viva una ronda de estimación con discusión real y salga con, al menos, cinco historias estimadas.

| Rol | Quién | Qué hace |
|---|---|---|
| Product Owner | Quien tenga esa responsabilidad | Lee cada historia y responde dudas de alcance; **no vota** |
| Scrum Master | Quien tenga esa responsabilidad | Facilita: controla el tiempo, pide que se revele a la vez y que hablen primero el más alto y el más bajo; **no vota** |
| Developers | El resto | Votan en secreto, revelan juntos y explican su carta |
| Secretario | Uno de los Developers, rotativo | Anota la ronda 1, la frase clave de la discusión y la ronda 2 |

1. **(3 min)** Preparen las cartas: papel con 1, 2, 3, 5, 8, 13, 20 para cada Developer (o usen el simulador). Acuerden la **historia de referencia** y su valor.
2. **(15 min)** Para cada historia (3 min máximo): el PO la lee (30 s), los Developers votan en secreto y revelan (30 s); si hay diferencia, explican el más alto y el más bajo (1 min) y se vuelve a votar. Si tras la segunda ronda no hay acuerdo, se toma el valor más alto y se anota la duda.
3. **(4 min)** El Scrum Master lee las historias de **13 o más**: el equipo propone cómo dividirlas.
4. **(3 min)** El secretario lee las **lecciones**: ¿qué supuestos distintos salieron a la luz? ¿Qué requerimiento no funcional se había olvidado?

> [!TIP]
> Nadie defiende su carta por orgullo. El objetivo no es acertar, sino **descubrir qué sabe el otro**. Si alguien votó muy distinto y tenía razón, lo profesional es reconocerlo en voz alta.

## 🆘 ¿Te atascaste?

<details>
<summary><b>No entendemos la diferencia entre puntos y horas</b></summary>

Los **puntos** comparan historias entre sí («HU-04 es más del doble que HU-02») y sirven para ordenar y pronosticar varios Sprints. Las **horas** se usan en las **tareas** del Sprint Backlog para comprobar que el plan de esta semana cabe en la capacidad. No conviertas puntos en horas con una regla fija: en el caso, HU-02 (3 puntos) tiene 4 h de tareas y HU-03 (2 puntos) tiene 2.5 h.
</details>

<details>
<summary><b>La Product Owner quiere meter más historias de las que caben</b></summary>

El Product Owner decide el **orden**; los Developers deciden **cuánto** pueden terminar. La Guía dice que la selección de cuánto trabajo cabe la hacen los Developers, en diálogo con el Product Owner. Muestren la cuenta de la capacidad (por ejemplo, 18 h frente a 17 h planificadas) y propongan un Objetivo del Sprint que se pueda cumplir.
</details>

<details>
<summary><b>Todas nuestras historias son «Must»: ¿cómo las ordenamos?</b></summary>

MoSCoW es un dato de entrada, no el orden. Dentro de las *Must*, ordenen por **dependencias** (¿qué tiene que existir antes?), después por **riesgo** (¿qué conviene aprender o proteger primero?) y por último por **valor**. Escriban cada decisión con su motivo, como lo hizo Ana.
</details>

<details>
<summary><b>Una historia salió de 13 o 20 puntos</b></summary>

Probablemente no cabe en un Sprint. Divídanla como en la semana 8: por regla de negocio (como HU-04 y HU-05), por flujo (camino feliz primero, errores después) o por tipo de dato. Si la división cambia **qué** pide la línea base, hace falta una solicitud de cambio; si solo cambia **cómo** se organiza el trabajo, basta con actualizar las historias y la matriz.
</details>

<details>
<summary><b>Llegó un pedido nuevo en medio del Sprint</b></summary>

Va al **Product Backlog**, no al Sprint Backlog. Durante el Sprint no se hacen cambios que pongan en riesgo el Objetivo del Sprint. Si además cambia el alcance aprobado, registren una solicitud de cambio, como la SC-002: la del caso se aprobó y se ordenó en el puesto 10, **fuera** del Sprint 1.
</details>

<details>
<summary><b>¿Usamos GitHub Projects o Markdown?</b></summary>

Para el curso, la evidencia oficial son los archivos Markdown y CSV del repositorio, porque quedan versionados y se revisan con pull requests. GitHub Projects es una buena **vista de trabajo diario**. Si lo usan, acuerden quién sincroniza el CSV y cuándo (por ejemplo, al cierre de cada Daily).
</details>

## 🏆 Retos por niveles

### 🥉 Básico · Defiende el orden de Ana

Rosa le dice a Ana: *«Quiero el reporte de productos más vendidos (HU-08) antes que el inicio de sesión (HU-09), porque con él decido mis compras»*. Escribe la respuesta de Ana en cinco líneas, usando los tres criterios (valor, dependencias, riesgo), el Objetivo del Producto y el estado de la matriz (*Must* / *Should*). Indica también qué **no** debe hacer Ana.

<details>
<summary>Pista</summary>

HU-08 viene de RF-08 (*Should*) y HU-09 de RF-09 (*Must*). El Objetivo del Producto incluye «decida sus compras con datos», así que el pedido de Rosa tiene valor: Ana debe escucharla y explicarle la decisión, no ignorarla. Lo que Ana no debe hacer es aceptar el cambio de orden solo porque lo pide la patrocinadora, ni meter HU-08 al Sprint en curso.
</details>

### 🥈 Intermedio · La capacidad por persona

Con la tabla de tareas del [Sprint Backlog del Sprint 1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-09/proyecto/05-scrum/sprint-01/sprint-backlog.md), calcula las horas de Carla, Diego y Elena. Cuenta T12 (*en pareja*) para **las dos** personas. Responde: (a) ¿alguien supera sus 6 h?; (b) ¿cuántas horas-persona suma el plan si la pareja cuenta doble?; (c) propón una redistribución de tareas que respete las 6 h por persona, o explica por qué no existe y qué debería cambiar en el plan.

<details>
<summary>Pista</summary>

Agrupa las tareas por responsable y suma. Si las horas-persona superan las 18 h de capacidad, ninguna redistribución alcanza: habría que quitar trabajo (¿qué tarea?), acortar alguna o aceptar el riesgo de forma explícita en la sección *Riesgos del Sprint*. Prueba tus cuentas con la tabla de carga por persona del simulador de Sprint Planning.
</details>

### 🥇 Avanzado · Del Markdown a GitHub Projects

Diseña cómo llevaría el Equipo Puente su Sprint 1 a GitHub: (1) el texto de la *issue* de HU-04 (título, historia, criterios como lista de tareas, requerimientos y enlace a la matriz); (2) los campos personalizados del proyecto (nombre y tipo) para puntos, valor, orden y Sprint; (3) las columnas de la vista de tablero y cómo se hace visible el límite WIP de 3; (4) una regla escrita para que `product-backlog.csv` y el proyecto no se contradigan. Entrégalo como `proyecto/05-scrum/herramientas.md` en tu repositorio.

<details>
<summary>Pista</summary>

Parte de la tabla *Las herramientas sirven a los artefactos* de la Teoría y de las secciones 8 y 9 del proceso Scrum. Para la regla de sincronización, define **quién** (por ejemplo, el Scrum Master o quien mueve la tarjeta), **cuándo** (al cierre de la Daily) y **cuál manda** si hay diferencias (el CSV revisado por pull request).
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Cuál es el compromiso de cada artefacto de Scrum?</b></summary>

Product Backlog → **Objetivo del Producto**; Sprint Backlog → **Objetivo del Sprint**; Increment → **Definición de Terminado**. Cada compromiso da foco y permite medir el avance del artefacto.
</details>

<details>
<summary><b>2. ¿Quién ordena el Product Backlog y quién estima sus elementos?</b></summary>

Lo **ordena** el Product Owner (Ana en el caso), después de escuchar a los interesados. Lo **estiman** los Developers que harán el trabajo (Carla, Diego y Elena); el Product Owner aclara dudas pero no vota.
</details>

<details>
<summary><b>3. En el planning poker de la HU-04 la ronda 1 fue 5 · 13 · 8. ¿Qué se hace?</b></summary>

No se promedia. Explican el voto más alto (Diego, 13: cabecera–detalle y prueba de usabilidad) y el más bajo (Carla, 5: ya existe en LP2), y se vuelve a votar. En el caso, la ronda 2 fue 8 · 8 · 8.
</details>

<details>
<summary><b>4. ¿Cómo decidió el Equipo Puente cuánto trabajo entraba al Sprint 1 si no tenía velocidad histórica?</b></summary>

Con la **capacidad** en horas: 3 Developers × 6 h = 18 h. Eligieron las cuatro primeras historias del Product Backlog (15 puntos), que juntas cumplen el Objetivo del Sprint, y comprobaron que sus 14 tareas sumaban 17 h, dentro de la capacidad.
</details>

<details>
<summary><b>5. Llega la SC-002 (alerta de stock mínimo) cuatro días antes del Sprint 1. ¿Por qué no entra al Sprint 1?</b></summary>

Porque el Product Owner la ordena según su **valor** y sus **dependencias**: HU-13 depende de HU-05 (descuento de stock), que no está en el Sprint 1, y no aporta al Objetivo del Sprint. El comité la aprobó para el Product Backlog, no para el Sprint, *«para no cambiar su Objetivo»*. Quedó en el puesto 10.
</details>

## 🏠 Actividad autónoma (2 h)

**Desarrollo del proyecto del semestre: Product Backlog y Sprint Backlog.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/05-scrum/product-backlog.md` y `product-backlog.csv` con el Objetivo del Producto, todas las historias estimadas y ordenadas, y tres o más decisiones de orden justificadas.
- [ ] `proyecto/05-scrum/estimacion-planning-poker.md` con la historia de referencia y las rondas de **todas** las historias.
- [ ] `proyecto/05-scrum/sprint-01/sprint-backlog.md` con la capacidad, el Objetivo del Sprint, las historias seleccionadas y sus tareas (responsable y horas), sin superar la capacidad total ni la de cada persona.
- [ ] El tablero del Sprint 1 con todas las tareas en *Por hacer* (en el repositorio, en GitHub Projects o en una foto dentro del repositorio).
- [ ] Si hubo un cambio de alcance: la solicitud de cambio, la matriz con su nueva versión y la línea base registrada.
- [ ] Un **pull request** revisado por otro integrante, con el pronóstico del Sprint 1 (historias, puntos y horas) en la descripción.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Nombrar los tres artefactos de Scrum con su compromiso y su responsable.
- [ ] Ordenar un Product Backlog por valor, dependencias y riesgo, y justificar cada decisión.
- [ ] Estimar historias con puntos relativos y planning poker a partir de una historia de referencia.
- [ ] Calcular la capacidad de un Sprint y comprobar que el plan cabe, en total y por persona.
- [ ] Escribir un Objetivo del Sprint concreto y descomponer las historias en tareas de un día o menos.
- [ ] Llevar un cambio aprobado al Product Backlog sin romper el Sprint en curso.
- [ ] Relacionar los artefactos del repositorio con una herramienta como GitHub Issues y GitHub Projects.

**Guarda tu avance:**

```bash
git switch -c semana-09-backlog
git add proyecto/05-scrum/ proyecto/02-requerimientos/ proyecto/03-configuracion/ proyecto/README.md
git commit -m "Forma el Product Backlog estimado y planifica el Sprint 1"
git push -u origin semana-09-backlog   # luego abre el pull request en GitHub
```

Compara con el caso guía: `git diff origin/semana-08 origin/semana-09 -- proyecto/` desde el repositorio del curso.

**La próxima semana:** cerrarás el Sprint 1. Registrarás las Daily Scrum, seguirás el avance con un **burndown**, harás la Sprint Review con la patrocinadora y la Retrospective, y medirás la **velocidad** real para planificar el Sprint 2.
