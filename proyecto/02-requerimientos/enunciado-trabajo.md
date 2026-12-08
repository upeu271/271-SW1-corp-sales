# Enunciado del trabajo (Statement of Work)

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas del Minimarket El Puente |
| Preparado por | Ana y Bruno, con la información base entregada por la patrocinadora |
| Fecha | 02/04/2027 (semana 3) |
| Versión | 1.0 |
| Base | Línea base LB-01.1 de requerimientos |

> El enunciado del trabajo describe **qué** se va a entregar y **por qué**. Es la información base del Project Charter de la semana 4.

## 1. Necesidad del negocio

El Minimarket El Puente registra sus ventas a mano y no conoce su stock real. Esto provoca errores en caja, cierres de 40 minutos que no cuadran
y compras decididas sin datos (ver el [problema de negocio](problema.md)). La gerente necesita un sistema que ordene la operación diaria antes de abrir dos cajas más el próximo año.

## 2. Descripción del alcance del producto

Un **sistema web de ventas** para uso interno del minimarket, con estos módulos:

| Módulo | Requerimientos | Resultado visible |
|---|---|---|
| Catálogo | RF-01, RF-02, RF-03 | Categorías y productos con precio y stock, con búsqueda rápida |
| Ventas | RF-04, RF-05, RF-06, RF-11 | Venta con varios productos, total automático, descuento de stock, anulación controlada y cliente opcional |
| Reportes | RF-07, RF-08, RF-12 | Ventas por fecha, productos más vendidos y ventas por cliente |
| Seguridad | RF-09, RF-10 | Inicio de sesión y permisos por rol |

Requerimientos no funcionales que condicionan todo el producto: RNF-01 a RNF-07 (seguridad, rendimiento, usabilidad, integridad, compatibilidad y privacidad).

## 3. Entregables

| # | Entregable | Para quién |
|:---:|---|---|
| 1 | Sistema de Ventas instalado en el ambiente del minimarket | Gerente y personal |
| 2 | Manual de usuario | Vendedores y supervisora |
| 3 | Capacitación de 15 minutos por vendedor | Vendedores |
| 4 | Informe del proyecto (formato APA 7) con los artefactos de gestión | Patrocinadora y docente |

## 4. Plan estratégico

El sistema apoya el objetivo de la gerente de **abrir dos cajas más en 2028** sin perder el control del stock ni del efectivo.

## 5. Supuestos y restricciones

| Tipo | Descripción |
|---|---|
| Supuesto | El minimarket cuenta con una computadora por caja y conexión a internet estable |
| Supuesto | La gerente entrega la lista de productos y categorías (unos 350) antes de la semana 7 |
| Restricción | El proyecto debe terminar en la semana 16 del semestre (28/06/2027) |
| Restricción | El equipo dispone de 6 horas semanales por integrante (2 h autónomas + 4 h de clase) |
| Restricción | Sin presupuesto para licencias: solo software libre o gratuito |

## 6. Exclusiones

Facturación electrónica ante la SUNAT, compras a proveedores, venta en línea, y el mantenimiento posterior a la entrega.

## 7. Criterios de aceptación del producto

- Todos los requerimientos *Must* de la línea base vigente están implementados y probados.
- La patrocinadora firma el acta de aceptación tras una demostración con ventas reales de un día.
