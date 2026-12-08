# Semana 1 · Introducción al curso y SWEBOK

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 1. Cuerpo de Conocimiento de Ingeniería de Software | 1 de 16 | 15/03–21/03/2027 | ninguna (empiezas desde cero) | [`semana-01`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-01) | 4 h académicas (2 h teoría + 2 h práctica) + 2 h autónomas |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Una casa edificada con sabiduría

**Lectura:** Proverbios 24:3-4

**Idea central del pasaje:** Una casa no se sostiene por casualidad: se levanta con sabiduría, se afirma con entendimiento y sus habitaciones se llenan con conocimiento. El texto pone en orden lo que hace falta para construir algo que dure.

Hoy abres el SWEBOK, un libro que reúne lo que la profesión ha aprendido —muchas veces a golpes— sobre cómo construir software. No es un recetario: es un mapa de dieciocho áreas que te recuerda que un sistema no es solo código. También son requerimientos bien escuchados, cambios bien controlados, pruebas honestas y un equipo que sabe trabajar junto. El proverbio distingue tres cosas: sabiduría para decidir bien, entendimiento para ver cómo encajan las partes y conocimiento para llenar cada habitación con lo que corresponde. Un equipo que empieza el semestre con esa humildad —«todavía no sé, pero voy a aprender de lo que otros ya descubrieron»— construye sobre suelo firme. La UPeU apuesta por una formación integral: el carácter con el que organizas tu equipo hoy pesa tanto como la técnica que dominarás en diciembre.

**Para dialogar:** ¿Qué «habitación» de tu formación profesional sientes más vacía hoy, y qué harás este semestre para llenarla?

**Aplicación práctica:** Al firmar el acta de tu equipo, escribe junto a tu nombre una fortaleza que pondrás al servicio de los demás y algo que quieres aprender de un compañero.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Al terminar la sesión, tu equipo tendrá **dos artefactos** en su repositorio:

1. El **acta de constitución del equipo**: integrantes, fortalezas, acuerdos de trabajo y herramientas.
2. El **mapa de áreas SWEBOK** de tu proyecto: cuáles de las 18 áreas aplican, cómo se van a evidenciar y en qué semana.

Ambos son la primera piedra del **producto de la Unidad 1**, el Project Charter fundamentado en SWEBOK: el acta define *quiénes* harán el proyecto y el mapa define *con qué conocimiento* lo harán.

## 🔥 Reto de arranque

Lee este caso (hipotético, pero muy común) y discútelo en grupos de tres durante **5 minutos**:

> Una cadena de boticas contrató a dos programadores muy hábiles para hacer su sistema de ventas. En tres meses el sistema estaba "terminado". El día del lanzamiento:
>
> - Los cajeros no podían registrar ventas con receta, porque nadie les preguntó cómo trabajaban.
> - Un cambio de precios pedido "por WhatsApp" a mitad del proyecto nunca se implementó, y nadie sabía si se había aprobado.
> - Nadie había probado qué pasaba con 20 cajas vendiendo a la vez.
> - Cuando uno de los programadores renunció, el otro no entendía la mitad del código.

1. ¿Cuál de estos problemas es de **programación**? ¿Cuáles no lo son?
2. Para cada problema, ¿qué debió hacer el equipo *antes* de escribir código?
3. Si tuvieras que darle un nombre a cada problema, ¿cuál sería?

> [!NOTE]
> Lo que acabas de nombrar —requerimientos, control de cambios, pruebas, gestión del equipo— son **áreas de conocimiento** del SWEBOK. Hoy vas a ver que la ingeniería de software es mucho más que programar, y que hay un mapa para no olvidar ninguna parte.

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

**La ingeniería de software aplica un enfoque sistemático y disciplinado al desarrollo de software.** No basta con que el programa funcione en la laptop de quien lo escribió: tiene que resolver el problema correcto, poder cambiar sin romperse, probarse y entregarse a tiempo con un equipo que se coordina.

**El SWEBOK es el cuerpo de conocimiento de la profesión.** La *Guide to the Software Engineering Body of Knowledge* (SWEBOK), versión 4.0, la publica la IEEE Computer Society (2024) y organiza la disciplina en **18 áreas de conocimiento** (*Knowledge Areas*, KA). No es una metodología ni un estándar que se "cumple": es un mapa de lo que un ingeniero de software debe conocer.

