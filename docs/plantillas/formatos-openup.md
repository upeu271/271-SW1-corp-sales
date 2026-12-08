# Plantilla · Formatos de seguimiento y control de OpenUP

> **Cómo usarla.** Esta plantilla reúne **cinco formatos**. Copia cada uno a su archivo dentro de `proyecto/06-openup/` en el repositorio de tu equipo y reemplaza cada texto entre `< >`:
>
> | Formato | Archivo en tu repositorio | Cuándo se llena |
> |---|---|---|
> | 1. Plan del proyecto (*Project Plan*) | `proyecto/06-openup/plan-proyecto.md` | Semana 13; se actualiza al cierre de cada iteración |
> | 2. Plan de iteración (*Iteration Plan*) | `proyecto/06-openup/plan-iteracion-<id>.md` | Al inicio de cada iteración (desde la semana 13) |
> | 3. Lista de elementos de trabajo (*Work Items List*) | `proyecto/06-openup/lista-elementos-trabajo.csv` | Semana 13; se actualiza en cada Sprint |
> | 4. Evaluación de la iteración | `proyecto/06-openup/evaluacion-iteracion-<id>.md` | Al cierre de cada iteración |
> | 5. Auditoría de la configuración | `proyecto/06-openup/auditoria-configuracion.md` | Al cierre de cada unidad, según la sección 8 de tu plan GCS |
>
> El `<id>` de la iteración sigue tu `proceso-openup.md` (I1, E1, C1, C2, T1…). La lista de riesgos (*Risk List*) no se repite aquí: sigue en `proyecto/04-charter/riesgos.csv` con la [plantilla de registro de riesgos](registro-riesgos.md).
> Ejemplos llenos del Equipo Puente (rama `semana-13`): [plan del proyecto](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/06-openup/plan-proyecto.md) · [plan de iteración T1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/06-openup/plan-iteracion-t1.md) · [lista de elementos de trabajo](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/06-openup/lista-elementos-trabajo.csv) · [evaluación de C2](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/06-openup/evaluacion-iteracion-c2.md) · [auditoría de la configuración](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/06-openup/auditoria-configuracion.md).

---

## 1. Plan del proyecto · `plan-proyecto.md`

| Campo | Valor |
|---|---|
| Proyecto | `<nombre del sistema y organización>` |
| Project Manager (rol OpenUP) | `<nombre>` |
| Fecha | `<dd/mm/aaaa> (semana N)` |
| Versión | `<1.0> · Base: Project Charter vX.Y y proceso OpenUP (proceso-openup.md)` |

### 1.1 Fases, iteraciones e hitos

| Fase | Iteración | Inicio | Fin | Objetivo de la iteración | Hito | Estado |
|---|---|---|---|---|---|:---:|
| Inicio | `<I1>` | `<dd/mm/aaaa>` | `<dd/mm/aaaa>` | `<qué se logra>` | *Lifecycle Objectives* (`<dd/mm>`) | `<✅ / 🔄 / ⏳>` |
| Elaboración | `<E1>` | | | | *Lifecycle Architecture* (`<dd/mm>`) | |
| Construcción | `<C1>` | | | | `<— si no es la última iteración de la fase>` | |
| Construcción | `<C2>` | | | | *Initial Operational Capability* (`<dd/mm>`) | |
| Transición | `<T1>` | | | | *Product Release* (`<dd/mm>`) | |

> El hito se evalúa al final de la **última** iteración de cada fase. Una fase puede tener una o más iteraciones.

### 1.2 Relación con los hitos del Charter

| Hito del Charter | Iteración | Fecha prevista | Fecha real |
|---|---|---|---|
| `<H1 · nombre exacto del Charter>` | `<I1>` | `<dd/mm>` | `<dd/mm ✅ / — / retraso y motivo>` |

> Copia el **número y el nombre** de cada hito tal como están en la sección de hitos de tu Charter vigente.

### 1.3 Organización

| Rol OpenUP | Integrante | Responsabilidad principal en `<iteración actual>` |
|---|---|---|
| Project Manager | `<nombre>` | `<plan de iteración, seguimiento…>` |
| Analyst | `<nombre>` | |
| Architect | `<nombre>` | |
| Developer | `<nombres>` | |
| Tester | `<nombre>` | |
| Stakeholder | `<patrocinador>` | `<aceptación…>` |

