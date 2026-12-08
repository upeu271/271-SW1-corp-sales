# Auditoría de la configuración · fin de la Construcción

| Campo | Valor |
|---|---|
| Fecha | 07/06/2027 (semana 13, cierre de la iteración C2) |
| Auditora | Carla (gestión de la configuración), con revisión de Elena |
| Alcance | Línea base LB-01.2 (matriz, casos de uso), diagramas de requerimientos y mapa SWEBOK |
| Referencia | [Plan de gestión de la configuración](../03-configuracion/plan-gcs.md), sección 8 |

## Hallazgos

| ID | Hallazgo | Desde | Corrección | Cambia el alcance |
|---|---|---|---|:---:|
| AC-01 | El caso de uso **CU-08 Gestionar usuarios y roles** no tenía un requerimiento funcional: RF-10 solo decía "restringir las funciones según el rol", aunque HU-10 (aprobada) ya pedía asignar roles | S2 | Se completa la redacción de RF-10: "Gestionar usuarios y asignarles un rol…"; queda trazado a CU-08 y HU-10 | No |
| AC-02 | RF-06 permite anular a SUPERVISOR **o ADMIN**, pero en el diagrama solo la Supervisora se conectaba a CU-04 | S2 | Se conecta también al Gerente con CU-04 | No |
| AC-03 | Todos los roles inician sesión (RF-09), pero CU-01 solo se conectaba al Vendedor | S2 | Se conectan la Supervisora y el Gerente a CU-01 | No |
| AC-04 | La fuente de **RNF-06** citaba la pregunta P7 de la entrevista, que trata del número de cajas, no de dispositivos | S2 | Fuente corregida: "Observación en caja (la supervisora usa una tableta)" | No |
| AC-06 | **RF-12** (ventas por cliente, SC-001) no tenía caso de uso: solo se agregó CU-09 para RF-11 | S3 | Se agrega **CU-10 Consultar ventas por cliente**, asociado al Gerente | No |
| AC-07 | **RNF-07** hablaba de "reportes públicos", pero el sistema es de uso interno | S3 | Redacción precisada: los datos del cliente "no se imprimen ni se exportan fuera del sistema" | No |
| AC-08 | La LB-01 se aprobó el 25/03, pero la matriz v1.0 seguía con estado *Propuesto*; el paso a *Aprobado* llegó sin explicación junto con la SC-001 | S2–S3 | Se documenta aquí: desde ahora el estado de cada fila cambia en el mismo commit que registra su línea base | No |
| AC-05 | El mapa SWEBOK decía "RF y RNF trazados a los objetivos"; desde la semana 2 se trazan a las **necesidades** (y desde el Charter, a los objetivos) | S1 | Redacción corregida en el mapa | No |

## Conclusión

Ningún hallazgo cambia el alcance: son ocho correcciones de **redacción y trazabilidad** de elementos ya aprobados. El comité de control de cambios las aprobó el 07/06/2027
y registró la línea base **LB-01.3** (matriz de requerimientos v1.3).

> **Lección:** estos errores existían desde la semana 2 y nadie los vio hasta que se auditó. Por eso el plan de gestión de la configuración exige una auditoría al cierre de cada unidad.
