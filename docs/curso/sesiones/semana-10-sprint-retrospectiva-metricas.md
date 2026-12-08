# Semana 10 · Scrum: sprints, retrospectiva y métricas

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 2. Metodología ágil Scrum | 10 de 16 | 17/05–23/05/2027 | [`semana-09`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-09) | [`semana-10`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-10) | 4 h académicas (2 h teoría + 2 h práctica) + 2 h autónomas |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Escudriñemos nuestros caminos

**Lectura:** Lamentaciones 3:40

**Idea central del pasaje:** En medio de la crisis, el autor invita a examinar con honestidad el propio camino y a volver al Señor. La revisión sincera no es para hundirse en la culpa, sino para corregir el rumbo.

La Sprint Retrospective es el momento en que el equipo escudriña sus caminos: qué funcionó, qué no y qué cambiará en el siguiente Sprint. Las métricas —la velocidad, el gráfico burndown— son un espejo: no mienten, pero tampoco cuentan toda la historia. Un burndown plano durante tres días puede significar pereza, pero también una tarea mal estimada o un compañero que estuvo enfermo. Examinar el camino exige honestidad para mirar los datos sin maquillarlos y misericordia para no convertir la retrospectiva en un juicio. El texto bíblico une ambas cosas: examen sincero y regreso confiado. Un equipo que se revisa así no teme a sus errores, porque sabe que cada Sprint es una nueva oportunidad para mejorar un poco. La meta no es un equipo perfecto, sino uno que aprende.

**Para dialogar:** ¿Te resulta más fácil examinar el trabajo del equipo o tu propio trabajo? ¿Por qué?

**Aplicación práctica:** En la retrospectiva de tu equipo, antes de señalar algo que «hicieron mal los demás», menciona una cosa que tú harás distinto en el próximo Sprint.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Hoy **cierras tu primer Sprint** con evidencias, no con impresiones. Al terminar la sesión, tu equipo tendrá en `proyecto/05-scrum/sprint-01/`:

1. El registro de las **Daily Scrum** del Sprint (`dailies.md`), con los impedimentos y las decisiones de cada día.
2. El acta de la **Sprint Review** (`sprint-review.md`): qué historias cumplen la Definición de Terminado, qué dijo la patrocinadora y cómo cambió el **Product Backlog**.
3. El acta de la **Sprint Retrospective** (`retrospectiva.md`): tablero *Mantener / Mejorar / Probar*, votación, análisis de los **5 porqués** y **acciones de mejora** con responsable.
4. El **reporte de métricas** (`metricas.md` y `burndown.csv`): burndown del Sprint y **velocidad**, con su lectura.

Además, el **Product Backlog** quedará actualizado tras la Review. Con estos archivos completas la evidencia del **producto de la Unidad 2** (avance del proyecto gestionado con Scrum), que sustentarás la próxima semana.

> [!NOTE]
> La semana pasada **planificaste** el Sprint 1 (Product Backlog estimado y Sprint Backlog con su Objetivo del Sprint). Hoy lo **ejecutas, lo inspeccionas y lo adaptas**: los tres pilares del empirismo aplicados a un Sprint completo.

## 🔥 Reto de arranque

Lee este caso (hipotético, pero muy común) y discútelo en grupos de tres durante **8 minutos**:

> Al cerrar el Sprint, tres equipos del mismo salón presentan sus números:
>
> - **Equipo Norte:** «Hicimos **40 puntos**; el Equipo Sur solo hizo 18. Somos el doble de productivos».
> - **Equipo Sur:** «Terminamos 18 puntos, pero tenemos **seis historias al 90 %**. En la práctica hicimos casi 40».
> - **Equipo Este:** muestra un burndown que es una **línea recta perfecta** de 20 a 0. Nadie recuerda haberlo actualizado durante la semana.
> - El docente anuncia: «El próximo Sprint, el equipo con más velocidad gana un punto extra».

1. ¿Se puede decir que el Equipo Norte es «el doble de productivo» que el Sur? ¿Qué tendrías que saber de sus puntos?
2. ¿Cuánta velocidad aporta una historia «al 90 %»? ¿Qué se presenta en la Sprint Review?
3. ¿Qué sospechas del burndown del Equipo Este? ¿Para qué sirve un burndown si nadie lo mira durante el Sprint?
4. ¿Qué crees que pasará con las estimaciones del siguiente Sprint después del anuncio del docente?

> [!TIP]
> Guarda tus respuestas. Al final de la sesión sabrás por qué los puntos de historia son **relativos a cada equipo**, por qué una historia no terminada aporta **cero** puntos, por qué un burndown es una herramienta **del equipo durante el Sprint** y no un informe para el docente, y por qué una métrica que se convierte en meta deja de medir.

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

**Un Sprint es un contenedor de tiempo fijo donde se convierte una idea en un Increment.** Empieza con la Sprint Planning y termina con la Sprint Retrospective. *La Guía de Scrum* (Schwaber y Sutherland, 2020) fija cuatro reglas para lo que pasa **durante** el Sprint:

| Durante el Sprint… | Qué significa en la práctica |
|---|---|
| No se hacen cambios que pongan en peligro el **Objetivo del Sprint** | Una idea nueva de la patrocinadora va al **Product Backlog**, no al Sprint en curso |
| La calidad no disminuye | No se «salta» la verificación para llegar a tiempo |
| El Product Backlog se refina según sea necesario | El refinamiento es continuo, no espera a la Review |
| El alcance puede aclararse y renegociarse con el Product Owner a medida que se aprende más | Si una historia no llega, se conversa con el PO **qué** se sacrifica para proteger el objetivo |