### 1.4 Seguimiento

- Cada iteración tiene su **plan** y su **evaluación** al final.
- El trabajo pendiente vive en la lista de elementos de trabajo (`lista-elementos-trabajo.csv`).
- Los riesgos se revisan en cada plan de iteración (`../04-charter/riesgos.csv`).

---

## 2. Plan de iteración · `plan-iteracion-<id>.md`

| Campo | Valor |
|---|---|
| Iteración | `<id> · <fase> · <dd/mm> – <dd/mm/aaaa> (<n> semanas)` |
| Elaborado por | `<nombre> (Project Manager), con el equipo` |
| Fecha | `<dd/mm/aaaa>` |
| Capacidad | `<semanas> × <personas> × <horas por persona por semana> = **<total> h**` |

### 2.1 Objetivos de la iteración

1. `<objetivo concreto, alineado con el objetivo de la fase>`
2. `<…>`

### 2.2 Criterios de evaluación

> Cada criterio debe poder responderse con **sí o no** al cierre de la iteración. Serán las filas de la evaluación.

| Criterio | Meta |
|---|---|
| `<qué se mide>` | `<valor verificable: 100 %, 0, 3 de 3, antes del dd/mm>` |

### 2.3 Elementos de trabajo asignados

| Semana | Elemento | Responsable | Estimación |
|---|---|---|:---:|
| `<S14 (dd–dd/mm)>` | `<WI-NN nombre>` | `<nombre>` | `<h>` |
| | **Total** | | **`<suma>` h** |

> **Holgura** = capacidad − total. Si es negativa, el plan no cabe: decide **antes** de empezar qué se reduce, se mueve o se difiere. Las semanas asignadas deben caer **dentro** de las fechas de la iteración.

### 2.4 Riesgos que vigila esta iteración

| Riesgo | Nivel | Acción en `<id>` |
|---|---|---|
| `<R-NN nombre>` | `<Alto / Medio / Bajo>` | `<acción concreta en esta iteración>` |

---

## 3. Lista de elementos de trabajo · `lista-elementos-trabajo.csv`

Encabezado (nueve columnas, en este orden):

```csv
id,elemento,tipo,origen,fase,iteracion,responsable,estimacion,estado
WI-01,<HU-NN nombre de la historia>,Historia,Product Backlog,<fase>,<iteración>,Developers,<n> pts,<Por hacer|En curso|En revisión|Terminado>
WI-NN,<trabajo que no es historia>,<Arquitectura|Pruebas|Desarrollo|Despliegue|Gestión>,<EDT x.y.z | acción de retrospectiva | SC-NNN>,<fase>,<iteración>,<nombre>,<n> h,Por hacer
```

| Columna | Qué va | Regla |
|---|---|---|
| `id` | `WI-NN` | Correlativo; nunca se reutiliza |
| `elemento` | Qué se hace | Si es una historia, empieza con su ID (`HU-04 Registrar una venta`) |
| `tipo` | Historia o la disciplina de OpenUP del trabajo | Arquitectura → *Architecture* · Pruebas → *Test* · Desarrollo → *Development* · Despliegue → *Deployment* · Gestión → *Project Management* |
| `origen` | De dónde sale | Algo aprobado: Product Backlog, entregable de la EDT, acción de retrospectiva, SC aprobada |
| `fase`, `iteracion` | Dónde se planifica | Coherentes con el plan del proyecto |
| `estimacion` | Puntos (historias) u horas (resto) | Con unidad: `5 pts`, `8 h` |
| `estado` | Columna del tablero | Los mismos estados del tablero de tu proceso |

---

## 4. Evaluación de la iteración · `evaluacion-iteracion-<id>.md`

| Campo | Valor |
|---|---|
| Iteración | `<id> · <fase> · <dd/mm> – <dd/mm/aaaa> (<Sprints que agrupa>)` |
| Evaluada por | `<Project Manager> con todo el equipo y <stakeholder>` |
| Fecha | `<dd/mm/aaaa>` |

