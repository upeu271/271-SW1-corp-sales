# Semana 14 · OpenUP: roles y entregables

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 3. Metodología ágil OpenUP | 14 de 16 | 14/06–20/06/2027 | [`semana-13`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-13) | [`semana-14`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-14) | 4 h académicas (2 h teoría + 2 h práctica) + 2 h autónomas |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Como perito arquitecto

**Lectura:** 1 Corintios 3:10-11

**Idea central del pasaje:** Pablo se describe como un arquitecto que puso el fundamento por la gracia recibida, y advierte que cada uno debe mirar cómo edifica encima. Hay un fundamento que sostiene todo, y el trabajo de cada constructor se construye sobre él.

El documento de arquitectura registra el fundamento del sistema: las decisiones que serían caras de cambiar después, como separar el cliente web de la API, elegir la base de datos o definir cómo se protegen los datos de la venta. Pablo reconoce dos cosas que todo arquitecto de software debería recordar. Primero, que el fundamento se pone una vez y bien; por eso OpenUP pide enfocarse temprano en la arquitectura. Segundo, que otros edificarán encima, y por eso las decisiones deben quedar escritas, explicadas y justificadas para quien venga después. En OpenUP, el arquitecto no trabaja solo: colabora con analistas, desarrolladores y testers, cada uno con sus entregables. Edificar con cuidado sobre lo que otros pusieron también es una forma de servicio.

**Para dialogar:** ¿Qué «fundamento» recibiste de otros (familia, docentes, compañeros) sobre el que hoy estás construyendo?

**Aplicación práctica:** En tu documento de arquitectura, escribe para cada decisión importante el «porqué» y la alternativa que descartaste.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Al terminar la sesión, tu equipo sabrá **qué rol de OpenUP produce cada entregable** y podrá **explicar la arquitectura de su sistema** a quien la necesite: a la patrocinadora, a los desarrolladores o a quien lo instale. Dejarás en tu repositorio:

1. La tabla de **roles, tareas y productos de trabajo** de OpenUP aplicada a tu equipo (`proyecto/06-openup/roles-entregables.md`), con el artefacto real de tu proyecto que cumple cada producto.
2. El **documento de arquitectura** (*Architecture Notebook*) en `proyecto/07-arquitectura/documento-arquitectura.md`: objetivos y restricciones, **decisiones con sus alternativas**, vistas para cada interesado, atributos de calidad y riesgos técnicos.
3. Los **diagramas de diseño como código** (Mermaid) en `proyecto/diagramas/` y el **diccionario de datos**.

> [!NOTE]
> La semana pasada abriste la Transición con el plan de iteración T1. Su primer elemento de trabajo era **WI-14: el documento de arquitectura**, una deuda que el Equipo Puente arrastraba desde la Elaboración. Hoy la pagas: aprendes quién escribe cada entregable en OpenUP y cómo se describe una arquitectura para que otros la entiendan y la puedan cuestionar.

## 🔥 Reto de arranque

Lee este caso (hipotético, pero muy común al final de un proyecto académico) y discútelo en grupos de tres durante **8 minutos**:

> Un equipo entrega su «documento de arquitectura». Tiene 30 páginas:
>
> - Doce capturas de pantalla de diagramas hechos en una herramienta de dibujo. Ninguno tiene título ni dice qué representa.
> - Un diagrama de clases con 45 clases, incluidas `VentaController`, `VentaDTO`, `VentaMapper` y `VentaRepositoryImpl`, que según el texto es «el modelo del negocio».
> - Una frase: «Se usó Spring Boot y Angular porque son las mejores tecnologías del mercado».
> - Cuando el docente pregunta «¿qué pasa con una venta si se cae internet en la tienda?», nadie sabe dónde buscar la respuesta.
> - Las cinco personas del equipo firman como «arquitecto».

1. ¿Para **quién** está escrito ese documento? ¿Le sirve a la dueña de la tienda? ¿Y al técnico que debe instalarlo?
2. ¿Qué le falta a la frase sobre Spring Boot y Angular para ser una **decisión de arquitectura**?
3. ¿Es un problema que las cinco personas firmen como arquitecto? ¿Qué pasa si nadie responde por el documento?

> [!TIP]
> Guarda tus respuestas: al final de la sesión las vas a contrastar con el documento de arquitectura del Equipo Puente. Pista: una decisión se justifica con **alternativas, razones y consecuencias**; una vista se dibuja **para un interesado**; y un rol no es una persona, pero cada producto necesita **un responsable**.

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

**En OpenUP, el trabajo se describe con tres piezas: roles, tareas y productos de trabajo.** Un **rol** es un conjunto de responsabilidades (no un cargo ni una persona); un rol **realiza tareas**, y las tareas **crean o modifican productos de trabajo** (*work products*): los documentos, modelos y código que el proyecto deja como evidencia. Las tareas se agrupan en las siete categorías (disciplinas) que viste la semana pasada. Los nombres oficiales vienen de la biblioteca de OpenUP 1.5.1.5 (ver [fuentes verificadas](../fuentes.md)):

```mermaid
flowchart LR
    R["Rol<br/>conjunto de responsabilidades"] -->|"realiza"| T["Tarea<br/>trabajo concreto"]
    T -->|"crea o modifica"| P[("Producto de trabajo<br/>evidencia que queda")]
    P -->|"es insumo de"| T2["Otra tarea<br/>de otro rol"]
    PE["Persona del equipo"] -.->|"cumple uno o más"| R
```

**OpenUP define siete roles básicos.** Un rol no es una persona: una persona puede cumplir varios roles, y un rol puede repartirse entre varias personas. Lo que no se negocia es que cada producto de trabajo tenga **un responsable claro**.

