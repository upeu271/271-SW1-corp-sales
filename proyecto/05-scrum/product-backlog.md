# Product Backlog

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas del Minimarket El Puente |
| Product Owner | Ana |
| Fecha | 10/05/2027 (semana 9) |
| Versión | 1.0 · Fuente de datos: [`product-backlog.csv`](product-backlog.csv) |
| Línea base | LB-01.2 (13 historias, 49 puntos) |

## Objetivo del Producto

> Que el Minimarket El Puente registre cada venta con su stock actualizado al instante y decida sus compras con datos, antes de abrir nuevas cajas en 2028.

## Elementos ordenados

El orden lo decide la Product Owner según el **valor** para el minimarket, las **dependencias** y el **riesgo**: primero lo que permite vender, después lo que protege el stock y el acceso, y al final los reportes de apoyo.
Las estimaciones vienen del [planning poker](estimacion-planning-poker.md).

| Orden | Historia | Título | Puntos | Valor | Requerimientos | Estado |
|:---:|---|---|:---:|---|---|---|
| 1 | HU-01 | Registrar categorías | 2 | Medio | RF-01 | Sprint 1 |
| 2 | HU-02 | Registrar productos | 3 | Alto | RF-02 | Sprint 1 |
| 3 | HU-03 | Buscar productos | 2 | Alto | RF-03 | Sprint 1 |
| 4 | HU-04 | Registrar una venta | 8 | Muy alto | RF-04, RNF-03, RNF-04 | Sprint 1 |
| 5 | HU-05 | Descontar el stock | 5 | Muy alto | RF-05, RNF-05 | Pendiente |
| 6 | HU-09 | Iniciar sesión | 5 | Alto | RF-09, RNF-01, RNF-02 | Pendiente |
| 7 | HU-10 | Asignar roles | 3 | Alto | RF-10 | Pendiente |
| 8 | HU-07 | Ventas por rango de fechas | 3 | Alto | RF-07 | Pendiente |
| 9 | HU-06 | Anular una venta | 5 | Medio | RF-06 | Pendiente |
| 10 | HU-13 | Alerta de stock mínimo | 3 | Medio | RF-13 | Pendiente |
| 11 | HU-08 | Productos más vendidos | 3 | Medio | RF-08 | Pendiente |
| 12 | HU-11 | Registrar al cliente en la venta | 5 | Medio | RF-11, RNF-07 | Pendiente |
| 13 | HU-12 | Ventas por cliente | 2 | Bajo | RF-12 | Pendiente |
| | | **Total** | **49** | | | |

## Decisiones de orden

- **HU-04 antes que HU-05:** sin ventas no hay stock que descontar (dependencia).
- **HU-09 y HU-10 en los puestos 6 y 7:** el acceso por roles protege la anulación (HU-06), que va después.
- **HU-13 (SC-002) en el puesto 10:** tiene valor, pero depende de HU-05 y no bloquea la venta.
- **HU-12 al final:** es *Could* en la matriz.

## Refinamiento

El Product Backlog se refina cada jueves en la reunión con Rosa: se aclaran criterios, se reestiman historias si cambió algo y se reordena.
