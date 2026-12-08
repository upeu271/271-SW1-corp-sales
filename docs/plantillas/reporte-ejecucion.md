# Plantilla · Reporte de ejecución de pruebas y registro de defectos

> **Cómo usarla.** Copia este archivo a `proyecto/08-pruebas/reporte-ejecucion.md` en el repositorio de tu equipo y crea al lado `proyecto/08-pruebas/registro-defectos.csv` con las columnas de la sección 2. Reemplaza cada texto entre `< >`.
> Se llena en la **semana 15**, después de cada ejecución (tarea *Run Tests* de OpenUP); el reporte se cierra cuando se verifica el último criterio de salida. Antes necesitas el plan de pruebas y los casos de prueba ([plantilla de casos](caso-prueba.md)).
> Ejemplo lleno: [reporte de ejecución del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/08-pruebas/reporte-ejecucion.md) y su [registro de defectos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/08-pruebas/registro-defectos.csv).

| Campo | Valor |
|---|---|
| Fecha | `<dd/mm/aaaa>` (semana `<n>`) |
| Preparado por | `<nombre>` (rol OpenUP: Tester) |
| Base | `plan-pruebas.md` · `casos-prueba.md` · `registro-defectos.csv` |

## 1. Resumen

> Una columna por ejecución. Si en una ejecución no se repiten todos los casos, dilo: el total que pasó puede ser **acumulado** (los que pasaron antes y no se tocaron + los re-ejecutados).

| Indicador | Ejecución 1 (`<dd/mm>`) | Ejecución 2 (`<dd/mm>`) |
|---|:---:|:---:|
| Casos ejecutados | `<n>` | `<n> (fallidos) + regresión (<CP-xx>)` |
| Pasaron | `<n>` | `<n de N (acumulado)>` |
| Fallaron | `<n (CP-xx, …)>` | `<n>` |
| No ejecutados | `<n y motivo>` | `<n>` |
| Defectos nuevos | `<n (DF-xx, …)>` | `<n>` |

## 2. Registro de defectos

> Una fila por defecto, también los encontrados **fuera** de un caso (columna `caso` = `Exploratoria`). La **descripción** dice qué se observó, dónde y con qué datos, no «no funciona». La **severidad** sale de la escala del plan: la decide la escala, no quien encontró el defecto.
> Estados: `Abierto`, `Cerrado` (corregido y verificado al re-ejecutar), `Aceptado` (queda abierto con aprobación escrita de la patrocinadora) o `Rechazado` (no se reproduce o no es un defecto).

```csv
id,fecha,caso,descripcion,severidad,responsable,causa,correccion,fecha_cierre,estado
DF-01,<aaaa-mm-dd>,<CP-xx>,<qué se observó>,<Crítica|Alta|Media|Baja>,<nombre>,<causa encontrada>,<qué se cambió>,<aaaa-mm-dd o —>,<Abierto|Cerrado|Aceptado|Rechazado>
```

Vista legible (opcional en el reporte):

| ID | Caso | Descripción | Severidad | Responsable | Estado |
|---|---|---|---|---|---|
| `<DF-01>` | `<CP-xx>` | `<…>` | `<Alta>` | `<nombre>` | `<Cerrado dd/mm>` |

## 3. Cumplimiento de los criterios de salida

> Copia los criterios **exactos** del plan de pruebas y verifica cada uno con un dato. Si alguno no se cumple, la conclusión lo dice.

| Criterio | Resultado | ¿Cumple? |
|---|---|:---:|
| `<100 % de los requerimientos Must con un caso que pasa>` | `<n de n (RF y RNF)>` | `<✅ / ❌>` |
| `<0 defectos críticos o altos abiertos>` | `<DF-xx cerrado el dd/mm>` | `<✅ / ❌>` |
| `<Defectos abiertos permitidos>` | `<DF-xx (Baja), aceptado por <nombre> el dd/mm>` | `<✅ / ❌>` |

## 4. Lectura de los resultados

- `<El defecto más importante y por qué importa al negocio (qué necesidad afecta)>`.
- `<Por qué no se detectó antes (qué faltaba en las pruebas de los Sprints)>`.
- `<Qué casos se repitieron como regresión y por qué (qué módulo tocó la corrección)>`.

## 5. Conclusión

`<¿Se cumplen los criterios de salida? ¿El sistema puede pasar a la instalación y la capacitación? Si no, qué falta y con qué elemento de trabajo se resolverá.>`

## Ejemplo del caso guía

Extracto del reporte del Equipo Puente (rama `semana-15`, 24/06/2027):

| Indicador | Ejecución 1 (21/06) | Ejecución 2 (24/06) |
|---|:---:|:---:|
| Casos ejecutados | 19 | 2 (los fallidos) + regresión de la venta (CP-04, CP-05) |
| Pasaron | 17 | 19 de 19 |
| Fallaron | 2 (CP-08, CP-12) | 0 |
| Defectos nuevos | 3 (DF-01, DF-02, DF-03) | 0 |

```csv
id,fecha,caso,descripcion,severidad,responsable,causa,correccion,fecha_cierre,estado
DF-02,2027-06-21,CP-08,El reporte por rango omite las ventas del último día después de las 00:00,Alta,Carla,El filtro comparaba la fecha final a las 00:00 en lugar de incluir todo el día,La fecha final se toma hasta las 23:59:59,2027-06-23,Cerrado
DF-03,2027-06-21,Exploratoria,La lista de alertas de stock mínimo no se actualiza hasta recargar la página,Baja,Diego,La lista se lee solo al abrir la pantalla,Aceptado por la patrocinadora: se documenta en el manual de usuario,—,Aceptado
```

| Criterio | Resultado | ¿Cumple? |
|---|---|:---:|
| 100 % de los requerimientos *Must* con un caso que pasa | 12 de 12 (8 RF y 4 RNF) | ✅ |
| 0 defectos críticos o altos abiertos | DF-02 (Alta) cerrado el 23/06 | ✅ |
| Defectos abiertos | DF-03 (Baja), aceptado por Rosa el 24/06 | ✅ |

> **Lectura del equipo:** DF-02 no lo detectaron las pruebas de los Sprints porque se probó con ventas de un solo día. La regresión de CP-04 y CP-05 se repitió porque la corrección de DF-02 tocó el módulo de ventas.

## Lista de verificación

- [ ] El resumen distingue cada ejecución y aclara si el total que pasó es acumulado.
- [ ] Cada caso fallido tiene al menos un defecto registrado, y cada defecto cita su caso (o `Exploratoria`).
- [ ] Cada defecto tiene descripción observable, severidad de la escala del plan, responsable, causa y corrección (o decisión).
- [ ] Los defectos cerrados se verificaron re-ejecutando su caso.
- [ ] Se re-ejecutaron como regresión los casos del módulo que tocó cada corrección.
- [ ] Los defectos que quedan abiertos tienen la aceptación escrita de la patrocinadora y se documentan en el manual de usuario.
- [ ] Cada criterio de salida se verifica con un dato, copiado tal cual del plan.
- [ ] La conclusión dice si el sistema puede pasar al despliegue y es coherente con los criterios.