| Rol (OpenUP) | En el curso | Responsabilidad principal | Productos de trabajo de los que responde |
|---|---|---|---|
| **Stakeholder** | Interesado | Expresar necesidades, validar lo construido y aceptarlo | (Participa en todos; no es dueño de ninguno) |
| **Analyst** | Analista | Entender el problema y acordar qué debe hacer el sistema | *Vision*, *Glossary*, *System-Wide Requirements*, *Use-Case Model*, *Use Case* |
| **Architect** | Arquitecto | Decidir la estructura del sistema y justificarla | *Architecture Notebook* |
| **Developer** | Desarrollador | Diseñar, implementar, probar su código e integrarlo | *Design*, *Implementation*, *Developer Test*, *Build* |
| **Tester** | Probador | Diseñar y ejecutar las pruebas, y registrar sus resultados | *Test Case*, *Test Script*, *Test Log* |
| **Project Manager** | Jefe de proyecto | Planificar, seguir y evaluar el proyecto y sus iteraciones | *Project Plan*, *Iteration Plan*, *Work Items List*, *Risk List* |
| **Any Role** | Cualquier rol | Tareas que cualquiera puede hacer: solicitar un cambio, gestionar la configuración | (Usa los productos de los demás) |

> [!NOTE]
> Los roles de OpenUP **no reemplazan** a los de Scrum: los complementan. En el Equipo Puente, Ana es Product Owner (Scrum) **y** Analyst (OpenUP); Carla es Developer (Scrum) **y** Architect y Developer (OpenUP). Scrum dice quién decide el *orden* del trabajo; OpenUP dice quién responde por cada *entregable*.

**El *Architecture Notebook* es el único producto de trabajo de la categoría Architecture.** En el curso lo llamamos **documento de arquitectura** y lo usamos para registrar, en un solo lugar: los **objetivos y restricciones** que condicionan la arquitectura, las **decisiones** con su justificación, las **vistas** que la describen y los **riesgos técnicos**. No es un manual del código: es la memoria de *por qué* el sistema tiene la forma que tiene. El SWEBOK v4 le dedica un área nueva, *Software Architecture*, separada de *Software Design*.

La estructura que usa el curso (y la [plantilla](../../plantillas/documento-arquitectura.md)) es la del Equipo Puente:

| Sección | Pregunta que responde | Se alimenta de |
|---|---|---|
| 1. Objetivos y restricciones | ¿Qué debe lograr la arquitectura y qué no podemos cambiar? | RNF, Charter, riesgos |
| 2. Decisiones (DA-xx) | ¿Qué decidimos, frente a qué alternativas y a qué costo? | Sección 1 |
| 3. Vistas | ¿Cómo se ve el sistema para cada interesado? | Diagramas `.mmd` |
| 4. Atributos de calidad | ¿Con qué táctica se cumple cada RNF y cómo se verificará? | RNF, decisiones |
| 5. Riesgos técnicos | ¿Qué puede fallar por culpa de la arquitectura? | Consecuencias de las decisiones |
| 6. Registro de decisiones | ¿Cuándo y quién decidió cada cosa, y dónde quedó? | Sprints, retrospectivas |

**Una arquitectura se describe con vistas, y cada vista responde a interesados concretos.** La norma ISO/IEC/IEEE 42010:2022 (*Architecture description*) parte de una idea sencilla: un sistema tiene **interesados** (*stakeholders*) con **inquietudes** (*concerns*) distintas, y la descripción se organiza en **vistas** (*views*), cada una construida según un **punto de vista** (*viewpoint*) que dice para quién es y qué preguntas responde. Un solo diagrama no le sirve a todos. La norma también pide registrar la **justificación** de las decisiones.

**El modelo C4 da una escala práctica para dibujar esas vistas.** Simon Brown propone cuatro niveles de acercamiento, como un mapa que se amplía (Brown, s. f.):

| Nivel C4 | Qué muestra | Para quién | En el caso guía |
|:---:|---|---|---|
| 1 · **Contexto** | El sistema como una caja, sus usuarios y los sistemas externos | Todos, incluso quien no es técnico | `contexto.mmd` |
| 2 · **Contenedores** | Las aplicaciones y almacenes de datos que se ejecutan por separado | Equipo técnico, quien instala | Navegador, API, base de datos y caché en `componentes.mmd` |
| 3 · **Componentes** | Las partes principales dentro de un contenedor | Developers | Módulos Seguridad, Catálogo, Ventas, Clientes y Reportes |
| 4 · **Código** | Clases y relaciones | Developers (solo si aporta) | `clases.mmd` |

> [!WARNING]
> En C4, **contenedor** significa «algo que se ejecuta o guarda datos por separado» (una aplicación web, una API, una base de datos). No es lo mismo que un **contenedor de Docker**, aunque en el despliegue del caso cada contenedor C4 termine dentro de un contenedor Docker. No mezcles los dos significados en tu documento.

**Una decisión de arquitectura sin alternativas es una opinión.** El Equipo Puente registra cada decisión con un formato breve: **contexto** (qué requerimiento o restricción la provoca), **decisión**, **alternativas evaluadas**, **por qué** y **consecuencias** (también las negativas). Las consecuencias son la parte más honesta: toda decisión cuesta algo.

```mermaid
flowchart LR
    RQ["Requerimiento o restricción<br/>RNF-05 · R-05 · RF-06"] --> AL["Alternativas<br/>al menos dos"]
    AL --> DE["Decisión<br/>DA-01 a DA-06"]
    DE --> CO["Consecuencias<br/>lo que se gana y lo que cuesta"]
    DE --> VI["Vista donde se ve<br/>componentes · despliegue · secuencia"]
    CO --> PR["Cómo se verifica<br/>caso de prueba (semana 15)"]
```

**Cada tipo de diagrama responde una pregunta distinta.** Elige el diagrama por la pregunta, no por costumbre. La [guía de diagramas](../../plantillas/guia-diagramas.md) trae un ejemplo mínimo de cada uno:

