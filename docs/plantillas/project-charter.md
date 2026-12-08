# Plantilla · Project Charter

> **Cómo usarla.** Copia este archivo a `proyecto/04-charter/project-charter.md` en el repositorio de tu equipo y reemplaza cada texto entre `< >`.
> Se llena en la **semana 4** (versión 1.0), se expone en la evaluación de la **semana 5** y se completa con los roles de Scrum en la semana 6.
> Insumos: tu problema de negocio y tu matriz de requerimientos en línea base (semanas 2 y 3) y tu enunciado del trabajo (semana 3). Va acompañado de la EDT ([plantilla](edt.md)) y del registro de riesgos ([plantilla](registro-riesgos.md)).
> Ejemplo lleno: [Project Charter del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-04/proyecto/04-charter/project-charter.md).
> Los enlaces escritos entre comillas invertidas (por ejemplo `` `[EDT](edt.md)` ``) apuntan a archivos de tu repositorio: quítales las comillas al copiarlos. Borra las líneas que empiezan con `> ✏️` cuando termines.

| Campo | Valor |
|---|---|
| Proyecto | `<nombre del sistema y organización>` |
| Patrocinador(a) | `<nombre y cargo de quien autoriza el proyecto>` |
| Equipo | `<nombre del equipo (integrantes)>` |
| Fecha | `<dd/mm/aaaa> (semana 4)` |
| Versión | 1.0 |
| Base | `[Enunciado del trabajo](../02-requerimientos/enunciado-trabajo.md)` · Línea base `<LB-xx>` |

## 1. Propósito y justificación

> ✏️ Dos o tres oraciones: para qué existe el proyecto y por qué ahora. La justificación debe tener **al menos un dato** de la organización (horas, soles, errores, clientes perdidos).

`<El proyecto existe para que … Justificación: hoy … (dato medible).>`

## 2. Problema

> ✏️ Resume el problema de negocio y enlaza el documento completo.

`<Problema en una o dos oraciones>` (detalle en el `[problema de negocio](../02-requerimientos/problema.md)`).

## 3. Objetivos

> ✏️ El objetivo general dice **qué** se implementa y **para cuándo**. Cada objetivo específico es SMART: tiene indicador y meta numérica, nace de una necesidad (N-xx) y se cumple con requerimientos concretos (RF-xx, RNF-xx).
> **Regla de trazabilidad:** cada RF y RNF de tu línea base debe aparecer en al menos un objetivo específico.

**Objetivo general:** `<implementar … que … al dd/mm/aaaa>`.

| ID | Objetivo específico (SMART) | Indicador y meta | Necesidad | Requerimientos |
|---|---|---|---|---|
| OE-1 | `<verbo + resultado>` | `<indicador con número (hoy: valor actual)>` | `<N-01>` | `<RF-xx, RNF-xx>` |
| OE-2 | `<…>` | `<…>` | `<N-02>` | `<…>` |
| OE-3 | `<…>` | `<…>` | `<N-03>` | `<…>` |

## 4. Alcance

> ✏️ La columna *Fuera del alcance* evita los malentendidos: escribe lo que el patrocinador podría suponer incluido. En este curso, **el mantenimiento y la evolución después de la entrega** siempre van fuera.

| Dentro del alcance | Fuera del alcance |
|---|---|
| `<módulo o funcionalidad>` | `<exclusión>` |
| `<…>` | Mantenimiento y evolución después de la entrega |

Requerimientos de alto nivel: los `<n>` RF y `<n>` RNF de la línea base `<LB-xx>` (`[matriz](../02-requerimientos/matriz-requerimientos.md)`).

## 5. Entregables y EDT

> ✏️ Resume la EDT: cuántos entregables principales y cuántos paquetes de trabajo.

La `[EDT](edt.md)` descompone el proyecto en `<n>` entregables principales y `<n>` paquetes de trabajo: `<lista de entregables principales>`.

## 6. Hitos

> ✏️ Un hito es un momento de control con fecha (usa el calendario del curso) y un criterio verificable.

| Hito | Fecha | Criterio |
|---|---|---|
| H1 · Charter aprobado | `<dd/mm/aaaa>` | Firma del patrocinador (evaluación de la Unidad 1) |
| H2 · `<…>` | `<dd/mm/aaaa>` | `<criterio verificable>` |

## 7. Equipo

| Integrante | Responsabilidad en el proyecto | Dedicación |
|---|---|:---:|
| `<nombre>` | `<responsabilidad>` | `<h/semana>` |

