# Product Backlog

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas del Minimarket El Puente |
| Product Owner | Ana |
| Fecha | 07/06/2027 (semana 13, tras la iteración C2) |
| Versión | 1.3 · Fuente de datos: [`product-backlog.csv`](product-backlog.csv) |
| Línea base | LB-01.2 (13 historias, 49 puntos) |

## Objetivo del Producto

> Que el Minimarket El Puente registre cada venta con su stock actualizado al instante y decida sus compras con datos, antes de abrir nuevas cajas en 2028.

## Elementos ordenados

El orden lo decide la Product Owner según el **valor** para el minimarket, las **dependencias** y el **riesgo**: primero lo que permite vender, después lo que protege el stock y el acceso, y al final los reportes de apoyo.
Las estimaciones vienen del [planning poker](estimacion-planning-poker.md).

| Orden | Historia | Título | Puntos | Valor | Requerimientos | Estado | Sprint |
|:---:|---|---|:---:|---|---|---|---|
| 1 | HU-01 | Registrar categorías | 2 | Medio | RF-01 | ✅ Terminada | Sprint 1 |
| 2 | HU-02 | Registrar productos | 3 | Alto | RF-02 | ✅ Terminada | Sprint 1 |
| 3 | HU-04 | Registrar una venta | 8 | Muy alto | RF-04, RNF-03, RNF-04 | ✅ Terminada | Sprint 1 |
| 4 | HU-03 | Buscar productos | 2 | Alto | RF-03 | ✅ Terminada | Sprint 2 |
| 5 | HU-05 | Descontar el stock | 5 | Muy alto | RF-05, RNF-05 | ✅ Terminada | Sprint 2 |
| 6 | HU-09 | Iniciar sesión | 5 | Alto | RF-09, RNF-01, RNF-02 | ✅ Terminada | Sprint 2 |
| 7 | HU-10 | Asignar roles | 3 | Alto | RF-10 | ✅ Terminada | Sprint 3 |
| 8 | HU-07 | Ventas por rango de fechas | 3 | Alto | RF-07 | ✅ Terminada | Sprint 3 |
| 9 | HU-06 | Anular una venta | 5 | Medio | RF-06 | ✅ Terminada | Sprint 3 |
| 10 | HU-13 | Alerta de stock mínimo | 3 | Medio | RF-13 | ✅ Terminada | Sprint 4 |
| 11 | HU-08 | Productos más vendidos | 3 | Medio | RF-08 | ✅ Terminada | Sprint 4 |
| 12 | HU-11 | Registrar al cliente en la venta | 5 | Medio | RF-11, RNF-07 | ✅ Terminada | Sprint 4 |
| 13 | HU-12 | Ventas por cliente | 2 | Bajo | RF-12 | ✅ Terminada | Sprint 4 |
| | | **Total** | **49** | | | **Terminados: 49 · Pendientes: 0** | |

## Decisiones de orden

- **HU-04 antes que HU-05:** sin ventas no hay stock que descontar (dependencia).
- **HU-09 y HU-10 en los puestos 6 y 7:** el acceso por roles protege la anulación (HU-06), que va después.
- **HU-13 (SC-002) en el puesto 10:** tiene valor, pero depende de HU-05 y no bloquea la venta.
- **HU-12 al final:** es *Could* en la matriz.

## Cambios tras el Sprint 1

- HU-01, HU-02 y HU-04 terminadas (13 puntos).
- **HU-03 sube al primer lugar de lo pendiente**: le falta el filtro por categoría (1.5 h). Conserva sus 2 puntos: la estimación mide el tamaño de la historia, no lo que falta.
- El ajuste del total en pantalla pedido por Rosa en la Review es parte de HU-04 (ya terminada) y se hará como tarea del Sprint 2.

## Cambios tras el Sprint 2

- HU-03, HU-05 y HU-09 terminadas (12 puntos). Total terminado: **25 de 49 puntos**.
- HU-13 suma un criterio pedido en la Review: mostrar el stock actualizado en la pantalla de venta (no cambia el alcance de RF-13).
- Con una velocidad promedio de 12.5 puntos, los **24 puntos pendientes** requieren unos **2 Sprints** más, que se planifican dentro de las iteraciones de OpenUP (Unidad 3).

## Cambios tras los Sprints 3 y 4 (iteración C2 de OpenUP)

- Sprint 3 (24/05–30/05): HU-10, HU-07 y HU-06 terminadas (11 puntos).
- Sprint 4 (31/05–06/06): HU-13, HU-08, HU-11 y HU-12 terminadas (13 puntos).
- **Product Backlog completo: 49 de 49 puntos.** El trabajo restante (pruebas de sistema, documentación, capacitación y entrega) se gestiona en la [lista de elementos de trabajo](../06-openup/lista-elementos-trabajo.csv) de OpenUP.
- La SC-003 (comprobante imprimible) se **difirió**: no entra en esta versión.

## Refinamiento

El Product Backlog se refina cada jueves en la reunión con Rosa: se aclaran criterios, se reestiman historias si cambió algo y se reordena.