### 4.1 Objetivos y resultado

| Objetivo de la iteración | Criterio de evaluación | Resultado |
|---|---|:---:|
| `<copiado del plan de iteración>` | `<copiado del plan de iteración>` | `<✅ / ❌ + dato real>` |

**Hito `<nombre OpenUP>`: `<alcanzado / no alcanzado>`.** `<Una oración: qué significa para el proyecto y qué falta.>`

### 4.2 Métricas de la iteración

| Sprint | Pronóstico | Terminado | Objetivo del Sprint |
|---|:---:|:---:|:---:|
| `<Sprint N>` | `<pts>` | `<pts>` | `<✅ / ❌>` |

Velocidad promedio del proyecto: `<(a + b + …) / n = x>` puntos por Sprint.

### 4.3 Cambios y riesgos

- `<SC-NNN: decisión y enlace>`
- `<riesgos nuevos, cerrados o que cambiaron de nivel>`
- `<auditorías u otros hallazgos de la iteración, con su número exacto de hallazgos>`

### 4.4 Lecciones para la siguiente iteración

| Qué pasó | Qué haremos en `<siguiente id>` |
|---|---|
| `<hecho observado>` | `<acción concreta que entra al siguiente plan de iteración>` |

---

## 5. Auditoría de la configuración · `auditoria-configuracion.md`

| Campo | Valor |
|---|---|
| Fecha | `<dd/mm/aaaa> (semana N, <momento: cierre de unidad o de iteración>)` |
| Auditor(a) | `<responsable de la configuración>, con revisión de <otro integrante>` |
| Alcance | `<líneas base y archivos revisados, con su versión>` |
| Referencia | Plan de gestión de la configuración (`../03-configuracion/plan-gcs.md`), sección de auditoría |

### 5.1 Hallazgos

| ID | Hallazgo | Desde | Corrección | Cambia el alcance |
|---|---|---|---|:---:|
| `<AC-01>` | `<hecho verificable: qué archivo dice qué y con qué no cuadra>` | `<semana en que se originó>` | `<qué se corrige y en qué archivo>` | `<No / Sí → SC-NNN>` |

> Ordena los hallazgos por ID. Un hallazgo que **sí** cambia el alcance no se corrige en la auditoría: se abre una solicitud de cambio y aquí solo se referencia.

### 5.2 Conclusión

`<Cuántos hallazgos, cuántos cambian el alcance, quién aprobó las correcciones y qué líneas base nuevas se registraron (LB-NN.N) en lineas-base.md.>`

> **Lección:** `<qué cambia en el proceso para que estos errores no se repitan>`

---

## Ejemplo del caso guía

**Plan del proyecto** — extracto de la tabla de fases del [plan del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/06-openup/plan-proyecto.md):

| Fase | Iteración | Inicio | Fin | Objetivo de la iteración | Hito | Estado |
|---|---|---|---|---|---|:---:|
| Construcción | C2 | 24/05/2027 | 06/06/2027 | Roles, anulación, reportes, clientes y alerta (Sprints 3–4) | *Initial Operational Capability* (06/06) | ✅ |
| Transición | T1 | 07/06/2027 | 27/06/2027 | Documentar la arquitectura, probar, capacitar e instalar | *Product Release* (28/06) | 🔄 |

**Plan de iteración T1** — capacidad, criterios y riesgos del [plan de iteración T1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/06-openup/plan-iteracion-t1.md):

| Campo | Valor |
|---|---|
| Iteración | T1 · Transición · 07/06 – 27/06/2027 (3 semanas) |
| Capacidad | 3 semanas × 5 personas × 4 h = **60 h** |

| Criterio | Meta |
|---|---|
| Casos de prueba ejecutados | 100 % de los requerimientos *Must* con al menos un caso |
| Defectos críticos abiertos | 0 |
| Vendedores capacitados | 3 de 3 |
| Acta de aceptación | Firmada antes del 28/06 |

| Riesgo | Nivel | Acción en T1 |
|---|---|---|
| R-07 Carga académica de fin de ciclo | Alto | Holgura de 2 h; el informe se escribe en paralelo desde S14 |
| R-08 Cambios durante la Transición | Alto | Solo se aprueban correcciones de defectos |

