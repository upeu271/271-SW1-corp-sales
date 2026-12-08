# Ingeniería de Software I · Sistema de Ventas

<!-- Archivo generado por curso/generar.mjs a partir de curso/calendario.json. No lo edites a mano. -->

Curso de 16 semanas en el que aplicas **SWEBOK, Scrum y OpenUP** a un proyecto de software real.
El caso guía es el **Sistema de Ventas** del curso de Lenguaje de Programación II: aquí no se programa,
se **gestiona y documenta** el proyecto con artefactos que crecen semana a semana.

| Dato | Valor |
|---|---|
| Semestre | 2027-1 (EP Ingeniería de Sistemas, ciclo 6) |
| Duración de cada sesión | **4 horas académicas** (2 h teoría + 2 h práctica) |
| Trabajo autónomo por semana | 2 h |
| Explicaciones interactivas | [Portada interactiva](https://upeu271.github.io/271-SW1-corp-sales/interactivo/) |
| Plantillas de artefactos | [Plantillas](../plantillas/README.md) |
| Meditaciones | [Las 16 meditaciones del curso](../meditaciones.md) |

> [!NOTE]
> Las fechas, la duración y la URL de Pages se cambian **solo** en `curso/calendario.json`.
> Después ejecuta `node curso/generar.mjs` desde la raíz para actualizar este índice, el README, la portada y las guías.

## Cómo se usa

1. Cada semana tiene una **rama** con los artefactos del caso guía tal como quedan al final de esa sesión. Las ramas son acumulativas.
2. Sigue la **guía** de la semana: primero trabajas sobre el caso guía y después aplicas lo mismo a **tu proyecto**.
3. Abre la **explicación interactiva** para recorrer la teoría con diagramas, simuladores y un mini-quiz.

```bash
git fetch origin
git switch semana-02            # artefactos del caso guía al final de la semana 2
git diff semana-02 semana-03    # qué artefactos se agregaron o cambiaron en la semana 3
```

## Calendario

| Sem | Unidad | Fechas | Tema | Rama | Guía | Explicación | Meditación |
|:---:|:---:|---|---|---|---|---|---|
| 1 | U1 | 15/03–21/03/2027 | Introducción al curso y SWEBOK | [`semana-01`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-01) | [Guía](sesiones/semana-01-introduccion-swebok.md) | [Interactiva](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-01/) | [Una casa edificada con sabiduría](meditaciones/semana-01.md) |
| 2 | U1 | 22/03–28/03/2027 | SWEBOK: Requerimientos, Arquitectura y Diseño | [`semana-02`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-02) | [Guía](sesiones/semana-02-requerimientos-arquitectura-diseno.md) | [Interactiva](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-02/) | [Pronto para oír](meditaciones/semana-02.md) |
| 3 | U1 | 29/03–04/04/2027 | SWEBOK: Construcción, Pruebas y Gestión de la Configuración | [`semana-03`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-03) | [Guía](sesiones/semana-03-construccion-pruebas-configuracion.md) | [Interactiva](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-03/) | [Que tu sí sea sí](meditaciones/semana-03.md) |
| 4 | U1 | 05/04–11/04/2027 | SWEBOK: Operaciones y Mantenimiento · Project Charter | [`semana-04`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-04) | [Guía](sesiones/semana-04-operaciones-mantenimiento-charter.md) | [Interactiva](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-04/) | [Calcular el costo antes de edificar](meditaciones/semana-04.md) |
| 5 | U1 | 12/04–18/04/2027 | **Evaluación de la Unidad I** | [`semana-05`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-05) | [Guía](sesiones/semana-05-evaluacion-unidad-1.md) | [Interactiva](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-05/) | [Preparados para presentar defensa](meditaciones/semana-05.md) |
| 6 | U1 | 19/04–25/04/2027 | **Sustentación del Project Charter: roles, artefactos y eventos Scrum** | [`semana-06`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-06) | [Guía](sesiones/semana-06-sustentacion-charter-scrum.md) | [Interactiva](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-06/) | [En la multitud de consejeros](meditaciones/semana-06.md) |
| 7 | U2 | 26/04–02/05/2027 | Fundamentos ágiles: Scrum, Kanban y XP | [`semana-07`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-07) | [Guía](sesiones/semana-07-fundamentos-agiles.md) | [Interactiva](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-07/) | [Mejores son dos que uno](meditaciones/semana-07.md) |
| 8 | U2 | 03/05–09/05/2027 | Scrum: roles y eventos | [`semana-08`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-08) | [Guía](sesiones/semana-08-scrum-roles-eventos.md) | [Interactiva](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-08/) | [Diversidad de dones, un mismo propósito](meditaciones/semana-08.md) |
| 9 | U2 | 10/05–16/05/2027 | Scrum: artefactos y herramientas | [`semana-09`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-09) | [Guía](sesiones/semana-09-scrum-artefactos.md) | [Interactiva](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-09/) | [Administradores de talentos](meditaciones/semana-09.md) |
| 10 | U2 | 17/05–23/05/2027 | Scrum: sprints, retrospectiva y métricas | [`semana-10`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-10) | [Guía](sesiones/semana-10-sprint-retrospectiva-metricas.md) | [Interactiva](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-10/) | [Escudriñemos nuestros caminos](meditaciones/semana-10.md) |
| 11 | U2 | 24/05–30/05/2027 | **Evaluación de la Unidad II** | [`semana-11`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-11) | [Guía](sesiones/semana-11-evaluacion-unidad-2.md) | [Interactiva](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-11/) | [No nos cansemos de hacer el bien](meditaciones/semana-11.md) |
| 12 | U3 | 31/05–06/06/2027 | Ciclo de vida OpenUP | [`semana-12`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-12) | [Guía](sesiones/semana-12-ciclo-vida-openup.md) | [Interactiva](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-12/) | [Todo tiene su tiempo](meditaciones/semana-12.md) |
| 13 | U3 | 07/06–13/06/2027 | OpenUP: fases y disciplinas | [`semana-13`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-13) | [Guía](sesiones/semana-13-openup-fases-disciplinas.md) | [Interactiva](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-13/) | [Nehemías recorre los muros](meditaciones/semana-13.md) |
| 14 | U3 | 14/06–20/06/2027 | OpenUP: roles y entregables | [`semana-14`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-14) | [Guía](sesiones/semana-14-openup-roles-entregables.md) | [Interactiva](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-14/) | [Como perito arquitecto](meditaciones/semana-14.md) |
| 15 | U3 | 21/06–27/06/2027 | OpenUP: tareas e iteraciones | [`semana-15`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-15) | [Guía](sesiones/semana-15-openup-tareas-iteraciones.md) | [Interactiva](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-15/) | [Prueba a tus siervos diez días](meditaciones/semana-15.md) |
| 16 | U3 | 28/06–04/07/2027 | **Evaluación de la Unidad III y sustentación del proyecto integrador** | [`semana-16`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-16) | [Guía](sesiones/semana-16-evaluacion-unidad-3-sustentacion.md) | [Interactiva](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-16/) | [Un espíritu superior](meditaciones/semana-16.md) |

Unidades: U1 Cuerpo de Conocimiento de Ingeniería de Software · U2 Metodología ágil Scrum · U3 Metodología ágil OpenUP.

## Práctica y trabajo autónomo (sílabo)

| Sem | Contenido | Práctica | Actividad autónoma |
|:---:|---|---|---|
| 1 | Introducción al curso y SWEBOK | Lectura del SWEBOK y discusión | Organización del grupo de trabajo |
| 2 | SWEBOK: Requerimientos, Arquitectura y Diseño | Matriz de requerimientos de un caso de estudio | Determinar el problema a resolver |
| 3 | SWEBOK: Construcción, Pruebas y Gestión de la Configuración | Control de cambios (caso simulado en clase) | Recolección de la información base (enunciado de trabajo) |
| 4 | SWEBOK: Operaciones y Mantenimiento · Project Charter | Formulación de un proyecto (Project Charter) | Elaborar el Project Charter del proyecto del semestre |
| 5 | **Evaluación de la Unidad I** | Examen teórico + exposición del Project Charter | Levantamiento de observaciones |
| 6 | **Sustentación del Project Charter: roles, artefactos y eventos Scrum** | Exponer y sustentar el Charter considerando roles, artefactos y eventos Scrum | Subsanar observaciones |
| 7 | Fundamentos ágiles: Scrum, Kanban y XP | Diseño del proceso de desarrollo con Scrum | Desarrollo del proyecto del semestre |
| 8 | Scrum: roles y eventos | Desarrollo de historias de usuario | Desarrollo del proyecto del semestre |
| 9 | Scrum: artefactos y herramientas | Product Backlog y Sprint Backlog | Desarrollo del proyecto del semestre |
| 10 | Scrum: sprints, retrospectiva y métricas | Análisis de indicadores | Desarrollo del proyecto del semestre |
| 11 | **Evaluación de la Unidad II** | Examen de caso práctico + exposición del avance con artefactos y evidencias Scrum | Levantamiento de observaciones |
| 12 | Ciclo de vida OpenUP | Diseño del proceso de desarrollo con OpenUP | Desarrollo del proyecto del semestre |
| 13 | OpenUP: fases y disciplinas | Seguimiento y control con los formatos de gestión | Desarrollo del proyecto del semestre |
| 14 | OpenUP: roles y entregables | Documento de arquitectura | Desarrollo del proyecto del semestre |
| 15 | OpenUP: tareas e iteraciones | Ejecución de los casos de prueba | Desarrollo del proyecto del semestre |
| 16 | **Evaluación de la Unidad III y sustentación del proyecto integrador** | Evaluación práctica de un caso + sustentación con evidencias de Scrum y su adaptación a OpenUP | Preparación de la sustentación y levantamiento de observaciones |
