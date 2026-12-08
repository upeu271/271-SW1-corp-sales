# Semana 7 · Fundamentos ágiles: Scrum, Kanban y XP

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 2. Metodología ágil Scrum | 7 de 16 | 26/04–02/05/2027 | [`semana-06`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-06) | [`semana-07`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-07) | 4 h académicas (2 h teoría + 2 h práctica) + 2 h autónomas |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Mejores son dos que uno

**Lectura:** Eclesiastés 4:9-12

**Idea central del pasaje:** El Predicador observa que dos personas trabajando juntas rinden más que una sola: si una cae, la otra la levanta, y un cordón de tres hilos no se rompe con facilidad. La colaboración multiplica la fuerza y protege de la caída.

El Manifiesto Ágil empieza valorando a los individuos y sus interacciones por encima de los procesos y las herramientas. No desprecia los procesos: recuerda que el software lo hacen personas que conversan, se equivocan y se ayudan. Scrum, Kanban y XP son formas distintas de organizar esa colaboración: Scrum con ciclos de duración fija, Kanban con un flujo continuo y límites al trabajo en curso, XP con prácticas técnicas como la programación en pareja, que es literalmente «dos mejor que uno». Elegir un proceso para tu equipo no es copiar una moda; es decidir cómo se van a levantar unos a otros cuando alguien se atrase, cuando un requerimiento cambie o cuando el trabajo pese más de lo esperado. El cordón de tres hilos es tu equipo bien organizado.

**Para dialogar:** ¿En qué momento del semestre pasado alguien te «levantó» en un trabajo grupal? ¿Qué hizo exactamente?

**Aplicación práctica:** Al definir tu proceso Scrum, agrega un acuerdo explícito sobre cómo pedirán ayuda cuando una tarea se bloquee.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Empieza la **Unidad 2: Metodología ágil Scrum**. Al terminar la sesión, tu equipo tendrá una carpeta nueva, `proyecto/05-scrum/`, con **dos artefactos**:

1. La **comparación de Scrum, Kanban y XP** aplicada a tu proyecto: criterios con peso, puntajes de 1 a 5 y una decisión justificada con números.
2. El **documento del proceso de desarrollo**: el marco que usará tu equipo (Scrum), cómo vive cada pilar, quién tiene cada responsabilidad, el calendario de eventos, los artefactos, la **Definición de Terminado** y las prácticas que adoptan de XP y de Kanban.

Hasta ahora el Charter decía *qué* se va a construir. Desde hoy, el equipo escribe **cómo va a trabajar** para construirlo. Es tu primera evidencia de las áreas *Software Engineering Process* (KA 10) y *Software Engineering Models and Methods* (KA 11) de SWEBOK.

## 🔥 Reto de arranque

Lee este caso (hipotético, pero muy frecuente) y discútelo en grupos de tres durante **7 minutos**:

> Un equipo de cuatro estudiantes dice que "trabaja con Scrum". Al final de su segundo Sprint:
>
> - El tablero tiene **11 tarjetas** en la columna *En curso* y solo **una** en *Terminado*.
> - La "Daily" dura 50 minutos porque se discuten los detalles técnicos de cada tarea.
> - Cada integrante dice que su parte "está al 90 %", pero nada se puede mostrar al cliente.
> - El módulo de ventas falló en la demostración: nadie lo había probado junto con el de inventario.
> - Nadie sabe quién decide qué se hace primero, así que cada uno elige lo que le gusta.

1. ¿Qué problema se resolvería **limitando** cuántas tarjetas pueden estar en curso al mismo tiempo?
2. ¿Qué **evento** de Scrum se está desvirtuando y cuál es su duración máxima?
3. ¿Qué **práctica técnica** habría evitado que dos módulos fallaran juntos en la demostración?
4. ¿Qué **responsabilidad** de Scrum falta, y quién debería tenerla?

> [!TIP]
> Acabas de usar, sin nombrarlos, los tres enfoques de hoy: el **límite de trabajo en curso** viene de **Kanban**; la Daily Scrum de 15 minutos y el Product Owner vienen de **Scrum**; la **integración continua** viene de **XP**. Hoy aprenderás que no son rivales: un buen equipo los combina con criterio.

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

### El punto de partida: el Manifiesto Ágil

**En 2001, un grupo de desarrolladores firmó el *Manifiesto por el Desarrollo Ágil de Software*.** No es un método: es una declaración de valores y principios que comparten Scrum, Kanban (en su uso en software), XP y muchos otros enfoques. Sus **cuatro valores** dicen que, al desarrollar software, se valora:

| Más… | …que |
|---|---|
| **Individuos e interacciones** | procesos y herramientas |
| **Software funcionando** | documentación extensiva |
| **Colaboración con el cliente** | negociación contractual |
| **Respuesta ante el cambio** | seguir un plan |

