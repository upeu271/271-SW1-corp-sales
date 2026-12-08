# Documento de arquitectura (*Architecture Notebook*)

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas del Minimarket El Puente |
| Responsable | Carla (rol OpenUP: Architect), con revisión de Diego y Elena |
| Fecha | 14/06/2027 (semana 14, iteración T1) · Elemento de trabajo WI-14 |
| Versión | 1.0 |
| Base | [Matriz de requerimientos v1.3](../02-requerimientos/matriz-requerimientos.md) · [Historias v1.2](../05-scrum/historias-usuario.md) · Sistema construido en el curso de LP2 |

> **Por qué recién ahora.** La arquitectura del sistema se heredó del curso de LP2 y se **validó** en la Elaboración con las historias de mayor riesgo (venta y stock),
> pero nunca se documentó. Este documento salda esa deuda (acción AM-04 de la retrospectiva del Sprint 2) y registra las decisiones con su porqué.

## 1. Objetivos y restricciones de la arquitectura

| Tipo | Descripción | Origen |
|---|---|---|
| Objetivo | Registrar una venta en 2 minutos o menos y confirmarla en menos de 2 segundos | RNF-03, RNF-04 |
| Objetivo | Que la venta y el descuento de stock ocurran juntos o no ocurran | RNF-05 |
| Objetivo | Proteger contraseñas y datos personales; controlar funciones por rol | RNF-01, RNF-02, RNF-07, RF-10 |
| Objetivo | Usarse desde las PC de caja y la tableta de la supervisora | RNF-06 |
| Restricción | Presupuesto bajo: un solo equipo servidor en el local | Charter §11 |
| Restricción | La conexión a internet es inestable (riesgo R-05) | Medición del 21–23/04/2027 |
| Restricción | Tecnologías conocidas por el equipo (las del curso de LP2) | Charter §11 |

## 2. Decisiones de arquitectura

Cada decisión indica el contexto, la decisión, las alternativas y sus consecuencias (formato breve de registro de decisiones).

| ID | Decisión | Alternativas evaluadas | Por qué | Consecuencias |
|---|---|---|---|---|
| DA-01 | Aplicación web con **frontend** (Angular) y **API REST** (Spring Boot) separados | Aplicación de escritorio; aplicación web monolítica | Una sola instalación sirve a las cajas y a la tableta (RNF-06); el equipo ya domina este estilo | Dos componentes que desplegar y versionar |
| DA-02 | Backend organizado **por módulos de negocio** (seguridad, catálogo, ventas, clientes, reportes), cada uno con sus capas | Organización solo por capas técnicas | Cada historia cambia un módulo; facilita la revisión de código | Las dependencias entre módulos deben ser explícitas (ventas usa catálogo y clientes) |
| DA-03 | Registro de la venta en **una sola transacción** con el descuento de stock | Descontar stock en un proceso posterior | Cumple RNF-05 y el criterio 3 de HU-05 | Bloqueos breves en productos muy vendidos; aceptables con las 3 cajas del local y verificados con 5 usuarios simultáneos en CP-04 (RNF-03) |
| DA-04 | **Autenticación con token** y control de acceso por rol en la API, no solo en la interfaz | Ocultar botones en la interfaz | Un usuario no puede saltarse la interfaz para anular (RF-06, RF-10) | Cada endpoint declara qué roles lo usan |
| DA-05 | **Servidor local** en el minimarket (mini PC) con contenedores; respaldo diario a disco externo | Servidor en la nube | El riesgo R-05: sin internet no se puede vender si el servidor está en la nube | El equipo de la tienda debe cuidar el respaldo (manual técnico) |
| DA-06 | **Caché** solo para reportes | Caché también para catálogo | Los reportes leen muchas ventas; el catálogo cambia con cada venta (stock) | La caché se invalida al registrar o anular una venta |

## 3. Vistas de la arquitectura

Las vistas siguen la idea de describir la arquitectura para interesados concretos (ISO/IEC/IEEE 42010) y el enfoque por niveles del modelo C4.

