# Métricas del Sprint 1

| Campo | Valor |
|---|---|
| Sprint | 1 · 10/05 – 16/05/2027 |
| Responsable | Bruno (Scrum Master) |
| Datos | [`burndown.csv`](burndown.csv) · [Sprint Backlog](sprint-backlog.md) · [Dailies](dailies.md) |

## 1. Resumen

| Indicador | Pronóstico | Real | Lectura |
|---|:---:|:---:|---|
| Historias terminadas | 4 | **3** | HU-03 no cumplió la Definición de Terminado |
| **Velocidad** (puntos terminados) | 15 | **13** | 87 % del pronóstico; es la base para el Sprint 2 |
| Horas de tareas completadas | 17 | **15.5** | Quedaron 1.5 h (T08 y T09) |
| Objetivo del Sprint | — | ✅ Cumplido | El vendedor registra una venta y ve el total |
| Impedimentos reportados | — | 2 | Duda de decimales (resuelto en 1 día) y enfermedad (2 días) |

> La velocidad cuenta **solo historias terminadas**: HU-03 tiene el 70 % de sus horas hechas, pero aporta 0 puntos.

## 2. Burndown (horas restantes por día)

```mermaid
xychart-beta
    title "Burndown del Sprint 1 (horas restantes)"
    x-axis ["Lun 10", "Mar 11", "Mié 12", "Jue 13", "Vie 14", "Sáb 15", "Dom 16", "Cierre"]
    y-axis "Horas" 0 --> 18
    line [17, 14.6, 12.1, 9.7, 7.3, 4.9, 2.4, 0]
    line [17, 14, 11.5, 9.5, 7.5, 4, 1.5, 1.5]
```

La primera línea es el ritmo **ideal** (17 h repartidas en 7 días) y la segunda el **real**.

| Día | Lun 10 | Mar 11 | Mié 12 | Jue 13 | Vie 14 | Sáb 15 | Dom 16 | Cierre |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Ideal | 17 | 14.6 | 12.1 | 9.7 | 7.3 | 4.9 | 2.4 | 0 |
| Real | 17 | 14 | 11.5 | 9.5 | 7.5 | 4 | 1.5 | 1.5 |

## 3. Lectura del gráfico

- **Martes y miércoles:** la línea real va por debajo de la ideal: el equipo empezó rápido con tareas conocidas de LP2.
- **Jueves y viernes:** la pendiente se aplana (Diego enfermo): el jueves la línea real casi toca la ideal (9.5 frente a 9.7) y el viernes la cruza (7.5 frente a 7.3).
- **Fin de semana:** el sábado se terminan T11, T12 (en pareja) y T06; el domingo, la prueba de usabilidad (T13) y la verificación de HU-04 (T14).
- **Cierre:** quedan 1.5 h; la línea no llega a cero y esas horas corresponden a una historia no terminada.

## 4. Uso de las métricas

La velocidad no es una nota del equipo ni se compara entre equipos: sirve para **pronosticar** el siguiente Sprint (acción AM-03 de la retrospectiva).
