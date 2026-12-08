# Plantilla · Documento de arquitectura (*Architecture Notebook*)

> **Cómo usarla.** Copia este archivo a `proyecto/07-arquitectura/documento-arquitectura.md` en el repositorio de tu equipo y reemplaza cada texto entre `< >`.
> Se llena en la **semana 14** (lo firma quien cumple el rol de **Architect** de OpenUP, con revisión de al menos otro integrante) y se actualiza cada vez que se toma una decisión técnica.
> Los diagramas van como código Mermaid en `proyecto/diagramas/*.mmd` (ver la [guía de diagramas](guia-diagramas.md)) y el diccionario de datos en `proyecto/07-arquitectura/diccionario-datos.md`.
> Ejemplo lleno: [documento de arquitectura del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/07-arquitectura/documento-arquitectura.md) y su [diccionario de datos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/07-arquitectura/diccionario-datos.md).

| Campo | Valor |
|---|---|
| Proyecto | `<nombre del sistema y organización>` |
| Responsable | `<nombre>` (rol OpenUP: Architect), con revisión de `<nombres>` |
| Fecha | `<dd/mm/aaaa>` (semana `<N>`, iteración `<id>`) · Elemento de trabajo `<WI-xx>` |
| Versión | `<1.0>` |
| Base | `<matriz de requerimientos vX.Y>` · `<historias de usuario vX.Y>` · `<otros insumos>` |

> `<Opcional: por qué se escribe ahora. Si la arquitectura ya existía (heredada o construida antes), dilo con honestidad y enlaza la acción o lección que originó este documento.>`

## 1. Objetivos y restricciones de la arquitectura

> Un **objetivo** sale de un requerimiento y el equipo busca cumplirlo. Una **restricción** viene de afuera (presupuesto, plazo, infraestructura, tecnologías permitidas) y se acepta. Cada fila necesita un **origen** que se pueda abrir.

| Tipo | Descripción | Origen |
|---|---|---|
| Objetivo | `<qué debe lograr la arquitectura, con un número si lo hay>` | `<RNF-xx, RF-xx>` |
| Restricción | `<qué no se puede cambiar>` | `<Charter §x, riesgo R-xx, medición del dd/mm>` |

## 2. Decisiones de arquitectura

> Mínimo **cinco**. Cada decisión: al menos una alternativa evaluada, un porqué con IDs (requerimiento, restricción o riesgo) y una consecuencia **negativa** o costo. Una decisión sin alternativas es una opinión.

| ID | Decisión | Alternativas evaluadas | Por qué | Consecuencias |
|---|---|---|---|---|
| DA-01 | `<estilo de la aplicación: web, escritorio, móvil…>` | `<alternativa 1>`; `<alternativa 2>` | `<requerimiento o restricción que la justifica>` | `<lo que cuesta>` |
| DA-02 | `<organización del código: por módulos, por capas…>` | `<…>` | `<…>` | `<…>` |
| DA-03 | `<integridad de los datos: transacciones, validaciones…>` | `<…>` | `<…>` | `<…>` |
| DA-04 | `<seguridad: autenticación, dónde se controla el acceso>` | `<…>` | `<…>` | `<…>` |
| DA-05 | `<despliegue: dónde se ejecuta y cómo se respalda>` | `<…>` | `<…>` | `<…>` |

## 3. Vistas de la arquitectura

> Cada vista responde a **interesados concretos** y a **una pregunta** (idea de ISO/IEC/IEEE 42010). Ordénalas de lo general a lo particular, como los niveles del modelo C4: contexto → contenedores → componentes → código.

| Vista | Diagrama | Para quién | Pregunta que responde |
|---|---|---|---|
| Contexto | `contexto.mmd` | `<patrocinador, docente>` | ¿Con quién interactúa el sistema? |
| Casos de uso y actividades | `<casos-uso.mmd · actividades-xxx.mmd>` | `<Analyst, Tester>` | ¿Qué hace cada actor y cómo es el flujo? |
| Lógica (dominio y clases) | `<dominio.mmd · clases.mmd>` | `<Developers>` | ¿Qué conceptos y responsabilidades hay? |
| Comportamiento | `<secuencia-xxx.mmd · estados-xxx.mmd>` | `<Developers, Tester>` | ¿Cómo ocurre el escenario clave y qué estados tiene? |
| Componentes | `<componentes.mmd>` | `<Developers>` | ¿Cómo se divide el software? |
| Despliegue | `<despliegue.mmd>` | `<quien instala, patrocinador>` | ¿Dónde se ejecuta cada parte? |
| Datos | `<er.mmd>` · `diccionario-datos.md` | `<Developers>` | ¿Cómo se guardan los datos? |
| Navegación | `<navegacion.mmd>` | `<usuarios, Tester>` | ¿Cómo se pasa de una pantalla a otra? |

### 3.1 Escenario clave: `<nombre del escenario más riesgoso>`

`<Una o dos oraciones: qué decisión explica este escenario y qué pasa si algo falla.>` Reemplaza los textos del diagrama por los de tu escenario.

