# Project Charter · Sistema de Ventas del Minimarket El Puente

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas del Minimarket El Puente |
| Patrocinadora | Rosa, gerente y propietaria |
| Equipo | Equipo Puente (Ana, Bruno, Carla, Diego, Elena) |
| Fecha | 19/04/2027 (semana 6) |
| Versión | 1.3 — corrige porcentajes, calendario de Sprints y plan de comunicación según la [auditoría de la configuración](../06-openup/auditoria-configuracion.md) (07/06/2027), sin cambio de alcance. La v1.2 agregó el marco Scrum (sección 16) y la v1.1 levantó las [observaciones de la Unidad 1](observaciones-u1.md) |
| Base | [Enunciado del trabajo](../02-requerimientos/enunciado-trabajo.md) · Línea base LB-01.1 |

## 1. Propósito y justificación

El minimarket registra sus ventas a mano y no conoce su stock real. El proyecto existe para que **cada venta quede registrada con sus productos, el stock se actualice al instante
y la gerente decida sus compras con datos**, antes de abrir dos cajas más en 2028. Justificación económica: el cierre de caja de 40 minutos diarios equivale a unas
**20 horas al mes** de trabajo de la supervisora, y las roturas de stock generan ventas perdidas que hoy no se miden.

## 2. Problema

Registrar las ventas a mano y sin control de stock provoca errores de cálculo en caja, cierres que no cuadran, productos agotados sin aviso y compras decididas sin datos
(detalle en el [problema de negocio](../02-requerimientos/problema.md)).

## 3. Objetivos

**Objetivo general:** implementar un sistema web de ventas que registre las ventas con descuento automático de stock, controle el acceso por roles y entregue reportes de ventas, al 28/06/2027.

| ID | Objetivo específico (SMART) | Indicador y meta | Necesidad | Requerimientos |
|---|---|---|---|---|
| OE-1 | Reducir el tiempo de registro de una venta | Venta de 6 productos en **≤ 1 min** (hoy 3 min 40 s) | N-01 | RF-03, RF-04, RNF-03, RNF-04, RNF-06 |
| OE-2 | Mantener el stock actualizado en tiempo real | **0** ventas registradas con stock insuficiente | N-02 | RF-02, RF-05, RF-06, RNF-05 |
| OE-3 | Entregar información para decidir compras y cerrar caja | Cierre de caja con el reporte del día en **≤ 10 min** (hoy 40 min) | N-03 | RF-07, RF-08, RF-11, RF-12 |
| OE-4 | Controlar las operaciones sensibles por rol | **100 %** de anulaciones con usuario y motivo registrados | N-04 | RF-06, RF-09, RF-10, RNF-01, RNF-02, RNF-07 |
| OE-5 | Ordenar el catálogo de productos | **350** productos cargados con categoría, precio y stock | N-05 | RF-01, RF-02 |

## 4. Alcance

| Dentro del alcance | Fuera del alcance |
|---|---|
| Catálogo de categorías y productos | Facturación electrónica ante la SUNAT |
| Venta cabecera–detalle con descuento de stock y cliente opcional | Compras a proveedores y cuentas por pagar |
| Anulación controlada de ventas | Venta en línea |
| Reportes de ventas por fecha, por producto y por cliente | Mantenimiento y evolución después de la entrega |
| Inicio de sesión y permisos por rol (ADMIN, SUPERVISOR, VENDEDOR) | Integración con balanzas o lectores de código de barras |
| Manual de usuario, capacitación e instalación | |

Requerimientos de alto nivel: los **12 RF y 7 RNF** de la línea base LB-01.1 ([matriz](../02-requerimientos/matriz-requerimientos.md)).

## 5. Entregables y EDT

La [EDT](edt.md) descompone el proyecto en 6 entregables principales y 16 paquetes de trabajo: gestión del proyecto, requerimientos, arquitectura y diseño,
sistema construido (4 módulos), pruebas y entrega.

## 6. Hitos

| Hito | Fecha | Criterio | Responsable |
|---|---|---|---|
| H1 · Charter aprobado | 14/04/2027 | Firma de la patrocinadora tras levantar las observaciones de la Unidad 1 | Bruno |
| H2 · Charter sustentado con el marco Scrum | 19/04/2027 | Roles, artefactos y eventos definidos | Bruno |
| H3 · Product Backlog listo | 10/05/2027 | Historias priorizadas y estimadas | Ana |
| H4 · Sprint 1 cerrado | 17/05/2027 | Incremento revisado en la Sprint Review | Ana |
| H5 · Avance Scrum evaluado | 24/05/2027 | Evaluación de la Unidad 2 | Bruno |
| H6 · Arquitectura estabilizada | 14/06/2027 | Documento de arquitectura aprobado | Carla |
| H7 · Pruebas ejecutadas | 21/06/2027 | Todos los casos *Must* aprobados | Elena |
| H8 · Entrega y sustentación | 28/06/2027 | Acta de aceptación e informe final | Bruno |