Y el manifiesto aclara: *aunque valoramos los elementos de la derecha, valoramos más los de la izquierda*. Ágil **no** significa "sin documentación ni plan": el Equipo Puente tiene Charter, EDT y línea base, y sigue siendo ágil.

**Los doce principios** bajan esos valores a la práctica. Resumidos con nuestras palabras (lee el texto oficial en las [fuentes del curso](../fuentes.md)):

| N.º | Idea central del principio | Dónde lo verás en el curso |
|:---:|---|---|
| 1 | Satisfacer al cliente con entregas tempranas y continuas de software con valor | Un Increment por Sprint |
| 2 | Aceptar cambios en los requerimientos, incluso tarde | SC-001 (semana 3) |
| 3 | Entregar software funcionando con frecuencia, prefiriendo periodos cortos | Sprints de una semana |
| 4 | Negocio y desarrolladores trabajan juntos a diario | Ana (PO) se reúne con Rosa cada semana |
| 5 | Construir proyectos en torno a personas motivadas, con apoyo y confianza | Acta del equipo (semana 1) |
| 6 | La conversación cara a cara es la forma más eficaz de comunicar | Daily Scrum |
| 7 | El software funcionando es la medida principal de progreso | Definición de Terminado |
| 8 | Ritmo sostenible que se pueda mantener indefinidamente | 6 h por semana por integrante (Charter) |
| 9 | Atención continua a la excelencia técnica y al buen diseño | Prácticas de XP |
| 10 | Simplicidad: maximizar el trabajo que **no** se hace | Priorización Must/Should/Could |
| 11 | Las mejores arquitecturas, requerimientos y diseños emergen de equipos autoorganizados | Developers que deciden el *cómo* |
| 12 | A intervalos regulares, el equipo reflexiona y ajusta su comportamiento | Sprint Retrospective |

### Scrum: un marco de trabajo empírico

**Scrum es un marco de trabajo liviano** para generar valor mediante soluciones adaptativas a problemas complejos (Schwaber y Sutherland, 2020). Se apoya en el **empirismo** —el conocimiento viene de la experiencia y se decide con base en lo observado— y en el pensamiento *lean*, que busca reducir el desperdicio. Es deliberadamente incompleto: dice qué roles, eventos y artefactos existen, pero **no** cómo programar ni cómo probar.

| Pilar empírico | Qué exige | Si falta… |
|---|---|---|
| **Transparencia** | Que el trabajo y el progreso sean visibles para quienes lo hacen y para quienes lo reciben | Se inspecciona algo engañoso y se decide mal |
| **Inspección** | Revisar con frecuencia los artefactos y el avance hacia los objetivos | Los problemas se descubren al final |
| **Adaptación** | Ajustar en cuanto algo se desvía de lo aceptable | La inspección no sirve para nada |

Los **cinco valores** de Scrum son **compromiso, foco, franqueza, respeto y coraje**. Sin ellos, los eventos se vuelven trámites: una Daily en la que nadie admite que está bloqueado no es inspección, es teatro.

En resumen (la semana 8 profundiza en roles y eventos):

- **Responsabilidades:** Product Owner, Scrum Master y Developers forman un solo **Scrum Team**, sin subequipos ni jerarquías.
- **Eventos:** el **Sprint** (de un mes o menos) contiene a la Sprint Planning, la Daily Scrum, la Sprint Review y la Sprint Retrospective.
- **Artefactos y compromisos:** Product Backlog → Objetivo del Producto; Sprint Backlog → Objetivo del Sprint; Increment → Definición de Terminado.

| Evento | Duración máxima (Sprint de un mes) | Equivalente proporcional para un Sprint de una semana |
|---|:---:|:---:|
| Sprint Planning | 8 h | 2 h |
| Daily Scrum | 15 min | 15 min (no cambia) |
| Sprint Review | 4 h | 1 h |
| Sprint Retrospective | 3 h | 45 min |

> [!NOTE]
> La Guía de Scrum fija los máximos para un Sprint de un mes y dice que en Sprints más cortos los eventos suelen ser más cortos. La columna de la derecha es la **proporción** que usa el caso guía; no es una cifra de la Guía.

### Kanban: gestionar el flujo

**Kanban es un método para gestionar y mejorar el flujo del trabajo** de forma evolutiva, partiendo de lo que el equipo ya hace (Anderson, 2010). No prescribe roles ni iteraciones. Sus prácticas centrales son:

1. **Visualizar el flujo de trabajo.** Un tablero con una columna por etapa (*Por hacer → En curso → En revisión → Terminado*) y una tarjeta por elemento de trabajo. Lo que no se ve, no se gestiona.
2. **Limitar el trabajo en curso** (*Work In Progress*, WIP). Cada columna tiene un número máximo de tarjetas. Cuando está llena, nadie "empuja" trabajo nuevo: se **jala** (*pull*) solo cuando se libera capacidad. El límite obliga a **terminar antes de empezar**.
3. **Gestionar el flujo.** Se mide cuánto tarda una tarjeta desde que se empieza hasta que se termina (**tiempo de ciclo**) y cuántas se terminan por unidad de tiempo (**throughput** o rendimiento). El diagrama de flujo acumulado muestra dónde se forman las colas.

A esto se suma hacer **explícitas las políticas** del proceso (por ejemplo, qué significa que una tarjeta pase a *Terminado*) y mejorar de forma colaborativa.

**¿Por qué limitar el WIP acelera?** Con el mismo ritmo de salida, más trabajo en curso significa que cada tarjeta espera más (relación conocida como *ley de Little*). Además, cada cambio de tarea cuesta tiempo de concentración. Lo comprobarás en el simulador de la explicación interactiva.

### XP: excelencia técnica

**Extreme Programming (XP) es un conjunto de valores, principios y prácticas de ingeniería** para equipos de software (Beck y Andres, 2004). Donde Scrum calla —cómo se programa y cómo se prueba—, XP habla.

- **Valores:** comunicación, simplicidad, retroalimentación, coraje y respeto.
- **Algunas prácticas primarias** de la segunda edición: sentarse juntos, equipo completo, espacio de trabajo informativo, trabajo energizado (ritmo sostenible), **programación en pareja**, historias, ciclo semanal, ciclo trimestral, holgura, *build* de diez minutos, **integración continua**, **programación con la prueba primero** y diseño incremental.

| Práctica de XP | Qué es | Qué riesgo reduce |
|---|---|---|
| Programación en pareja | Dos personas, un teclado: una escribe, la otra revisa y piensa en el diseño | Errores en código crítico; conocimiento concentrado en una sola persona |
| Integración continua | Integrar los cambios varias veces al día y ejecutar las pruebas automáticas en cada integración | "En mi máquina funcionaba"; módulos que fallan al juntarse |
| Prueba primero (TDD) | Escribir la prueba automática antes del código que la hace pasar | Código sin pruebas; requerimientos ambiguos |
| Diseño incremental | Mejorar el diseño un poco cada día (refactorización) en lugar de todo al inicio | Diseños que no aguantan el cambio |

> [!NOTE]
> Algunos textos usan los nombres de la primera edición de XP, como *cliente en el sitio*, *juego de la planificación* o *velocidad del proyecto*. En la segunda edición (la que cita el curso), esas ideas aparecen como *equipo completo*, *participación real del cliente* y los ciclos semanal y trimestral.

### Tres enfoques que se combinan

| | Scrum | Kanban | XP |
|---|---|---|---|
| **Pregunta que responde** | ¿Cómo organizamos el trabajo en ciclos para inspeccionar y adaptar? | ¿Cómo hacemos fluir el trabajo sin atascos? | ¿Cómo construimos software de calidad técnica? |
| **Ritmo** | Sprints fijos de un mes o menos | Flujo continuo | Ciclo semanal |
| **Lo que aporta al Equipo Puente** | Marco principal | Límite WIP en el tablero | Pareja e integración continua |

Elegir un proceso es una **decisión de ingeniería**, no de gusto: por eso el caso guía compara con criterios ponderados. En SWEBOK, definir y adaptar el proceso del equipo pertenece a *Software Engineering Process* (KA 10), y los métodos ágiles se estudian en *Software Engineering Models and Methods* (KA 11).

```mermaid
flowchart TD
    M["Manifiesto Ágil<br/>4 valores · 12 principios"] --> S["Scrum<br/>pilares, valores, eventos"]
    M --> K["Kanban<br/>visualizar, limitar WIP, flujo"]
    M --> X["XP<br/>valores y prácticas técnicas"]
    S -->|"marco principal"| P["Proceso del Equipo Puente<br/>proceso-scrum.md"]
    K -->|"tablero con WIP 3"| P
    X -->|"pareja + integración continua"| P
    C["Comparación ponderada<br/>Scrum 48 · XP 43 · Kanban 32"] --> P
    P --> D["Definición de Terminado v1.0<br/>levanta OB-06"]
```

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 7:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-07/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-07/index.html`](../../interactivo/semana-07/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

El Equipo Puente abrió la Unidad 2 en la rama `semana-07`. Mira primero qué cambió respecto de la semana 6:

```bash
git switch semana-07
git diff --stat semana-06 semana-07 -- proyecto
git log --oneline semana-06..semana-07
```

Verás **4 archivos** tocados y **4 commits**: la comparación, el proceso, la actualización del riesgo R-05 y… una corrección: *"Corrige el puntaje ponderado de XP en la comparación (43, no 42)"*. Ese commit es la primera lección del día: **las cuentas se rehacen**, y un error se corrige con un commit visible, no se esconde.

### Bloque A · La comparación ponderada

Abre [`proyecto/05-scrum/comparativa-scrum-kanban-xp.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-07/proyecto/05-scrum/comparativa-scrum-kanban-xp.md).