| Vista | Diagrama | Para quién | Pregunta que responde |
|---|---|---|---|
| Contexto | [`contexto.mmd`](../diagramas/contexto.mmd) | Rosa, docente | ¿Con quién interactúa el sistema? |
| Casos de uso y actividades | [`casos-uso.mmd`](../diagramas/casos-uso.mmd) · [`actividades-venta.mmd`](../diagramas/actividades-venta.mmd) | Analyst, Tester | ¿Qué hace cada actor y cómo es el flujo en caja? |
| Lógica (dominio y clases) | [`dominio.mmd`](../diagramas/dominio.mmd) · [`clases.mmd`](../diagramas/clases.mmd) | Developers | ¿Qué conceptos y responsabilidades hay? |
| Comportamiento | [`secuencia-venta.mmd`](../diagramas/secuencia-venta.mmd) · [`estados-venta.mmd`](../diagramas/estados-venta.mmd) | Developers, Tester | ¿Cómo se registra una venta y qué estados tiene? |
| Componentes | [`componentes.mmd`](../diagramas/componentes.mmd) | Developers | ¿Cómo se divide el software? |
| Despliegue | [`despliegue.mmd`](../diagramas/despliegue.mmd) | Carla (instalación), Rosa | ¿Dónde se ejecuta cada parte? |
| Datos | [`er.mmd`](../diagramas/er.mmd) · [Diccionario de datos](diccionario-datos.md) | Developers | ¿Cómo se guardan los datos? |
| Navegación | [`navegacion.mmd`](../diagramas/navegacion.mmd) | Vendedores, Tester | ¿Cómo se pasa de una pantalla a otra? |

### 3.1 Escenario clave: registrar una venta

El diagrama de secuencia muestra la decisión DA-03: si algún producto no tiene stock suficiente, **toda** la venta se revierte y el vendedor ve qué producto falló.

```mermaid
sequenceDiagram
    actor V as Vendedor
    participant API as API de ventas
    participant BD as Base de datos
    V->>API: Confirmar venta
    API->>BD: Inicia la transacción
    alt todas las líneas tienen stock
        API->>BD: Descuenta stock y guarda la venta
        API->>BD: Confirma
        API-->>V: Venta registrada
    else alguna línea sin stock
        API->>BD: Revierte
        API-->>V: "Stock insuficiente" y el producto
    end
```

## 4. Atributos de calidad y cómo se cumplen

| Requerimiento | Táctica | Cómo se verifica |
|---|---|---|
| RNF-01 Contraseñas | Hash con sal (BCrypt, decisión del Sprint 2) | Caso de prueba CP-09 (semana 15) |
| RNF-02 Sesión de 30 min | Expiración del token | CP-10 |
| RNF-03 Tiempo de respuesta | Transacción corta; índices en `producto(nombre)` y `venta(fecha)` | CP-04 con cronómetro |
| RNF-04 Usabilidad | Pantalla de venta con búsqueda y total grande (Review del Sprint 1) | Prueba con un vendedor |
| RNF-05 Atomicidad | DA-03 | CP-06 (fallo simulado) |
| RNF-06 Dispositivos | Diseño adaptable; probado en la tableta | CP-12 |
| RNF-07 Datos personales | DA-04 y sin exportación de datos de clientes | CP-13 |

## 5. Riesgos técnicos

| Riesgo | Mitigación |
|---|---|
| Falla del mini PC servidor | Respaldo diario y procedimiento de restauración en el manual técnico |
| Crecimiento de la tabla de ventas | Índice por fecha; revisar en un año (fuera del alcance del proyecto) |

## 6. Registro de decisiones técnicas (acción AM-04)

| Fecha | Decisión | Quién | Dónde quedó |
|---|---|---|---|
| 19/05/2027 | BCrypt para contraseñas | Carla, revisado por Elena | Sprint 2, T20 y T24 |
| 14/06/2027 | DA-01 a DA-06 documentadas | Carla | Este documento |
