# Reporte de avance Scrum · Unidad 2

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas del Minimarket El Puente |
| Fecha | 24/05/2027 (semana 11, evaluación de la Unidad 2) |
| Preparado por | Bruno (Scrum Master) y Ana (Product Owner) |
| Periodo | Sprint 1 (10/05–16/05) y Sprint 2 (17/05–23/05/2027) |

## 1. Resumen ejecutivo

En dos Sprints de una semana, el Equipo Puente terminó **6 de 13 historias (25 de 49 puntos, 51 %)**. Un vendedor ya puede iniciar sesión,
buscar productos, registrar una venta con su total y el stock se descuenta de forma segura. Ambos Objetivos de Sprint se cumplieron.

## 2. Proceso aplicado

| Elemento de Scrum | Evidencia |
|---|---|
| Responsabilidades | Ana (Product Owner), Bruno (Scrum Master), Carla, Diego y Elena (Developers) — [proceso](proceso-scrum.md) |
| Product Backlog con Objetivo del Producto | [Product Backlog](product-backlog.md) estimado con [planning poker](estimacion-planning-poker.md) |
| Sprint Backlog con Objetivo del Sprint | [Sprint 1](sprint-01/sprint-backlog.md) · [Sprint 2](sprint-02/sprint-backlog.md) |
| Increment con Definición de Terminado | [Sprint Review 1](sprint-01/sprint-review.md) · [Eventos del Sprint 2](sprint-02/eventos.md) |
| Sprint Planning | 10/05 y 17/05/2027 |
| Daily Scrum | 8 registros: [Sprint 1](sprint-01/dailies.md) y [Sprint 2](sprint-02/eventos.md#daily-scrum) |
| Sprint Review | 17/05 y 24/05/2027, con la patrocinadora |
| Sprint Retrospective | [Sprint 1](sprint-01/retrospectiva.md) (3 acciones) · [Sprint 2](sprint-02/eventos.md#sprint-retrospective) (1 acción) |

## 3. Métricas

| Sprint | Pronóstico (pts) | Terminado (pts) | Cumplimiento | Objetivo del Sprint |
|---|:---:|:---:|:---:|:---:|
| Sprint 1 | 15 | 13 | 87 % | ✅ |
| Sprint 2 | 12 | 12 | 100 % | ✅ |
| **Promedio** | | **12.5** | | |

```mermaid
xychart-beta
    title "Velocidad por Sprint (puntos terminados)"
    x-axis ["Sprint 1", "Sprint 2"]
    y-axis "Puntos" 0 --> 16
    bar [13, 12]
```

**Puntos pendientes:** 24. **Pronóstico:** con 12.5 puntos por Sprint, se necesitan 2 Sprints más (fin estimado: 06/06/2027).

## 4. Gestión del alcance

| Cambio | Cómo se gestionó |
|---|---|
| SC-002 Alerta de stock mínimo | Aprobada antes del Sprint 1; entró al Product Backlog sin alterar el Sprint en curso |
| Total en tamaño grande (Review 1) | Ajuste dentro de HU-04: tarea T23 del Sprint 2 |
| Stock visible en la venta (Review 2) | Criterio adicional de HU-13, sin cambio de alcance |

## 5. Mejora continua

| Acción | Origen | Resultado |
|---|---|---|
| AM-01 Pareja de apoyo en la misma Daily | Retro 1 | Aplicada el 21/05: el bloqueo no pasó de un día |
| AM-02 Verificar tras cada tarea | Retro 1 | Burndown del Sprint 2 sin acumulación final |
| AM-03 Pronóstico ≤ velocidad | Retro 1 | Pronóstico de 12 con velocidad 13: 100 % cumplido |
| AM-04 Registrar decisiones técnicas | Retro 2 | Pendiente: se aplicará en el documento de arquitectura |

## 6. Riesgos

| Riesgo | Cambio en la Unidad 2 |
|---|---|
| R-05 Conexión inestable | Bajó a nivel Medio tras la medición del 21–23/04 |
| R-07 Carga de fin de ciclo | Sigue Alto: quedan 24 puntos y el documento de arquitectura |

## 7. Observaciones de la evaluación de la Unidad 2

| ID | Observación | Acción | Estado |
|---|---|---|---|
| OB-07 | El reporte no muestra cuántas horas dedicó cada Developer | Se agrega la distribución por persona en el informe final (sección Gestión ágil) | Pendiente para S16 |
| OB-08 | La Sprint Review del Sprint 2 se hizo durante la evaluación y no el domingo previsto | Se aclara en el proceso que, durante el curso, la Review se hace en la sesión de clase | ✅ Levantada (proceso v1.0, sección 5) |