Total estimado de WI-14 a WI-22: **58 h** → holgura de **2 h**.

**Lista de elementos de trabajo** — una historia terminada y tres elementos de la Transición de la [lista del caso](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/06-openup/lista-elementos-trabajo.csv):

```csv
id,elemento,tipo,origen,fase,iteracion,responsable,estimacion,estado
WI-03,HU-04 Registrar una venta,Historia,Product Backlog,Construcción,C1,Developers,8 pts,Terminado
WI-14,Documento de arquitectura (Architecture Notebook),Arquitectura,AM-04 y proceso OpenUP,Transición,T1,Carla,8 h,Por hacer
WI-16,Ejecución de casos de prueba y registro de defectos,Pruebas,EDT 1.5.2,Transición,T1,Elena y Diego,10 h,Por hacer
WI-19,Capacitación de vendedores (15 min c/u),Despliegue,EDT 1.6.2,Transición,T1,Ana,3 h,Por hacer
```

**Evaluación de la iteración** — objetivos de la [evaluación de C2](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/06-openup/evaluacion-iteracion-c2.md):

| Objetivo de la iteración | Criterio de evaluación | Resultado |
|---|---|:---:|
| Terminar las historias pendientes del Product Backlog | 24 puntos con la Definición de Terminado | ✅ 24/24 (Sprint 3: 11; Sprint 4: 13) |
| Alcanzar la capacidad operativa inicial | Rosa registra 10 ventas de prueba sin ayuda | ✅ 10 de 10 (07/06) |

| Qué pasó | Qué haremos en T1 |
|---|---|
| La arquitectura nunca se documentó (deuda reconocida en S12) | WI-14 es lo primero de T1 |

**Auditoría de la configuración** — dos hallazgos de la [auditoría del 07/06/2027](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-13/proyecto/06-openup/auditoria-configuracion.md):

| ID | Hallazgo | Desde | Corrección | Cambia el alcance |
|---|---|---|---|:---:|
| AC-06 | **RF-12** (ventas por cliente, SC-001) no tenía caso de uso: solo se agregó CU-09 para RF-11 | S3 | Se agrega **CU-10 Consultar ventas por cliente**, asociado al Gerente | No |
| AC-09 | El Charter aprobado el 14/04 **nunca se registró como línea base** (el plan GCS anunciaba LB-02) y la auditoría prevista para la semana 5 no se hizo | S5 | Se registra **LB-02** (Charter v1.1 y enunciado de trabajo, 14/04/2027) y **LB-02.1** (Charter v1.3, 07/06/2027) | No |

Conclusión del caso: dieciséis hallazgos, ninguno cambia el alcance; el comité los aprobó y se registraron **LB-01.3** y **LB-02.1**.

## Lista de verificación

- [ ] El plan del proyecto tiene las cuatro fases, cada iteración con fechas, objetivo, hito (en la última de cada fase) y estado.
- [ ] Los hitos del Charter aparecen en el plan del proyecto con el **mismo número y nombre** que en el Charter vigente, y la versión del Charter citada es la última en línea base.
- [ ] Cada rol de OpenUP tiene un integrante y una responsabilidad principal en la iteración actual.
- [ ] El plan de iteración tiene capacidad calculada, total estimado y holgura; si la holgura es negativa, hay una decisión escrita.
- [ ] Las semanas asignadas a cada elemento caen dentro de las fechas de la iteración.
- [ ] Cada criterio de evaluación se puede responder con sí o no.
- [ ] La lista de elementos de trabajo tiene las nueve columnas, incluye el trabajo que no es historia y cada fila tiene un origen trazable.
- [ ] La evaluación copia los objetivos y criterios del plan, registra el resultado con datos, dice si se alcanzó el hito y deja lecciones con acción.
- [ ] La auditoría tiene alcance, referencia, hallazgos verificables con «cambia el alcance» y una conclusión con las líneas base registradas.
- [ ] Los números que un documento cita de otro (horas, hallazgos, versiones) coinciden con el documento original.
