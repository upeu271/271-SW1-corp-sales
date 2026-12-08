# Plan de gestión de la configuración del software

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas del Minimarket El Puente |
| Responsable | Carla (responsable de la gestión de la configuración) |
| Fecha | 29/03/2027 (semana 3) |
| Versión | 1.0 |
| Referencia | SWEBOK v4.0, área 8: *Software Configuration Management* |

## 1. Propósito

Asegurar que el equipo y la patrocinadora sepan **en todo momento** qué versión de cada artefacto es la vigente, qué cambió, quién lo aprobó y por qué.

## 2. Elementos de configuración (EC)

Un elemento de configuración es todo artefacto cuyo cambio debe controlarse.

| ID | Elemento de configuración | Ubicación | Responsable | Entra en línea base |
|---|---|---|---|---|
| EC-01 | Acta de constitución del equipo | `proyecto/00-equipo/acta-equipo.md` | Bruno | — (documento interno) |
| EC-02 | Mapa SWEBOK | `proyecto/01-swebok/mapa-swebok.md` | Elena | — (documento interno) |
| EC-03 | Problema de negocio | `proyecto/02-requerimientos/problema.md` | Ana | LB-01 |
| EC-04 | Matriz de requerimientos | `proyecto/02-requerimientos/matriz-requerimientos.csv` (y su vista `.md`) | Ana | LB-01 |
| EC-05 | Diagramas de requerimientos | `proyecto/diagramas/contexto.mmd`, `casos-uso.mmd` | Diego | LB-01 |
| EC-06 | Enunciado de trabajo | `proyecto/02-requerimientos/enunciado-trabajo.md` | Ana | LB-02 (con el Charter) |
| EC-07 | Solicitudes de cambio | `proyecto/03-configuracion/solicitudes/` | Carla | — (registro) |
| EC-08 | Código fuente del sistema | Repositorio de LP2 (`sales-backend`, `sales-frontend`) | Developers | Por versión liberada |

## 3. Identificación y versiones

- **Nombres de archivo:** minúsculas, palabras separadas por guiones, sin tildes ni espacios (`matriz-requerimientos.md`).
- **Versión del documento:** `mayor.menor` en la tabla inicial de cada artefacto. Cambia la **menor** con un cambio aprobado (1.0 → 1.1) y la **mayor** con una nueva línea base de todo el documento.
- **Identificadores únicos que no se reutilizan:** `N-xx` (necesidades), `RF-xx`, `RNF-xx`, `SC-xxx` (solicitudes de cambio), `LB-xx` (líneas base). Un requerimiento eliminado conserva su ID con estado *Retirado*.

## 4. Estrategia de ramas y commits (construcción)

```mermaid
gitGraph
    commit id: "LB-01"
    branch docs/sc-001-clientes
    commit id: "Analiza SC-001"
    commit id: "Agrega RF-11 y RF-12"
    checkout main
    merge docs/sc-001-clientes id: "PR #1 aprobado"
    commit id: "LB-01.1"
```

| Regla | Detalle |
|---|---|
| Rama principal | `main` siempre contiene la versión vigente; no se hacen commits directos |
| Ramas de trabajo | `docs/<tema>` para documentos, `feat/<tema>` y `fix/<tema>` para código |
| Integración | Solo por **pull request** con al menos una aprobación de otro integrante |
| Mensajes de commit | En español, en imperativo y explicando el porqué (ejemplo: "Agrega RF-11 por la SC-001 aprobada") |

## 5. Línea base

Una **línea base** es un conjunto de elementos de configuración revisados y aprobados formalmente, que solo cambia mediante el control de cambios.

| Línea base | Contenido | Aprobada por | Fecha | Ubicación |
|---|---|---|---|---|
| LB-01 Requerimientos | EC-03, EC-04 (v1.0), EC-05 | Rosa (patrocinadora) y Ana | 25/03/2027 | Rama `semana-02` del caso guía |
| LB-01.1 Requerimientos | LB-01 + SC-001 aprobada (matriz v1.1) | Comité de control de cambios | 31/03/2027 | Rama `semana-03` del caso guía |

Detalle en [`lineas-base.md`](lineas-base.md).

## 6. Control de cambios

### 6.1 Comité de control de cambios (CCC)

| Integrante | Rol en el comité |
|---|---|
| Rosa | Patrocinadora: decide sobre alcance, costo y plazo |
| Ana | Enlace con el negocio: presenta el valor del cambio |
| Bruno | Coordinador: presenta el impacto en el cronograma |
| Carla | Gestión de la configuración: verifica el registro y actualiza la línea base |

Quórum: Rosa y dos integrantes del equipo. Reunión: jueves después de la reunión semanal, solo si hay solicitudes pendientes.

### 6.2 Flujo

```mermaid
flowchart LR
    A["1. Solicitud<br/>registrada (SC-xxx)"] --> B["2. Análisis<br/>de impacto"]
    B --> C{"3. Comité de<br/>control de cambios"}
    C -->|Aprobada| D["4. Actualizar artefactos<br/>(pull request)"]
    C -->|Rechazada| F["Se archiva con el motivo"]
    C -->|Diferida| G["Se reevalúa en<br/>una fecha acordada"]
    D --> E["5. Nueva versión<br/>de la línea base"]
```

**Regla del equipo:** ningún cambio de alcance se implementa sin una solicitud aprobada, aunque llegue por mensaje de la patrocinadora.

## 7. Registro del estado

El [registro de cambios](registro-cambios.csv) lista cada solicitud con su estado (Registrada, En análisis, Aprobada, Rechazada, Diferida, Implementada).

## 8. Auditoría de la configuración

Al cierre de cada unidad (semanas 5, 11 y 16), Carla verifica que:

- [ ] Cada artefacto de la línea base tiene la versión indicada en `lineas-base.md`.
- [ ] Cada cambio de versión de la matriz tiene una solicitud de cambio aprobada.
- [ ] Ningún requerimiento implementado está fuera de la línea base vigente.
