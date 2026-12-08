# Estructura de desglose del trabajo (EDT)

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas del Minimarket El Puente |
| Fecha | 07/04/2027 (semana 4) |
| Versión | 1.0 |
| Regla | Cada paquete de trabajo es un **entregable** (sustantivo), no una actividad; la suma de los hijos es el 100 % del padre |

```mermaid
flowchart TD
    P["1.0 Sistema de Ventas<br/>Minimarket El Puente"]
    P --> G["1.1 Gestión del proyecto"]
    P --> R["1.2 Requerimientos"]
    P --> D["1.3 Arquitectura y diseño"]
    P --> C["1.4 Sistema construido"]
    P --> T["1.5 Pruebas"]
    P --> E["1.6 Entrega"]
    G --> G1["1.1.1 Project Charter"]
    G --> G2["1.1.2 Plan de gestión de la configuración"]
    G --> G3["1.1.3 Informes de seguimiento"]
    R --> R1["1.2.1 Matriz de requerimientos"]
    R --> R2["1.2.2 Historias de usuario"]
    D --> D1["1.3.1 Documento de arquitectura"]
    D --> D2["1.3.2 Modelos de diseño y datos"]
    C --> C1["1.4.1 Módulo Catálogo"]
    C --> C2["1.4.2 Módulo Ventas"]
    C --> C3["1.4.3 Módulo Reportes"]
    C --> C4["1.4.4 Módulo Seguridad"]
    T --> T1["1.5.1 Plan y casos de prueba"]
    T --> T2["1.5.2 Reporte de ejecución"]
    E --> E1["1.6.1 Sistema instalado"]
    E --> E2["1.6.2 Manual de usuario y capacitación"]
    E --> E3["1.6.3 Informe final y acta de aceptación"]
```

## Diccionario de la EDT

| Código | Paquete de trabajo | Criterio de terminado | Requerimientos | Responsable | Semana |
|---|---|---|---|---|:---:|
| 1.1.1 | Project Charter | Aprobado y firmado por la patrocinadora | — | Bruno | 4–6 |
| 1.1.2 | Plan de gestión de la configuración | Línea base vigente registrada | — | Carla | 3 |
| 1.1.3 | Informes de seguimiento | Uno por Sprint o iteración | — | Bruno | 10–15 |
| 1.2.1 | Matriz de requerimientos | En línea base, sin necesidades sin cubrir | Todos | Ana | 2–3 |
| 1.2.2 | Historias de usuario | Cumplen INVEST y tienen criterios de aceptación | Todos los RF | Ana | 8 |
| 1.3.1 | Documento de arquitectura | Revisado por el equipo; decisiones justificadas | RNF-01 a RNF-07 | Carla | 14 |
| 1.3.2 | Modelos de diseño y datos | Diagramas coherentes con la matriz | RF-01 a RF-12 | Diego | 14 |
| 1.4.1 | Módulo Catálogo | Pruebas aprobadas | RF-01, RF-02, RF-03 | Developers | 9–10 |
| 1.4.2 | Módulo Ventas | Pruebas aprobadas | RF-04, RF-05, RF-06, RF-11 | Developers | 10–13 |
| 1.4.3 | Módulo Reportes | Pruebas aprobadas | RF-07, RF-08, RF-12 | Developers | 13 |
| 1.4.4 | Módulo Seguridad | Pruebas aprobadas | RF-09, RF-10 | Developers | 11–13 |
| 1.5.1 | Plan y casos de prueba | Un caso por criterio de aceptación *Must* | Todos | Elena | 15 |
| 1.5.2 | Reporte de ejecución | Todos los casos ejecutados con evidencia | Todos | Elena | 15 |
| 1.6.1 | Sistema instalado | Funciona en la caja del minimarket | Todos | Carla | 16 |
| 1.6.2 | Manual de usuario y capacitación | Un vendedor nuevo cumple RNF-04 | RNF-04 | Elena | 16 |
| 1.6.3 | Informe final y acta de aceptación | Informe APA 7 y acta firmada | — | Bruno | 16 |

> El código del sistema (1.4) se construyó en el curso de Lenguaje de Programación II; en este curso se gestiona y se documenta su desarrollo.
