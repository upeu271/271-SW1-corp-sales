# Plan de pruebas

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas del Minimarket El Puente |
| Responsable | Elena (rol OpenUP: Tester), con Diego |
| Fecha | 14/06/2027 (semana 14, WI-15) · ejecutado en la semana 15 |
| Versión | 1.0 |
| Referencias | [Matriz de requerimientos v1.4](../02-requerimientos/matriz-requerimientos.md) · [Historias v1.2](../05-scrum/historias-usuario.md) · [Plan de iteración T1](../06-openup/plan-iteracion-t1.md) |

## 1. Objetivo

Comprobar que el sistema cumple los requerimientos aprobados en la línea base antes de entregarlo (hito *Product Release*, 28/06/2027).

## 2. Alcance

| Incluido | Excluido |
|---|---|
| Los 13 RF y 7 RNF de la línea base LB-01.4 | Funciones diferidas (SC-003: comprobante imprimible) |
| Pruebas de sistema, integración y aceptación | Pruebas unitarias: las hizo cada Developer al construir (Definición de Terminado) |
| PC de caja y tableta de la supervisora | Pruebas de carga más allá de 5 usuarios simultáneos |

## 3. Niveles y enfoque

| Nivel | Quién | Qué se prueba | Casos |
|---|---|---|---|
| Unitarias | Developers (durante los Sprints) | Clases y métodos | En el código (fuera de este plan) |
| Integración | Elena y Carla | Venta + stock + base de datos | CP-06 |
| Sistema | Elena y Diego | Cada requerimiento, de punta a punta | CP-01 a CP-14, CP-16 a CP-18 |
| Aceptación | Rosa y un vendedor | Escenarios reales de caja | CP-15, CP-19 |

## 4. Ambiente

Mini PC de pruebas con la misma configuración del servidor del minimarket (decisión DA-05), base de datos de prueba con 40 productos y 3 usuarios (uno por rol). **No se usan datos reales de clientes**: los documentos de prueba son ficticios.

## 5. Criterios

| Criterio | Regla |
|---|---|
| Entrada | Product Backlog terminado (hito *Initial Operational Capability*) y ambiente listo |
| Suspensión | Un defecto crítico que impida registrar ventas |
| Salida | 100 % de los requerimientos *Must* con al menos un caso que pasa; 0 defectos críticos o altos abiertos |

## 6. Severidad de los defectos

| Severidad | Significado |
|---|---|
| Crítica | Impide vender o corrompe datos |
| Alta | Un requerimiento *Must* no se cumple |
| Media | Un requerimiento se cumple con dificultad o en un dispositivo falla |
| Baja | Detalle visual o de comodidad |

## 7. Casos de prueba

Los 19 casos están en [`casos-prueba.csv`](casos-prueba.csv) y se resumen en [casos-prueba.md](casos-prueba.md). Cada caso se traza a un requerimiento y a una historia.

## 8. Cronograma

| Fecha | Actividad |
|---|---|
| 14–18/06 | Diseño de casos y preparación del ambiente |
| 21/06 | Primera ejecución completa |
| 22–23/06 | Corrección de defectos (WI-17) |
| 24/06 | Re-ejecución de los casos fallidos y prueba de regresión de la venta |