> Los roles de Scrum (Product Owner, Scrum Master y Developers) se agregan en la semana 6.

## 8. Interesados

| Interesado | Interés | Estrategia |
|---|---|---|
| `<nombre y cargo> (patrocinador)` | `<qué le importa>` | `<cómo lo involucra el equipo>` |
| `<usuarios>` | `<…>` | `<…>` |

## 9. Estimación y presupuesto referencial

> ✏️ Declara el **método** de estimación. Valoriza el esfuerzo, suma los recursos y agrega una **reserva de contingencia** para los riesgos. Aclara que los montos son referenciales.

Estimación por `<método>`: `<n>` integrantes × `<h>` h/semana × `<n>` semanas = **`<total>` horas-persona**.

| Concepto | Cálculo | Monto (S/) |
|---|---|---:|
| Horas del equipo (costo referencial) | `<h> × S/ <costo>` | `<monto>` |
| `<recurso>` | `<cálculo>` | `<monto>` |
| **Subtotal** | | **`<monto>`** |
| Reserva de contingencia (`<%>`) | | `<monto>` |
| **Total referencial** | | **`<monto>`** |

> Montos ficticios con fines académicos.

## 10. Riesgos principales

> ✏️ Copia aquí los riesgos de nivel **Alto** (P × I ≥ 12) de tu `riesgos.csv`, de mayor a menor puntaje.

Del `[registro de riesgos](riesgos.csv)` (probabilidad × impacto, escala 1 a 5; Alto ≥ 12):

| ID | Riesgo | P | I | Puntaje | Respuesta |
|---|---|:---:|:---:|:---:|---|
| `<R-xx>` | `<Si…, entonces…>` | `<1–5>` | `<1–5>` | **`<P×I>`** | `<respuesta y acción>` |

## 11. Supuestos y restricciones

> ✏️ Un supuesto se da por cierto sin haberlo comprobado (cada uno es una posible fuente de riesgo); una restricción es un límite fijo.

`<Supuestos y restricciones, o enlace a la sección correspondiente del enunciado del trabajo>`

## 12. Después de la entrega

> ✏️ Di quién **opera** el sistema y deja el **mantenimiento** fuera del alcance.

La **operación** diaria del sistema la asume `<organización>` con el manual de usuario. El **mantenimiento** y la evolución del sistema
quedan fuera del alcance de este proyecto: si `<el patrocinador>` los necesita, se formularán como un proyecto nuevo.

## 13. Criterios de éxito

1. Los objetivos específicos alcanzan su meta, medida en la semana 16.
2. Todos los requerimientos *Must* de la línea base vigente pasan sus casos de prueba.
3. `<El patrocinador firma el acta de aceptación>`.

## 14. Aprobación

| Nombre | Rol | Firma | Fecha |
|---|---|:---:|---|
| `<nombre>` | Patrocinador(a) | Pendiente (evaluación de la semana 5) | |
| `<nombre>` | Coordinador(a) del equipo | `<✔>` | `<dd/mm/aaaa>` |

## 15. Plan de comunicación (se agrega en la semana 5)

| Qué se comunica | A quién | Medio | Frecuencia | Responsable |
|---|---|---|---|---|
| `<avance y decisiones pendientes>` | `<patrocinador>` | `<reunión de 20 min>` | `<semanal>` | `<nombre>` |
| `<tareas y bloqueos>` | `<equipo>` | `<tablero del repositorio>` | `<diaria desde el Sprint 1>` | `<nombre>` |

## 16. Marco de trabajo Scrum previsto (se agrega en la semana 6)

### 16.1 Responsabilidades

| Responsabilidad | Integrante | Qué hará en este proyecto |
|---|---|---|
| Product Owner | `<una sola persona>` | `<ordena el Product Backlog, se reúne con el patrocinador>` |
| Scrum Master | `<una sola persona, distinta del PO>` | `<facilita los eventos, elimina impedimentos>` |
| Developers | `<resto del equipo>` | `<construyen el Increment>` |

### 16.2 Artefactos y compromisos

| Artefacto | Compromiso | Desde |
|---|---|---|
| Product Backlog | Objetivo del Producto: `<…>` | `<semana>` |
| Sprint Backlog | Objetivo del Sprint (uno por Sprint) | `<semana>` |
| Increment | Definición de Terminado (preliminar): `<…>` | `<semana>` |

### 16.3 Eventos

