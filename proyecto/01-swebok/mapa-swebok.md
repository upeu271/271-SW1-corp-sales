# Mapa de áreas de conocimiento SWEBOK aplicables al caso

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas del Minimarket El Puente |
| Fuente | *Guide to the Software Engineering Body of Knowledge (SWEBOK Guide)*, versión 4.0 (IEEE Computer Society, 2024) |
| Fecha | 15/03/2027 (semana 1) |
| Versión | 1.1 (corrección de redacción por la auditoría AC-05, semana 13) |

## Cómo leer este mapa

SWEBOK v4.0 organiza la ingeniería de software en **18 áreas de conocimiento** (*Knowledge Areas*, KA).
Para cada una, el equipo decidió si **aplica** al proyecto del semestre, **cómo** se evidenciará y **en qué semana** del curso se trabaja.
El curso cubre el **desarrollo** del software; el mantenimiento y la evolución se estudian en otro curso.

| Nivel | Significado |
|---|---|
| **Alta** | Genera un artefacto propio del proyecto |
| **Media** | Se aplica dentro de otro artefacto |
| **Conceptual** | Se estudia, pero no genera artefacto en este curso |
| **Base** | Fundamento que se da por adquirido en cursos previos |

## Mapa

| N.º | Área de conocimiento (KA) | Aplicación | Cómo se evidencia en el Sistema de Ventas | Semana |
|:---:|---|:---:|---|:---:|
| 1 | Software Requirements · Requerimientos | **Alta** | Matriz de requerimientos con RF y RNF trazados a las necesidades; historias de usuario | 2, 8 |
| 2 | Software Architecture · Arquitectura | **Alta** | Documento de arquitectura: vistas y decisiones (cliente web, API REST, base de datos) | 2, 14 |
| 3 | Software Design · Diseño | **Alta** | Modelo de dominio, diagramas de clases, secuencia y entidad-relación | 2, 14 |
| 4 | Software Construction · Construcción | Media | Estrategia de ramas, convención de commits y revisión por pull request (el código se construyó en LP2) | 3 |
| 5 | Software Testing · Pruebas | **Alta** | Plan de pruebas y casos de prueba ejecutados con resultados | 3, 15 |
| 6 | Software Engineering Operations · Operaciones | Conceptual | Ambientes de ejecución y entrega del sistema, solo como referencia | 4 |
| 7 | Software Maintenance · Mantenimiento | Conceptual | Fuera del alcance (se ve en otro curso) | 4 |
| 8 | Software Configuration Management · Gestión de la configuración | **Alta** | Plan de gestión de la configuración, línea base y solicitudes de cambio | 3 |
| 9 | Software Engineering Management · Gestión | **Alta** | Project Charter, EDT, riesgos, Product Backlog, métricas del Sprint | 4, 9, 10 |
| 10 | Software Engineering Process · Proceso | **Alta** | Proceso Scrum definido y su adaptación al ciclo de vida OpenUP | 7, 12 |
| 11 | Software Engineering Models and Methods · Modelos y métodos | Media | Métodos ágiles (Scrum, Kanban, XP, OpenUP) y modelado con UML | 7, 12 |
| 12 | Software Quality · Calidad | Media | Definición de Terminado, criterios de aceptación y revisión entre pares | 8, 15 |
| 13 | Software Security · Seguridad | Media | Requerimientos de seguridad (roles, contraseñas, sesión) en la matriz | 2 |
| 14 | Software Engineering Professional Practice · Práctica profesional | Media | Acta de equipo, acuerdos de trabajo, comunicación con la patrocinadora | 1 |
| 15 | Software Engineering Economics · Economía | Media | Estimación de esfuerzo y costos en el Project Charter | 4 |
| 16 | Computing Foundations · Fundamentos de computación | Base | Cursos previos (programación, bases de datos, redes) | — |
| 17 | Mathematical Foundations · Fundamentos matemáticos | Base | Cursos previos (lógica, estadística) | — |
| 18 | Engineering Foundations · Fundamentos de ingeniería | Base | Medición: velocidad y burndown del Sprint | 10 |

## Resumen

- **Áreas con artefacto propio (Alta):** 7 → Requerimientos, Arquitectura, Diseño, Pruebas, Gestión de la configuración, Gestión, Proceso.
- **Aplicadas dentro de otros artefactos (Media):** 6.
- **Conceptuales en este curso:** 2 (Operaciones y Mantenimiento).
- **Base:** 3.

## Preguntas abiertas para la semana 2

1. ¿Qué problema concreto del minimarket resuelve el sistema? (lo define la patrocinadora en la entrevista)
2. ¿Qué requerimientos de seguridad exige el negocio además de los roles?