**Las 18 áreas se agrupan en tres bloques** (la agrupación es del curso, para estudiarlas mejor):

| Bloque | Áreas (KA) |
|---|---|
| **Ciclo de desarrollo** | 1 Requerimientos · 2 Arquitectura · 3 Diseño · 4 Construcción · 5 Pruebas · 6 Operaciones · 7 Mantenimiento |
| **Gestión y soporte** | 8 Gestión de la configuración · 9 Gestión · 10 Proceso · 11 Modelos y métodos · 12 Calidad · 13 Seguridad · 14 Práctica profesional · 15 Economía |
| **Fundamentos** | 16 Computación · 17 Matemáticas · 18 Ingeniería |

**La versión 4.0 agrega tres áreas nuevas** respecto de la v3: *Software Architecture*, *Software Engineering Operations* y *Software Security*. Es una señal de hacia dónde va la profesión: sistemas en la nube, operados de forma continua y expuestos a ataques.

**Este curso cubre el desarrollo del software.** Las áreas de Requerimientos, Arquitectura, Diseño, Pruebas, Gestión de la configuración, Gestión y Proceso generarán artefactos en tu proyecto. Operaciones y Mantenimiento se presentan en la semana 4 solo a nivel conceptual: el mantenimiento y la evolución se estudian en otro curso.

**Cada área se convierte en artefactos concretos.** En el curso, el conocimiento no se queda en teoría: Requerimientos produce una matriz, Gestión de la configuración produce una línea base y solicitudes de cambio, Gestión produce el Project Charter y el backlog. Por eso, antes de empezar, el equipo arma un **mapa SWEBOK**: qué áreas aplican al proyecto y cómo se evidenciará cada una.

**Un equipo de ingeniería empieza por acordar cómo trabajará.** El área de *Práctica profesional* incluye la dinámica de grupo, la comunicación y la ética. El acta de constitución del equipo deja por escrito quiénes son, en qué son fuertes y cuáles son las reglas de juego, antes de que aparezca el primer conflicto.

```mermaid
flowchart LR
    S["SWEBOK v4.0<br/>18 áreas"] --> D["Ciclo de desarrollo<br/>Requerimientos · Arquitectura · Diseño<br/>Construcción · Pruebas"]
    S --> G["Gestión y soporte<br/>Configuración · Gestión · Proceso<br/>Calidad · Seguridad · Práctica profesional"]
    S --> F["Fundamentos<br/>Computación · Matemáticas · Ingeniería"]
    D --> A1["Matriz de requerimientos (S2)<br/>Arquitectura (S14) · Pruebas (S15)"]
    G --> A2["Acta de equipo (S1) · Control de cambios (S3)<br/>Project Charter (S4) · Scrum (S7–S11)"]
    F --> A3["Cursos previos<br/>y métricas (S10)"]
```

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 1:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-01/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-01/index.html`](../../interactivo/semana-01/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

En todo el curso trabajarás con un **caso guía**: el **Sistema de Ventas del Minimarket El Puente**, gestionado por el **Equipo Puente**. Es el mismo sistema que se programó en Lenguaje de Programación II (catálogo de productos, ventas con descuento de stock, reportes y seguridad por roles). El minimarket y el equipo son ficticios.

### Bloque A · Conoce el curso y el repositorio

- [ ] Clona el repositorio del curso y lista las ramas:

  ```bash
  git clone git@github.com:upeu271/271-SW1-corp-sales.git
  cd 271-SW1-corp-sales
  git branch -r
  ```

- [ ] Cámbiate a la rama de esta semana y mira qué artefactos tiene el caso guía:

  ```bash
  git switch semana-01
  ls proyecto/ proyecto/00-equipo proyecto/01-swebok
  ```

- [ ] Abre el [índice del curso](../README.md) y ubica las tres evaluaciones de unidad (semanas 5, 11 y 16) y sus pesos.

> [!IMPORTANT]
> **Punto de control A.** Puedes responder sin mirar: ¿qué se entrega en cada unidad? (U1: Project Charter; U2: avance gestionado con Scrum; U3: proyecto integrador sustentado con OpenUP). En tu terminal, `git branch --show-current` muestra `semana-01`.

### Bloque B · El acta del Equipo Puente

Abre [`proyecto/00-equipo/acta-equipo.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-01/proyecto/00-equipo/acta-equipo.md) en la rama `semana-01`. Observa cómo está construida:

- [ ] **Integrantes y fortalezas.** Cada integrante declara una fortaleza y algo que quiere aprender. Por ejemplo:

  | Integrante | Fortaleza declarada | Quiere aprender | Responsabilidad inicial |
  |---|---|---|---|
  | Carla | Backend (Spring Boot, Oracle) en LP2 | Arquitectura | Responsable de la gestión de la configuración (repositorio) |
  | Elena | Pruebas y redacción | Calidad del software | Responsable de la documentación y del formato APA |

  Fíjate en que todavía **no hay roles de Scrum**: el acta solo asigna responsabilidades de coordinación. Los roles de Product Owner, Scrum Master y Developers se asignan en la semana 6.

- [ ] **Acuerdos de trabajo.** Son siete, y cada uno es **verificable**. Compara:

  | ❌ Acuerdo vago | ✅ Acuerdo del Equipo Puente |
  |---|---|
  | "Vamos a ser puntuales" | "Si alguien no puede asistir, avisa con 12 horas de anticipación y revisa el acta" |
  | "Nos ayudaremos" | "Ningún artefacto se da por terminado sin la revisión de otro integrante (pull request aprobado)" |
  | "Resolveremos los conflictos" | "Si no hay consenso en 10 minutos, decide el coordinador y se anota en el acta" |

- [ ] **Herramientas.** El equipo decidió escribir todo como Markdown en el repositorio y los diagramas como código (Mermaid). Así cada cambio queda versionado.

> [!IMPORTANT]
> **Punto de control B.** Explica con tus palabras por qué "nos ayudaremos" no es un buen acuerdo y reescríbelo para que se pueda verificar al final del semestre.

### Bloque C · El mapa SWEBOK del caso

