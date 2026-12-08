# Plantilla · Especificación de requerimientos

> **Cómo usarla.** Copia este archivo a `proyecto/02-requerimientos/especificacion-requerimientos.md` en el repositorio de tu equipo y reemplaza cada texto entre `< >`.
> Se empieza en la **semana 2**: úsala primero para **preparar la entrevista** (sección 5) y después para describir con detalle los requerimientos más importantes (sección 6). La lista completa de requerimientos vive en la [matriz de requerimientos](matriz-requerimientos.md); este documento la complementa, no la repite.
> Ejemplos llenos del caso guía: [entrevista 01](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-02/proyecto/02-requerimientos/entrevista-01.md), [problema de negocio](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-02/proyecto/02-requerimientos/problema.md) y [matriz](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-02/proyecto/02-requerimientos/matriz-requerimientos.md).

| Campo | Valor |
|---|---|
| Proyecto | `<nombre del sistema y organización>` |
| Equipo | `<nombre del equipo>` |
| Fecha | `<dd/mm/aaaa>` |
| Versión | 1.0 |

## 1. Propósito

`<Para qué sirve este documento y quién lo leerá (equipo, patrocinador, docente).>`

## 2. Alcance del sistema

`<Qué hará el sistema en una o dos oraciones y qué módulos abarca.>`

**Fuera del alcance:** `<copia la sección 6 de problema.md>`

## 3. Interesados

| Interesado | Rol en el sistema | Interés principal | Cómo participa en los requerimientos |
|---|---|---|---|
| `<patrocinador>` | `<ADMIN…>` | `<…>` | `<entrevista, valida la matriz>` |
| `<usuario directo>` | `<…>` | `<…>` | `<observación, prueba de usabilidad>` |

## 4. Necesidades

Resumen de las necesidades de `problema.md`:

| ID | Necesidad |
|---|---|
| N-01 | `<…>` |
| N-02 | `<…>` |

## 5. Técnicas de obtención

### 5.1 Plan

| Técnica | Con quién | Fecha y duración | Responsables | Evidencia |
|---|---|---|---|---|
| Entrevista semiestructurada | `<patrocinador>` | `<dd/mm, 30–45 min>` | `<quien conduce>` · `<quien anota>` | `entrevista-01.md` |
| Observación | `<usuarios en su puesto>` | `<dd/mm, 20–30 min>` | `<…>` | Sección "Observaciones" de `entrevista-01.md` |
| Revisión de documentos | `<formularios, reportes, listas>` | `<…>` | `<…>` | `<foto o copia sin datos personales>` |

### 5.2 Guion de preguntas para la entrevista

Haz preguntas **abiertas** y, ante cada respuesta vaga, una de seguimiento: *¿cuánto?, ¿cuántos?, ¿quién?, ¿cada cuánto?, ¿qué pasa si…?*

| # | Pregunta | Para descubrir |
|:---:|---|---|
| 1 | ¿Cómo hacen hoy `<el proceso principal>`, paso a paso? | Situación actual |
| 2 | ¿Qué problema le preocupa más? ¿Me cuenta la última vez que ocurrió? | Dolor principal y evidencia |
| 3 | ¿Cuánto tiempo toma `<la tarea crítica>`? ¿Qué sale mal con más frecuencia? | Datos para requerimientos de rendimiento y de exactitud |
| 4 | ¿Qué información le gustaría ver y para qué decisión la usaría? | Reportes y su propósito |
| 5 | ¿Quiénes usarían el sistema y qué hace cada uno? | Interesados y roles |
| 6 | ¿Qué **no** debería poder hacer cada tipo de usuario? | Requerimientos de seguridad |
| 7 | ¿Cuántas personas o puestos trabajan a la vez? ¿Crecerá en el próximo año? | Concurrencia y capacidad |
| 8 | ¿En qué equipos trabajarían (computadora, tableta, celular)? | Compatibilidad |
| 9 | ¿Qué espera del sistema? ¿Cómo sabría que funcionó? | Criterios de éxito (cuidado con "rápido" y "fácil": pide un número) |
| 10 | ¿Qué cosas **no** quiere que haga el sistema por ahora? | Fuera del alcance |
| 11 | ¿Hay reglas del negocio o normas que debamos respetar? | Restricciones |
| 12 | ¿Cuándo podemos mostrarle la matriz para que la valide? | Acuerdo de validación |