El **Sprint Backlog** es un plan *de y para* los Developers: se actualiza durante todo el Sprint y debe tener el detalle suficiente para inspeccionar el avance en la Daily Scrum. Por eso el Equipo Puente lo descompuso en **tareas con horas**: así puede medir cuánto falta cada día.

**La Daily Scrum inspecciona el avance hacia el Objetivo del Sprint y adapta el plan.** Ya la estudiaste en la semana 8 (15 minutos, para los Developers, sin estructura obligatoria). Hoy importa lo que **deja**: los **impedimentos** visibles y las **decisiones** del día. Un impedimento que se nombra en la Daily y no se resuelve ese día es una señal para la retrospectiva.

**La Sprint Review inspecciona el resultado del Sprint y decide las adaptaciones futuras.** El Scrum Team presenta a los interesados lo que **terminó**, se conversa el avance hacia el Objetivo del Producto y se ajusta el **Product Backlog**. La Guía insiste en que es una **sesión de trabajo**, no una presentación. Y fija una regla dura sobre el Increment:

> Si un elemento del Product Backlog no cumple la **Definición de Terminado**, no puede presentarse en la Sprint Review: **vuelve al Product Backlog** para considerarlo en el futuro (Schwaber y Sutherland, 2020).

**La Sprint Retrospective planifica formas de aumentar la calidad y la efectividad.** El Scrum Team inspecciona cómo le fue con las **personas, las interacciones, los procesos, las herramientas y la Definición de Terminado**; identifica los cambios más útiles y puede llevarlos al Sprint Backlog del siguiente Sprint. **La Retrospective cierra el Sprint.** La Guía no impone técnicas; el curso usa tres que se combinan bien:

| Técnica | Para qué sirve | Cómo se hace | Error frecuente |
|---|---|---|---|
| **Tablero Mantener / Mejorar / Probar** | Recoger datos y opiniones de todos | Cada uno escribe tarjetas en silencio en las tres columnas; se agrupan las repetidas | Llenar «Mejorar» con quejas sobre personas |
| **Votación por puntos** | Elegir **qué** atacar primero | Cada persona reparte un número fijo de puntos (por ejemplo, 4) entre las tarjetas | Querer resolver todo: se ataca lo más votado |
| **5 porqués** | Pasar del síntoma a la **causa raíz** | Se pregunta «¿por qué?» a cada respuesta, unas cinco veces, hasta llegar a algo que el equipo **puede cambiar** | Detenerse en «porque Diego se enfermó»: eso no se puede cambiar |
| **Acciones SMART** | Convertir el análisis en compromiso | Cada acción es específica, medible, alcanzable, relevante y con plazo (Wake, 2003), con **un** responsable y **cómo se verificará** | «Comunicarnos mejor»: no se puede verificar |

El formato *Mantener / Mejorar / Probar* es una de muchas variantes; lo importante no es la plantilla, sino que la retrospectiva termine con **pocas acciones verificables** (una a tres) y que en la siguiente retrospectiva se revise si se cumplieron.

> [!WARNING]
> La retrospectiva analiza el **proceso**, no juzga a las personas. «Diego se enfermó» es un hecho; la pregunta útil es **por qué el equipo no reaccionó a tiempo**. Si una tarjeta señala a alguien, reescríbela como un problema del sistema de trabajo.

**Las métricas son datos para inspeccionar, no notas.** *La Guía de Scrum* no define el burndown ni la velocidad: menciona los burndown, los burnup y los flujos acumulados como **prácticas para pronosticar el progreso** y advierte que no reemplazan el empirismo (Schwaber y Sutherland, 2020). El curso usa dos:

| Métrica | Qué mide | Cómo se calcula | Para qué sirve | Para qué **no** sirve |
|---|---|---|---|---|
| **Burndown del Sprint** | Trabajo restante del Sprint Backlog, día a día | Suma de las horas de las tareas no terminadas al final de cada día, frente a una línea **ideal** que baja recta de la estimación inicial a cero | Detectar a tiempo bloqueos (línea plana), trabajo agregado (línea que sube) o riesgo de no terminar | Evaluar a cada persona ni «demostrar» que se trabajó |
| **Velocidad** | Puntos de historia **terminados** en un Sprint | Suma de los puntos de las historias que cumplen la Definición de Terminado; las no terminadas aportan **0** | **Pronosticar** cuánto cabe en el siguiente Sprint, junto con la capacidad | Ser una meta, un premio o una comparación entre equipos |

**Cómo se lee un burndown:**

- **Real por debajo de la ideal:** el equipo va adelantado (o sobreestimó).
- **Tramo plano:** nadie terminó trabajo ese día: un bloqueo, una ausencia o tareas demasiado grandes.
- **Tramo que sube:** se **agregó** trabajo al Sprint Backlog (o se reestimó al alza).
- **No llega a cero:** quedan tareas; si pertenecen a una historia, esa historia **no** suma velocidad.
- **Línea recta perfecta:** sospecha. Un burndown real tiene irregularidades; uno «perfecto» suele haberse dibujado al final.

**Por qué la velocidad no se compara entre equipos ni se vuelve meta.** Los puntos son una escala **relativa** que cada equipo construye con su propia historia de referencia (en el Equipo Puente, HU-02 = 3 puntos). Los 13 puntos del Equipo Puente y los 13 de otro equipo no miden lo mismo. Y si se premia la velocidad, el camino más corto para «mejorar» es inflar las estimaciones: la métrica sube, el producto no. Usa la velocidad solo **dentro** del equipo y solo para **pronosticar**.