## 7. Equipo

| Integrante | Responsabilidad en el proyecto | Dedicación |
|---|---|:---:|
| Ana | Enlace con la patrocinadora; requerimientos | 6 h/semana |
| Bruno | Coordinación, cronograma y seguimiento | 6 h/semana |
| Carla | Gestión de la configuración y arquitectura | 6 h/semana |
| Diego | Diseño, diagramas y prototipos | 6 h/semana |
| Elena | Pruebas, documentación y formato APA | 6 h/semana |

> Desde la versión 1.2, cada integrante tiene además una responsabilidad de Scrum (sección 16.1).

## 8. Interesados

| Interesado | Interés | Estrategia |
|---|---|---|
| Rosa, gerente (patrocinadora) | Control del negocio, reportes | Reunión semanal; aprueba cambios y entregables |
| Supervisora de turno | Cierre de caja y anulaciones | Valida los reportes y la anulación |
| Vendedores (4) | Rapidez en caja | Pruebas de usabilidad (RNF-04) y capacitación |
| Docente del curso | Aplicación de SWEBOK, Scrum y OpenUP | Evaluaciones de unidad |

## 9. Estimación y presupuesto referencial

Estimación por **juicio de expertos** del equipo sobre la EDT: 5 integrantes × 6 h/semana × 13 semanas (S4 a S16) = **390 horas-persona**, distribuidas así:

| Entregable de la EDT | Horas | % |
|---|---:|---:|
| 1.1 Gestión del proyecto | 70 | 17.9 % |
| 1.2 Requerimientos | 60 | 15.4 % |
| 1.3 Arquitectura y diseño | 60 | 15.4 % |
| 1.4 Sistema construido (gestión y documentación de la construcción) | 90 | 23.1 % |
| 1.5 Pruebas | 60 | 15.4 % |
| 1.6 Entrega | 50 | 12.8 % |
| **Total** | **390** | **100.0 %** |

| Concepto | Cálculo | Monto (S/) |
|---|---|---:|
| Horas del equipo (costo referencial de practicante) | 390 h × S/ 15 | 5 850.00 |
| Servidor en la nube (4 meses) | 4 × S/ 60 | 240.00 |
| Capacitación (material impreso) | Global | 50.00 |
| **Subtotal** | | **6 140.00** |
| Reserva de contingencia (10 %) | | 614.00 |
| **Total referencial** | | **6 754.00** |

> Montos ficticios con fines académicos. El equipo no cobra por el proyecto; el presupuesto muestra a la patrocinadora el valor del trabajo.

## 10. Riesgos principales

Del [registro de riesgos](riesgos.csv) (probabilidad × impacto, escala 1 a 5; Alto ≥ 12):

| ID | Riesgo | P | I | Puntaje | Respuesta |
|---|---|:---:|:---:|:---:|---|
| R-05 | Conexión a internet inestable en el minimarket | 3 | 5 | **15** | Medir la conexión 3 días antes del 26/04; si falla más de 2 veces al día, servidor en la red local |
| R-01 | Patrocinadora no disponible para validar | 3 | 4 | **12** | Reunión fija los jueves |
| R-02 | Cambios de alcance frecuentes | 4 | 3 | **12** | Control de cambios |
| R-07 | Carga académica de fin de ciclo | 4 | 3 | **12** | Adelantar arquitectura y pruebas |

## 11. Supuestos y restricciones

