# Diccionario de datos

| Campo | Valor |
|---|---|
| Fecha | 14/06/2027 (semana 14) |
| Diagrama | [`er.mmd`](../diagramas/er.mmd) |

| Tabla | Columna | Tipo | Restricción | Descripción | Requerimiento |
|---|---|---|---|---|---|
| CATEGORIA | id | NUMBER | PK | Identificador | RF-01 |
| CATEGORIA | nombre | VARCHAR(60) | NOT NULL, UNIQUE | Nombre de la categoría | RF-01 |
| CATEGORIA | activa | CHAR(1) | 'S' o 'N' | Si se muestra en el catálogo | RF-01 |
| PRODUCTO | id | NUMBER | PK | Identificador | RF-02 |
| PRODUCTO | categoria_id | NUMBER | FK → CATEGORIA, NOT NULL | Categoría del producto | RF-02 |
| PRODUCTO | nombre | VARCHAR(100) | NOT NULL | Nombre comercial | RF-02, RF-03 |
| PRODUCTO | precio | NUMBER(10,2) | > 0 | Precio de venta en soles, dos decimales | RF-02 |
| PRODUCTO | stock | NUMBER | ≥ 0 | Unidades disponibles | RF-05 |
| PRODUCTO | stock_minimo | NUMBER | ≥ 0, por defecto 5 | Umbral de alerta | RF-13 |
| VENTA | id | NUMBER | PK | Número de venta | RF-04 |
| VENTA | fecha | TIMESTAMP | NOT NULL | Fecha y hora de registro | RF-04, RF-07 |
| VENTA | total | NUMBER(10,2) | ≥ 0 | Suma de subtotales | RF-04 |
| VENTA | estado | VARCHAR(10) | REGISTRADA o ANULADA | Estado de la venta | RF-06 |
| VENTA | vendedor_id | NUMBER | FK → USUARIO, NOT NULL | Quién registró | RF-04 |
| VENTA | cliente_id | NUMBER | FK → CLIENTE, opcional | Cliente identificado | RF-11 |
| VENTA | anulado_por | NUMBER | FK → USUARIO, opcional | Quién anuló | RF-06 |
| VENTA | motivo_anulacion | VARCHAR(200) | Obligatorio si está anulada | Motivo | RF-06 |
| DETALLE_VENTA | id | NUMBER | PK | Identificador | RF-04 |
| DETALLE_VENTA | venta_id | NUMBER | FK → VENTA, NOT NULL | Venta a la que pertenece | RF-04 |
| DETALLE_VENTA | producto_id | NUMBER | FK → PRODUCTO, NOT NULL | Producto vendido | RF-04 |
| DETALLE_VENTA | cantidad | NUMBER | > 0 | Unidades | RF-04 |
| DETALLE_VENTA | precio_unitario | NUMBER(10,2) | > 0 | Precio al momento de la venta | RF-04 |
| CLIENTE | id | NUMBER | PK | Identificador | RF-11 |
| CLIENTE | documento | VARCHAR(11) | UNIQUE (DNI 8 o RUC 11 dígitos) | Documento de identidad | RF-11, RNF-07 |
| CLIENTE | nombre | VARCHAR(120) | NOT NULL | Nombre o razón social | RF-11, RNF-07 |
| USUARIO | id | NUMBER | PK | Identificador | RF-09 |
| USUARIO | nombre_usuario | VARCHAR(40) | NOT NULL, UNIQUE | Nombre de inicio de sesión | RF-09 |
| USUARIO | hash_contrasena | VARCHAR(100) | NOT NULL | Contraseña cifrada (nunca en texto plano) | RNF-01 |
| USUARIO | rol | VARCHAR(12) | ADMIN, SUPERVISOR o VENDEDOR | Rol del usuario | RF-10 |
| USUARIO | activo | CHAR(1) | 'S' o 'N' | Usuario habilitado | RF-10 |

> **Por qué `precio_unitario` se copia en el detalle:** si el precio del producto cambia mañana, la venta de hoy debe seguir mostrando el precio cobrado.
