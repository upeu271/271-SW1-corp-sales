# Estimación con planning poker

| Campo | Valor |
|---|---|
| Fecha | 10/05/2027 (semana 9, sesión de clase) |
| Participan | Carla, Diego y Elena (Developers estiman); Ana (PO) aclara dudas; Bruno (SM) facilita |
| Escala | Puntos de historia en serie de Fibonacci modificada: 1, 2, 3, 5, 8, 13, 20 |
| Historia de referencia | **HU-02 Registrar productos = 3 puntos** (todos la conocen del curso de LP2) |

## Rondas

Se estima el **tamaño relativo** (esfuerzo, complejidad e incertidumbre) comparando con la historia de referencia, no las horas.

| Historia | Ronda 1 (Carla · Diego · Elena) | Discusión | Ronda 2 | Estimación |
|---|---|---|---|:---:|
| HU-01 | 2 · 2 · 2 | Consenso inmediato | — | **2** |
| HU-03 | 2 · 3 · 2 | Diego pensó en búsqueda por código de barras: está fuera del alcance | 2 · 2 · 2 | **2** |
| HU-04 | 5 · 13 · 8 | Diego (13): cabecera–detalle y prueba de usabilidad con un vendedor; Carla (5): ya existe en LP2 | 8 · 8 · 8 | **8** |
| HU-05 | 5 · 5 · 3 | Elena (3) no había considerado la operación atómica (RNF-05) | 5 · 5 · 5 | **5** |
| HU-06 | 5 · 5 · 5 | Consenso inmediato | — | **5** |
| HU-07 | 3 · 2 · 3 | Diego (2) no consideró las ventas anuladas en el total | 3 · 3 · 3 | **3** |
| HU-08 | 3 · 3 · 3 | Consenso inmediato | — | **3** |
| HU-09 | 3 · 5 · 5 | Carla (3) no contó la expiración de la sesión (RNF-02) | 5 · 5 · 5 | **5** |
| HU-10 | 3 · 3 · 2 | Acuerdo en 3 por las pruebas con los tres roles | 3 · 3 · 3 | **3** |
| HU-11 | 5 · 5 · 5 | Consenso inmediato (incluye RNF-07) | — | **5** |
| HU-12 | 2 · 2 · 2 | Consenso inmediato | — | **2** |
| HU-13 | 3 · 3 · 2 | Acuerdo en 3 por la configuración del stock mínimo | 3 · 3 · 3 | **3** |

**Total del Product Backlog: 49 puntos.**

## Lecciones

- Las diferencias grandes (HU-04: 5 frente a 13) revelaron supuestos distintos; la discusión valió más que el número.
- Cuando alguien olvidó un requerimiento no funcional (HU-05, HU-09), la trazabilidad de la matriz lo hizo visible.
