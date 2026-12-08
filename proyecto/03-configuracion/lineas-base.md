# Líneas base del proyecto

| Línea base | Elementos (versión) | Motivo | Aprobación | Fecha | Dónde verla |
|---|---|---|---|---|---|
| **LB-01** Requerimientos | Problema de negocio 1.0 · Matriz de requerimientos 1.0 (10 RF, 6 RNF) · Diagramas de contexto y casos de uso | Validación de la matriz con la patrocinadora | Rosa y Ana | 25/03/2027 | Rama `semana-02` |
| **LB-01.1** Requerimientos | Matriz de requerimientos 1.1 (12 RF, 7 RNF) · Casos de uso con CU-09 | SC-001 aprobada | Comité de control de cambios | 31/03/2027 | Rama `semana-03` |
| **LB-01.2** Requerimientos | Matriz de requerimientos 1.2 (13 RF, 7 RNF) · Historias de usuario 1.1 (13 HU) | SC-002 aprobada | Comité de control de cambios | 06/05/2027 | Rama `semana-09` |
| **LB-01.3** Requerimientos | Matriz de requerimientos 1.3 (13 RF, 7 RNF; redacción de RF-10 y RNF-07 y fuente de RNF-06 corregidas) · Casos de uso con actores corregidos y CU-10 | [Auditoría de la configuración](../06-openup/auditoria-configuracion.md) (sin cambio de alcance) | Comité de control de cambios | 07/06/2027 | Rama `semana-13` |
| **LB-01.4** Requerimientos | Matriz de requerimientos 1.4: columna de casos de prueba y criterio de RF-11 sin el comprobante diferido por la SC-003 | Diseño de casos de prueba (sin cambio de alcance) | Comité de control de cambios | 18/06/2027 | Rama `semana-15` |
| **LB-02** Gestión del proyecto | Project Charter v1.1 · enunciado de trabajo | Firma de la patrocinadora (registrada tarde: [AC-09](../06-openup/auditoria-configuracion.md)) | Rosa | 14/04/2027 | Rama `semana-05` |
| **LB-02.1** Gestión del proyecto | Project Charter v1.3 | Auditoría de la configuración (sin cambio de alcance) | Rosa | 07/06/2027 | Rama `semana-13` |

Para ver exactamente qué cambió entre dos líneas base:

```bash
git diff semana-02 semana-03 -- proyecto/02-requerimientos/matriz-requerimientos.csv
```
