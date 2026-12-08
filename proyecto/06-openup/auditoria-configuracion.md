# Auditoría de la configuración · fin de la Construcción

| Campo | Valor |
|---|---|
| Fecha | 07/06/2027 (semana 13, cierre de la iteración C2) |
| Auditora | Carla (gestión de la configuración), con revisión de Elena |
| Alcance | Línea base LB-01.2 (matriz, casos de uso), diagramas, mapa SWEBOK, Project Charter, historias de usuario y proceso Scrum |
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


## Hallazgos sobre el Charter, las historias y el proceso

| ID | Hallazgo | Desde | Corrección | Cambia el alcance |
|---|---|---|---|:---:|
| AC-09 | El Charter aprobado el 14/04 **nunca se registró como línea base** (el plan GCS anunciaba LB-02) y la auditoría prevista para la semana 5 no se hizo | S5 | Se registra **LB-02** (Charter v1.1 y enunciado de trabajo, 14/04/2027) y **LB-02.1** (Charter v1.3, 07/06/2027) en las [líneas base](../03-configuracion/lineas-base.md) | No |
| AC-10 | La v1.1 movió el hito H1 del 12/04 al 14/04, pero las observaciones decían que no cambiaban fechas comprometidas | S5 | Se reconoce: el H1 se reprogramó dos días para incluir las correcciones; debió anotarse en el registro de cambios | No |
| AC-11 | La tabla de horas del Charter sumaba 99 % por redondeo y decía 100 % | S5 | Porcentajes con un decimal (suman 100.0 %) | No |
| AC-12 | El Charter definía Sprints "de lunes a domingo", pero la Review y la Retrospective se hacen el lunes en clase: quedaban **fuera** del Sprint, y la Guía de Scrum dice que la Retrospective cierra el Sprint | S6 | El Sprint va de la Planning del lunes a la Retrospective del lunes siguiente (Sprint 1: 10/05–17/05). Los burndown conservan su eje diario hasta el domingo | No |
| AC-13 | La v1.2 del Charter no tuvo una firma nueva; y el plan de comunicación ponía a Bruno en la reunión con Rosa, mientras la sección 16 se la asignaba a Ana (PO) | S6 | Rosa firma la v1.3; la reunión semanal es de Ana desde el Sprint 1 | No |
| AC-14 | La sección 16.2 del Charter seguía llamando "preliminar" a la Definición de Terminado después de aprobarse la v1.0 en el proceso Scrum | S7 | Se enlaza la versión vigente | No |
| AC-15 | La comparación Scrum/Kanban/XP citaba la 2.ª edición de XP (Beck y Andres, 2004) con términos de la 1.ª ("cliente en el sitio", "juego de la planificación") | S7 | Términos actualizados (equipo completo, ciclo semanal y trimestral); los puntajes no cambian | No |
| AC-16 | HU-09 no tenía criterio para **cerrar** sesión (RF-09 lo pide); el criterio 1 de HU-11 ("igual de rápido") no era verificable y el 2 mencionaba un comprobante que luego se difirió (SC-003) | S8 | Historias v1.2: criterio 4 en HU-09 y criterios de HU-11 medibles | No |

## Conclusión

Ningún hallazgo cambia el alcance: son dieciséis correcciones de **redacción y trazabilidad** de elementos ya aprobados. El comité de control de cambios las aprobó el 07/06/2027
y registró las líneas base **LB-01.3** (matriz de requerimientos v1.3) y **LB-02.1** (Charter v1.3).

> **Lección:** estos errores existían desde la semana 2 y nadie los vio hasta que se auditó. Por eso el plan de gestión de la configuración exige una auditoría al cierre de cada unidad.