- [ ] Lee la sección 1: el equipo parte de los **cuatro valores del Manifiesto Ágil** y aclara que no niega el valor de procesos, documentación, contratos y planes.
- [ ] Lee la tabla de la sección 2 y ubica las tres diferencias que más pesan: el **ritmo** (Sprints fijos, flujo continuo, iteraciones semanales), los **roles** (Scrum los define, Kanban no) y las **prácticas técnicas** (solo XP las prescribe).
- [ ] Revisa la fila *Ante un cambio urgente*. Compárala con lo que pasó en la semana 3 con SC-001: ¿qué habría hecho cada enfoque?
- [ ] **Rehaz las tres sumas** de la evaluación (sección 3):

  | Necesidad del proyecto | Peso | Scrum | Kanban | XP |
  |---|:---:|:---:|:---:|:---:|
  | Revisar avances con la patrocinadora en fechas fijas | 3 | 5 | 2 | 4 |
  | Roles claros para un equipo de estudiantes | 3 | 5 | 2 | 3 |
  | Pocas horas por semana y tareas que se bloquean | 2 | 3 | 5 | 3 |
  | Calidad técnica en las operaciones de venta | 2 | 2 | 2 | 5 |
  | Evidencias para la evaluación del curso | 2 | 5 | 3 | 3 |
  | **Puntaje ponderado** | | **48** | **32** | **43** |

  - Kanban: 3·2 + 3·2 + 2·5 + 2·2 + 2·3 = 6 + 6 + 10 + 4 + 6 = **32**.
  - XP: 3·4 + 3·3 + 2·3 + 2·5 + 2·3 = 12 + 9 + 6 + 10 + 6 = **43**.

- [ ] Observa que **Kanban gana** en la necesidad *"Pocas horas por semana y tareas que se bloquean"* (5) y **XP gana** en *"Calidad técnica en las operaciones de venta"* (5). Por eso la decisión de la sección 4 no es "solo Scrum": toma lo mejor de cada uno.

> [!IMPORTANT]
> **Punto de control A.** Sabes reproducir los tres puntajes (48, 32 y 43) y explicar por qué el equipo adoptó prácticas de Kanban y XP aunque perdieron: cada uno es el mejor en **una** necesidad concreta del proyecto. Prueba en el comparador interactivo qué peso tendría que tener la calidad técnica para que XP supere a Scrum.

### Bloque B · El proceso: por qué Scrum, pilares y valores

