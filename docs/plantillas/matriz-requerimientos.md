# Plantilla · Matriz de requerimientos

> **Cómo usarla.** La matriz tiene **dos archivos** en `proyecto/02-requerimientos/` del repositorio de tu equipo:
> `matriz-requerimientos.csv` es la **fuente** (se edita, se ordena y se compara con `git diff`) y `matriz-requerimientos.md` es su **vista legible** (lo que lee el patrocinador en GitHub). Si difieren, manda el CSV y se actualiza la vista.
> Se llena en la **semana 2** y la próxima semana se congela como **línea base**: desde entonces, cada cambio pasa por una solicitud de cambio.
> Ejemplo lleno: [matriz del Equipo Puente (.md)](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-02/proyecto/02-requerimientos/matriz-requerimientos.md) y [su CSV](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-02/proyecto/02-requerimientos/matriz-requerimientos.csv).

## 1. El archivo fuente: `matriz-requerimientos.csv`

Copia esta cabecera tal cual (diez columnas, en este orden) y agrega una fila por requerimiento:

```text
id,requerimiento,tipo,categoria,prioridad,fuente,necesidad,criterio_aceptacion,estado,version
```

| Columna | Qué va | Valores permitidos o ejemplo |
|---|---|---|
| `id` | Identificador único que nunca se reutiliza | `RF-01`, `RF-02`… para funcionales; `RNF-01`… para no funcionales |
| `requerimiento` | Enunciado: una sola cosa, sin palabras ambiguas | "Consultar las ventas de un rango de fechas con su total" |
| `tipo` | Funcional o no funcional | `Funcional` · `No funcional` |
| `categoria` | Módulo o cualidad | `Catálogo`, `Ventas`, `Reportes`, `Seguridad`, `Rendimiento`, `Usabilidad`, `Integridad`, `Compatibilidad`… |
| `prioridad` | MoSCoW | `Must` · `Should` · `Could` · `Won't` |
| `fuente` | De dónde salió (persona, técnica, pregunta) | `Entrevista 01 (P4)`, `Observación en caja`, `Equipo (buena práctica)` |
| `necesidad` | Necesidad(es) del problema de negocio que cubre; varias separadas por `;` | `N-03` · `N-02;N-04` |
| `criterio_aceptacion` | Situación concreta y resultado esperado que permite decir *cumple* o *no cumple* | "Las ventas anuladas no suman al total del rango" |
| `estado` | Situación del requerimiento | `Propuesto` · `Aprobado` · `Implementado` · `Verificado` · `Retirado` |
| `version` | Versión de la fila | `1.0` |

> [!TIP]
> Si un texto contiene comas, enciérralo entre comillas dobles: `"Registrar, editar, listar y eliminar productos"`. Una hoja de cálculo lo hace sola al guardar como CSV (UTF-8).

## 2. La vista legible: `matriz-requerimientos.md`

Copia desde aquí hasta la lista de verificación y reemplaza cada texto entre `< >`.

| Campo | Valor |
|---|---|
| Proyecto | `<nombre del sistema y organización>` |
| Fuente de datos | `matriz-requerimientos.csv` (la tabla de abajo es su vista legible) |
| Fecha | `<dd/mm/aaaa>` (semana 2) |
| Versión | 1.0 |

**Prioridad (MoSCoW):** Must = imprescindible · Should = importante · Could = deseable · Won't = no en esta versión.

> **Requerimientos ambiguos reformulados.** `<Cita la frase ambigua del interesado, de dónde salió y en qué requerimientos verificables se convirtió.>`

### 2.1 Requerimientos funcionales

| ID | Requerimiento | Categoría | Prioridad | Fuente | Necesidad | Criterio de aceptación | Estado |
|---|---|---|---|---|---|---|---|
| **RF-01** | `<qué debe hacer el sistema>` | `<categoría>` | `<Must/Should/Could/Won't>` | `<fuente>` | `<N-xx>` | `<situación → resultado esperado>` | Propuesto |
| **RF-02** | `<…>` | `<…>` | `<…>` | `<…>` | `<…>` | `<…>` | Propuesto |

### 2.2 Requerimientos no funcionales

| ID | Requerimiento | Categoría | Prioridad | Fuente | Necesidad | Criterio de aceptación | Estado |
|---|---|---|---|---|---|---|---|
| **RNF-01** | `<cualidad o restricción con número y condición>` | `<Rendimiento/Seguridad/Usabilidad…>` | `<…>` | `<…>` | `<N-xx>` | `<cómo se mide>` | Propuesto |

### 2.3 Trazabilidad necesidad → requerimiento

