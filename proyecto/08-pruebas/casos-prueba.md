# Casos de prueba

| Campo | Valor |
|---|---|
| Fuente de datos | [`casos-prueba.csv`](casos-prueba.csv) |
| Diseñados por | Elena y Diego · 14–18/06/2027 |

## Resumen y trazabilidad

| ID | Caso | Requerimiento | Historia | Nivel | Ejecución 1 (21/06) | Ejecución 2 (24/06) |
|---|---|---|---|---|---|---|
| CP-01 | No eliminar categoría con productos | RF-01 | HU-01 | Sistema | Pasó | — |
| CP-02 | Rechazar precio negativo | RF-02 | HU-02 | Sistema | Pasó | — |
| CP-03 | Buscar por nombre | RF-03 | HU-03 | Sistema | Pasó | — |
| CP-04 | Total de la venta y tiempo de respuesta | RF-04; RNF-03 | HU-04 | Sistema | Pasó (48 de 50 en ≤ 2 s: 96 %) | — |
| CP-05 | Rechazar venta sin stock suficiente | RF-05 | HU-05 | Sistema | Pasó | — |
| CP-06 | Venta atómica ante un fallo | RNF-05 | HU-05 | Integración | Pasó | — |
| CP-07 | Anular venta por rol | RF-06 | HU-06 | Sistema | Pasó | — |
| CP-08 | Ventas por rango excluyen anuladas | RF-07 | HU-07 | Sistema | Falló (DF-02) | Pasó |
| CP-09 | Contraseñas no legibles | RNF-01 | HU-09 | Sistema | Pasó | — |
| CP-10 | Sesión expira a los 30 min | RNF-02 | HU-09 | Sistema | Pasó | — |
| CP-11 | Credenciales incorrectas y cierre de sesión | RF-09 | HU-09 | Sistema | Pasó | — |
| CP-12 | Uso en los tres dispositivos | RNF-06 | — | Sistema | Falló (DF-01) | Pasó |
| CP-13 | Datos de clientes protegidos | RNF-07 | HU-11 | Sistema | Pasó | — |
| CP-14 | Vendedor sin opciones restringidas | RF-10 | HU-10 | Sistema | Pasó | — |
| CP-15 | Venta con y sin cliente | RF-11 | HU-11 | Aceptación | Pasó | — |
| CP-16 | Productos más vendidos | RF-08 | HU-08 | Sistema | Pasó | — |
| CP-17 | Ventas por cliente | RF-12 | HU-12 | Sistema | Pasó | — |
| CP-18 | Alerta de stock mínimo | RF-13 | HU-13 | Sistema | Pasó | — |
| CP-19 | Usabilidad con un vendedor nuevo | RNF-04 | HU-04 | Aceptación | Pasó (1 min 35 s) | — |

## Ejemplo completo: CP-05

| Elemento | Contenido |
|---|---|
| Requerimiento | RF-05 |
| Historia | HU-05 |
| Precondición | Yogur 1 L con stock 2 |
| Pasos | 1) Vender 3 unidades |
| Datos de entrada | 3 unidades |
| Resultado esperado | Venta rechazada y stock sigue en 2 |
| Resultado obtenido | Pasó |

> Un buen caso de prueba se puede repetir: otra persona, con la misma precondición y los mismos datos, debe obtener el mismo resultado.