Los del [enunciado del trabajo](../02-requerimientos/enunciado-trabajo.md#5-supuestos-y-restricciones): una computadora por caja con internet, lista de productos antes de la semana 7,
fin del proyecto el 28/06/2027, 6 h semanales por integrante y sin presupuesto para licencias.

## 12. Después de la entrega

La **operación** diaria del sistema la asume el minimarket con el manual de usuario. El **mantenimiento** y la evolución del sistema
quedan fuera del alcance de este proyecto: si la patrocinadora los necesita, se formularán como un proyecto nuevo.

## 13. Criterios de éxito

1. Los cinco objetivos específicos alcanzan su meta, medida en la semana 16.
2. Todos los requerimientos *Must* de la línea base vigente pasan sus casos de prueba.
3. La patrocinadora firma el acta de aceptación.

## 14. Aprobación

| Nombre | Rol | Firma | Fecha |
|---|---|:---:|---|
| Rosa | Patrocinadora | ✔ | 14/04/2027 |
| Bruno | Coordinador del equipo | ✔ | 14/04/2027 |
| Rosa | Patrocinadora (versión 1.3, correcciones de la auditoría) | ✔ | 07/06/2027 |

## 15. Plan de comunicación

| Qué | A quién | Cómo | Frecuencia | Responsable |
|---|---|---|---|---|
| Avance del proyecto y decisiones pendientes | Patrocinadora | Reunión presencial o virtual de 20 min | Semanal (jueves) | Bruno hasta la semana 8; Ana (Product Owner) desde el Sprint 1 |
| Solicitudes de cambio y su decisión | Comité de control de cambios | Documento SC en el repositorio + reunión | Cuando haya solicitudes | Carla |
| Tareas y bloqueos del equipo | Equipo | Reunión de equipo y tablero del repositorio | Semanal (y diaria desde el Sprint 1) | Bruno |
| Entregables para validar | Patrocinadora y supervisora | Demostración y enlace al documento | En cada hito | Ana |
| Evaluaciones del curso | Docente | Repositorio y exposición | Semanas 5, 6, 11 y 16 | Bruno |

## 16. Marco de trabajo Scrum previsto

El proyecto se gestionará con **Scrum** según *La Guía de Scrum* (Schwaber y Sutherland, 2020). En la Unidad 3 el mismo trabajo se ubicará en el ciclo de vida de **OpenUP**.

### 16.1 Scrum Team

| Responsabilidad (Guía 2020) | Integrante | Qué hará en este proyecto |
|---|---|---|
| **Product Owner** | Ana | Ordena el Product Backlog según el valor para el minimarket; es la única voz que prioriza; se reúne con Rosa cada semana |
| **Scrum Master** | Bruno | Facilita los eventos, protege al equipo de interrupciones y ayuda a eliminar impedimentos |
| **Developers** | Carla, Diego, Elena | Crean el Increment de cada Sprint y se autogestionan para cumplir el Objetivo del Sprint |

Rosa, la patrocinadora, **no es parte del Scrum Team**: es la principal interesada (*stakeholder*) y participa en la Sprint Review.
Las responsabilidades del Charter (sección 7) se mantienen: Carla sigue a cargo de la configuración y Elena de las pruebas, ahora como Developers.

### 16.2 Artefactos y sus compromisos

| Artefacto | Compromiso | Primera versión prevista |
|---|---|---|
| **Product Backlog** | **Objetivo del Producto:** "Que el Minimarket El Puente registre cada venta con su stock actualizado al instante y decida sus compras con datos, antes de abrir nuevas cajas en 2028" | Semana 9, a partir de las historias de usuario de la semana 8 |
| **Sprint Backlog** | **Objetivo del Sprint**, definido en cada Sprint Planning | Semana 9 (Sprint 1) |
| **Increment** | **Definición de Terminado** (preliminar; la versión vigente es la 1.0 del [proceso Scrum](../05-scrum/proceso-scrum.md)): revisado por otro integrante con un pull request aprobado, criterios de aceptación verificados, documentación actualizada y sin defectos críticos abiertos | Semana 10 |

### 16.3 Eventos

Sprints de **una semana** (de lunes a domingo), para que cada sesión de clase coincida con el cierre y el inicio de un Sprint.
La Guía de Scrum fija duraciones máximas para un Sprint de un mes; para Sprints más cortos, los eventos suelen ser más cortos. El equipo acordó estos máximos:

| Evento | Cuándo | Duración máxima | Participan |
|---|---|---|---|
| **Sprint** | De la Sprint Planning del lunes a la Sprint Retrospective del lunes siguiente (en clase) | 1 semana | Scrum Team |
| **Sprint Planning** | Lunes, al inicio del Sprint | 2 h | Scrum Team |
| **Daily Scrum** | Martes a viernes, 21:00 (virtual) | 15 min | Developers (el PO y el SM si hace falta) |
| **Sprint Review** | Lunes, en la sesión de clase, al cierre del Sprint | 1 h | Scrum Team y Rosa |
| **Sprint Retrospective** | Después de la Review | 45 min | Scrum Team |

### 16.4 Calendario previsto de Sprints

| Sprint | Fechas | Semana del curso | Objetivo tentativo |
|---|---|:---:|---|
| Sprint 1 | 10/05 – 17/05/2027 (cierra con la Retrospective del 17/05) | 9–10 | Catálogo y venta básica |
| Sprint 2 | 17/05 – 24/05/2027 (cierra con la Retrospective del 24/05) | 10–11 | Venta completa con stock y seguridad |
| Sprints siguientes | Desde el 24/05/2027 | 12–15 | Se planifican dentro de las iteraciones de OpenUP |