```mermaid
flowchart LR
    SB[("Sprint Backlog<br/>17 h · 14 tareas")] --> DS["Daily Scrum<br/>impedimentos y decisiones"]
    DS -->|"cada día"| BD["Burndown<br/>horas restantes"]
    BD --> DS
    DS --> IN[("Increment<br/>solo lo terminado")]
    IN --> SR["Sprint Review<br/>con Rosa"]
    SR -->|"adapta"| PB[("Product Backlog<br/>actualizado")]
    SR --> RE["Sprint Retrospective<br/>Mantener · Mejorar · Probar"]
    BD -->|"datos"| RE
    RE --> AC["Acciones SMART<br/>AM-01 a AM-03"]
    AC -->|"al siguiente Sprint"| SP["Sprint Planning<br/>Sprint 2"]
    PB --> SP
```

Así se ve el burndown real del Equipo Puente (el mismo bloque que está en su `metricas.md`; GitHub y MkDocs Material reciente dibujan el gráfico `xychart-beta`):

```mermaid
xychart-beta
    title "Burndown del Sprint 1 (horas restantes)"
    x-axis ["Lun 10", "Mar 11", "Mié 12", "Jue 13", "Vie 14", "Sáb 15", "Dom 16", "Cierre"]
    y-axis "Horas" 0 --> 18
    line [17, 14.6, 12.1, 9.7, 7.3, 4.9, 2.4, 0]
    line [17, 14, 11.5, 9.5, 7.5, 4, 1.5, 1.5]
```

La primera línea es la **ideal** y la segunda la **real**. Si tu visor no dibuja el gráfico, mira la tabla del Bloque C o el simulador de la explicación interactiva.

Fuentes y terminología: [fuentes verificadas del curso](../fuentes.md).

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 10:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-10/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-10/index.html`](../../interactivo/semana-10/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

El Equipo Puente cerró su Sprint 1 en la rama `semana-10`. Mira primero qué cambió respecto de la semana anterior:

```bash
git switch semana-10
git diff --stat semana-09 semana-10 -- proyecto
git log --oneline semana-09..semana-10
```

Verás **cuatro commits**, uno por evidencia: *Registra las Daily Scrum del Sprint 1 con sus impedimentos*, *Mide el Sprint 1: burndown y velocidad de 13 puntos*, *Documenta la Sprint Review del Sprint 1 y actualiza el Product Backlog* y *Registra la retrospectiva del Sprint 1 con tres acciones de mejora*. Aparecen cinco archivos nuevos en `proyecto/05-scrum/sprint-01/` y cambian el Product Backlog (`.md` y `.csv`) y el `README.md` del proyecto.

### Bloque A · Lo que se planificó

Abre el [Sprint Backlog del Sprint 1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-10/proyecto/05-scrum/sprint-01/sprint-backlog.md) (semana 9). Es el punto de partida de todo lo demás:

| Campo | Valor |
|---|---|
| Objetivo del Sprint | **Que un vendedor pueda registrar una venta con productos del catálogo y ver su total calculado** |
| Capacidad | 3 Developers × 6 h = **18 h** |
| Pronóstico | 4 historias · **15 puntos** · 17 h de tareas (14 tareas, T01 a T14) |

- [ ] Ubica las cuatro historias y sus puntos: HU-01 (2), HU-02 (3), HU-03 (2) y HU-04 (8).
- [ ] Fíjate en que hay **dos unidades** distintas: los **puntos** estiman el tamaño de cada historia; las **horas** estiman las tareas. La velocidad se mide en puntos y el burndown en horas.
- [ ] Lee el riesgo del Sprint: *«T13 depende de que un vendedor del minimarket pueda venir el sábado 15/05. Plan B: un compañero de otro equipo que no conozca el sistema»*. Un buen Sprint Backlog anticipa lo que puede salir mal.

> [!IMPORTANT]
> **Punto de control A.** Sabes explicar por qué el equipo eligió **15 puntos** sin tener velocidad histórica: las cuatro historias juntas cumplen el Objetivo del Sprint y sus tareas (17 h) caben en la capacidad (18 h).

### Bloque B · Las Daily Scrum: impedimentos y decisiones

Abre [`dailies.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-10/proyecto/05-scrum/sprint-01/dailies.md). El equipo no transcribe lo que dijo cada persona: registra solo **avance, impedimentos, decisiones y horas restantes**.

| Fecha | Duración | Avance hacia el objetivo | Impedimentos | Decisiones | Horas restantes |
|---|:---:|---|---|---|:---:|
| Mié 12/05 | 14 min | T04 terminada; HU-01 verificada (T03); T05 en curso | Carla no sabe si el precio admite 3 decimales | Ana consulta con Rosa: 2 decimales | 11.5 |
| Jue 13/05 | 15 min | T05 y T07 terminadas; T10 en curso | **Diego está enfermo**: T08 (filtro por categoría) detenida | Se aplica el acuerdo de ayuda: Elena tomará T08 si Diego no vuelve el viernes | 9.5 |
| Vie 14/05 | 13 min | T10 terminada; T11 en curso; T12 se hará en pareja el sábado | Diego sigue enfermo; Elena prioriza T06, T13 y T14 | Se protege el Objetivo del Sprint: HU-04 primero, T08 después | 7.5 |