| Diagrama | Para qué sirve | Error típico |
|---|---|---|
| Casos de uso | Qué hace cada actor con el sistema | Casos de uso que son pantallas o pasos («Presionar Guardar») |
| Actividades | El flujo de un proceso de negocio, con decisiones | Mezclar lo que hace la persona con lo que hace la base de datos |
| Dominio | Los conceptos del negocio y sus relaciones | Llenarlo de clases técnicas (`Controller`, `DTO`) |
| Clases de diseño | Responsabilidades y atributos que se programarán | Dibujar todas las clases sin decir qué parte del sistema muestra |
| Secuencia | Cómo colaboran las partes en **un** escenario | Querer mostrar todos los caminos en un solo diagrama |
| Estados | Por qué estados pasa **un** objeto y qué lo hace cambiar | Confundir estados con acciones («Guardando») |
| Componentes | Cómo se divide el software y quién depende de quién | Flechas sin sentido claro o dependencias circulares |
| Despliegue | Dónde se ejecuta cada parte y cómo se comunica | Olvidar la red, el respaldo o los dispositivos reales |
| Entidad-relación | Cómo se guardan los datos y sus cardinalidades | Cardinalidades que no coinciden con el diccionario de datos |
| Navegación | Cómo se pasa de una pantalla a otra según el rol | Pantallas sin salida o que el rol no puede ver |

**Diagramas como código.** El Equipo Puente escribe sus diagramas en **Mermaid** (archivos `.mmd`): se versionan con Git como cualquier otro elemento de configuración, se revisan en un pull request línea por línea y GitHub los dibuja. Un diagrama en una imagen no se puede comparar con `git diff`.

Fuentes y terminología: [fuentes verificadas del curso](../fuentes.md).

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 14:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-14/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-14/index.html`](../../interactivo/semana-14/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

El Equipo Puente cerró el elemento de trabajo **WI-14** en la rama `semana-14`. Primero mira qué cambió respecto de la semana anterior:

```bash
git switch semana-14
git diff --stat semana-13 semana-14 -- proyecto
git log --oneline semana-13..semana-14
```

Verás tres commits, del más antiguo al más reciente: *Modela el sistema con nueve diagramas como código*, *Documenta la arquitectura con seis decisiones y sus alternativas* y *Relaciona los roles de OpenUP con tareas, productos de trabajo y artefactos del caso*. Cambian 14 archivos: doce son nuevos (nueve `.mmd`, el documento de arquitectura, el diccionario de datos y `roles-entregables.md`), y se actualizan la lista de elementos de trabajo y el `README.md`.

### Bloque A · Quién cumple cada rol en el Equipo Puente

Abre [`roles-entregables.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/06-openup/roles-entregables.md), sección 1.

- [ ] Lee la tabla de roles (resumida):

  | Rol OpenUP | Integrante | Tareas principales en el proyecto | Artefacto del caso |
  |---|---|---|---|
  | Stakeholder | Rosa | Expresar necesidades, validar, aceptar | Entrevista 01, firmas del Charter, Sprint Reviews |
  | Analyst | Ana | Identificar y detallar requerimientos | Problema, matriz, casos de uso, historias |
  | Architect | Carla | Concebir y refinar la arquitectura | Documento de arquitectura |
  | Developer | Carla y Diego | Diseñar, implementar, probar como desarrollador, integrar | Diagramas de diseño, código del curso de LP2, pull requests |
  | Tester | Elena | Crear y ejecutar pruebas | Plan y casos de prueba (semana 15) |
  | Project Manager | Bruno | Planificar el proyecto y las iteraciones, evaluar resultados | Plan del proyecto, plan de T1, elementos de trabajo, riesgos |
  | Any Role | Todos | Solicitar cambios, gestionar la configuración | Solicitudes de cambio, líneas base |

