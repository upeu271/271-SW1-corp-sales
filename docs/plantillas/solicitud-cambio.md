# Plantilla · Solicitud de cambio

> **Cómo usarla.** Copia este archivo a `proyecto/03-configuracion/solicitudes/SC-xxx.md` en el repositorio de tu equipo (un archivo por solicitud, con su ID: `SC-001.md`, `SC-002.md`…) y reemplaza cada texto entre `< >`.
> Se usa desde la **semana 3** y durante todo el semestre, cada vez que alguien pida un cambio que afecte a una **línea base** (alcance, prioridades, criterios de aceptación). Las erratas no necesitan solicitud: se corrigen con un pull request normal.
> Después de cada decisión, actualiza la fila de la solicitud en `proyecto/03-configuracion/registro-cambios.csv`.
> Ejemplo lleno: [SC-001 del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-03/proyecto/03-configuracion/solicitudes/SC-001.md).

| Campo | Valor |
|---|---|
| ID | `<SC-xxx>` (no se reutiliza nunca) |
| Título | `<título corto del cambio>` |
| Fecha de solicitud | `<dd/mm/aaaa>` |
| Solicitante | `<nombre (rol)>` |
| Canal original | `<reunión, mensaje de voz, correo…; quién lo formalizó en esta solicitud>` |
| Línea base afectada | `<LB-xx y artefacto con su versión, por ejemplo: LB-01 Requerimientos (matriz v1.0)>` |
| Prioridad propuesta | `<Must / Should / Could / Won't>` |
| Estado | `<Registrada / En análisis / Aprobada / Aprobada con ajuste / Rechazada / Diferida / Implementada>` (`<fecha>`) |

## 1. Descripción del cambio

`<Qué se pide, idealmente con las palabras del solicitante entre comillas.>`

## 2. Justificación

- `<Qué problema resuelve o qué valor aporta al negocio.>`
- `<Qué pasa si no se hace.>`

## 3. Análisis de impacto (`<responsables>`, `<dd/mm/aaaa>`)

| Dimensión | Impacto |
|---|---|
| **Requerimientos** | `<requerimientos nuevos con su ID propuesto (RF-xx, RNF-xx) o "ninguno">` |
| **Requerimientos existentes** | `<cuáles cambian y cómo; cuáles no cambian aunque lo parezca>` |
| **Diseño** | `<entidades, pantallas o componentes nuevos o modificados>` |
| **Esfuerzo estimado** | `<días-persona por requerimiento, con el supuesto de la estimación>` |
| **Cronograma** | `<días que se agregan a la entrega afectada, por alternativa>` |
| **Riesgos** | `<riesgos nuevos (seguridad, privacidad, dependencia de terceros…)>` |
| **Calidad** | `<efecto sobre los RNF: rendimiento, usabilidad, integridad…>` |

## 4. Alternativas evaluadas

> Mínimo dos alternativas además de "rechazar". Una buena alternativa intermedia (aprobar una parte, cambiar la prioridad, diferir una pieza) suele ser la que gana.

| Alternativa | Ventaja | Desventaja |
|---|---|---|
| A. `<aprobar todo tal cual>` | `<…>` | `<…>` |
| B. `<aprobar con ajuste>` | `<…>` | `<…>` |
| C. `<rechazar o diferir>` | `<…>` | `<…>` |

## 5. Decisión del comité de control de cambios (`<dd/mm/aaaa>`)

Quórum: `<quiénes deben estar presentes según el plan GCS>`.

| Integrante | Rol en el comité | Voto |
|---|---|:---:|
| `<nombre>` | `<patrocinador / enlace con el negocio / coordinador / gestión de la configuración>` | `<A / B / C>` |

**Decisión: `<alternativa>`.** `<Qué se aprueba exactamente, con IDs y prioridades, y qué ajustes o requerimientos nuevos surgieron del análisis.>`
`<Si se rechaza o difiere: motivo y, si se difiere, fecha en que se reevalúa.>`

## 6. Implementación

> Se llena solo si la solicitud se aprueba. Cada casilla se marca cuando su pull request está integrado en `main`.

- [ ] `<Artefacto>` actualizado a la versión `<x.y>` (pull request revisado por `<nombre>`).
- [ ] `<Diagrama o documento afectado>` actualizado.
- [ ] Línea base `<LB-xx.y>` registrada en `lineas-base.md`.
- [ ] Registro de cambios actualizado (estado *Implementada*).

## Ejemplo del caso guía

Extracto de la [SC-001](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-03/proyecto/03-configuracion/solicitudes/SC-001.md) del Equipo Puente:

| Campo | Valor |
|---|---|
| ID | SC-001 |
| Solicitante | Rosa (patrocinadora) |
| Canal original | Mensaje de voz al grupo del equipo, formalizado en esta solicitud por Ana |
| Línea base afectada | LB-01 Requerimientos (matriz v1.0) |
| Estado | ✅ **Aprobada con ajuste** (31/03/2027) |

| Dimensión | Impacto |
|---|---|
| **Cronograma** | +3 días si se aprueban ambos; +2 días solo con RF-11 en la primera entrega |
| **Riesgos** | Se registran datos personales (DNI): exige cuidar la privacidad (ver RNF-07) |

| Integrante | Voto |
|---|---|
| Rosa | B |
| Ana | B |
| Bruno | B |
| Carla | A |

**Decisión: alternativa B.** Se aprueban **RF-11 (Should)** y **RF-12 (Could)**, y se agrega **RNF-07** (privacidad de los datos del cliente), que surgió del análisis de riesgos.

## Lista de verificación

- [ ] El ID es nuevo y coincide con el nombre del archivo y con la fila del registro de cambios.
- [ ] El canal original está anotado, aunque el pedido haya llegado por un mensaje informal.
- [ ] El análisis de impacto cubre todas las dimensiones (aunque alguna diga "sin impacto") e indica días.
- [ ] Hay al menos dos alternativas además de rechazar.
- [ ] Los votos están registrados uno por uno y hubo quórum.
- [ ] Si se aprobó: la matriz subió de versión, las filas nuevas tienen la versión nueva y existe la nueva línea base.
- [ ] Los cambios se integraron por pull request revisado por otro integrante.