- [ ] **Impedimento 1 (duda del cliente).** Carla no sabe cuántos decimales lleva el precio. ¿Quién resolvió? **Ana**, la Product Owner, consultando a Rosa: es una duda sobre **qué** se construye, no sobre cómo. Se resolvió en menos de un día.
- [ ] **Impedimento 2 (enfermedad).** El jueves Diego enferma y T08 se detiene. La decisión fue **esperar al viernes**. Lee la *Observación del Scrum Master* al final: el acuerdo de ayuda decía «el mismo día».
- [ ] **La decisión del viernes.** Con dos Developers no alcanza para todo: el equipo **protege el Objetivo del Sprint** (HU-04 primero) y deja T08 para después. Es una renegociación del alcance **dentro** del Sprint, no un cambio del objetivo.
- [ ] Revisa el *Avance del fin de semana (sin Daily)*: sábado, T11, T12 en pareja y T06; domingo, la prueba de usabilidad (T13: **1 min 50 s**) y la verificación de HU-04 (T14). Quedan **1.5 h**: T08 y T09 de HU-03.
- [ ] Cuenta las duraciones: ninguna Daily pasó de **15 minutos** (12, 14, 15 y 13).

> [!IMPORTANT]
> **Punto de control B.** Puedes responder: ¿por qué la decisión del viernes («HU-04 primero, T08 después») es correcta en Scrum? (Porque el compromiso del Sprint Backlog es el **Objetivo del Sprint**, no la lista completa de tareas. Sin HU-04 no hay venta; sin el filtro por categoría, el vendedor todavía puede buscar por nombre.)

### Bloque C · El burndown y la velocidad

Abre [`metricas.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-10/proyecto/05-scrum/sprint-01/metricas.md) y su fuente de datos, [`burndown.csv`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-10/proyecto/05-scrum/sprint-01/burndown.csv):

```text
dia,fecha,horas_restantes,horas_ideales
0,2027-05-10,17,17.0
1,2027-05-11,14,14.6
2,2027-05-12,11.5,12.1
3,2027-05-13,9.5,9.7
4,2027-05-14,7.5,7.3
5,2027-05-15,4,4.9
6,2027-05-16,1.5,2.4
7,2027-05-16 (cierre),1.5,0.0
```

| Día | Lun 10 | Mar 11 | Mié 12 | Jue 13 | Vie 14 | Sáb 15 | Dom 16 | Cierre |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Ideal | 17 | 14.6 | 12.1 | 9.7 | 7.3 | 4.9 | 2.4 | 0 |
| Real | 17 | 14 | 11.5 | 9.5 | 7.5 | 4 | 1.5 | 1.5 |

- [ ] **Línea ideal.** Rehaz la cuenta: 17 h ÷ 7 tramos ≈ 2.43 h por tramo. 17 − 2.43 = 14.57 ≈ **14.6**; 17 − 2 × 2.43 = 12.14 ≈ **12.1**…
- [ ] **Lectura por tramos** (sección 3 de `metricas.md`): martes y miércoles la real va **por debajo** (tareas conocidas de LP2); jueves y viernes la pendiente **se aplana** (Diego enfermo) y la real cruza **por encima** de la ideal; el fin de semana baja fuerte; al cierre **no llega a cero**.
- [ ] **Velocidad.** Suma solo las historias terminadas: HU-01 (2) + HU-02 (3) + HU-04 (8) = **13 puntos**. HU-03 aporta **0**, aunque tenga trabajo hecho. Resumen del reporte:

  | Indicador | Pronóstico | Real | Lectura |
  |---|:---:|:---:|---|
  | Historias terminadas | 4 | **3** | HU-03 no cumplió la Definición de Terminado |
  | **Velocidad** (puntos terminados) | 15 | **13** | 87 % del pronóstico; es la base para el Sprint 2 |
  | Horas de tareas completadas | 17 | **15.5** | Quedaron 1.5 h (T08 y T09) |
  | Impedimentos reportados | — | 2 | Duda de decimales (resuelto en 1 día) y enfermedad (2 días) |

- [ ] **Para pensar.** `metricas.md` dice que HU-03 *«tiene el 70 % de sus horas hechas»*. Con el Sprint Backlog, rehaz la cuenta: HU-03 tiene T07 (1 h, hecha), T08 (1 h) y T09 (0.5 h). ¿Qué porcentaje obtienes? Sea cual sea, ¿cambia la velocidad? (No: 70 % o 40 %, una historia no terminada aporta **0**.)
- [ ] Lee la sección 4 del reporte: *«La velocidad no es una nota del equipo ni se compara entre equipos: sirve para **pronosticar** el siguiente Sprint»*.
- [ ] En la explicación interactiva, abre el **simulador de Sprint**, juega un Sprint y luego pulsa **«Ver el Sprint real del caso»** para comparar tu línea con la del Equipo Puente.

> [!IMPORTANT]
> **Punto de control C.** Sabes leer en el burndown **cuándo** se notó el problema (el tramo plano del jueves y viernes) y explicar por qué la velocidad es 13 y no 15 ni 15.5.

### Bloque D · La Sprint Review y el Product Backlog actualizado

Abre [`sprint-review.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-10/proyecto/05-scrum/sprint-01/sprint-review.md). Lunes 17/05/2027, 19:00, 50 minutos, con Rosa.

| Historia | Pts | ¿Terminada? | Evidencia |
|---|:---:|:---:|---|
| HU-01 Registrar categorías | 2 | ✅ | Criterios 1–3 verificados; pull request aprobado |
| HU-02 Registrar productos | 3 | ✅ | Criterios 1–3 verificados; pull request aprobado |
| HU-04 Registrar una venta | 8 | ✅ | Venta de 2 "Leche entera 1 L" + 1 "Pan de molde" = S/ 17.10; prueba de usabilidad del 16/05: 1 min 50 s |
| HU-03 Buscar productos | 2 | ❌ | Búsqueda por nombre lista; **el filtro por categoría (T08) no se terminó** y la historia no cumple la Definición de Terminado |

