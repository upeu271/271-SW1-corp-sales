# Evidencias de los eventos · Sprint 2

## Daily Scrum

| Fecha | Duración | Avance hacia el objetivo | Impedimentos | Decisiones | Horas restantes |
|---|:---:|---|---|---|:---:|
| Mar 18/05 | 11 min | T08, T09 y T23 terminadas: **HU-03 terminada**; T15 terminada | Ninguno | — | 13.5 |
| Mié 19/05 | 13 min | T16 terminada; T19 terminada | Carla duda entre dos algoritmos de hash | Se elige BCrypt, el que ya usa el código de LP2; Elena lo revisa en T24 | 11 |
| Jue 20/05 | 12 min | T17 y T18 terminadas: **HU-05 terminada**; T20 en curso | Ninguno | — | 8.5 |
| Vie 21/05 | 14 min | T20 terminada; T21 en curso | Diego no puede probar la expiración sin esperar 30 min | Bruno asigna a Carla como pareja **en esta misma Daily** (AM-01): configuran 1 min solo para la prueba | 6 |

Fin de semana: el sábado T21 y T24 (pareja Carla–Elena); el domingo T22 y T25. **HU-09 terminada.**

## Sprint Review (lunes 24/05/2027, durante la evaluación de la Unidad 2)

| Historia | Pts | ¿Terminada? | Evidencia |
|---|:---:|:---:|---|
| HU-03 Buscar productos | 2 | ✅ | "lec" muestra 2 productos; filtro "Lácteos" verificado |
| HU-05 Descontar el stock | 5 | ✅ | Stock 24 → 22; venta de 3 con stock 2 rechazada; fallo simulado sin cambios en el stock |
| HU-09 Iniciar sesión | 5 | ✅ | Contraseñas con hash; mensaje genérico de error; sesión expirada tras 30 min |

**Objetivo del Sprint: ✅ cumplido.** Rosa pidió ver el stock actualizado en la pantalla de venta: Ana lo agrega como criterio de HU-13 (alerta de stock), que ya está en el Product Backlog; no cambia el alcance.

## Sprint Retrospective

| Acción del Sprint 1 | ¿Se cumplió? | Evidencia |
|---|:---:|---|
| AM-01 Pareja de apoyo asignada en la misma Daily | ✅ | Daily del 21/05 |
| AM-02 Verificar después de cada tarea | ✅ | El burndown no acumula horas al final |
| AM-03 Pronóstico ≤ velocidad (13) | ✅ | Pronóstico de 12 puntos |

| 👍 Mantener | 🔧 Mejorar | 🧪 Probar |
|---|---|---|
| Asignar parejas en la Daily | Las dudas técnicas se resolvieron por chat y no quedó registro | Registrar las decisiones técnicas en el repositorio (se retoma en el documento de arquitectura) |

Nueva acción: **AM-04** — toda decisión técnica se anota en `proyecto/` el mismo día (responsable: Carla).
