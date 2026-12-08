# Reporte de ejecución de pruebas

| Campo | Valor |
|---|---|
| Fecha | 24/06/2027 (semana 15) |
| Preparado por | Elena (Tester) |
| Base | [Plan de pruebas](plan-pruebas.md) · [Casos](casos-prueba.md) · [Registro de defectos](registro-defectos.csv) |

## 1. Resumen

| Indicador | Ejecución 1 (21/06) | Ejecución 2 (24/06) |
|---|:---:|:---:|
| Casos ejecutados | 19 | 2 (los fallidos) + regresión de la venta (CP-04, CP-05) |
| Pasaron | 17 | 19 de 19 |
| Fallaron | 2 (CP-08, CP-12) | 0 |
| Defectos nuevos | 3 (DF-01, DF-02, DF-03) | 0 |

```mermaid
pie title Resultado final de los 19 casos
    "Pasaron en la primera ejecución" : 17
    "Pasaron tras corregir un defecto" : 2
```

## 2. Cumplimiento de los criterios de salida

| Criterio | Resultado | ¿Cumple? |
|---|---|:---:|
| 100 % de los requerimientos *Must* con un caso que pasa | 12 de 12 (8 RF y 4 RNF) | ✅ |
| 0 defectos críticos o altos abiertos | DF-02 (Alta) cerrado el 23/06 | ✅ |
| Defectos abiertos | DF-03 (Baja), aceptado por Rosa el 24/06 | ✅ |

## 3. Lectura de los resultados

- **DF-02** es el defecto más importante: un reporte que omite ventas daría a la gerente datos falsos para decidir compras (necesidad N-03).
  No lo detectaron las pruebas de los Sprints porque se probó con ventas de un solo día.
- **DF-01** confirma el valor de probar en el dispositivo real (RNF-06), no solo en la PC.
- La prueba de regresión de la venta (CP-04 y CP-05) se repitió porque la corrección de DF-02 tocó el módulo de ventas.

## 4. Conclusión

El sistema **cumple los criterios de salida** del plan y puede pasar a la instalación y capacitación (WI-19, WI-20).
