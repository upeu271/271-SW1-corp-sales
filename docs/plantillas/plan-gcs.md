# Plantilla · Plan de gestión de la configuración del software

> **Cómo usarla.** Copia este archivo a `proyecto/03-configuracion/plan-gcs.md` en el repositorio de tu equipo y reemplaza cada texto entre `< >`. Crea junto a él `lineas-base.md`, `registro-cambios.csv` y la carpeta `solicitudes/`.
> Se llena en la **semana 3** y se revisa en cada auditoría (semanas 5, 11 y 16). Lo escribe la persona responsable de la gestión de la configuración, pero todo el equipo debe conocerlo.
> Ejemplo lleno: [plan GCS del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-03/proyecto/03-configuracion/plan-gcs.md).

| Campo | Valor |
|---|---|
| Proyecto | `<nombre del sistema y organización>` |
| Responsable | `<nombre> (responsable de la gestión de la configuración)` |
| Fecha | `<dd/mm/aaaa>` (semana 3) |
| Versión | 1.0 |
| Referencia | SWEBOK v4.0, área 8: *Software Configuration Management* |

## 1. Propósito

`<Una o dos oraciones: qué garantiza este plan al equipo y al patrocinador (por ejemplo, saber en todo momento qué versión de cada artefacto es la vigente, qué cambió, quién lo aprobó y por qué).>`

## 2. Elementos de configuración (EC)

Un elemento de configuración es todo artefacto cuyo cambio debe controlarse.

| ID | Elemento de configuración | Ubicación | Responsable | Entra en línea base |
|---|---|---|---|---|
| EC-01 | `<Acta de constitución del equipo>` | `<proyecto/00-equipo/acta-equipo.md>` | `<nombre>` | `<— (documento interno) / LB-xx>` |
| EC-02 | `<…>` | `<…>` | `<…>` | `<…>` |

> Entran en una línea base los compromisos con el cliente (problema, matriz, diagramas de requerimientos, enunciado del trabajo). Los documentos internos se controlan, pero no se congelan.

## 3. Identificación y versiones

- **Nombres de archivo:** `<regla; por ejemplo: minúsculas, palabras separadas por guiones, sin tildes ni espacios>`.
- **Versión del documento:** `<regla; por ejemplo: mayor.menor en la tabla inicial; sube la menor con un cambio aprobado y la mayor con una nueva línea base de todo el documento>`.
- **Identificadores únicos que no se reutilizan:** `<N-xx, RF-xx, RNF-xx, SC-xxx, LB-xx…; qué pasa con un requerimiento eliminado>`.

## 4. Estrategia de ramas y commits (construcción)

```mermaid
gitGraph
    commit id: "LB-01"
    branch docs/tema
    commit id: "Primer cambio"
    commit id: "Segundo cambio"
    checkout main
    merge docs/tema id: "PR aprobado"
```

| Regla | Detalle |
|---|---|
| Rama principal | `<qué contiene main y si se permiten commits directos>` |
| Ramas de trabajo | `<prefijos: docs/…, feat/…, fix/…>` |
| Integración | `<pull request con cuántas aprobaciones y de quién>` |
| Mensajes de commit | `<idioma, modo verbal y qué deben explicar; un ejemplo real>` |
| Protección en GitHub | `<qué reglas de protección de main activaron>` |

## 5. Líneas base

Una **línea base** es un conjunto de elementos de configuración revisados y aprobados formalmente, que solo cambia mediante el control de cambios.

| Línea base | Contenido | Aprobada por | Fecha | Ubicación |
|---|---|---|---|---|
| LB-01 `<nombre>` | `<EC-xx (versión), …>` | `<patrocinador y responsable>` | `<dd/mm/aaaa>` | `<rama, etiqueta o commit>` |

Detalle en `lineas-base.md`.

## 6. Control de cambios

### 6.1 Comité de control de cambios (CCC)

| Integrante | Rol en el comité |
|---|---|
| `<patrocinador>` | `<decide sobre alcance, costo y plazo>` |
| `<nombre>` | `<enlace con el negocio / coordinador / gestión de la configuración>` |

Quórum: `<quiénes deben estar para decidir>`. Reunión: `<cuándo se reúne>`.

### 6.2 Flujo

```mermaid
flowchart LR
    A["1. Solicitud<br/>registrada (SC-xxx)"] --> B["2. Análisis<br/>de impacto"]
    B --> C{"3. Comité de<br/>control de cambios"}
    C -->|"Aprobada"| D["4. Actualizar artefactos<br/>(pull request)"]
    C -->|"Rechazada"| F["Se archiva con el motivo"]
    C -->|"Diferida"| G["Se reevalúa en<br/>una fecha acordada"]
    D --> E["5. Nueva versión<br/>de la línea base"]
```

**Regla del equipo:** `<por ejemplo: ningún cambio de alcance se implementa sin una solicitud aprobada, aunque llegue por mensaje del patrocinador>`.

**Qué no necesita solicitud:** `<por ejemplo: erratas y formato que no cambian el significado; se corrigen con un pull request normal>`.

## 7. Registro del estado

El registro de cambios (`registro-cambios.csv`) lista cada solicitud con su estado (`<Registrada, En análisis, Aprobada, Rechazada, Diferida, Implementada>`). Encabezado del CSV:

```csv
id,fecha,solicitante,titulo,linea_base,impacto_dias,decision,fecha_decision,estado,artefactos_afectados
```

## 8. Auditoría de la configuración

Al cierre de cada unidad (semanas 5, 11 y 16), `<responsable>` verifica que:

- [ ] Cada artefacto de la línea base tiene la versión indicada en `lineas-base.md`.
- [ ] Cada cambio de versión de la matriz tiene una solicitud de cambio aprobada.
- [ ] Ningún requerimiento implementado está fuera de la línea base vigente.
- [ ] `<otra verificación propia de tu proyecto>`

## Ejemplo del caso guía

Extracto del [plan GCS del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-03/proyecto/03-configuracion/plan-gcs.md):

| ID | Elemento de configuración | Ubicación | Responsable | Entra en línea base |
|---|---|---|---|---|
| EC-03 | Problema de negocio | `proyecto/02-requerimientos/problema.md` | Ana | LB-01 |
| EC-04 | Matriz de requerimientos | `proyecto/02-requerimientos/matriz-requerimientos.csv` (y su vista `.md`) | Ana | LB-01 |
| EC-07 | Solicitudes de cambio | `proyecto/03-configuracion/solicitudes/` | Carla | — (registro) |

| Línea base | Contenido | Aprobada por | Fecha |
|---|---|---|---|
| LB-01 Requerimientos | EC-03, EC-04 (v1.0), EC-05 | Rosa (patrocinadora) y Ana | 25/03/2027 |
| LB-01.1 Requerimientos | LB-01 + SC-001 aprobada (matriz v1.1) | Comité de control de cambios | 31/03/2027 |

Quórum del comité: Rosa y dos integrantes del equipo.

## Lista de verificación

- [ ] Todos los artefactos de `proyecto/` aparecen como elementos de configuración con responsable.
- [ ] Está claro qué elementos entran en cada línea base.
- [ ] Las reglas de nombres, versiones e IDs son concretas (se pueden verificar en el repositorio).
- [ ] `main` está protegida y solo recibe cambios por pull request aprobado.
- [ ] El comité tiene integrantes, roles y quórum, y el patrocinador forma parte de él.
- [ ] Existen `lineas-base.md` y `registro-cambios.csv` con al menos la LB-01.
- [ ] La auditoría tiene fechas y responsable.