### 5.3 Registro de la entrevista

| Campo | Valor |
|---|---|
| Fecha | `<dd/mm/aaaa, hh:mm–hh:mm>` |
| Técnica | `<entrevista semiestructurada + observación>` |
| Entrevistado | `<nombre y cargo; sin datos personales sensibles>` |
| Entrevistadores | `<quien conduce>`, `<quien anota>` |

| # | Pregunta | Respuesta (resumen; entre comillas lo literal) |
|:---:|---|---|
| 1 | `<…>` | `<…>` |

**Observaciones:** `<lo que viste, con datos medidos>`

**Acuerdos:** `<fecha de validación, documentos que enviará el entrevistado…>`

## 6. Requerimientos

La lista completa con tipo, prioridad y trazabilidad está en la [matriz de requerimientos](matriz-requerimientos.md). Aquí se detallan los requerimientos **Must** y los que necesiten más explicación, con esta plantilla por requerimiento:

### `<ID>` · `<nombre corto>`

| Campo | Valor |
|---|---|
| Enunciado | `<una sola cosa, sin palabras ambiguas>` |
| Tipo · Categoría | `<Funcional / No funcional>` · `<categoría>` |
| Prioridad (MoSCoW) | `<Must / Should / Could / Won't>` |
| Fuente | `<persona y técnica: Entrevista 01 (P6)>` |
| Necesidad | `<N-xx>` |
| Actores | `<quién lo usa o a quién afecta>` |
| Reglas y condiciones | `<reglas del negocio, validaciones, casos límite>` |
| Criterio de aceptación | `<Dado… cuando… entonces…>` |
| Dependencias | `<otros requerimientos relacionados>` |
| Estado · Versión | Propuesto · 1.0 |

## 7. Glosario

| Término | Definición en esta organización |
|---|---|
| `<término del negocio>` | `<qué significa aquí>` |

## Ejemplo del caso guía

Así quedaría **RF-06** del Equipo Puente con la plantilla por requerimiento (datos de la matriz, la entrevista 01 y la observación en caja, rama `semana-02`):

| Campo | Valor |
|---|---|
| Enunciado | Anular una venta registrada, reponiendo el stock y guardando quién la anuló |
| Tipo · Categoría | Funcional · Ventas |
| Prioridad (MoSCoW) | Should |
| Fuente | Entrevista 01 (P6): "Eso lo hace la supervisora o yo." |
| Necesidad | N-02 (conocer el stock real) y N-04 (controlar quién hace qué) |
| Actores | Supervisora (SUPERVISOR) y gerente (ADMIN) |
| Reglas y condiciones | Un VENDEDOR no puede anular (RF-10). En la observación, una devolución se tachó en el cuaderno sin registrar quién ni por qué |
| Criterio de aceptación | Solo SUPERVISOR o ADMIN pueden anular; la venta queda en estado ANULADA |
| Dependencias | RF-05 (descuento de stock), RF-07 (las anuladas no suman al total), RF-10 (roles) |
| Estado · Versión | Propuesto · 1.0 |

Y dos preguntas reales del guion que usó el equipo:

| # | Pregunta | Respuesta de la patrocinadora |
|:---:|---|---|
| 6 | ¿Qué no debería poder hacer un vendedor? | Anular ventas ni cambiar precios. "Eso lo hace la supervisora o yo." |
| 7 | ¿Cuántas cajas atienden a la vez? | Hasta 3 hoy; piensa abrir 2 más el próximo año. |

## Lista de verificación

- [ ] El guion tiene al menos 8 preguntas abiertas e incluye preguntas sobre seguridad, concurrencia y fuera del alcance.
- [ ] La entrevista quedó registrada con fecha, técnica, roles de los entrevistadores y acuerdos.
- [ ] Cada requerimiento **Must** tiene su ficha con criterio de aceptación verificable.
- [ ] Las fuentes y necesidades coinciden con las de la matriz.
- [ ] El glosario define los términos del negocio que un desarrollador nuevo no entendería.
- [ ] No hay datos personales sensibles de los entrevistados.