Abre [`proyecto/01-swebok/mapa-swebok.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-01/proyecto/01-swebok/mapa-swebok.md). El Equipo Puente clasificó cada una de las 18 áreas en cuatro niveles:

| Nivel | Significado | Cuántas áreas |
|---|---|:---:|
| **Alta** | Genera un artefacto propio del proyecto | 7 |
| **Media** | Se aplica dentro de otro artefacto | 6 |
| **Conceptual** | Se estudia, pero no genera artefacto en este curso | 2 |
| **Base** | Fundamento de cursos previos | 3 |

- [ ] Ubica las tres áreas nuevas de la v4.0 (Arquitectura, Operaciones y Seguridad) y anota qué nivel les dio el equipo y por qué.
- [ ] Revisa cómo se redactó la columna *Cómo se evidencia*. Por ejemplo:

  | N.º | Área | Aplicación | Cómo se evidencia en el Sistema de Ventas | Semana |
  |:---:|---|:---:|---|:---:|
  | 8 | Software Configuration Management | **Alta** | Plan de gestión de la configuración, línea base y solicitudes de cambio | 3 |
  | 13 | Software Security | Media | Requerimientos de seguridad (roles, contraseñas, sesión) en la matriz | 2 |

  Cada fila nombra un **artefacto** concreto, no una intención ("aplicaremos seguridad").

- [ ] Fíjate en las **preguntas abiertas** al final del mapa: el equipo deja escrito lo que todavía no sabe. Eso es honestidad profesional y prepara la semana 2.
- [ ] Mira cómo se construyó el caso commit por commit:

  ```bash
  git log --oneline semana-01
  ```

> [!IMPORTANT]
> **Punto de control C.** Tu lectura del mapa debe permitirte responder: ¿por qué Mantenimiento es "Conceptual" y no "Alta"? (Porque el curso cubre el desarrollo; el mantenimiento se estudia en otro curso y no genera artefactos aquí.)

## 🚀 Ahora tu proyecto

Repite el taller con **tu propio proyecto del semestre**. Si tu equipo aún no tiene proyecto, elige una organización real y cercana (un negocio familiar, una oficina de la universidad, una iglesia, una ONG) que necesite un sistema de información.

- [ ] **1. Crea el repositorio del equipo** en la organización del curso, con el nombre `271-SW1-<campus>-<proyecto>` (campus: `lim`, `jul` o `tpp`), y agrega a todos los integrantes como colaboradores.
- [ ] **2. Crea la carpeta `proyecto/00-equipo/`** y copia la [plantilla del acta de constitución del equipo](../../plantillas/acta-equipo.md).
- [ ] **3. Llena el acta** con tu equipo: integrantes, fortalezas, al menos **cinco acuerdos verificables** y herramientas.
- [ ] **4. Crea `proyecto/01-swebok/`** y copia la [plantilla del mapa SWEBOK](../../plantillas/mapa-swebok.md).
- [ ] **5. Clasifica las 18 áreas** para tu proyecto y escribe, para cada área *Alta* o *Media*, el artefacto con el que la evidenciarás.
- [ ] **6. Sube ambos archivos** con un pull request revisado por otro integrante.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo |
|---|---|
| `proyecto/00-equipo/acta-equipo.md` | Integrantes, fortalezas, 5 o más acuerdos verificables, herramientas, conformidad de todos |
| `proyecto/01-swebok/mapa-swebok.md` | Las 18 áreas clasificadas, con artefacto y semana para cada área *Alta* o *Media* |

## 🤝 Dinámica de equipo: "El mapa en la pared" (25 min)

**Objetivo:** que todo el equipo entienda las 18 áreas, no solo quien escribe el mapa.

| Rol | Quién | Qué hace |
|---|---|---|
| Moderador | 1 integrante | Controla el tiempo y da la palabra |
| Defensores | 2 o 3 integrantes | Cada uno "defiende" un bloque de áreas (desarrollo, gestión, fundamentos) |
| Relator | 1 integrante | Anota en el mapa la decisión final y su justificación |

1. **(5 min)** El moderador reparte las 18 áreas entre los defensores (escritas en papeles o en una pizarra digital).
2. **(10 min)** Cada defensor presenta sus áreas en 30 segundos cada una: qué estudian y si aplican al proyecto.
3. **(7 min)** El equipo vota el nivel de cada área en desacuerdo (Alta, Media, Conceptual o Base). Si hay empate, se escribe la duda como pregunta abierta.
4. **(3 min)** El relator lee el resumen: cuántas áreas hay en cada nivel.

> [!TIP]
> Si dos defensores clasifican igual un área por razones distintas, anoten **ambas** razones. La semana 4 (Project Charter) las va a necesitar.

## 🆘 ¿Te atascaste?

<details>
<summary><b>No sabemos qué proyecto elegir</b></summary>

Busca una organización que puedas **visitar o entrevistar** esta semana: sin acceso a usuarios reales no podrás levantar requerimientos en la semana 2. Evita proyectos que sean solo un sitio informativo: el sistema debe registrar y procesar datos (ventas, citas, inventario, matrículas, préstamos).
</details>

<details>
<summary><b>Todas las áreas nos parecen "Alta"</b></summary>

Pregúntate: *¿qué archivo concreto voy a entregar para esta área?* Si no puedes nombrarlo, no es "Alta". Con cinco integrantes y 16 semanas, entre 6 y 8 áreas con artefacto propio es razonable.
</details>

<details>
<summary><b>¿Podemos poner Mantenimiento como "Alta" si nuestro proyecto es mejorar un sistema existente?</b></summary>

En este curso, no: el alcance es el **desarrollo**. Si tu organización ya tiene un sistema, plantea el proyecto como el desarrollo de un **nuevo módulo** con sus propios requerimientos.
</details>

<details>
<summary><b><code>git clone</code> falla con <i>Permission denied (publickey)</i></b></summary>

Tu llave SSH no está registrada en GitHub. Genera una con `ssh-keygen -t ed25519 -C "tu-usuario"`, agrega la llave pública (`~/.ssh/id_ed25519.pub`) en *GitHub → Settings → SSH and GPG keys* y prueba con `ssh -T git@github.com`. Mientras tanto, puedes clonar por HTTPS.
</details>

<details>
<summary><b>Un integrante no aparece y no podemos firmar el acta</b></summary>

Firmen quienes estén, anoten en el acta la fecha límite para que el ausente la revise, y avisen al docente. El acta puede tener versión 1.1 cuando se incorpore.
</details>

## 🏆 Retos por niveles

### 🥉 Básico · Las tres áreas nuevas

Escribe un párrafo de cinco líneas que explique por qué crees que SWEBOK v4.0 agregó *Software Architecture*, *Software Engineering Operations* y *Software Security*, y qué tienen que ver con un sistema de ventas web.

<details>
<summary>Pista</summary>

Piensa en dónde corre hoy un sistema de ventas (la nube, un servidor del negocio), quién lo opera todos los días y qué pasa si alguien roba las contraseñas de los vendedores.
</details>

### 🥈 Intermedio · Del área al artefacto

Para cada área que tu equipo marcó como *Alta*, escribe el **nombre del archivo** que la evidenciará y la **sección del informe final** donde aparecerá (revisa la lista de secciones en el [índice del curso](../README.md)).

<details>
<summary>Pista</summary>

Por ejemplo: *Software Requirements → `proyecto/02-requerimientos/matriz-requerimientos.md` → sección 6, Requerimientos.*
</details>

### 🥇 Avanzado · SWEBOK frente a un caso real

Busca un informe público sobre un proyecto de software que fracasó o tuvo problemas graves (una noticia o un informe de una entidad pública). Identifica qué **tres áreas de SWEBOK** se descuidaron y cita la fuente en formato APA 7.

<details>
<summary>Pista</summary>

Usa solo fuentes verificables (con fecha, autor u organización y URL). Explica la relación con cada área con tus propias palabras; no copies el diagnóstico del informe.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿El SWEBOK es una metodología de desarrollo como Scrum?</b></summary>

No. El SWEBOK es un **cuerpo de conocimiento**: describe qué sabe y hace la profesión, organizado en áreas. Scrum es un **marco de trabajo** que dice cómo organizar el trabajo de un equipo. Los métodos ágiles, como Scrum, se estudian dentro del área de *Modelos y métodos* del SWEBOK.
</details>

<details>
<summary><b>2. ¿Cuántas áreas de conocimiento tiene SWEBOK v4.0 y cuáles son nuevas?</b></summary>

Tiene **18**. Las nuevas respecto de la v3 son **Software Architecture**, **Software Engineering Operations** y **Software Security**.
</details>

<details>
<summary><b>3. En el caso de la cadena de boticas, ¿qué área se descuidó cuando nadie supo si el cambio de precios se aprobó?</b></summary>

**Software Configuration Management** (gestión de la configuración): no había línea base ni control de cambios. Lo verás en la semana 3.
</details>

<details>
<summary><b>4. ¿Por qué un acta de equipo pertenece a la ingeniería de software y no es "solo un trámite"?</b></summary>

Porque el área de **Práctica profesional** incluye la dinámica de grupo y la comunicación. Un equipo sin acuerdos explícitos discute las reglas en medio de una crisis; el acta las fija cuando todos están tranquilos y permite verificarlas después.
</details>

<details>
<summary><b>5. ¿Qué tiene de malo esta fila del mapa: "Software Testing · Alta · Haremos pruebas"?</b></summary>

No nombra un **artefacto** ni una **semana**. Una versión verificable sería: "Plan de pruebas y casos de prueba ejecutados con resultados · semana 15".
</details>

## 🏠 Actividad autónoma (2 h)

**Organización del grupo de trabajo.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/00-equipo/acta-equipo.md` completa, con la conformidad de **todos** los integrantes.
- [ ] `proyecto/01-swebok/mapa-swebok.md` con las 18 áreas clasificadas.
- [ ] Un párrafo en el `README.md` del repositorio que presente el proyecto en tres líneas: organización, problema que intuyen y personas que usarán el sistema.
- [ ] Al menos un **pull request** aprobado por otro integrante (será tu primera evidencia de revisión entre pares).

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Explicar qué es el SWEBOK y nombrar sus 18 áreas de conocimiento.
- [ ] Distinguir un cuerpo de conocimiento de un marco de trabajo.
- [ ] Clasificar las áreas de SWEBOK según cómo aplican a un proyecto real.
- [ ] Redactar acuerdos de equipo verificables.
- [ ] Moverme entre las ramas del caso guía con `git switch` y `git log`.

**Guarda tu avance:**

```bash
git switch -c semana-01-equipo
git add proyecto/
git commit -m "Constituye el equipo y mapea las áreas SWEBOK del proyecto"
git push -u origin semana-01-equipo   # luego abre el pull request en GitHub
```

Compara con el caso guía: `git diff origin/semana-01 -- proyecto/` desde el repositorio del curso.

**La próxima semana:** escucharás a la "patrocinadora" del caso y convertirás sus necesidades en una **matriz de requerimientos** funcionales y no funcionales, con trazabilidad. Lleva preparada la entrevista con tu organización.