- [ ] Ubica a **Carla**: cumple **dos** roles de OpenUP (Architect y Developer) y en Scrum es Developer. Además, sigue a cargo de la gestión de la configuración desde la semana 1. La nota final del archivo lo dice: *«Un rol no es una persona […]. Lo importante es que cada producto de trabajo tenga un responsable claro»*.
- [ ] Compara con la sección 3 de [`proceso-openup.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/06-openup/proceso-openup.md) (semana 12): ahí el Stakeholder incluía a la supervisora y a los vendedores; en `roles-entregables.md` solo aparece Rosa porque es quien **valida y acepta**.
- [ ] Fíjate en que Bruno firma los planes como **Project Manager**, un rol que **no existe** en Scrum: el Scrum Master facilita, pero no planifica las iteraciones.
- [ ] Explora el **mapa de roles** de la explicación interactiva: selecciona cada rol y mira qué tareas y productos se iluminan, y qué archivo real del caso los cumple.

> [!IMPORTANT]
> **Punto de control A.** Sabes responder: si el documento de arquitectura tiene un error, ¿a quién se le pide la corrección? (A **Carla**, como Architect. Cualquier integrante puede *detectar* el error y abrir la observación —eso es *Any Role*—, pero el producto tiene un solo responsable.)

### Bloque B · Productos de trabajo por categoría y su estado

Sigue en `roles-entregables.md`, sección 2: el estado de cada categoría al **14/06/2027**.

- [ ] Lee la tabla:

  | Categoría (OpenUP) | Producto de trabajo | Estado |
  |---|---|:---:|
  | Requirements | Visión (problema y objetivos), glosario, requerimientos del sistema, modelo de casos de uso | ✅ (glosario 🔄) |
  | Architecture | *Architecture Notebook* | ✅ |
  | Development | Diseño, implementación, pruebas del desarrollador, *build* | ✅ |
  | Test | Casos, guiones y registro de pruebas | 🔄 semana 15 |
  | Project Management | Plan del proyecto, plan de iteración, lista de elementos de trabajo, lista de riesgos | ✅ |
  | Deployment | Manual de usuario, capacitación, instalación | 🔄 semana 15 |
  | Environment | Proceso adaptado y plantillas | ✅ |

- [ ] Busca el **glosario**: es el único producto de Requirements que el equipo no tiene. Está pendiente como parte del informe final. ¿Qué términos del caso pondrías? (Pista: *línea base*, *venta anulada*, *stock mínimo*.)
- [ ] Observa que la **Visión** de OpenUP no es un archivo llamado `vision.md`: el equipo la cubre con el [problema de negocio](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/02-requerimientos/problema.md) y los objetivos del Charter. Lo que importa es el **contenido**, no el nombre del archivo.
- [ ] Revisa el diff de la [lista de elementos de trabajo](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/06-openup/lista-elementos-trabajo.csv): `WI-14` pasa a **Terminado** y `WI-15` (plan y casos de prueba, Elena) a **En curso**.
- [ ] **Para pensar.** La tabla de roles dice que el plan y los casos de prueba son de la «semana 15», pero el [plan de iteración T1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/06-openup/plan-iteracion-t1.md) asigna `WI-15` a la semana 14 y la lista lo marca *En curso*. ¿Es una contradicción o dos cosas distintas (empezar vs. terminar)? ¿Cómo lo escribirías para que no haya dudas?

> [!IMPORTANT]
> **Punto de control B.** Puedes nombrar, para cada categoría, **un** producto de trabajo oficial de OpenUP y el archivo del caso que lo cumple (o decir que está pendiente y en qué elemento de trabajo se hará).

### Bloque C · El documento de arquitectura: objetivos, restricciones y decisiones

Abre el [documento de arquitectura](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/07-arquitectura/documento-arquitectura.md). Lo firma Carla como Architect, con revisión de Diego y Elena, y se basa en la matriz v1.3 y las historias v1.2.

- [ ] Lee el recuadro *«Por qué recién ahora»*: la arquitectura se **heredó** del curso de LP2, se **validó** en la Elaboración con las historias de mayor riesgo (venta y stock), pero nunca se **documentó**. El documento salda la acción **AM-04** de la retrospectiva del Sprint 2 (*toda decisión técnica se anota el mismo día*).
- [ ] En la sección 1, une cada objetivo con su requerimiento: RNF-03 y RNF-04 (rapidez), **RNF-05** (venta y stock juntos o nada), RNF-01, RNF-02, RNF-07 y RF-10 (seguridad), RNF-06 (cajas y tableta). Las **restricciones** son distintas: no se eligen, se aceptan (presupuesto bajo, internet inestable por **R-05**, tecnologías que el equipo ya conoce).
- [ ] Lee las seis decisiones de la sección 2. Tres de ellas, con su contexto:

  | ID | Decisión | Alternativa descartada | Por qué | Consecuencia (lo que cuesta) |
  |---|---|---|---|---|
  | DA-03 | Registro de la venta en **una sola transacción** con el descuento de stock | Descontar stock en un proceso posterior | Cumple RNF-05 y el criterio 3 de HU-05 | Bloqueos breves en productos muy vendidos |
  | DA-04 | **Autenticación con token** y control de acceso por rol **en la API**, no solo en la interfaz | Ocultar botones en la interfaz | Un usuario no puede saltarse la interfaz para anular (RF-06, RF-10) | Cada endpoint declara qué roles lo usan |
  | DA-05 | **Servidor local** en el minimarket (mini PC) con contenedores; respaldo diario a disco externo | Servidor en la nube | R-05: sin internet no se puede vender si el servidor está en la nube | El equipo de la tienda debe cuidar el respaldo |

- [ ] Compara DA-03 con el criterio 3 de HU-05: *«Dado una venta de dos productos en la que falla el descuento del segundo, cuando se intenta registrar, entonces no se guarda la venta ni cambia ningún stock»*. La decisión de arquitectura existe **para** que ese criterio se pueda cumplir.
- [ ] Fíjate en que DA-04 va **más allá** del criterio de RF-10 (*«Un VENDEDOR no ve las opciones de anular»*): ocultar un botón no impide llamar a la API directamente. Por eso el control vive en el servidor.
- [ ] Prueba las tres decisiones en el **registro de decisiones** de la explicación interactiva: elige la alternativa descartada y mira qué requerimientos y riesgos se rompen.

> [!IMPORTANT]
> **Punto de control C.** Puedes reescribir la frase del reto de arranque («Se usó Spring Boot y Angular porque son las mejores tecnologías») como la **DA-01** del caso: decisión, alternativas (aplicación de escritorio, web monolítica), por qué (una sola instalación sirve a cajas y tableta, RNF-06; el equipo domina el estilo) y consecuencia (dos componentes que desplegar y versionar).

### Bloque D · Las vistas: un diagrama para cada interesado

Sigue en la sección 3 del documento. El equipo declara que sus vistas siguen la idea de ISO/IEC/IEEE 42010 y los niveles del modelo C4.

- [ ] Lee la tabla de vistas y fíjate en la columna **Para quién**:

  | Vista | Diagrama | Para quién | Pregunta que responde |
  |---|---|---|---|
  | Contexto | [`contexto.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/contexto.mmd) | Rosa, docente | ¿Con quién interactúa el sistema? |
  | Componentes | [`componentes.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/componentes.mmd) | Developers | ¿Cómo se divide el software? |
  | Despliegue | [`despliegue.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/despliegue.mmd) | Carla (instalación), Rosa | ¿Dónde se ejecuta cada parte? |
  | Datos | [`er.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/er.mmd) · [diccionario](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/07-arquitectura/diccionario-datos.md) | Developers | ¿Cómo se guardan los datos? |
  | Comportamiento | [`secuencia-venta.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/secuencia-venta.mmd) · [`estados-venta.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/estados-venta.mmd) | Developers, Tester | ¿Cómo se registra una venta y qué estados tiene? |

  El documento tiene ocho vistas en total; también están *Casos de uso y actividades*, *Lógica (dominio y clases)* y *Navegación*.
- [ ] Ubica los niveles C4: `contexto.mmd` es el nivel 1; `componentes.mmd` mezcla el nivel 2 (navegador, API, base de datos, caché) y el 3 (los cinco módulos dentro de la API), como dice su comentario (*«estilo C4, nivel 2 y 3»*).
- [ ] En [`despliegue.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/despliegue.mmd) busca DA-05: un **mini PC servidor en la trastienda** con Docker Compose (frontend, backend, base de datos con volumen persistente y caché), dos PC de caja y la tableta de la supervisora por **red local**, y un respaldo diario a un **disco USB externo**.
- [ ] **Para pensar.** El [problema de negocio](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/02-requerimientos/problema.md) dice que el minimarket atiende con **hasta 3 cajas** y RNF-03 se mide con **5 cajas simultáneas** (las 3 de hoy y las 2 que se abrirán en 2028). El despliegue dibuja **dos** PC de caja y la DA-03 dice que los bloqueos son *«aceptables con 2 cajas»*. ¿Qué número debería usar la arquitectura y qué cambiaría en DA-03 y en la vista de despliegue?
- [ ] En [`componentes.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/componentes.mmd) busca DA-02 (módulos de negocio) y DA-06 (la caché solo la usa Reportes). Verifica la consecuencia de DA-02: *Ventas usa Catálogo y Clientes*, y las flechas `VEN --> CAT` y `VEN --> CLI` lo muestran.
- [ ] Abre la sección 3.1: el **escenario clave** «registrar una venta» en un diagrama de secuencia corto, dentro del propio documento. Es la vista que mejor explica DA-03.
- [ ] Recorre las cinco pestañas del **visor de vistas** en la explicación interactiva y, en cada una, pulsa las decisiones para ver dónde aparecen.

> [!IMPORTANT]
> **Punto de control D.** Puedes decir qué vista le mostrarías a **Rosa** para explicarle qué pasa si se corta internet (despliegue: el servidor está en la tienda y las cajas usan la red local) y cuál a **Elena** para diseñar la prueba de RNF-05 (secuencia: el bloque `alt` de stock insuficiente).

### Bloque E · Los nueve diagramas de diseño como código

Abre la carpeta [`proyecto/diagramas/`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-14/proyecto/diagramas). Los dos primeros (`contexto.mmd` y `casos-uso.mmd`) son de la semana 2; los otros nueve llegan hoy, con Diego a cargo de los diagramas desde el acta del equipo.

- [ ] **Dominio vs. clases.** Compara [`dominio.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/dominio.mmd) con [`clases.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/clases.mmd). El dominio habla en el idioma del negocio (`LineaDeVenta`, atributos sin tipo); el diseño ya decide tipos (`BigDecimal`, `LocalDateTime`), métodos (`descontar`, `anular`) y una clase técnica (`VentaService`). Son dos productos distintos: el primero lo entiende Rosa; el segundo, quien programa.
- [ ] **Secuencia.** En [`secuencia-venta.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/secuencia-venta.mmd) sigue los 18 mensajes numerados: la pantalla calcula el total, la API **verifica el rol** (DA-04), `VentaService` abre la transacción y, dentro de un `loop`, descuenta el stock de cada línea o **revierte** (DA-03).
- [ ] **Para pensar.** En ese diagrama, el bloque `else stock insuficiente` revierte la transacción y avisa al vendedor, pero después del `loop` el diagrama sigue con *«Guarda la venta y sus detalles»*. Leído al pie de la letra, ¿la venta se guarda aunque se haya revertido? ¿Qué cambiarías para que el diagrama diga lo que el equipo quiso decir? (Lo resuelves en el reto básico.)
- [ ] **Estados.** En [`estados-venta.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/estados-venta.mmd), una venta pasa por `EnEdicion` → `Registrada` → `Anulada`. Compara con el [diccionario de datos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/07-arquitectura/diccionario-datos.md): la columna `VENTA.estado` solo admite **REGISTRADA o ANULADA**. `EnEdicion` existe en la pantalla, no en la base de datos.
- [ ] **Actividades.** [`actividades-venta.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/actividades-venta.mmd) cuenta el proceso **en caja**, desde que el cliente llega hasta que se cobra, con las decisiones *¿Lo encuentra?*, *¿Hay más productos?*, *¿Registrar documento?* y *¿Stock suficiente?*. Nadie habla de transacciones: es el flujo del negocio.
- [ ] **Datos.** En [`er.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/er.mmd), `USUARIO` se relaciona **dos veces** con `VENTA` (registra y anula). Lee en el diccionario por qué `precio_unitario` se copia en `DETALLE_VENTA`: *«si el precio del producto cambia mañana, la venta de hoy debe seguir mostrando el precio cobrado»*. Cada columna del diccionario tiene su requerimiento.
- [ ] **Navegación.** [`navegacion.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/navegacion.mmd) muestra las pantallas desde el menú principal *según el rol*, y colorea las que son solo de ADMIN (usuarios, categorías) y de supervisión (anular, reportes).

