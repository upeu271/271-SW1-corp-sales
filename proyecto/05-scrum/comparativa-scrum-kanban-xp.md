# Comparación de Scrum, Kanban y XP para el proyecto

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas del Minimarket El Puente |
| Fecha | 26/04/2027 (semana 7) |
| Versión | 1.0 |
| Fuentes | Manifiesto Ágil (2001) · *La Guía de Scrum* (Schwaber y Sutherland, 2020) · Anderson (2010) · Beck y Andres (2004) |

## 1. Punto de partida: el Manifiesto Ágil

Los tres enfoques comparten los cuatro valores del Manifiesto por el Desarrollo Ágil de Software: individuos e interacciones, software funcionando,
colaboración con el cliente y respuesta ante el cambio, sin negar el valor de los procesos, la documentación, los contratos y los planes.

## 2. Comparación

| Criterio | Scrum | Kanban | XP |
|---|---|---|---|
| Qué es | Marco de trabajo para generar valor con soluciones adaptativas | Método para gestionar y mejorar el flujo de trabajo | Conjunto de valores y prácticas de ingeniería de software |
| Ritmo | Sprints de duración fija (un mes o menos) | Flujo continuo, sin iteraciones obligatorias | Iteraciones cortas (típicamente semanales) |
| Roles | Product Owner, Scrum Master, Developers | No prescribe roles | Equipo completo (*whole team*) con participación real del cliente |
| Planificación | Sprint Planning con Objetivo del Sprint | Se jala trabajo cuando hay capacidad | Ciclo semanal y trimestral con historias (*weekly cycle*, *quarterly cycle*) |
| Control del trabajo | Sprint Backlog comprometido con un objetivo | **Límite de trabajo en curso** por columna | Iteración pequeña y entregas frecuentes |
| Prácticas técnicas | No prescribe | No prescribe | Programación en pareja, TDD, integración continua, refactorización |
| Métrica típica | Velocidad y burndown | Tiempo de ciclo y diagrama de flujo acumulado | No prescribe una métrica; usa historias terminadas por ciclo |
| Ante un cambio urgente | Entra al Product Backlog para un próximo Sprint (salvo que el Objetivo del Sprint pierda sentido) | Entra al flujo cuando se libera capacidad | Se reprioriza en la siguiente iteración |

## 3. Evaluación para este proyecto (1 = bajo, 5 = alto)

| Necesidad del proyecto | Peso | Scrum | Kanban | XP |
|---|:---:|:---:|:---:|:---:|
| Revisar avances con la patrocinadora en fechas fijas | 3 | 5 | 2 | 4 |
| Roles claros para un equipo de estudiantes | 3 | 5 | 2 | 3 |
| Pocas horas por semana y tareas que se bloquean | 2 | 3 | 5 | 3 |
| Calidad técnica en las operaciones de venta | 2 | 2 | 2 | 5 |
| Evidencias para la evaluación del curso | 2 | 5 | 3 | 3 |
| **Puntaje ponderado** | | **48** | **32** | **43** |

Cálculo: suma de peso × puntaje. Scrum: 3·5 + 3·5 + 2·3 + 2·2 + 2·5 = 48.

## 4. Decisión

El equipo usará **Scrum** como marco principal y adopta dos prácticas de **XP** (programación en pareja e integración continua) y una de **Kanban** (límite de trabajo en curso en el tablero).
El detalle está en el [proceso de desarrollo](proceso-scrum.md).