Abre [`proyecto/05-scrum/proceso-scrum.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-07/proyecto/05-scrum/proceso-scrum.md). Su tabla inicial dice que se basa en *La Guía de Scrum*, en la [sección 16 del Charter v1.2](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-07/proyecto/04-charter/project-charter.md#16-marco-de-trabajo-scrum-previsto) y en la comparación.

- [ ] Lee la sección 1, *Por qué Scrum*. Encuentra las tres razones del proyecto: requerimientos que **ya cambiaron** (SC-001), una patrocinadora que quiere **ver avances frecuentes** y un equipo con **pocas horas** por semana.
- [ ] Lee la sección 3. Cada pilar tiene una práctica **observable**:

  | Pilar (Guía 2020) | Cómo lo aplica el Equipo Puente |
  |---|---|
  | Transparencia | Backlogs y tablero públicos en el repositorio; burndown actualizado cada día |
  | Inspección | Daily Scrum, Sprint Review con la patrocinadora y revisión de cada pull request |
  | Adaptación | Cada retrospectiva produce al menos una mejora que entra en el siguiente Sprint Backlog |

- [ ] Ubica el acuerdo que convierte el valor **franqueza** en una regla verificable: *"si una tarea está bloqueada más de un día, se dice en la Daily"*.
- [ ] Mira el diagrama Mermaid de la sección 2 (*Flujo del Sprint*): las dos flechas de vuelta son la **adaptación** en acción: la Review alimenta el Product Backlog y la Retrospective mejora la siguiente Planning.

> [!IMPORTANT]
> **Punto de control B.** Puedes decir, para cada pilar, **qué evidencia** buscaría un auditor en el repositorio del Equipo Puente (por ejemplo, para Adaptación: una mejora de la retrospectiva que aparece como elemento del siguiente Sprint Backlog).

### Bloque C · Responsabilidades y calendario

- [ ] Lee la sección 4. La columna más útil es **No hace**:

  | Responsabilidad | Integrante | Decide | No hace |
  |---|---|---|---|
  | Product Owner | Ana | El orden del Product Backlog y si un elemento del Increment se acepta | Asignar tareas a los Developers |
  | Scrum Master | Bruno | Cómo facilitar los eventos y a quién escalar un impedimento | Decidir el alcance ni dar órdenes técnicas |
  | Developers | Carla, Diego, Elena | Cómo convertir el Sprint Backlog en un Increment terminado | Cambiar el Objetivo del Sprint sin hablar con el PO |

- [ ] Recuerda lo que fijó el Charter (sección 16.1): **Rosa no es parte del Scrum Team**; es la principal interesada y participa en la Sprint Review.
- [ ] Lee la sección 5 y verifica las duraciones contra la tabla de la teoría: Planning **2 h**, Daily **15 min**, Review **1 h**, Retrospective **45 min**, todas proporcionales a un Sprint de **una semana** (Charter, sección 16.3).
- [ ] Observa el orden del lunes: **Review (19:00) → Retrospective (20:00) → Planning (20:45)**. Se cierra un Sprint y se abre el siguiente en la misma sesión de clase.

> [!IMPORTANT]
> **Punto de control C.** Sabes responder: si Rosa le pide directamente a Diego "agrégame un botón de descuento para mañana", ¿qué hace Diego según el proceso? (Lo lleva a Ana, la Product Owner: ella decide si entra al Product Backlog y en qué orden; los Developers no cambian el Objetivo del Sprint por su cuenta.)

### Bloque D · Artefactos y Definición de Terminado

- [ ] Lee la sección 6: el Product Backlog vivirá en `proyecto/05-scrum/product-backlog.csv` **desde la semana 9**, y cada Sprint tendrá su carpeta `sprint-NN/`. Hoy el equipo solo define **dónde** vivirán.
- [ ] Compara la Definición de Terminado **preliminar** del Charter (sección 16.2) con la **v1.0** de la sección 7 del proceso:

  | Charter v1.2 (preliminar) | Proceso v1.0 (verificable) |
  |---|---|
  | "revisado por otro integrante con un pull request aprobado" | El cambio entró a `main` por un pull request aprobado por otro integrante |
  | "criterios de aceptación verificados" | Todos sus criterios de aceptación se verificaron **y la evidencia está en el repositorio** |
  | "documentación actualizada" | La **matriz de requerimientos y los diagramas** afectados están actualizados |
  | "sin defectos críticos abiertos" | No hay defectos **críticos ni altos** abiertos asociados |
  | — | **El Product Owner lo revisó en la Sprint Review** (nuevo) |

- [ ] Relaciónalo con la observación **OB-06** del [guion de sustentación](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-07/proyecto/04-charter/guion-sustentacion-u1.md): *"La Definición de Terminado es preliminar: deberá revisarse al definir el proceso Scrum"*. La sección 7 la levanta.

> [!IMPORTANT]
> **Punto de control D.** Puedes explicar por qué "documentación actualizada" no es verificable y "la matriz de requerimientos y los diagramas afectados están actualizados" sí: el segundo dice **qué archivos** revisar.

### Bloque E · Prácticas de XP y Kanban, y un riesgo que se inspeccionó

- [ ] Lee la sección 8 del proceso:

  | Práctica | Origen | Cómo se aplica |
  |---|---|---|
  | Programación en pareja para tareas de riesgo alto | XP | Las tareas de la venta (stock, anulación) se hacen en pareja |
  | Integración continua | XP | Cada pull request ejecuta las pruebas automáticas del repositorio de código |
  | Tablero visible con límite de trabajo en curso | Kanban | Columna *En curso* con límite de **3** tarjetas (una por Developer) |

- [ ] Relaciona la pareja con los requerimientos: *"stock"* es RF-05 y RNF-05 (operación atómica); *"anulación"* es RF-06. Son justo los que más daño hacen si fallan.
- [ ] Mira el tablero de la sección 9 (*Por hacer · En curso (máx. 3) · En revisión · Terminado*) y el **acuerdo de ayuda** de la sección 10: bloqueo de más de un día → el Scrum Master asigna una pareja de apoyo ese mismo día.
- [ ] Abre el diff de [`riesgos.csv`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-07/proyecto/04-charter/riesgos.csv): `git diff semana-06 semana-07 -- proyecto/04-charter/riesgos.csv`. **R-05** tenía una acción con fecha límite (*medir la conexión antes del 26/04/2027*). El equipo la cumplió:

  | | Antes (semana 6) | Después (semana 7) |
  |---|---|---|
  | Probabilidad × impacto | 3 × 5 = 15 · **Alto** | 2 × 5 = 10 · **Medio** |
  | Acción | Medir 3 días; si falla más de 2 veces al día, plan B | *"Medición del 21 al 23/04/2027: una caída de 4 min en 3 días. No se activa el plan B; se vuelve a medir antes de la entrega"* |

  Eso es **inspección y adaptación** aplicadas a la gestión de riesgos: se midió, se bajó la probabilidad con datos y se dejó otra inspección programada.

> [!IMPORTANT]
> **Punto de control E.** Sabes explicar por qué el límite de *En curso* es 3 y no 5 (hay tres Developers) y qué pasa con ese límite cuando dos de ellos programan en pareja (una sola tarjeta ocupa a dos personas, así que en la práctica habrá como máximo dos tarjetas en curso). Pruébalo en el tablero Kanban de la explicación interactiva.

## 🚀 Ahora tu proyecto

Repite el taller con el proyecto de tu equipo. Insumos: la sección de Scrum de tu Charter (semana 6), las observaciones de tu sustentación y tu registro de riesgos.

- [ ] **1. Crea la carpeta** `proyecto/05-scrum/`.
- [ ] **2. Comparación:** crea `comparativa-scrum-kanban-xp.md` con la tabla de diferencias y una evaluación de **al menos 5 necesidades reales de tu proyecto**, cada una con peso (1–3) y puntajes de 1 a 5 para Scrum, Kanban y XP. Escribe el cálculo de al menos un puntaje. Puedes armarla en el comparador interactivo y copiar el Markdown.
- [ ] **3. Proceso:** copia la [plantilla del proceso de desarrollo](../../plantillas/proceso-desarrollo.md) como `proyecto/05-scrum/proceso-scrum.md` y llena sus 10 secciones.
- [ ] **4. Pilares y valores:** una práctica observable por pilar y al menos **un acuerdo verificable** que nazca de un valor de Scrum.
- [ ] **5. Responsabilidades:** PO, SM y Developers con nombre, qué deciden y qué **no** hacen. Indica quién es el interesado principal que asiste a la Review.
- [ ] **6. Calendario:** día, hora, duración máxima, entrada y salida de cada evento, coherentes con la duración de tu Sprint.
- [ ] **7. Definición de Terminado v1.0:** al menos **5 condiciones** verificables. Si en la sustentación te observaron la DoD, cita la observación que levantas.
- [ ] **8. Prácticas adoptadas:** al menos una de XP y una de Kanban, cada una con *cómo se aplica* en tu proyecto (no basta con nombrarla).
- [ ] **9. Riesgos:** revisa tu `riesgos.csv`: ¿alguna acción tenía fecha que ya venció? Actualízala con lo que realmente pasó.
- [ ] **10. README:** agrega la fila de `05-scrum/` a `proyecto/README.md` y abre un pull request.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo |
|---|---|
| `proyecto/05-scrum/comparativa-scrum-kanban-xp.md` | Tabla de diferencias, evaluación ponderada con 5 o más necesidades, cálculo explícito y decisión |
| `proyecto/05-scrum/proceso-scrum.md` | Las 10 secciones de la plantilla, con diagrama del flujo del Sprint y Definición de Terminado v1.0 |
| `proyecto/04-charter/riesgos.csv` | Acciones vencidas actualizadas con su resultado |
| `proyecto/README.md` | Fila nueva para la carpeta `05-scrum/` |

## 🤝 Dinámica de equipo: "La fábrica de tarjetas" (25 min)

**Objetivo:** sentir en el cuerpo por qué limitar el trabajo en curso hace que se termine **más**, no menos.

| Rol | Quién | Qué hace |
|---|---|---|
| Cliente | 1 integrante | Recibe las tarjetas terminadas y anota el minuto en que llega cada una |
| Trabajadores | 3 integrantes | Cada uno es una etapa: **escribir** (un RF en una tarjeta), **revisar** (subrayar el verbo), **probar** (escribir un criterio de aceptación) |
| Cronometrista | 1 integrante (o el docente) | Controla las rondas y anota cuántas tarjetas hay en cada etapa al final |

1. **(2 min)** Preparen 12 papelitos o *post-its* y una hoja con tres columnas: *Escribir · Revisar · Probar*.
2. **(6 min) Ronda 1, sin límite.** Durante 4 minutos, cada trabajador puede empezar tantas tarjetas como quiera y pasarlas cuando quiera. El cliente anota cuándo recibe cada tarjeta terminada.
3. **(6 min) Ronda 2, WIP = 1 por etapa.** Mismo tiempo, pero nadie empieza una tarjeta nueva mientras tenga una sin pasar, y solo se pasa a la siguiente etapa si está libre (se **jala**).
4. **(6 min)** Comparen: tarjetas terminadas (*throughput*), tiempo promedio desde que se empezó cada tarjeta hasta que llegó al cliente (*tiempo de ciclo*) y tarjetas "a medias" al final.
5. **(5 min)** Decidan el **límite WIP** de su propio tablero y escríbanlo en la sección 9 del proceso.

> [!TIP]
> Si en la ronda 2 alguien se queda sin trabajo, no es un fracaso: es una **señal**. En Kanban, quien está libre ayuda a la etapa que está atascada en lugar de empezar algo nuevo. Eso es lo que el Equipo Puente escribió como *acuerdo de ayuda*.

## 🆘 ¿Te atascaste?

<details>
<summary><b>Nuestra comparación da a Scrum como ganador "porque el curso lo pide"</b></summary>

Esa no es una necesidad del proyecto. Las necesidades salen de tu **Charter y tus riesgos**: ¿tu cliente puede reunirse en fechas fijas?, ¿hay tareas que se bloquean esperando a terceros?, ¿hay operaciones críticas que exigen calidad técnica? El caso guía incluye *"Evidencias para la evaluación del curso"* como **una** necesidad con peso 2, no como la razón de todo. Si con criterios honestos gana Kanban o XP, escríbelo y explica que usarán Scrum como marco y adoptarán prácticas del ganador.
</details>

<details>
<summary><b>No sabemos qué pesos poner</b></summary>

Usa una escala corta (1 = deseable, 2 = importante, 3 = crítica) y pregúntate qué pasaría si el proceso fallara en esa necesidad. Un buen control: si cambias un peso en 1 punto y el ganador cambia, la decisión está **ajustada** y conviene explicarlo. Pruébalo en el comparador interactivo.
</details>

<details>
<summary><b>Somos cuatro: ¿quién es Product Owner y quién Scrum Master?</b></summary>

Con cuatro integrantes, uno es PO, otro SM y los demás son Developers. El SM puede aportar como Developer cuando no está facilitando, pero el PO debe quedar libre para hablar con el cliente y ordenar el backlog. Lo que **no** se recomienda es que una persona sea PO y SM a la vez: son responsabilidades que se equilibran entre sí.
</details>

<details>
<summary><b>¿Podemos usar Kanban en lugar de Scrum?</b></summary>

En este curso, la Unidad 2 se evalúa como *avance gestionado con Scrum*, así que el marco principal es Scrum. Pero nada impide —y el caso guía lo hace— usar un **tablero Kanban con límite WIP** dentro del Sprint. Kanban se puede aplicar dentro de Scrum para gestionar el flujo del Sprint Backlog.
</details>

<details>
<summary><b>Nuestra Definición de Terminado se parece a los criterios de aceptación</b></summary>

No son lo mismo. Los **criterios de aceptación** son propios de **cada** elemento (por ejemplo, el de RF-05: con stock insuficiente, la venta se rechaza). La **Definición de Terminado** aplica a **todos** los elementos por igual (revisión por pull request, matriz actualizada, sin defectos altos). Una buena DoD incluye "todos sus criterios de aceptación se verificaron", pero no los repite.
</details>

<details>
<summary><b>No tenemos integración continua: ¿la ponemos igual?</b></summary>

No escribas una práctica que no harán. Escribe la versión que **sí** pueden sostener (por ejemplo, "antes de aprobar un pull request, el revisor ejecuta las pruebas en su máquina y lo anota en el comentario") y deja la integración continua automática como mejora para una retrospectiva.
</details>

## 🏆 Retos por niveles

### 🥉 Básico · Del principio al artefacto

Elige **cuatro** de los doce principios del Manifiesto Ágil y, para cada uno, escribe en una línea qué artefacto o práctica de tu `proceso-scrum.md` lo pone en práctica. Si algún principio no aparece en tu proceso, propón cómo incorporarlo.

<details>
<summary>Pista</summary>

En el caso guía, el principio 12 (reflexionar y ajustar) está en la regla *"cada retrospectiva produce al menos una mejora que entra en el siguiente Sprint Backlog"*, y el principio 7 (software funcionando como medida de progreso) está en la Definición de Terminado.
</details>

### 🥈 Intermedio · Análisis de sensibilidad

En el comparador interactivo, carga la tabla del caso guía y encuentra **el cambio más pequeño** (en un peso o en un puntaje) que haría que XP empate o supere a Scrum. Escribe en tu comparación un párrafo que diga si tu propia decisión es **robusta** o **ajustada**.

<details>
<summary>Pista</summary>

La diferencia es de 5 puntos (48 − 43). Un punto de peso en *"Calidad técnica en las operaciones de venta"* vale 3 puntos de diferencia (XP 5 − Scrum 2). ¿Cuántos puntos de peso necesitas?
</details>

### 🥇 Avanzado · El WIP y la pareja

El tablero del Equipo Puente limita *En curso* a 3 (una tarjeta por Developer), pero el proceso también pide programar **en pareja** las tareas de stock y anulación. Escribe una política explícita para el tablero que resuelva la tensión (¿cuenta la tarjeta de la pareja como una o como dos?, ¿qué hace el tercer Developer?) y verifícala simulando 10 días en el tablero Kanban interactivo con límites distintos. Reporta tiempo de ciclo y throughput.

<details>
<summary>Pista</summary>

Kanban pide hacer **explícitas las políticas**. Una opción: "una tarjeta en pareja cuenta como una; el límite baja a 2 mientras haya pareja". Compara en el simulador WIP 2 frente a WIP 3 y fíjate en cuál de las dos métricas cambia más.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. «Somos ágiles, así que no hacemos documentación.» ¿Qué dice realmente el Manifiesto?</b></summary>

El Manifiesto valora **más** el software funcionando **que** la documentación extensiva, pero aclara que también valora los elementos de la derecha. Ágil significa documentar lo que aporta valor (como la Definición de Terminado o la matriz de requerimientos), no eliminar la documentación.
</details>

<details>
<summary><b>2. ¿Cuáles son los tres pilares de Scrum y por qué la adaptación depende de los otros dos?</b></summary>

**Transparencia, inspección y adaptación.** Solo se puede adaptar lo que se inspecciona, y solo se inspecciona bien lo que es transparente. Si el tablero miente ("todo al 90 %"), la inspección engaña y la adaptación se hace en la dirección equivocada.
</details>

<details>
<summary><b>3. Un tablero tiene límite WIP 3 en «En curso» y ya tiene 3 tarjetas. Un Developer queda libre. ¿Qué hace según Kanban?</b></summary>

**No** jala una tarjeta nueva a *En curso*. Ayuda a terminar o revisar una de las que ya están (o a desbloquear una tarjeta bloqueada). El límite obliga a **terminar antes de empezar**, lo que reduce el tiempo de ciclo.
</details>

<details>
<summary><b>4. ¿Qué aporta XP que Scrum no prescribe? Da dos ejemplos del caso guía.</b></summary>

**Prácticas técnicas de ingeniería.** El Equipo Puente adoptó la **programación en pareja** para las tareas de stock y anulación, y la **integración continua**: cada pull request ejecuta las pruebas automáticas.
</details>

<details>
<summary><b>5. ¿Por qué la Sprint Review del Equipo Puente dura máximo 1 h y no 4 h?</b></summary>

Porque la Guía de Scrum fija **4 h** como máximo para un Sprint de **un mes**, y en Sprints más cortos los eventos suelen ser más cortos. El Sprint del equipo dura **una semana**, así que usa una duración proporcional: **1 h**.
</details>

## 🏠 Actividad autónoma (2 h)

**Desarrollo del proyecto del semestre: proceso de desarrollo del equipo.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/05-scrum/comparativa-scrum-kanban-xp.md` con la evaluación ponderada y el cálculo de cada puntaje revisado por un segundo integrante (recuerda el commit "43, no 42" del caso guía).
- [ ] `proyecto/05-scrum/proceso-scrum.md` con las 10 secciones de la plantilla y el diagrama Mermaid del flujo del Sprint.
- [ ] Una **Definición de Terminado v1.0** con al menos 5 condiciones verificables, leída y aceptada por todo el equipo.
- [ ] El tablero del equipo creado (GitHub Projects, Trello o en papel con foto en el repositorio) con las columnas y el límite WIP de la sección 9.
- [ ] `proyecto/04-charter/riesgos.csv` revisado: acciones vencidas actualizadas.
- [ ] Un **pull request** aprobado por otro integrante que incluya la fila nueva en `proyecto/README.md`.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Explicar los cuatro valores del Manifiesto Ágil y relacionar sus principios con prácticas concretas.
- [ ] Nombrar los pilares y valores de Scrum y dar una evidencia observable de cada pilar.
- [ ] Explicar las prácticas centrales de Kanban y por qué limitar el WIP reduce el tiempo de ciclo.
- [ ] Describir prácticas de XP como la programación en pareja y la integración continua, y el riesgo que reduce cada una.
- [ ] Comparar marcos de trabajo con criterios ponderados y defender la decisión con números.
- [ ] Redactar el proceso de desarrollo de mi equipo con una Definición de Terminado verificable.

**Guarda tu avance:**

```bash
git switch -c semana-07-proceso
git add proyecto/05-scrum/ proyecto/04-charter/riesgos.csv proyecto/README.md
git commit -m "Define el proceso de desarrollo con Scrum y compara Scrum, Kanban y XP"
git push -u origin semana-07-proceso   # luego abre el pull request en GitHub
```

Compara con el caso guía: `git diff origin/semana-06 origin/semana-07 -- proyecto/` desde el repositorio del curso.

**La próxima semana:** profundizarás en los **roles y eventos de Scrum** y escribirás las **historias de usuario** de tu proyecto, con sus criterios de aceptación, a partir de la matriz de requerimientos. Serán la materia prima del Product Backlog.