- [ ] **Objetivo cumplido con una historia sin terminar.** ¿Contradicción? No: el objetivo era que el vendedor registre una venta con productos del catálogo y vea el total. Eso se logró (busca por nombre). Pero HU-03 **no se presenta como terminada**: no se muestra trabajo a medias como si estuviera listo.
- [ ] **Evidencia concreta.** Compara la evidencia de HU-04 con sus criterios de la semana 8: el total **S/ 17.10** es el criterio 1 y **1 min 50 s** (menos de 2 minutos) es el criterio 3 (RNF-04).
- [ ] **Retroalimentación de Rosa.** Tres comentarios, tres tratamientos distintos:

  | Comentario | Tipo | Acción |
  |---|---|---|
  | "El total debería verse más grande: el vendedor lo dicta en voz alta" | Mejora dentro de HU-04 (RF-04) | Se agrega al Sprint 2 como tarea de ajuste; no cambia el alcance |
  | "¿Puede calcular el vuelto?" | Idea nueva | Ana la anota como idea; Rosa decide no pedirla por ahora |
  | "Me gusta que no deje guardar precios negativos" | Validación | — |

  Observa que el vuelto **no** entra al Sprint ni a la línea base: una idea nueva se conversa; si Rosa la pidiera, pasaría por una solicitud de cambio, como la SC-001.

- [ ] **El Product Backlog adaptado.** Abre el [Product Backlog v1.1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-10/proyecto/05-scrum/product-backlog.md) y mira el cambio:

  ```bash
  git diff semana-09 semana-10 -- proyecto/05-scrum/product-backlog.csv
  ```

  | Orden | Historia | Puntos | Estado | Sprint |
  |:---:|---|:---:|---|---|
  | 1 | HU-01 Registrar categorías | 2 | ✅ Terminada | Sprint 1 |
  | 2 | HU-02 Registrar productos | 3 | ✅ Terminada | Sprint 1 |
  | 3 | HU-04 Registrar una venta | 8 | ✅ Terminada | Sprint 1 |
  | 4 | HU-03 Buscar productos | 2 | Pendiente | Sprint 1 (no terminada) |
  | 5 | HU-05 Descontar el stock | 5 | Pendiente | — |

- [ ] Lee *Cambios tras el Sprint 1*: HU-03 **sube al primer lugar de lo pendiente** y **conserva sus 2 puntos**: *«la estimación mide el tamaño de la historia, no lo que falta»*. Total: **Terminados 13 · Pendientes 36** (49 − 13).

> [!IMPORTANT]
> **Punto de control D.** Sabes explicar dos reglas: (1) lo que no cumple la Definición de Terminado **vuelve al Product Backlog** y no se presenta como terminado; (2) una historia no terminada **no se reestima** a «lo que falta» para sumar puntos parciales.

### Bloque E · La retrospectiva: del tablero a las acciones

