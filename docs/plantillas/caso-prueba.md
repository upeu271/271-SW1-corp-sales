# Plantilla · Casos de prueba

> **Cómo usarla.** Copia este archivo a `proyecto/08-pruebas/casos-prueba.md` en el repositorio de tu equipo y crea al lado `proyecto/08-pruebas/casos-prueba.csv` con las columnas de la sección 2 (el CSV es la fuente de datos; el Markdown es su vista legible). Reemplaza cada texto entre `< >`.
> Se llena en la **semana 15**, antes de ejecutar (tarea *Create Test Cases* de OpenUP), y se completa con el resultado de cada ejecución (tarea *Run Tests*). Antes de llenarla necesitas la matriz de requerimientos vigente con sus **criterios de aceptación**, las historias de usuario y el plan de pruebas (sección 1).
> Ejemplo lleno: [casos de prueba del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/08-pruebas/casos-prueba.md) ([CSV](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/08-pruebas/casos-prueba.csv)) y su [plan de pruebas](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/08-pruebas/plan-pruebas.md).

| Campo | Valor |
|---|---|
| Proyecto | `<nombre del sistema y de la organización>` |
| Fuente de datos | `casos-prueba.csv` |
| Diseñados por | `<nombres>` (rol OpenUP: Tester) · `<dd/mm–dd/mm/aaaa>` |
| Línea base de requerimientos | `<LB-xx.y · matriz vN.N>` |

## 1. Antes de los casos: el plan de pruebas

> Si tu equipo aún no tiene `proyecto/08-pruebas/plan-pruebas.md`, créalo con estas secciones mínimas. Sin criterios de salida no sabrás cuándo terminaste de probar.

| Sección del plan | Qué debe decir |
|---|---|
| Objetivo | `<Qué se comprueba y antes de qué hito (por ejemplo, Product Release del dd/mm/aaaa)>` |
| Alcance | `<Incluido: requerimientos de la línea base, niveles, dispositivos>` · `<Excluido: lo diferido o lo que no se probará, con el motivo>` |
| Niveles | `<Unidad (quién, dónde) · Integración · Sistema · Aceptación (con usuarios reales)>` |
| Ambiente | `<Equipo, datos de prueba, usuarios por rol>`. **Sin datos reales de personas.** |
| Criterio de entrada | `<Cuándo tiene sentido empezar a probar>` |
| Criterio de suspensión | `<Qué defecto detiene las pruebas>` |
| Criterio de salida | `<Cobertura mínima de requerimientos Must + defectos graves abiertos permitidos (normalmente 0)>` |
| Escala de severidad | `<Crítica / Alta / Media / Baja, cada una anclada en algo verificable>` |
| Cronograma | `<Diseño · ejecución 1 · corrección · ejecución 2 y regresión>` |

## 2. Resumen y trazabilidad

> Una fila por caso. **Todo requerimiento Must tiene al menos un caso.** Un caso puede cubrir dos requerimientos (por ejemplo, un RF y el RNF de rendimiento que se mide al ejecutarlo).
> Valores de ejecución: `Pasó`, `Falló (DF-xx)`, `No ejecutado (<motivo>)` o `—` si no se re-ejecutó.

| ID | Caso | Requerimiento | Historia | Nivel | Ejecución 1 (`<dd/mm>`) | Ejecución 2 (`<dd/mm>`) |
|---|---|---|---|---|---|---|
| CP-01 | `<verbo + condición que se prueba>` | `<RF-xx>` | `<HU-xx>` | `<Sistema>` | `<Pasó>` | `<—>` |
| CP-02 | `<…>` | `<RNF-xx>` | `<HU-xx o —>` | `<Integración>` | `<Falló (DF-01)>` | `<Pasó>` |
| CP-03 | `<…>` | `<RF-xx>` | `<HU-xx>` | `<Aceptación>` | `<…>` | `<…>` |

Columnas del CSV:

```csv
id,titulo,requerimiento,historia,nivel,precondicion,pasos,datos,resultado_esperado,ejecucion_1,ejecucion_2
CP-01,<título>,<RF-xx>,<HU-xx>,<Sistema>,<estado previo>,1) <paso> 2) <paso>,<datos concretos>,<resultado observable>,<Pasó>,—
```

## 3. Ficha de un caso