| Evento | Cuándo | Duración máxima | Participan |
|---|---|---|---|
| Sprint | `<de la Planning a la Retrospective>` | `<1 o 2 semanas>` | Scrum Team |
| Sprint Planning | `<día>` | `<proporcional a 8 h por mes>` | Scrum Team |
| Daily Scrum | `<días y hora>` | 15 min | Developers |
| Sprint Review | `<al cierre del Sprint>` | `<proporcional a 4 h por mes>` | Scrum Team e interesados |
| Sprint Retrospective | `<después de la Review; cierra el Sprint>` | `<proporcional a 3 h por mes>` | Scrum Team |

### 16.4 Calendario previsto de Sprints

| Sprint | Fechas | Semana del curso | Objetivo tentativo |
|---|---|:---:|---|
| Sprint 1 | `<dd/mm – dd/mm>` | `<n>` | `<…>` |

> En el caso guía, la auditoría de la semana 13 (AC-12) corrigió un error frecuente: un Sprint "de lunes a domingo" con la Review el lunes siguiente deja la Review fuera del Sprint. El Sprint termina con su Retrospective.

## Ejemplo del caso guía

Extracto real del [Charter del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-04/proyecto/04-charter/project-charter.md) (rama `semana-04`):

**Objetivo general:** implementar un sistema web de ventas que registre las ventas con descuento automático de stock, controle el acceso por roles y entregue reportes de ventas, al 28/06/2027.

| ID | Objetivo específico (SMART) | Indicador y meta | Necesidad | Requerimientos |
|---|---|---|---|---|
| OE-1 | Reducir el tiempo de registro de una venta | Venta de 6 productos en **≤ 1 min** (hoy 3 min 40 s) | N-01 | RF-03, RF-04, RNF-03, RNF-04, RNF-06 |
| OE-2 | Mantener el stock actualizado en tiempo real | **0** ventas registradas con stock insuficiente | N-02 | RF-02, RF-05, RF-06, RNF-05 |
| OE-4 | Controlar las operaciones sensibles por rol | **100 %** de anulaciones con usuario y motivo registrados | N-04 | RF-06, RF-09, RF-10, RNF-01, RNF-02, RNF-07 |

| Dentro del alcance | Fuera del alcance |
|---|---|
| Catálogo de categorías y productos | Facturación electrónica ante la SUNAT |
| Venta cabecera–detalle con descuento de stock y cliente opcional | Compras a proveedores y cuentas por pagar |
| Anulación controlada de ventas | Venta en línea |
| Reportes de ventas por fecha, por producto y por cliente | Mantenimiento y evolución después de la entrega |

| Concepto | Cálculo | Monto (S/) |
|---|---|---:|
| Horas del equipo (costo referencial de practicante) | 390 h × S/ 15 | 5 850.00 |
| Servidor en la nube (4 meses) | 4 × S/ 60 | 240.00 |
| Capacitación (material impreso) | Global | 50.00 |
| **Subtotal** | | **6 140.00** |
| Reserva de contingencia (10 %) | | 614.00 |
| **Total referencial** | | **6 754.00** |

| ID | Riesgo | P | I | Puntaje | Respuesta |
|---|---|:---:|:---:|:---:|---|
| R-05 | Conexión a internet inestable en el minimarket | 3 | 5 | **15** | Verificar en S7; plan B en red local |
| R-01 | Patrocinadora no disponible para validar | 3 | 4 | **12** | Reunión fija los jueves |

> [!TIP]
> Puedes armar el primer borrador con el **constructor de Project Charter** de la [explicación interactiva de la semana 4](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-04/): valida tus objetivos y tu alcance y te entrega este mismo formato en Markdown.

## Lista de verificación

- [ ] La justificación tiene al menos un dato medible de la organización.
- [ ] El objetivo general tiene fecha; cada objetivo específico tiene indicador con número, necesidad y requerimientos.
- [ ] **Cada RF y RNF** de la línea base vigente aparece en al menos un objetivo específico.
- [ ] El alcance tiene al menos cuatro exclusiones, incluida *Mantenimiento y evolución después de la entrega*.
- [ ] La sección 5 coincide con la EDT (mismos entregables y misma cantidad de paquetes).
- [ ] Cada hito tiene fecha del calendario del curso y criterio verificable.
- [ ] El presupuesto declara su método, cuadra aritméticamente y tiene reserva de contingencia.
- [ ] Los riesgos de la sección 10 son exactamente los de nivel Alto del registro.
- [ ] La sección 12 dice quién opera el sistema y deja el mantenimiento fuera del alcance.
- [ ] La firma del patrocinador figura como *Pendiente* hasta la evaluación de la semana 5.
