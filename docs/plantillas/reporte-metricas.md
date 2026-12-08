# Plantilla · Reporte de métricas del Sprint

> **Cómo usarla.** Copia este archivo a `proyecto/05-scrum/sprint-NN/metricas.md` en el repositorio de tu equipo, crea a su lado `burndown.csv` (formato al final) y reemplaza cada texto entre `< >`.
> Se llena desde la **semana 10**, al cierre de **cada Sprint**, antes de la Sprint Retrospective: sus datos son la entrada de la retrospectiva. Las horas restantes se anotan **cada día** (al final de la Daily), no se reconstruyen al final.
> Ejemplo lleno: [métricas del Sprint 1 del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-10/proyecto/05-scrum/sprint-01/metricas.md) y su [`burndown.csv`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-10/proyecto/05-scrum/sprint-01/burndown.csv).

> [!WARNING]
> Las métricas sirven al **equipo** para inspeccionar y **pronosticar**. La velocidad **no** es una nota, una meta ni un dato para comparar equipos: los puntos son una escala relativa que cada equipo construye con su propia historia de referencia.

# Métricas del Sprint `<n>`

| Campo | Valor |
|---|---|
| Sprint | `<n>` · `<dd/mm>` – `<dd/mm/aaaa>` |
| Responsable | `<nombre (normalmente el Scrum Master)>` |
| Datos | [`burndown.csv`](burndown.csv) · [Sprint Backlog](sprint-backlog.md) · [Dailies](dailies.md) |

## 1. Resumen

| Indicador | Pronóstico | Real | Lectura |
|---|:---:|:---:|---|
| Historias terminadas | `<n>` | **`<n>`** | `<cuáles no cumplieron la Definición de Terminado>` |
| **Velocidad** (puntos terminados) | `<n>` | **`<n>`** | `<% del pronóstico; para qué se usará>` |
| Horas de tareas completadas | `<n>` | **`<n>`** | `<qué tareas quedaron>` |
| Objetivo del Sprint | — | `<✅ Cumplido / ❌ No cumplido>` | `<una oración>` |
| Impedimentos reportados | — | `<n>` | `<cuáles y cuánto duró cada uno>` |

> La velocidad cuenta **solo historias terminadas**: una historia con trabajo a medias aporta **0** puntos.

## 2. Burndown (horas restantes por día)

> Una etiqueta del eje x por cada fila de `burndown.csv`. La primera `line` es la **ideal** (el total de horas repartido en partes iguales hasta 0) y la segunda la **real**. Las dos deben tener tantos valores como etiquetas. Reemplaza los valores de este bloque de muestra (un Sprint de 10 h y 4 tramos) por los tuyos.

```mermaid
xychart-beta
    title "Burndown del Sprint n (horas restantes)"
    x-axis ["Día 0", "Día 1", "Día 2", "Día 3", "Cierre"]
    y-axis "Horas" 0 --> 10
    line [10, 7.5, 5, 2.5, 0]
    line [10, 8, 8, 4, 1]
```

La primera línea es el ritmo **ideal** y la segunda el **real**.

| Día | `<día 0>` | `<día 1>` | `<…>` | Cierre |
|---|:---:|:---:|:---:|:---:|
| Ideal | `<n>` | `<n>` | `<n>` | 0 |
| Real | `<n>` | `<n>` | `<n>` | `<n>` |

## 3. Lectura del gráfico

> Al menos tres observaciones, por tramos, con la **causa** tomada de las Daily: real por debajo o por encima de la ideal, tramos planos (bloqueos), tramos que suben (trabajo agregado), si llega o no a cero.

- **`<tramo>`:** `<qué muestra la línea y por qué>`
- **`<tramo>`:** `<…>`
- **Cierre:** `<cuántas horas quedan y a qué historias pertenecen>`

## 4. Uso de las métricas

`<Cómo usará el equipo estos datos: pronóstico del siguiente Sprint (no más que la velocidad observada, ajustada a la capacidad) y acciones de la retrospectiva relacionadas.>`

## Formato de `burndown.csv`

```text
dia,fecha,horas_restantes,horas_ideales
0,<aaaa-mm-dd>,<total>,<total>
1,<aaaa-mm-dd>,<restantes al final del día 1>,<ideal>
…
<último>,<aaaa-mm-dd> (cierre),<restantes>,0.0
```

Ideal del día *d* = total − total × *d* ÷ número de tramos (redondea a un decimal).

## Ejemplo del caso guía

Extracto real del Sprint 1 del Equipo Puente (17 h de tareas, 7 tramos, rama `semana-10`):

| Indicador | Pronóstico | Real | Lectura |
|---|:---:|:---:|---|
| Historias terminadas | 4 | **3** | HU-03 no cumplió la Definición de Terminado |
| **Velocidad** (puntos terminados) | 15 | **13** | 87 % del pronóstico; es la base para el Sprint 2 |
| Horas de tareas completadas | 17 | **15.5** | Quedaron 1.5 h (T08 y T09) |
| Objetivo del Sprint | — | ✅ Cumplido | El vendedor registra una venta y ve el total |
| Impedimentos reportados | — | 2 | Duda de decimales (resuelto en 1 día) y enfermedad (2 días) |

```mermaid
xychart-beta
    title "Burndown del Sprint 1 (horas restantes)"
    x-axis ["Lun 10", "Mar 11", "Mié 12", "Jue 13", "Vie 14", "Sáb 15", "Dom 16", "Cierre"]
    y-axis "Horas" 0 --> 18
    line [17, 14.6, 12.1, 9.7, 7.3, 4.9, 2.4, 0]
    line [17, 14, 11.5, 9.5, 7.5, 4, 1.5, 1.5]
```

| Día | Lun 10 | Mar 11 | Mié 12 | Jue 13 | Vie 14 | Sáb 15 | Dom 16 | Cierre |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Ideal | 17 | 14.6 | 12.1 | 9.7 | 7.3 | 4.9 | 2.4 | 0 |
| Real | 17 | 14 | 11.5 | 9.5 | 7.5 | 4 | 1.5 | 1.5 |

- **Martes y miércoles:** la línea real va por debajo de la ideal: el equipo empezó rápido con tareas conocidas de LP2.
- **Jueves y viernes:** la pendiente se aplana (Diego enfermo) y la línea real cruza por encima de la ideal.
- **Cierre:** quedan 1.5 h; la línea no llega a cero y esas horas corresponden a una historia no terminada.

> La velocidad no es una nota del equipo ni se compara entre equipos: sirve para **pronosticar** el siguiente Sprint (acción AM-03 de la retrospectiva).

## Lista de verificación

- [ ] La velocidad suma solo historias que cumplen **todos** los puntos de la Definición de Terminado.
- [ ] `burndown.csv` tiene una fila por día, del inicio al cierre, y coincide con las horas restantes de las Daily.
- [ ] El gráfico y la tabla de respaldo muestran los mismos valores.
- [ ] La lectura explica cada tramo con un hecho registrado en las Daily.
- [ ] El reporte dice para qué se usarán las métricas (pronóstico) y no compara con otros equipos.