> Usa esta ficha para el caso más importante (o para todos, si el equipo lo prefiere). El **resultado esperado** sale del criterio de aceptación y debe ser **observable**: un mensaje, un número, un estado. Otra persona, con la misma precondición y los mismos datos, debe obtener el mismo resultado.

| Elemento | Contenido |
|---|---|
| ID y título | `<CP-xx · …>` |
| Requerimiento | `<RF-xx>` · criterio: `<copia el criterio de aceptación>` |
| Historia | `<HU-xx>` |
| Nivel | `<Unidad / Integración / Sistema / Aceptación>` |
| Precondición | `<Estado del sistema antes de empezar, con números: «producto X con stock 2»>` |
| Pasos | `<1) … 2) …>` |
| Datos de entrada | `<Valores exactos>` |
| Resultado esperado | `<Lo que se debe observar>` |
| Resultado obtenido | `<Pasó / Falló (DF-xx) / No ejecutado (motivo)>` |
| Ejecutó | `<nombre>` · `<dd/mm/aaaa>` |

## 4. Cobertura de los requerimientos Must

| Requerimiento Must | Caso(s) | ¿Tiene un caso que pasa? |
|---|---|:---:|
| `<RF-xx>` | `<CP-xx>` | `<✅ / ❌>` |
| **Total** | | **`<n>` de `<n>`** |

## Ejemplo del caso guía

Extracto de los casos del Equipo Puente (rama `semana-15`, 19 casos para 13 RF y 7 RNF):

| ID | Caso | Requerimiento | Historia | Nivel | Ejecución 1 (21/06) | Ejecución 2 (24/06) |
|---|---|---|---|---|---|---|
| CP-04 | Total de la venta y tiempo de respuesta | RF-04; RNF-03 | HU-04 | Sistema | Pasó (48 de 50 en ≤ 2 s: 96 %) | — |
| CP-05 | Rechazar venta sin stock suficiente | RF-05 | HU-05 | Sistema | Pasó | — |
| CP-06 | Venta atómica ante un fallo | RNF-05 | HU-05 | Integración | Pasó | — |
| CP-08 | Ventas por rango excluyen anuladas | RF-07 | HU-07 | Sistema | Falló (DF-02) | Pasó |
| CP-19 | Usabilidad con un vendedor nuevo | RNF-04 | HU-04 | Aceptación | Pasó (1 min 35 s) | — |

Ficha completa de **CP-05**:

| Elemento | Contenido |
|---|---|
| Requerimiento | RF-05 |
| Historia | HU-05 |
| Precondición | Yogur 1 L con stock 2 |
| Pasos | 1) Vender 3 unidades |
| Datos de entrada | 3 unidades |
| Resultado esperado | Venta rechazada y stock sigue en 2 |
| Resultado obtenido | Pasó |

Y una fila del CSV, con un truco para que la prueba sea económica (la expiración se configura en 1 minuto solo para probar):

```csv
CP-10,Sesión expira a los 30 min,RNF-02,HU-09,Sistema,Sesión iniciada; expiración configurada en 1 min solo para la prueba,1) Esperar el tiempo 2) Hacer una acción,—,El sistema pide iniciar sesión otra vez,Pasó,—
```

> Al diseñar CP-15, el equipo vio que el criterio de RF-11 mencionaba un comprobante diferido por la SC-003: lo corrigió en la matriz v1.4 (línea base LB-01.4). **Diseñar casos también encuentra defectos en los requerimientos.**

## Lista de verificación

- [ ] Existe el plan de pruebas con criterios de entrada, suspensión y salida y una escala de severidad.
- [ ] Cada requerimiento **Must** tiene al menos un caso; la tabla de cobertura lo demuestra.
- [ ] Cada caso cita su requerimiento y su historia (o `—` si no tiene historia, como un RNF de compatibilidad).
- [ ] Cada resultado esperado es observable (mensaje, número, estado) y sale del criterio de aceptación.
- [ ] Las precondiciones y los datos son concretos: otra persona puede repetir el caso sin preguntar.
- [ ] Los datos de prueba son ficticios: ningún dato real de clientes ni de trabajadores.
- [ ] Hay casos de al menos tres niveles (integración, sistema y aceptación con usuarios reales).
- [ ] La matriz de requerimientos tiene la columna `caso_prueba` y su nueva versión está registrada en `lineas-base.md`.
- [ ] El CSV y el Markdown dicen lo mismo.