Abre [`retrospectiva.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-10/proyecto/05-scrum/sprint-01/retrospectiva.md). Lunes 17/05, 20:00, 40 minutos, **sin la patrocinadora**, facilitada por Bruno. Datos de entrada: el burndown y las dailies.

- [ ] **El tablero con votos:**

  | 👍 Mantener | 🔧 Mejorar | 🧪 Probar |
  |---|---|---|
  | La programación en pareja en T12 evitó errores en el cálculo del total (3 votos) | El acuerdo de ayuda se aplicó un día tarde cuando Diego enfermó (**4 votos**) | Revisar el burndown al inicio de cada Daily (2 votos) |
  | Las preguntas a Rosa se resolvieron en menos de un día (2 votos) | Las tareas de verificación quedaron todas para el final del Sprint (3 votos) | Verificar cada criterio apenas termina su tarea, no al final (3 votos) |
  | La Daily nunca pasó de 15 minutos (1 voto) | Se pronosticaron 15 puntos sin velocidad histórica (2 votos) | — |

  Cada tarjeta es un **hecho observable** («se aplicó un día tarde»), no una opinión sobre una persona.

- [ ] **Los 5 porqués** del problema más votado:

  1. ¿Por qué HU-03 no se terminó? Porque T08 quedó detenida dos días.
  2. ¿Por qué quedó detenida? Porque Diego enfermó y nadie la tomó.
  3. ¿Por qué nadie la tomó el jueves? Porque se decidió esperar al viernes.
  4. ¿Por qué se esperó? Porque el acuerdo de ayuda no decía **quién** decide la pareja de apoyo.
  5. ¿Por qué no lo decía? Porque se escribió sin un caso real.

  Fíjate en el paso 2: el análisis **no se detiene** en «Diego enfermó» (no se puede evitar), sino que sigue hasta algo que el equipo **sí** puede cambiar: la redacción de su acuerdo.

- [ ] **Las acciones de mejora:**

  | ID | Acción | Responsable | Cómo se verificará |
  |---|---|---|---|
  | AM-01 | El acuerdo de ayuda ahora dice: "el Scrum Master asigna la pareja de apoyo **en la misma Daily** en que se reporta el bloqueo" | Bruno | En la retrospectiva del Sprint 2: ningún bloqueo dura más de un día |
  | AM-02 | Cada tarea de implementación tiene su verificación inmediatamente después en el tablero | Elena | En el burndown del Sprint 2 no se acumulan horas de verificación al final |
  | AM-03 | El pronóstico del Sprint 2 no supera la velocidad del Sprint 1 (13 puntos) | Ana y Developers | Sprint Backlog del Sprint 2 |

  Revisa cada una con SMART: tiene **un responsable**, un **plazo** (el Sprint 2) y una forma de **verificarla** con datos que el equipo ya produce (burndown, Sprint Backlog).

- [ ] Relaciona cada acción con una tarjeta: AM-01 ← «acuerdo de ayuda tarde» (4 votos); AM-02 ← «verificación al final» (3) y «verificar cada criterio apenas termina» (3); AM-03 ← «15 puntos sin velocidad histórica» (2) y usa la métrica del Bloque C para **pronosticar**.
- [ ] **Para pensar (1).** Compara el paso 4 de los porqués con la sección 10 del [proceso Scrum](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-10/proyecto/05-scrum/proceso-scrum.md#10-acuerdo-de-ayuda): *«Si una tarea está bloqueada **más de un día**, quien la tiene lo dice en la Daily; el Scrum Master asigna a una pareja de apoyo ese mismo día»*. ¿El acuerdo de verdad no decía quién decide? ¿Qué parte del acuerdo pudo hacer que el equipo esperara al viernes?
- [ ] **Para pensar (2).** La Guía dice que los Developers se **autogestionan**: deciden quién hace qué. ¿Es coherente que el Scrum Master **asigne** la pareja de apoyo (AM-01)? Propón una redacción que conserve la rapidez sin quitarle la decisión a los Developers.

> [!IMPORTANT]
> **Punto de control E.** Tu lectura de la retrospectiva permite responder: ¿qué problema se atacó primero y por qué? (El más votado: el acuerdo de ayuda aplicado tarde, con 4 votos.) ¿Cómo sabrá el equipo, dentro de una semana, si AM-01 funcionó? (Si ningún bloqueo dura más de un día.)

## 🚀 Ahora tu proyecto

Repite el taller con el **Sprint 1 de tu equipo**. Tus insumos son el Sprint Backlog que planificaste la semana pasada, el tablero del equipo y las actas de tus Daily.

- [ ] **1. Consolida las Daily** en `proyecto/05-scrum/sprint-01/dailies.md` con la [plantilla de acta de Daily Scrum](../../plantillas/acta-daily.md): fecha, duración, avance hacia el objetivo, impedimentos, decisiones y **horas restantes** de cada día. Si no hubo Daily algún día, dilo (como el *Avance del fin de semana* del caso).
- [ ] **2. Arma el burndown** en `proyecto/05-scrum/sprint-01/burndown.csv` con las columnas `dia,fecha,horas_restantes,horas_ideales`. La ideal baja recta de tu total de horas a 0.
- [ ] **3. Escribe el reporte de métricas** en `proyecto/05-scrum/sprint-01/metricas.md` con la [plantilla de reporte de métricas](../../plantillas/reporte-metricas.md): resumen (pronóstico frente a real), gráfico `xychart-beta`, tabla de respaldo, lectura del gráfico por tramos y uso de las métricas.
- [ ] **4. Calcula la velocidad** contando **solo** las historias que cumplen **todos** los puntos de tu Definición de Terminado.
- [ ] **5. Haz la Sprint Review** con tu patrocinador (o quien lo represente) y llena `proyecto/05-scrum/sprint-01/sprint-review.md` con la primera parte de la [plantilla de acta de Sprint Review y Retrospective](../../plantillas/sprint-review-retrospectiva.md): Increment con evidencia por historia y retroalimentación clasificada (mejora, idea nueva, validación).
- [ ] **6. Actualiza el Product Backlog** (`.csv` y `.md`): estado de cada historia, historias no terminadas reubicadas **con sus puntos originales**, totales terminados y pendientes, y una sección *Cambios tras el Sprint 1*. Sube la versión.
- [ ] **7. Haz la retrospectiva** y llena `proyecto/05-scrum/sprint-01/retrospectiva.md` con la segunda parte de la plantilla: tablero con votos, 5 porqués del problema más votado y **de una a tres acciones SMART** con responsable y forma de verificación.
- [ ] **8. Actualiza el `proyecto/README.md`** con una fila para `05-scrum/sprint-01/`.

> [!TIP]
> Antes de escribir la retrospectiva, úsala en vivo con el **tablero de retrospectiva** de la explicación interactiva: agrega tarjetas, voten por puntos, sigan los 5 porqués y redacten las acciones; al final copia el Markdown y pégalo en `retrospectiva.md`.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo |
|---|---|
| `proyecto/05-scrum/sprint-01/dailies.md` | Una fila por Daily con duración, impedimentos, decisiones y horas restantes |
| `proyecto/05-scrum/sprint-01/burndown.csv` | Una fila por día con horas restantes e ideales, del inicio al cierre |
| `proyecto/05-scrum/sprint-01/metricas.md` | Resumen, burndown (gráfico y tabla), lectura por tramos, velocidad solo con historias terminadas |
| `proyecto/05-scrum/sprint-01/sprint-review.md` | Fecha, asistentes, objetivo y resultado, Increment con evidencia, retroalimentación y cambios al Product Backlog |
| `proyecto/05-scrum/sprint-01/retrospectiva.md` | Técnica, tablero con votos, 5 porqués y de 1 a 3 acciones SMART con responsable |
| `proyecto/05-scrum/product-backlog.csv` y `.md` | Estados actualizados, totales terminados y pendientes, nueva versión |

## 🤝 Dinámica de equipo: "La retro de 25 minutos" (25 min)

**Objetivo:** que tu equipo haga una retrospectiva real del Sprint 1, con datos, sin culpables y con acciones que se puedan verificar.

| Rol | Quién | Qué hace |
|---|---|---|
| Facilitador | El Scrum Master | Explica la técnica, da la palabra y cuida que se hable de procesos, no de personas |
| Guardián del tiempo | 1 integrante | Avisa al terminar cada paso |
| Relator | 1 integrante | Escribe el tablero, los porqués y las acciones (en papel, pizarra o en el tablero interactivo) |
| Participantes | Todo el Scrum Team (sin el patrocinador) | Escriben tarjetas, votan y proponen acciones |

1. **(3 min) Datos.** El facilitador muestra el burndown y la lista de impedimentos de las Daily. Nadie opina todavía.
2. **(5 min) Tarjetas en silencio.** Cada persona escribe al menos una tarjeta en cada columna: *Mantener*, *Mejorar*, *Probar*.
3. **(3 min) Agrupar.** El relator lee las tarjetas y junta las repetidas.
4. **(3 min) Votar.** Cada persona reparte **4 puntos** entre las tarjetas de *Mejorar* (puede poner varios en la misma).
5. **(6 min) 5 porqués.** Con la tarjeta más votada, el equipo pregunta «¿por qué?» hasta llegar a una causa que **pueda cambiar**.
6. **(5 min) Acciones.** Redacten de una a tres acciones SMART con responsable y cómo se verificará. El facilitador lee el resultado final.

> [!TIP]
> Empiecen la próxima retrospectiva revisando las acciones de esta. Una acción que nadie revisa es una promesa, no una mejora.

## 🆘 ¿Te atascaste?

<details>
<summary><b>No terminamos ninguna historia: ¿nuestra velocidad es cero?</b></summary>

Sí, y es un dato valioso, no un fracaso que haya que maquillar. Revisa en la retrospectiva por qué: ¿historias demasiado grandes?, ¿todo «en curso» a la vez?, ¿verificación al final? Para el siguiente Sprint, elige menos historias, más pequeñas, y termina una antes de empezar la siguiente. No cuentes puntos parciales.
</details>

<details>
<summary><b>Nuestro burndown sube en vez de bajar</b></summary>

Significa que **agregaron** trabajo al Sprint Backlog o reestimaron al alza. No lo escondas: anota en la lectura del gráfico qué tareas se agregaron y por qué. Si el trabajo nuevo vino de una idea del patrocinador, la pregunta para la retrospectiva es por qué no fue al **Product Backlog** a través del Product Owner.
</details>

<details>
<summary><b>No anotamos las horas restantes cada día</b></summary>

Reconstrúyelas con honestidad a partir de las actas de las Daily, los commits y los pull requests (`git log --since="2027-05-10" --until="2027-05-17" --oneline`) y escribe en `metricas.md` que el burndown se reconstruyó. Agrega una acción en la retrospectiva: «Actualizar las horas restantes al final de cada Daily».
</details>

<details>
<summary><b>La retrospectiva se convirtió en una sesión de quejas contra un compañero</b></summary>

Detengan el paso y reescriban la tarjeta como un problema del proceso: «Carla no revisa los pull requests» se convierte en «Los pull requests esperan más de un día sin revisor». El facilitador puede recordar el valor de **respeto** de Scrum. Si el conflicto es personal y serio, se trata aparte, con el Scrum Master, no en la retrospectiva.
</details>

<details>
<summary><b>Nuestro patrocinador no pudo asistir a la Sprint Review</b></summary>

Hagan la Review con quien lo represente (el Product Owner presenta el Increment a otro interesado) y envíen al patrocinador un video corto o una demostración grabada con las preguntas concretas que necesitan responder. Anoten en el acta quién asistió y cómo se recogió la retroalimentación.
</details>

<details>
<summary><b>El gráfico <code>xychart-beta</code> no se dibuja</b></summary>

Revisa que el bloque de código esté marcado como `mermaid`, que la primera línea sea `xychart-beta`, que las etiquetas del eje x vayan entre comillas dobles y que cada `line [...]` tenga **tantos valores como etiquetas** en el eje x. Si tu visor no soporta el gráfico, la tabla de respaldo en el mismo archivo basta como evidencia.
</details>

## 🏆 Retos por niveles

### 🥉 Básico · Lee tres burndowns

Dibuja a mano (o con el simulador) estos tres burndowns de un Sprint de 20 h y 5 días, y escribe una lectura de dos líneas para cada uno: (a) 20, 16, 16, 16, 8, 0; (b) 20, 17, 19, 15, 10, 6; (c) 20, 16, 12, 8, 4, 0.

<details>
<summary>Pista</summary>

En (a) busca el tramo **plano**: ¿qué pudo pasar esos días? En (b) busca el tramo que **sube** y el final que **no llega a cero**. En (c) pregúntate si es demasiado perfecto: ¿se actualizó cada día o se dibujó al final?
</details>

### 🥈 Intermedio · Acciones que sí se pueden verificar

Reescribe estas acciones de retrospectiva como acciones SMART con responsable y forma de verificación, usando datos del Equipo Puente: (a) «Comunicarnos mejor»; (b) «Probar más»; (c) «Estimar mejor».

<details>
<summary>Pista</summary>

Compara con AM-01, AM-02 y AM-03. Cada acción debe decir **qué** cambia exactamente, **quién** la impulsa y **qué dato** del siguiente Sprint (Daily, burndown, Sprint Backlog) mostrará si se cumplió.
</details>

### 🥇 Avanzado · Pronostica el Sprint 2

Con la velocidad del Sprint 1 (13 puntos), la capacidad de 18 h, la acción AM-03 y el Product Backlog v1.1 (HU-03 primero, luego HU-05, HU-09, HU-10…), propón qué historias entrarían al Sprint 2 del Equipo Puente y un Objetivo del Sprint coherente con el objetivo tentativo del Charter (*«Venta completa con stock y seguridad»*). Justifica por qué tu pronóstico no supera la velocidad y qué harías con la tarea de ajuste del total pedida por Rosa.

<details>
<summary>Pista</summary>

Suma en orden: HU-03 (2) + HU-05 (5) + HU-09 (5) = 12; ¿cabe HU-10 (3)? Recuerda que HU-03 solo tiene 1.5 h pendientes pero **conserva** sus 2 puntos. Pregúntate también si un objetivo de «stock y seguridad» es **un** objetivo o dos. La propuesta es tuya: el Sprint 2 real del caso lo verás la próxima semana.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Cuál es la velocidad del Sprint 1 del Equipo Puente y por qué no es 15?</b></summary>

**13 puntos**: HU-01 (2) + HU-02 (3) + HU-04 (8). Se pronosticaron 15, pero HU-03 (2 puntos) no cumplió la Definición de Terminado porque faltó el filtro por categoría (T08) y su verificación (T09). Una historia no terminada aporta **0** puntos, aunque tenga horas hechas.
</details>

<details>
<summary><b>2. ¿Qué se inspecciona en la Sprint Review y qué se inspecciona en la Sprint Retrospective?</b></summary>

En la **Review**, el **Increment** (el resultado del Sprint) junto con los interesados; sale un **Product Backlog** adaptado. En la **Retrospective**, el **proceso**: personas, interacciones, procesos, herramientas y Definición de Terminado; salen **acciones de mejora** para el siguiente Sprint. La Retrospective cierra el Sprint.
</details>

<details>
<summary><b>3. En el burndown del caso, ¿qué indica el tramo del jueves y el viernes?</b></summary>

La pendiente se **aplana** (de 9.5 a 7.5 h) y la línea real cruza **por encima** de la ideal: el equipo terminó menos trabajo porque Diego estaba enfermo y T08 quedó detenida. Es la señal que el burndown da **durante** el Sprint para reaccionar, no solo al final.
</details>

<details>
<summary><b>4. ¿Por qué el análisis de los 5 porqués no se detuvo en «porque Diego enfermó»?</b></summary>

Porque una enfermedad no se puede evitar ni es una causa que el equipo controle. El objetivo es llegar a una causa que el equipo **pueda cambiar**: el acuerdo de ayuda no dejaba claro quién decide la pareja de apoyo ni cuándo. De ahí sale la acción AM-01.
</details>

<details>
<summary><b>5. Otro equipo del salón tiene una velocidad de 25 puntos. ¿El Equipo Puente (13) debe proponerse alcanzarla?</b></summary>

No. Los puntos son una escala **relativa** que cada equipo construye con su propia historia de referencia, así que no se comparan entre equipos. Además, si la velocidad se vuelve meta, lo más fácil es inflar las estimaciones. La velocidad sirve solo para que **el mismo equipo pronostique** su siguiente Sprint (AM-03).
</details>

## 🏠 Actividad autónoma (2 h)

**Desarrollo del proyecto del semestre: cierre del Sprint 1 con análisis de indicadores.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/05-scrum/sprint-01/dailies.md` con **todas** las Daily del Sprint y las horas restantes de cada día.
- [ ] `proyecto/05-scrum/sprint-01/burndown.csv` y `metricas.md` con el gráfico `xychart-beta`, la tabla de respaldo y una **lectura por tramos** de al menos tres observaciones.
- [ ] La **velocidad** calculada solo con historias terminadas y una oración sobre cómo la usarán para pronosticar el Sprint 2.
- [ ] `proyecto/05-scrum/sprint-01/sprint-review.md` con evidencia concreta por historia (datos de prueba, tiempos medidos, pull requests).
- [ ] `proyecto/05-scrum/sprint-01/retrospectiva.md` con el tablero votado, los 5 porqués y de una a tres acciones SMART.
- [ ] El **Product Backlog** actualizado (`.csv` y `.md`) con su nueva versión.
- [ ] Un **pull request** revisado por otro integrante, con un resumen de los indicadores en la descripción (velocidad, horas completadas, impedimentos).

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Registrar las Daily Scrum con impedimentos, decisiones y horas restantes.
- [ ] Construir y leer un burndown: tramos planos, que suben y que no llegan a cero.
- [ ] Calcular la velocidad contando solo historias que cumplen la Definición de Terminado.
- [ ] Conducir una Sprint Review que inspecciona el Increment y adapta el Product Backlog.
- [ ] Facilitar una retrospectiva con *Mantener / Mejorar / Probar*, votación por puntos y 5 porqués.
- [ ] Redactar acciones de mejora SMART con responsable y forma de verificación.
- [ ] Explicar por qué la velocidad no es una meta ni se compara entre equipos.

**Guarda tu avance:**

```bash
git switch -c semana-10-cierre-sprint-01
git add proyecto/05-scrum/ proyecto/README.md
git commit -m "Cierra el Sprint 1: dailies, review, retrospectiva y métricas"
git push -u origin semana-10-cierre-sprint-01   # luego abre el pull request en GitHub
```

Compara con el caso guía: `git diff origin/semana-09 origin/semana-10 -- proyecto/` desde el repositorio del curso.

**La próxima semana:** es la **evaluación de la Unidad 2**: un examen de caso práctico y la **exposición del avance** de tu proyecto con los artefactos y evidencias Scrum (Product Backlog, Sprint Backlog, Daily, Review, Retrospective y métricas). Llega con tu Sprint 1 cerrado y tu Sprint 2 en marcha.