> [!IMPORTANT]
> **Punto de control E.** Para cada uno de los nueve diagramas nuevos sabes decir **qué pregunta responde** y **a qué requerimiento o decisión** se refiere. Si un diagrama no responde ninguna pregunta de nadie, sobra.

### Bloque F · Atributos de calidad y riesgos técnicos

Vuelve al documento de arquitectura, secciones 4 a 6.

- [ ] Lee la tabla de atributos de calidad: cada RNF tiene una **táctica** y un **cómo se verifica**. Por ejemplo, RNF-05 → DA-03 → *CP-06 (fallo simulado)*; RNF-03 → transacción corta e índices en `producto(nombre)` y `venta(fecha)` → *CP-04 con cronómetro*. Los casos de prueba **CP-xx** son la promesa para la semana 15: aún no existen, pero ya tienen número.
- [ ] Lee los dos **riesgos técnicos** (falla del mini PC servidor; crecimiento de la tabla de ventas) y su mitigación. El primero es la consecuencia negativa de DA-05.
- [ ] Revisa el **registro de decisiones técnicas** (sección 6): la decisión de usar BCrypt del 19/05/2027 (Sprint 2, tareas T20 y T24) quedó registrada con fecha, autora, revisora y dónde se aplicó. Ese registro es la acción AM-04 hecha costumbre.