```mermaid
sequenceDiagram
    actor U as Actor principal
    participant API as Componente que atiende
    participant BD as Base de datos
    U->>API: Acción del escenario
    API->>BD: Operación sobre los datos
    alt caso normal
        API-->>U: Resultado esperado
    else caso de error
        API-->>U: Mensaje de error y qué hacer
    end
```

## 4. Atributos de calidad y cómo se cumplen

> Un renglón por cada RNF de la matriz. La verificación anuncia el caso de prueba que se escribirá en la semana 15.

| Requerimiento | Táctica | Cómo se verifica |
|---|---|---|
| `<RNF-xx nombre corto>` | `<decisión DA-xx o técnica concreta>` | `<CP-xx: cómo se medirá>` |

## 5. Riesgos técnicos

| Riesgo | Mitigación |
|---|---|
| `<qué puede fallar por la arquitectura elegida>` | `<qué se hace para reducirlo>` |

## 6. Registro de decisiones técnicas

> Toda decisión técnica se anota **el mismo día** en que se toma, aunque sea pequeña.

| Fecha | Decisión | Quién | Dónde quedó |
|---|---|---|---|
| `<dd/mm/aaaa>` | `<decisión>` | `<quién decidió, quién revisó>` | `<Sprint, tarea, commit o archivo>` |

## Ejemplo del caso guía

Extracto del [documento de arquitectura del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/07-arquitectura/documento-arquitectura.md) (rama `semana-14`, versión 1.0, responsable Carla como Architect, con revisión de Diego y Elena):

**Objetivos y restricciones (selección):**

| Tipo | Descripción | Origen |
|---|---|---|
| Objetivo | Que la venta y el descuento de stock ocurran juntos o no ocurran | RNF-05 |
| Objetivo | Proteger contraseñas y datos personales; controlar funciones por rol | RNF-01, RNF-02, RNF-07, RF-10 |
| Restricción | La conexión a internet es inestable (riesgo R-05) | Medición del 21–23/04/2027 |

**Decisiones (selección):**

| ID | Decisión | Alternativas evaluadas | Por qué | Consecuencias |
|---|---|---|---|---|
| DA-01 | Aplicación web con **frontend** (Angular) y **API REST** (Spring Boot) separados | Aplicación de escritorio; aplicación web monolítica | Una sola instalación sirve a las cajas y a la tableta (RNF-06); el equipo ya domina este estilo | Dos componentes que desplegar y versionar |
| DA-03 | Registro de la venta en **una sola transacción** con el descuento de stock | Descontar stock en un proceso posterior | Cumple RNF-05 y el criterio 3 de HU-05 | Bloqueos breves en productos muy vendidos; aceptable con 2 cajas |
| DA-04 | **Autenticación con token** y control de acceso por rol en la API, no solo en la interfaz | Ocultar botones en la interfaz | Un usuario no puede saltarse la interfaz para anular (RF-06, RF-10) | Cada endpoint declara qué roles lo usan |
| DA-05 | **Servidor local** en el minimarket (mini PC) con contenedores; respaldo diario a disco externo | Servidor en la nube | El riesgo R-05: sin internet no se puede vender si el servidor está en la nube | El equipo de la tienda debe cuidar el respaldo (manual técnico) |

**Atributos de calidad (selección):**

| Requerimiento | Táctica | Cómo se verifica |
|---|---|---|
| RNF-03 Tiempo de respuesta | Transacción corta; índices en `producto(nombre)` y `venta(fecha)` | CP-04 con cronómetro |
| RNF-05 Atomicidad | DA-03 | CP-06 (fallo simulado) |

**Registro de decisiones técnicas:**

| Fecha | Decisión | Quién | Dónde quedó |
|---|---|---|---|
| 19/05/2027 | BCrypt para contraseñas | Carla, revisado por Elena | Sprint 2, T20 y T24 |
| 14/06/2027 | DA-01 a DA-06 documentadas | Carla | Este documento |

> **Mira con ojo crítico el ejemplo.** La DA-03 habla de «2 cajas», pero el problema de negocio menciona hasta 3 cajas y RNF-03 se mide con 5 simultáneas; y la DA-05 elige un servidor local mientras el registro de riesgos dice que, tras la medición de R-05, no se activó ese plan. Un documento de arquitectura también se audita: revisa que tus números y tus riesgos digan lo mismo en todos los artefactos.

## Lista de verificación

- [ ] El documento tiene un responsable con el rol de Architect y al menos un revisor.
- [ ] Cada objetivo y cada restricción tienen un origen que se puede abrir (RNF, RF, Charter, riesgo o medición).
- [ ] Hay cinco o más decisiones; cada una con alternativa, porqué con IDs y una consecuencia negativa.
- [ ] Cada vista dice **para quién** es y **qué pregunta** responde, y enlaza un diagrama `.mmd` que existe.
- [ ] El escenario clave muestra qué pasa cuando algo falla, no solo el camino feliz.
- [ ] Cada RNF de la matriz aparece en la sección 4 con una táctica y un caso de prueba previsto.
- [ ] Los números (cajas, usuarios, tiempos) coinciden con la matriz, el Charter y el registro de riesgos.
- [ ] El diccionario de datos coincide con el diagrama ER y cada columna tiene un requerimiento.
- [ ] La sección 6 registra con fecha las decisiones tomadas durante los Sprints.
