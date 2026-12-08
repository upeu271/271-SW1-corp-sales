# Plantilla · Enunciado del trabajo (Statement of Work)

> **Cómo usarla.** Copia este archivo a `proyecto/02-requerimientos/enunciado-trabajo.md` en el repositorio de tu equipo y reemplaza cada texto entre `< >`.
> Se llena en la **semana 3** como actividad autónoma (recolección de la información base) y es la entrada del **Project Charter** de la semana 4. Escríbelo **después** de declarar tu línea base de requerimientos: el alcance debe trazarse a los IDs de la matriz vigente.
> Ejemplo lleno: [enunciado del trabajo del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-03/proyecto/02-requerimientos/enunciado-trabajo.md).

| Campo | Valor |
|---|---|
| Proyecto | `<nombre del sistema y organización>` |
| Preparado por | `<integrantes>`, con la información base entregada por `<patrocinador>` |
| Fecha | `<dd/mm/aaaa>` (semana 3) |
| Versión | 1.0 |
| Base | `<línea base de requerimientos vigente, por ejemplo: LB-01>` |

> El enunciado del trabajo describe **qué** se va a entregar y **por qué**. Es la información base del Project Charter.

## 1. Necesidad del negocio

`<Por qué se hace el proyecto: situación actual, impacto del problema (con datos de la entrevista u observación) y qué necesita la organización. Enlaza el problema de negocio de la semana 2.>`

## 2. Descripción del alcance del producto

`<Qué tipo de sistema es y para quién (uso interno, clientes externos…).>`

| Módulo | Requerimientos | Resultado visible |
|---|---|---|
| `<módulo>` | `<RF-xx, RF-yy>` | `<qué podrá hacer el usuario>` |

Requerimientos no funcionales que condicionan todo el producto: `<RNF-xx a RNF-yy (resumen de sus categorías)>`.

## 3. Entregables

| # | Entregable | Para quién |
|:---:|---|---|
| 1 | `<sistema instalado, manual, capacitación, informe…>` | `<destinatario>` |

## 4. Plan estratégico

`<Con qué objetivo, meta o plan de la organización se alinea el proyecto. Anota la fuente: "conversación con <nombre> el <dd/mm>" o el documento de la organización.>`

## 5. Supuestos y restricciones

| Tipo | Descripción |
|---|---|
| Supuesto | `<algo que se da por cierto y que, si falla, afecta al proyecto>` |
| Restricción | `<plazo, horas disponibles, presupuesto, tecnología obligatoria…>` |

## 6. Exclusiones

`<Lo que el patrocinador podría esperar y NO se hará. Mínimo tres.>`

## 7. Criterios de aceptación del producto

- `<Condición verificable para que el patrocinador acepte el producto, referida a la línea base vigente.>`
- `<Cómo y quién lo acepta (demostración, acta).>`

## Ejemplo del caso guía

Extracto del [enunciado del trabajo del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-03/proyecto/02-requerimientos/enunciado-trabajo.md):

| Módulo | Requerimientos | Resultado visible |
|---|---|---|
| Catálogo | RF-01, RF-02, RF-03 | Categorías y productos con precio y stock, con búsqueda rápida |
| Ventas | RF-04, RF-05, RF-06, RF-11 | Venta con varios productos, total automático, descuento de stock, anulación controlada y cliente opcional |
| Reportes | RF-07, RF-08, RF-12 | Ventas por fecha, productos más vendidos y ventas por cliente |
| Seguridad | RF-09, RF-10 | Inicio de sesión y permisos por rol |

**Plan estratégico:** "El sistema apoya el objetivo de la gerente de **abrir dos cajas más en 2028** sin perder el control del stock ni del efectivo."

**Exclusiones:** "Facturación electrónica ante la SUNAT, compras a proveedores, venta en línea, y el mantenimiento posterior a la entrega."

## Lista de verificación

- [ ] La necesidad del negocio cita datos concretos del problema (no solo opiniones).
- [ ] Cada módulo del alcance se traza a IDs de la matriz, y todo RF de la línea base vigente aparece en algún módulo.
- [ ] El plan estratégico nombra un objetivo real de la organización y su fuente.
- [ ] Hay supuestos y restricciones distintos (un supuesto puede fallar; una restricción no se negocia).
- [ ] Hay al menos tres exclusiones explícitas.
- [ ] Los criterios de aceptación se refieren a la línea base vigente y se pueden verificar.
- [ ] La tabla inicial indica en qué línea base se apoya el enunciado.