> [!IMPORTANT]
> **Punto de control F (clave).** Toda decisión DA-xx se traza **hacia atrás** a un requerimiento, restricción o riesgo, y **hacia adelante** a una vista donde se ve y a una forma de verificarla. Si a una decisión le falta alguno de los tres, está incompleta.

## 🚀 Ahora tu proyecto

Repite el taller con el proyecto de tu equipo. Tus insumos son la matriz de requerimientos vigente, las historias de usuario, el registro de riesgos, el Charter y tu `proceso-openup.md`. Usa las plantillas de [documento de arquitectura](../../plantillas/documento-arquitectura.md) y la [guía de diagramas](../../plantillas/guia-diagramas.md).

- [ ] **1. Roles y entregables.** Crea `proyecto/06-openup/roles-entregables.md` con dos tablas, como en el caso: (a) rol de OpenUP → integrante → tareas → productos de trabajo → **archivo real** de tu repositorio; (b) categoría → productos → estado (✅ / 🔄 / pendiente con su elemento de trabajo).
- [ ] **2. Objetivos y restricciones.** Copia la plantilla a `proyecto/07-arquitectura/documento-arquitectura.md` y llena la sección 1: cada objetivo con su RNF o RF; cada restricción con su origen (Charter, riesgo, medición).
- [ ] **3. Decisiones.** Registra **al menos cinco** decisiones DA-xx, cada una con al menos **una alternativa** descartada, el porqué (con IDs de requerimientos o riesgos) y una consecuencia **negativa**.
- [ ] **4. Vistas.** Llena la tabla de vistas: diagrama, **para quién** y qué pregunta responde. Como mínimo: contexto, componentes, despliegue, datos y un escenario de secuencia.
- [ ] **5. Diagramas como código.** En `proyecto/diagramas/`, escribe en Mermaid los diagramas que falten (dominio, clases, secuencia, estados, actividades, componentes, despliegue, ER, navegación). Revisa cada uno con la lista de errores típicos de la guía de diagramas.
- [ ] **6. Diccionario de datos.** Crea `proyecto/07-arquitectura/diccionario-datos.md`: tabla, columna, tipo, restricción, descripción y **requerimiento**. Comprueba que coincide con tu diagrama ER.
- [ ] **7. Atributos de calidad.** Por cada RNF, una táctica y un caso de prueba previsto (CP-xx) para la semana 15.
- [ ] **8. Actualiza** la lista de elementos de trabajo (el elemento de arquitectura pasa a *Terminado*) y `proyecto/README.md` con las filas nuevas.

> [!TIP]
> Antes de subir, pasa tres de tus decisiones por el **registro de decisiones** de la explicación interactiva: si no puedes nombrar qué requerimiento o riesgo se rompería con la alternativa descartada, tu decisión todavía no está justificada.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo |
|---|---|
| `proyecto/06-openup/roles-entregables.md` | Siete roles con integrante, tareas, productos y archivo real; estado por categoría |
| `proyecto/07-arquitectura/documento-arquitectura.md` | Objetivos y restricciones con origen; 5 o más decisiones con alternativas y consecuencias; tabla de vistas; escenario clave; atributos de calidad; riesgos técnicos; registro de decisiones |
| `proyecto/07-arquitectura/diccionario-datos.md` | Todas las tablas del ER con tipo, restricción y requerimiento |
| `proyecto/diagramas/*.mmd` | Los diagramas de diseño en Mermaid, cada uno con un comentario `%%` que diga qué muestra |
| `proyecto/06-openup/lista-elementos-trabajo.csv` | El elemento de arquitectura en *Terminado* |
| `proyecto/README.md` | Filas nuevas para roles, arquitectura y diagramas |

## 🤝 Dinámica de equipo: "Defiende tu decisión" (25 min)

**Objetivo:** que cada decisión de arquitectura sobreviva a las preguntas de quienes la van a sufrir antes de quedar en el documento.

| Rol | Quién | Qué hace |
|---|---|---|
| Architect | Quien tenga ese rol en el equipo | Presenta la decisión: contexto, decisión, alternativas, porqué y consecuencias |
| Abogado de la alternativa | 1 integrante | Defiende con argumentos la alternativa **descartada** |
| Stakeholder | 1 integrante (en el papel de la patrocinadora) | Pregunta qué cambia para el negocio: costo, qué pasa si algo falla |
| Tester | 1 integrante | Pregunta: «¿cómo lo voy a verificar?» y propone el caso de prueba |
| Project Manager | Quien tenga ese rol | Controla el tiempo (5 min por decisión) y anota los cambios |

