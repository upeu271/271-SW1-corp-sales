# Problema de negocio

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas del Minimarket El Puente |
| Fuente | [Entrevista 01](entrevista-01.md) con la patrocinadora y observación en caja |
| Fecha | 22/03/2027 (semana 2) |
| Versión | 1.0 |

## 1. Contexto

El Minimarket El Puente (organización ficticia) vende abarrotes, bebidas y artículos de limpieza. Atiende con hasta **3 cajas** simultáneas,
una supervisora por turno y **4 vendedores**. Tiene alrededor de **350 productos** organizados en categorías.

## 2. Situación actual

Las ventas se anotan a mano en un cuaderno por caja y los totales se pasan a Excel al cierre del día. El stock se controla con un conteo
mensual. Los precios están en una lista impresa.

## 3. Enunciado del problema

| Elemento | Descripción |
|---|---|
| **El problema de** | registrar las ventas a mano y sin control de stock |
| **afecta a** | la gerente, la supervisora y los vendedores del minimarket |
| **cuyo impacto es** | errores de cálculo en caja, cierres de 40 minutos que no cuadran, productos agotados sin aviso y compras decididas "a ojo" |
| **una solución exitosa sería** | un sistema web que registre cada venta con sus productos, calcule los totales, descuente el stock al instante, controle qué puede hacer cada usuario y muestre cuánto se vende por día y por producto |

## 4. Necesidades identificadas

Cada requerimiento de la [matriz](matriz-requerimientos.md) se traza a una de estas necesidades.

| ID | Necesidad | Evidencia |
|---|---|---|
| N-01 | Registrar ventas rápido y sin errores de cálculo | Venta de 6 productos en 3 min 40 s con doble suma manual |
| N-02 | Conocer el stock real de cada producto | "Me entero de que se acabó cuando un cliente lo pide" |
| N-03 | Saber cuánto se vende por día y qué productos se venden más | Pedido explícito de la gerente para decidir compras |
| N-04 | Controlar quién hace qué (anulaciones, precios) | Anulación tachada sin registro de quién ni por qué |
| N-05 | Mantener ordenado el catálogo de productos y precios | Lista impresa con correcciones a mano |

## 5. Interesados (stakeholders)

| Interesado | Interés principal | Influencia |
|---|---|:---:|
| Rosa, gerente (patrocinadora) | Control del negocio y del stock; reportes para comprar | Alta |
| Supervisora de turno | Cierre de caja rápido; control de anulaciones | Media |
| Vendedores (4) | Registrar ventas rápido sin equivocarse | Media |
| Clientes del minimarket | Atención rápida en caja | Baja |

## 6. Fuera del alcance

- Facturación electrónica ante la SUNAT.
- Compras a proveedores y cuentas por pagar.
- Venta en línea.
