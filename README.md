<h1 align="center">Ingeniería de Software I · Sistema de Ventas</h1>

<h3 align="center">Aplica SWEBOK, Scrum y OpenUP a un proyecto de software real:<br />inícialo con un Project Charter, gestiónalo con Scrum y adáptalo a OpenUP</h3>

<p align="center">UPeU · EP Ingeniería de Sistemas · Ciclo 6 · Semestre 2027-1 · Docente: Noe Wilber Tipo Mamani</p>

<p align="center">
  <img src="https://img.shields.io/badge/SWEBOK-v4.0-0B63C5?style=flat-square" alt="SWEBOK v4.0" />
  <img src="https://img.shields.io/badge/Scrum-Gu%C3%ADa_2020-157347?style=flat-square" alt="Guía de Scrum 2020" />
  <img src="https://img.shields.io/badge/OpenUP-EPF-6D28D9?style=flat-square" alt="OpenUP" />
  <img src="https://img.shields.io/badge/Informe-APA_7-B45309?style=flat-square" alt="Informe APA 7" />
  <img src="https://img.shields.io/badge/Sitio-MkDocs_Material-526CFE?style=flat-square&logo=materialformkdocs&logoColor=white" alt="MkDocs Material" />
</p>

<p align="center">
  <a href="https://upeu271.github.io/271-SW1-corp-sales/interactivo/"><img src="https://img.shields.io/badge/%E2%96%B6%20Abrir%20la%20simulaci%C3%B3n%20interactiva-0B63C5?style=for-the-badge" alt="▶ Abrir la simulación interactiva" /></a>
</p>

<p align="center">
  <a href="#el-recorrido">Recorrido</a> &nbsp;·&nbsp;
  <a href="#cómo-trabajar">Cómo trabajar</a> &nbsp;·&nbsp;
  <a href="#las-16-semanas">16 semanas</a> &nbsp;·&nbsp;
  <a href="#evaluación">Evaluación</a> &nbsp;·&nbsp;
  <a href="docs/curso/README.md">Índice del curso</a> &nbsp;·&nbsp;
  <a href="docs/plantillas/README.md">Plantillas</a> &nbsp;·&nbsp;
  <a href="docs/meditaciones.md">Meditaciones</a>
</p>

---

## Propósito