1. **(2 min)** El Project Manager elige las **cuatro** decisiones más discutibles del borrador.
2. **(16 min)** Por cada decisión: el Architect la presenta (1 min), el abogado defiende la alternativa (1 min), el Stakeholder y el Tester preguntan (2 min) y el equipo decide en 1 minuto: **se mantiene**, **se reescribe** (falta un porqué o una consecuencia) o **cambia**.
3. **(5 min)** Reescriban juntos la consecuencia o el porqué de una decisión marcada «se reescribe».
4. **(2 min)** El Project Manager anota en la sección 6 del documento (registro de decisiones) la fecha, quién decidió y quién revisó.

> [!TIP]
> El abogado de la alternativa no «pierde» si la decisión se mantiene: su trabajo es que el equipo escriba el porqué **completo**. Si su argumento no se puede rebatir en 2 minutos, anótalo como consecuencia o como riesgo técnico.

## 🆘 ¿Te atascaste?

<details>
<summary><b>Nuestra arquitectura «no tiene decisiones»: usamos lo que nos enseñaron</b></summary>

Usar lo que el equipo ya conoce **es** una decisión, y una muy razonable (el Equipo Puente la anota como restricción y como porqué de DA-01). Pregúntate qué alternativas había: ¿web o escritorio?, ¿servidor local o en la nube?, ¿dónde se controla el acceso?, ¿cómo se garantiza que la venta y el stock no se desincronicen? Cada respuesta es una DA-xx.
</details>

<details>
<summary><b>No sabemos si algo es un objetivo o una restricción</b></summary>

Un **objetivo** de arquitectura sale de un requerimiento y el equipo busca cumplirlo (RNF-05: venta y stock juntos o nada). Una **restricción** viene de afuera y no se discute: presupuesto, plazo, conexión inestable, tecnologías permitidas. Si puedes negociarla con la patrocinadora, probablemente es un requerimiento.
</details>

<details>
<summary><b>Nuestro diagrama de clases tiene 40 clases y nadie lo entiende</b></summary>

Decide **qué pregunta** responde. El Equipo Puente dibuja solo la capa de dominio y el servicio de ventas (siete clases y dos enumeraciones). Los controladores, DTO y repositorios se repiten en todos los módulos: descríbelos una vez en el texto («cada módulo tiene sus capas», DA-02) en lugar de dibujarlos todos.
</details>

<details>
<summary><b>Mermaid no dibuja nuestro diagrama</b></summary>

Revisa tres cosas: (1) etiquetas con paréntesis, dos puntos o tildes en nodos de `flowchart` deben ir **entre comillas dobles**; (2) usa `<br/>` para saltos de línea; (3) en `erDiagram` y `classDiagram` los nombres no llevan espacios. Pega el diagrama en el editor en línea de Mermaid o en una vista previa de GitHub antes del commit, y copia los ejemplos mínimos de la [guía de diagramas](../../plantillas/guia-diagramas.md).
</details>

<details>
<summary><b>¿Un integrante puede tener dos roles de OpenUP? ¿Y un rol dos integrantes?</b></summary>

Sí a las dos. En el caso, Carla es Architect y Developer, y el rol Developer lo comparten Carla y Diego. Lo que debe quedar claro es quién **responde** por cada producto de trabajo: el documento de arquitectura es de Carla, aunque Diego y Elena lo revisen.
</details>

<details>
<summary><b>¿Necesito C4 y 42010 o basta con «poner los diagramas»?</b></summary>

No tienes que seguir la norma al pie de la letra, pero sí su idea: **cada vista para un interesado y una pregunta**. C4 te da un orden para empezar (contexto → contenedores → componentes) y evita el error más común: empezar por el diagrama de clases.
</details>

## 🏆 Retos por niveles

### 🥉 Básico · Que la secuencia diga lo que pasa