Cada necesidad del problema de negocio debe estar cubierta por al menos un requerimiento, y cada requerimiento debe tener al menos una necesidad que lo justifique. Marca con ● cada cruce y suma la cobertura por columna.

| Requerimiento | N-01 | N-02 | N-03 | N-04 | N-05 |
|---|:---:|:---:|:---:|:---:|:---:|
| RF-01 | `<●>` |  |  |  |  |
| RF-02 |  | `<●>` |  |  |  |
| RNF-01 |  |  |  | `<●>` |  |
| **Cobertura** | `<n>` | `<n>` | `<n>` | `<n>` | `<n>` |

**Resumen:** `<n>` requerimientos funcionales y `<n>` no funcionales; `<n>` con prioridad Must. `<Ninguna necesidad queda sin cubrir / Necesidades sin cubrir: …>`

## Ejemplo del caso guía

Extracto de la matriz del Equipo Puente (rama `semana-02`). Primero, tres filas del CSV:

```text
id,requerimiento,tipo,categoria,prioridad,fuente,necesidad,criterio_aceptacion,estado,version
RF-05,Descontar el stock al registrar una venta y rechazarla si algún producto no tiene stock suficiente,Funcional,Ventas,Must,Entrevista 01 (P2),N-02,"Con stock 2 y una venta de 3 unidades, la venta se rechaza y el stock sigue en 2",Propuesto,1.0
RF-06,"Anular una venta registrada, reponiendo el stock y guardando quién la anuló",Funcional,Ventas,Should,Entrevista 01 (P6),N-02;N-04,"Solo SUPERVISOR o ADMIN pueden anular; la venta queda en estado ANULADA",Propuesto,1.0
RNF-03,Registrar una venta responde en 2 segundos o menos (percentil 95) con 5 cajas simultáneas,No funcional,Rendimiento,Must,Entrevista 01 (P7 y P8),N-01,"Prueba con 5 usuarios simultáneos: 95 % de las ventas en 2 s o menos",Propuesto,1.0
```

Y su vista en la matriz `.md`:

| ID | Requerimiento | Categoría | Prioridad | Fuente | Necesidad | Criterio de aceptación | Estado |
|---|---|---|---|---|---|---|---|
| **RF-05** | Descontar el stock al registrar una venta y rechazarla si algún producto no tiene stock suficiente | Ventas | Must | Entrevista 01 (P2) | N-02 | Con stock 2 y una venta de 3 unidades, la venta se rechaza y el stock sigue en 2 | Propuesto |
| **RF-06** | Anular una venta registrada, reponiendo el stock y guardando quién la anuló | Ventas | Should | Entrevista 01 (P6) | N-02, N-04 | Solo SUPERVISOR o ADMIN pueden anular; la venta queda en estado ANULADA | Propuesto |
| **RNF-03** | Registrar una venta responde en 2 segundos o menos (percentil 95) con 5 cajas simultáneas | Rendimiento | Must | Entrevista 01 (P7 y P8) | N-01 | Prueba con 5 usuarios simultáneos: 95 % de las ventas en 2 s o menos | Propuesto |

> **Requerimiento ambiguo reformulado.** La patrocinadora pidió que el sistema sea "rápido y fácil de usar" (entrevista 01, P8). El equipo lo dividió en dos requerimientos verificables: **RNF-03** (rendimiento: 2 s o menos) y **RNF-04** (usabilidad: venta de 3 productos en 2 min o menos).

Fila de cobertura de la cuadrícula completa (16 requerimientos): **N-01 = 5 · N-02 = 4 · N-03 = 2 · N-04 = 5 · N-05 = 2**. Ninguna necesidad queda sin cubrir.

## Lista de verificación

- [ ] El CSV tiene exactamente las diez columnas de la cabecera, en el mismo orden.
- [ ] Todos los `id` son únicos y siguen el prefijo de su tipo (`RF-` funcional, `RNF-` no funcional).
- [ ] Cada requerimiento expresa **una sola cosa** y no contiene "rápido", "fácil", "amigable", "intuitivo", "etc." ni "muchos".
- [ ] Cada requerimiento tiene prioridad MoSCoW, fuente real y criterio de aceptación verificable.
- [ ] Cada requerimiento tiene al menos una necesidad, y ninguna necesidad tiene cobertura 0.
- [ ] Hay requerimientos no funcionales de al menos rendimiento, seguridad y usabilidad.
- [ ] La vista `.md` coincide con el CSV (mismos IDs, mismos textos).
- [ ] La matriz se presentó o se agendó para validación con el patrocinador.