Este curso no es de programación: es de **ingeniería**. Tomas el **Sistema de Ventas** que programaste en
[Lenguaje de Programación II](https://github.com/upeu271/271-LP2-corp-sales) y lo tratas como lo trataría un equipo profesional:
con requerimientos trazables, control de cambios, un Project Charter, un proceso Scrum con métricas y su adaptación al ciclo de vida de OpenUP.

Lo que evoluciona semana a semana no es código, sino los **artefactos del proyecto**: el Charter, la matriz de requerimientos,
el Product Backlog, el documento de arquitectura y los casos de prueba. Todos viven en [`proyecto/`](proyecto/) como Markdown y CSV,
para que `git diff` te muestre exactamente qué cambió.

> [!NOTE]
> **Resultado de aprendizaje de la asignatura.** Aplicas SWEBOK y dos marcos ágiles (Scrum y OpenUP) en un proyecto de software:
> lo inicias con un Project Charter, lo gestionas con roles, artefactos y eventos de Scrum, y lo comparas frente al ciclo de vida,
> fases, roles y entregables de OpenUP.

**Producto del curso:** un **proyecto integrador sustentado** que consolida el Charter y los artefactos Scrum, evidencia tareas
e iteraciones bajo OpenUP e incorpora el documento de arquitectura y los casos de prueba ejecutados, entregado como
**informe en formato APA 7** ([plantilla Word y PDF](docs/plantillas/informe/README.md)).

## El recorrido

<p align="center">
  <img src="docs/assets/recorrido.svg" width="100%" alt="Animación: una ficha recorre cinco estaciones —SWEBOK, Project Charter, Scrum, OpenUP y sustentación— y en cada una se ilumina el artefacto que produce el equipo." />
</p>

<details>
<summary><b>El mismo recorrido en Mermaid (alternativa accesible)</b></summary>
<br />

```mermaid
flowchart LR
    subgraph U1["Unidad 1 · SWEBOK"]
        A["📚 SWEBOK<br/>S1–S4<br/>mapa de áreas · matriz de requerimientos<br/>control de cambios"] --> B["📝 Project Charter<br/>S4–S6<br/>objetivos · EDT · riesgos"]
    end
    subgraph U2["Unidad 2 · Scrum"]
        C["🔁 Scrum<br/>S7–S11<br/>historias · backlog · sprint<br/>burndown · retrospectiva"]
    end
    subgraph U3["Unidad 3 · OpenUP"]
        D["🧭 OpenUP<br/>S12–S15<br/>fases · iteraciones<br/>arquitectura · pruebas"] --> E["🎤 Sustentación<br/>S16<br/>informe APA 7"]
    end
    B --> C --> D
```

</details>

## Cómo trabajar

**Requisitos:** Git, un editor de Markdown (VS Code o IntelliJ IDEA) y un navegador. Para el informe, Microsoft Word o LibreOffice.

- [ ] **1. Clona el repositorio**

  ```bash
  git clone git@github.com:upeu271/271-SW1-corp-sales.git
  cd 271-SW1-corp-sales
  ```

- [ ] **2. Cámbiate a la rama de la semana** (cada rama tiene los artefactos del caso guía al final de esa sesión)

  ```bash
  git switch semana-01
  ls proyecto/
  ```

- [ ] **3. Compara semanas** para ver cómo crece el proyecto

  ```bash
  git diff semana-03 semana-04 --stat     # qué archivos cambiaron
  git diff semana-03 semana-04 -- proyecto/  # el detalle línea por línea
  ```

- [ ] **4. Sigue la guía de la semana** en el [sitio del curso](https://upeu271.github.io/271-SW1-corp-sales/) o en [`docs/curso/`](docs/curso/README.md)
- [ ] **5. Aplica lo mismo a tu proyecto** con las [plantillas de artefactos](docs/plantillas/README.md) y súbelo al repositorio de tu equipo

> [!TIP]
> Para ver el sitio en tu equipo: `pip install -r requirements.txt` y luego `mkdocs serve`.
> Si cambias fechas o la duración de las sesiones, edita solo `curso/calendario.json` y ejecuta `node curso/generar.mjs`.

## Las 16 semanas

<!-- gen:semanas -->
| Sem | Fechas | Tema | Rama | Guía | Interactiva | Meditación |
|:---:|---|---|---|---|---|---|
| 1 | 15/03–21/03/2027 | Introducción al curso y SWEBOK | [`semana-01`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-01) | [Guía](docs/curso/sesiones/semana-01-introduccion-swebok.md) | [▶ Abrir](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-01/) | [Una casa edificada con sabiduría](docs/curso/meditaciones/semana-01.md) |
| 2 | 22/03–28/03/2027 | SWEBOK: Requerimientos, Arquitectura y Diseño | [`semana-02`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-02) | [Guía](docs/curso/sesiones/semana-02-requerimientos-arquitectura-diseno.md) | [▶ Abrir](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-02/) | [Pronto para oír](docs/curso/meditaciones/semana-02.md) |
| 3 | 29/03–04/04/2027 | SWEBOK: Construcción, Pruebas y Gestión de la Configuración | [`semana-03`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-03) | [Guía](docs/curso/sesiones/semana-03-construccion-pruebas-configuracion.md) | [▶ Abrir](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-03/) | [Que tu sí sea sí](docs/curso/meditaciones/semana-03.md) |
| 4 | 05/04–11/04/2027 | SWEBOK: Operaciones y Mantenimiento · Project Charter | [`semana-04`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-04) | [Guía](docs/curso/sesiones/semana-04-operaciones-mantenimiento-charter.md) | [▶ Abrir](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-04/) | [Calcular el costo antes de edificar](docs/curso/meditaciones/semana-04.md) |
| 5 | 12/04–18/04/2027 | **Evaluación de la Unidad I** | [`semana-05`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-05) | [Guía](docs/curso/sesiones/semana-05-evaluacion-unidad-1.md) | [▶ Abrir](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-05/) | [Preparados para presentar defensa](docs/curso/meditaciones/semana-05.md) |
| 6 | 19/04–25/04/2027 | **Sustentación del Project Charter: roles, artefactos y eventos Scrum** | [`semana-06`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-06) | [Guía](docs/curso/sesiones/semana-06-sustentacion-charter-scrum.md) | [▶ Abrir](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-06/) | [En la multitud de consejeros](docs/curso/meditaciones/semana-06.md) |
| 7 | 26/04–02/05/2027 | Fundamentos ágiles: Scrum, Kanban y XP | [`semana-07`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-07) | [Guía](docs/curso/sesiones/semana-07-fundamentos-agiles.md) | [▶ Abrir](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-07/) | [Mejores son dos que uno](docs/curso/meditaciones/semana-07.md) |
| 8 | 03/05–09/05/2027 | Scrum: roles y eventos | [`semana-08`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-08) | [Guía](docs/curso/sesiones/semana-08-scrum-roles-eventos.md) | [▶ Abrir](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-08/) | [Diversidad de dones, un mismo propósito](docs/curso/meditaciones/semana-08.md) |
| 9 | 10/05–16/05/2027 | Scrum: artefactos y herramientas | [`semana-09`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-09) | [Guía](docs/curso/sesiones/semana-09-scrum-artefactos.md) | [▶ Abrir](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-09/) | [Administradores de talentos](docs/curso/meditaciones/semana-09.md) |
| 10 | 17/05–23/05/2027 | Scrum: sprints, retrospectiva y métricas | [`semana-10`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-10) | [Guía](docs/curso/sesiones/semana-10-sprint-retrospectiva-metricas.md) | [▶ Abrir](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-10/) | [Escudriñemos nuestros caminos](docs/curso/meditaciones/semana-10.md) |
| 11 | 24/05–30/05/2027 | **Evaluación de la Unidad II** | [`semana-11`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-11) | [Guía](docs/curso/sesiones/semana-11-evaluacion-unidad-2.md) | [▶ Abrir](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-11/) | [No nos cansemos de hacer el bien](docs/curso/meditaciones/semana-11.md) |
| 12 | 31/05–06/06/2027 | Ciclo de vida OpenUP | [`semana-12`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-12) | [Guía](docs/curso/sesiones/semana-12-ciclo-vida-openup.md) | [▶ Abrir](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-12/) | [Todo tiene su tiempo](docs/curso/meditaciones/semana-12.md) |
| 13 | 07/06–13/06/2027 | OpenUP: fases y disciplinas | [`semana-13`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-13) | [Guía](docs/curso/sesiones/semana-13-openup-fases-disciplinas.md) | [▶ Abrir](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-13/) | [Nehemías recorre los muros](docs/curso/meditaciones/semana-13.md) |
| 14 | 14/06–20/06/2027 | OpenUP: roles y entregables | [`semana-14`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-14) | [Guía](docs/curso/sesiones/semana-14-openup-roles-entregables.md) | [▶ Abrir](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-14/) | [Como perito arquitecto](docs/curso/meditaciones/semana-14.md) |
| 15 | 21/06–27/06/2027 | OpenUP: tareas e iteraciones | [`semana-15`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-15) | [Guía](docs/curso/sesiones/semana-15-openup-tareas-iteraciones.md) | [▶ Abrir](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-15/) | [Prueba a tus siervos diez días](docs/curso/meditaciones/semana-15.md) |
| 16 | 28/06–04/07/2027 | **Evaluación de la Unidad III y sustentación del proyecto integrador** | [`semana-16`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-16) | [Guía](docs/curso/sesiones/semana-16-evaluacion-unidad-3-sustentacion.md) | [▶ Abrir](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-16/) | [Un espíritu superior](docs/curso/meditaciones/semana-16.md) |
<!-- /gen:semanas -->

## Evaluación

| Componente | Producto de la unidad | Sesiones | Total |
|---|:---:|:---:|:---:|
| Unidad 1 · Cuerpo de Conocimiento de Ingeniería de Software: **Project Charter** fundamentado en SWEBOK | 20 % | 5 % | 25 % |
| Unidad 2 · Metodología ágil Scrum: **avance del proyecto gestionado con Scrum** | 20 % | 5 % | 25 % |
| Unidad 3 · Metodología ágil OpenUP: **proyecto integrador sustentado** | 30 % | 10 % | 40 % |
| Competencia general: Investigación e innovación | — | — | 10 % |
| **Total** | | | **100 %** |

Nota mínima aprobatoria: **13**. Las evaluaciones de unidad son en las semanas **5** (y sustentación en la 6), **11** y **16**.

## Estructura del repositorio

```text
271-SW1-corp-sales/
├── proyecto/                 # caso guía: artefactos del Sistema de Ventas (crecen semana a semana)
├── curso/
│   ├── calendario.json       # fuente única de fechas, duración y URL
│   └── generar.mjs           # regenera índices, tablas y menús
├── docs/                     # sitio MkDocs (una sola fuente para GitHub y Pages)
│   ├── curso/sesiones/       # una guía por semana
│   ├── curso/meditaciones/   # una meditación por semana
│   ├── interactivo/          # explicaciones interactivas en HTML (abren con doble clic)
│   ├── plantillas/           # plantillas de artefactos e informe APA 7 (Word y PDF)
│   └── assets/               # recorrido.svg y estilos del sitio
├── herramientas/             # scripts reproducibles (informe .docx)
├── mkdocs.yml · overrides/   # configuración del sitio
└── .github/                  # publicación en gh-pages y plantilla de pull request
```

## Créditos

Curso de la Universidad Peruana Unión, EP Ingeniería de Sistemas. El caso guía continúa el Sistema de Ventas de
[Lenguaje de Programación II](https://github.com/upeu271/271-LP2-corp-sales). La organización del caso, *Minimarket El Puente*, es ficticia.