Reescribe [`secuencia-venta.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/secuencia-venta.mmd) para que, cuando un producto no tiene stock, quede **claro** que la venta no se guarda y el flujo termina. Mantén los cinco participantes y la numeración automática.

<details>
<summary>Pista</summary>

Mermaid tiene el bloque `break` para «interrumpir el flujo si se cumple una condición». Pon el `break stock insuficiente` dentro del `loop`, con la reversión y los mensajes de error adentro; después del `loop`, el camino que guarda y confirma la venta queda solo para cuando todo el stock alcanzó. Compara tu versión con la sección 3.1 del documento de arquitectura, que usa un `alt` sin `loop`.
</details>

### 🥈 Intermedio · La decisión que falta

El diccionario de datos usa tipos como `NUMBER` y `VARCHAR`, y la vista de componentes solo dice *«Base de datos relacional»*. Ninguna de las seis decisiones explica **qué** sistema de base de datos se usa ni por qué. Redacta la **DA-07** para el Equipo Puente con el formato del documento: decisión, al menos dos alternativas, porqué (con restricciones o requerimientos del caso) y consecuencias.

<details>
<summary>Pista</summary>

Mira las restricciones del Charter §11 (*sin presupuesto para licencias*) y del documento (*tecnologías conocidas por el equipo, las del curso de LP2*), y los requerimientos que dependen de la base de datos: RNF-05 (transacciones), RNF-03 (índices) y el respaldo diario de DA-05. El [acta del equipo](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/00-equipo/acta-equipo.md) dice que Carla trabajó el backend de LP2 con Spring Boot y Oracle: confírmalo con ella antes de escribirlo, porque una decisión no se inventa.
</details>

### 🥇 Avanzado · ¿Local o en la nube? Audita la DA-05

La DA-05 elige un servidor local «por el riesgo R-05». Pero el [registro de riesgos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/04-charter/riesgos.csv) dice de R-05: *«Medición del 21 al 23/04/2027: una caída de 4 min en 3 días. No se activa el plan B»*, y el plan B era justamente el servidor en la red local. Además, el presupuesto del [Charter §9](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/04-charter/project-charter.md#9-estimación-y-presupuesto-referencial) incluye un *«Servidor en la nube (4 meses)»*, y el documento de arquitectura cita el *Charter §11* para la restricción de un solo servidor en el local. Escribe un informe de una página para Carla: ¿la DA-05 está bien justificada?, ¿qué artefactos se contradicen?, ¿hace falta una solicitud de cambio o basta con corregir la redacción?

<details>
<summary>Pista</summary>

Separa dos preguntas: (1) ¿es **buena** la decisión? (una caída de 4 minutos puede ser poco, pero el impacto de R-05 es 5: sin ventas no hay negocio); (2) ¿es **coherente** con el resto del repositorio? Revisa R-05, Charter §9 y §11, el enunciado del trabajo (supuesto *«conexión a internet estable»*) y la respuesta del guion de sustentación de la U1. Decide con el criterio de la semana 13: si cambia el alcance o el costo comprometido, va por solicitud de cambio; si solo es redacción, es un hallazgo de auditoría.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Qué relación hay entre un rol, una tarea y un producto de trabajo en OpenUP?</b></summary>

Un **rol** (conjunto de responsabilidades) **realiza tareas**, y cada tarea **crea o modifica productos de trabajo**. Por ejemplo, el Architect realiza la tarea de concebir y refinar la arquitectura, y produce el *Architecture Notebook*. Una persona puede cumplir varios roles (Carla es Architect y Developer).
</details>

<details>
<summary><b>2. Nombra un producto de trabajo oficial de OpenUP de cada una de estas categorías: Requirements, Architecture, Test y Project Management.</b></summary>

Requirements: *Vision*, *Glossary*, *System-Wide Requirements*, *Use-Case Model* o *Use Case*. Architecture: *Architecture Notebook*. Test: *Test Case*, *Test Script* o *Test Log*. Project Management: *Project Plan*, *Iteration Plan*, *Work Items List* o *Risk List*.
</details>

<details>
<summary><b>3. Según ISO/IEC/IEEE 42010, ¿por qué una arquitectura se describe con varias vistas y no con un solo diagrama?</b></summary>

Porque el sistema tiene **interesados con inquietudes distintas**: Rosa quiere saber qué pasa si se corta internet; un Developer, cómo se divide el código; Elena, cómo se registra una venta para probarla. Cada **vista** responde a las inquietudes de unos interesados según un **punto de vista**. En el caso, la tabla de vistas del documento tiene la columna «Para quién».
</details>

<details>
<summary><b>4. ¿Qué partes tiene una decisión de arquitectura bien registrada? Usa la DA-03 como ejemplo.</b></summary>

Contexto, decisión, alternativas, porqué y consecuencias. DA-03: registrar la venta en **una sola transacción** con el descuento de stock (decisión); alternativa: descontar el stock en un proceso posterior; porqué: cumple **RNF-05** y el criterio 3 de HU-05; consecuencia: bloqueos breves en productos muy vendidos. Se ve en la vista de secuencia y se verificará con el caso de prueba CP-06.
</details>

<details>
<summary><b>5. En el modelo C4, ¿qué es un «contenedor»? ¿Es lo mismo que un contenedor de Docker?</b></summary>

En C4, un contenedor es una aplicación o un almacén de datos que se ejecuta por separado: en el caso, la aplicación web Angular, la API Spring Boot, la base de datos y la caché (nivel 2). **No** es lo mismo que un contenedor de Docker, aunque en el despliegue del caso (DA-05) cada uno de esos contenedores C4 corra dentro de un contenedor Docker.
</details>

## 🏠 Actividad autónoma (2 h)

**Desarrollo del proyecto del semestre: documento de arquitectura.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/06-openup/roles-entregables.md` con los siete roles, sus integrantes, tareas, productos de trabajo y el archivo real que cumple cada producto.
- [ ] `proyecto/07-arquitectura/documento-arquitectura.md` con **cinco o más decisiones** DA-xx, cada una con alternativa, porqué trazado a un RF, RNF, restricción o riesgo, y una consecuencia negativa.
- [ ] La tabla de **vistas** con «para quién» y «qué pregunta responde», y el escenario clave en un diagrama de secuencia.
- [ ] Al menos **seis diagramas** Mermaid en `proyecto/diagramas/` que se dibujen sin errores en GitHub.
- [ ] `proyecto/07-arquitectura/diccionario-datos.md` coherente con el diagrama ER.
- [ ] Un **pull request** revisado por quien cumple el rol de Tester, con el resultado de «Defiende tu decisión» en la descripción.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Explicar la relación entre roles, tareas y productos de trabajo de OpenUP.
- [ ] Asignar los siete roles de OpenUP a las personas de mi equipo y nombrar el producto de trabajo del que responde cada una.
- [ ] Registrar una decisión de arquitectura con alternativas, porqué y consecuencias.
- [ ] Describir una arquitectura con vistas para interesados concretos (ISO/IEC/IEEE 42010) y ubicarlas en los niveles del modelo C4.
- [ ] Elegir el tipo de diagrama según la pregunta que debe responder y escribirlo como código en Mermaid.
- [ ] Trazar cada decisión hacia un requerimiento y hacia una forma de verificarla.

**Guarda tu avance:**

```bash
git switch -c semana-14-arquitectura
git add proyecto/06-openup/ proyecto/07-arquitectura/ proyecto/diagramas/ proyecto/README.md
git commit -m "Documenta la arquitectura con decisiones, vistas y diagramas como código"
git push -u origin semana-14-arquitectura   # luego abre el pull request en GitHub
```

Compara con el caso guía: `git diff origin/semana-13 origin/semana-14 -- proyecto/` desde el repositorio del curso.

**La próxima semana:** seguirás en la Transición con el rol de **Tester**: convertirás los criterios de aceptación y los atributos de calidad (los CP-xx que hoy quedaron anunciados) en un **plan de pruebas** con sus casos, los ejecutarás y registrarás los defectos.
