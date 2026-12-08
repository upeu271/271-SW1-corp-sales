# Matriz de requerimientos

| Campo | Valor |
|---|---|
| Proyecto | Sistema de Ventas del Minimarket El Puente |
| Fuente de datos | [`matriz-requerimientos.csv`](matriz-requerimientos.csv) (la tabla de abajo es su vista legible) |
| Fecha | 18/06/2027 (semana 15) |
| Versión | 1.4 |

**Prioridad (MoSCoW):** Must = imprescindible · Should = importante · Could = deseable · Won't = no en esta versión.

> **Línea base LB-01.4.** Agrega la columna **Caso de prueba** (trazabilidad completa: necesidad → requerimiento → historia → caso de prueba) y corrige el criterio de **RF-11**, que mencionaba el comprobante diferido por la [SC-003](../03-configuracion/solicitudes/SC-003.md). La LB-01.3 corrigió redacciones tras la [auditoría](../06-openup/auditoria-configuracion.md); la LB-01.2 incorporó la [SC-002](../03-configuracion/solicitudes/SC-002.md) y la LB-01.1 la [SC-001](../03-configuracion/solicitudes/SC-001.md).
>
> **Requerimiento ambiguo reformulado.** "Rápido y fácil de usar" (entrevista 01, P8) se dividió en **RNF-03** (rendimiento) y **RNF-04** (usabilidad).

## 1. Requerimientos funcionales

| ID | Requerimiento | Categoría | Prioridad | Fuente | Necesidad | Criterio de aceptación | Estado | HU | Caso de prueba |
|---|---|---|---|---|---|---|---|---|---|
| **RF-01** | Registrar, editar, listar y eliminar categorías de productos; no se elimina una categoría con productos | Catálogo | Must | Entrevista 01 (P5) | N-05 | Al eliminar una categoría con productos, el sistema lo impide y explica el motivo | Aprobado | HU-01 | CP-01 |
| **RF-02** | Registrar, editar, listar y eliminar productos con nombre, precio, stock y categoría | Catálogo | Must | Entrevista 01 (observación) | N-05, N-02 | No se acepta precio ni stock negativo; todo producto tiene una categoría | Aprobado | HU-02 | CP-02 |
| **RF-03** | Buscar productos por nombre o por categoría | Catálogo | Must | Observación en caja | N-01 | Al escribir 3 letras del nombre, aparecen los productos que las contienen | Aprobado | HU-03 | CP-03 |
| **RF-04** | Registrar una venta con uno o más productos, calculando subtotales y total | Ventas | Must | Entrevista 01 (P1) | N-01 | El total es la suma de cantidad × precio de cada línea, sin intervención manual | Aprobado | HU-04 | CP-04 |
| **RF-05** | Descontar el stock al registrar una venta y rechazarla si algún producto no tiene stock suficiente | Ventas | Must | Entrevista 01 (P2) | N-02 | Con stock 2 y una venta de 3 unidades, la venta se rechaza y el stock sigue en 2 | Aprobado | HU-05 | CP-05 |
| **RF-06** | Anular una venta registrada, reponiendo el stock y guardando quién la anuló | Ventas | Should | Entrevista 01 (P6) | N-02, N-04 | Solo SUPERVISOR o ADMIN pueden anular; la venta queda en estado ANULADA | Aprobado | HU-06 | CP-07 |
| **RF-07** | Consultar las ventas de un rango de fechas con su total | Reportes | Must | Entrevista 01 (P4) | N-03 | Las ventas anuladas no suman al total del rango | Aprobado | HU-07 | CP-08 |
| **RF-08** | Mostrar los productos más vendidos en un periodo | Reportes | Should | Entrevista 01 (P4) | N-03 | Lista ordenada por cantidad vendida, de mayor a menor | Aprobado | HU-08 | CP-16 |
| **RF-09** | Iniciar y cerrar sesión con usuario y contraseña | Seguridad | Must | Entrevista 01 (P5) | N-04 | Con credenciales incorrectas no se ingresa y no se indica cuál dato falló | Aprobado | HU-09 | CP-11 |
| **RF-10** | Gestionar usuarios y asignarles un rol (ADMIN, SUPERVISOR, VENDEDOR) que restringe las funciones que pueden usar | Seguridad | Must | Entrevista 01 (P6) | N-04 | Un VENDEDOR no ve las opciones de anular ventas ni de editar precios | Aprobado | HU-10 | CP-14 |
| **RF-11** | Registrar clientes (tipo y número de documento, nombre) y asociarlos opcionalmente a una venta | Ventas | Should | SC-001 | N-01, N-03 | Una venta sin cliente se registra igual; con cliente, la venta registrada muestra su nombre y documento | Aprobado | HU-11 | CP-15 |
| **RF-12** | Consultar las ventas de un cliente en un periodo | Reportes | Could | SC-001 | N-03 | El total por cliente excluye las ventas anuladas | Aprobado | HU-12 | CP-17 |
| **RF-13** | Configurar un stock mínimo por producto y mostrar una alerta cuando el stock llegue a ese valor o menos | Catálogo | Should | SC-002 | N-02 | Con stock mínimo 5 y stock 6, al vender 1 unidad el producto aparece en la lista de alertas | Aprobado | HU-13 | CP-18 |

## 2. Requerimientos no funcionales

| ID | Requerimiento | Categoría | Prioridad | Fuente | Necesidad | Criterio de aceptación | Estado | HU | Caso de prueba |
|---|---|---|---|---|---|---|---|---|---|
| **RNF-01** | Las contraseñas se almacenan con una función de hash; nunca en texto plano | Seguridad | Must | Equipo (buena práctica) | N-04 | Revisión de la tabla de usuarios: ninguna contraseña legible | Aprobado | HU-09 | CP-09 |
| **RNF-02** | La sesión expira tras 30 minutos sin actividad | Seguridad | Should | Equipo (buena práctica) | N-04 | Tras 30 minutos inactivo, la siguiente acción pide iniciar sesión | Aprobado | HU-09 | CP-10 |
| **RNF-03** | Registrar una venta responde en 2 segundos o menos (percentil 95) con 5 cajas simultáneas | Rendimiento | Must | Entrevista 01 (P7 y P8) | N-01 | Prueba con 5 usuarios simultáneos: 95 % de las ventas en 2 s o menos | Aprobado | HU-04 | CP-04 |
| **RNF-04** | Un vendedor nuevo, tras 15 minutos de capacitación, registra una venta de 3 productos en 2 minutos o menos | Usabilidad | Should | Entrevista 01 (P8) | N-01 | Prueba con un vendedor que no usó el sistema: 2 min o menos | Aprobado | HU-04 | CP-19 |
| **RNF-05** | La venta y el descuento de stock se guardan juntos o no se guarda nada (operación atómica) | Integridad | Must | Equipo (análisis de RF-05) | N-02 | Si falla el descuento de stock, la venta no queda registrada | Aprobado | HU-05 | CP-06 |
| **RNF-06** | Funciona en las versiones actuales de Chrome y Edge en pantallas desde 1366 px y en tabletas de 10 pulgadas | Compatibilidad | Could | Observación en caja (la supervisora usa una tableta) | N-01 | Prueba visual en los tres dispositivos sin desplazamiento horizontal | Aprobado | — | CP-12 |
| **RNF-07** | Los datos personales del cliente (DNI, nombre) solo los ven usuarios autenticados y no se imprimen ni se exportan fuera del sistema | Seguridad | Must | SC-001 (análisis de impacto) | N-04 | Sin sesión iniciada, ninguna consulta devuelve datos de clientes | Aprobado | HU-11 | CP-13 |

## 3. Trazabilidad necesidad → requerimiento

Cada necesidad del [problema de negocio](problema.md) debe estar cubierta por al menos un requerimiento, y cada requerimiento debe tener una necesidad que lo justifique.

| Requerimiento | N-01 | N-02 | N-03 | N-04 | N-05 |
|---|:---:|:---:|:---:|:---:|:---:|
| RF-01 |  |  |  |  | ● |
| RF-02 |  | ● |  |  | ● |
| RF-03 | ● |  |  |  |  |
| RF-04 | ● |  |  |  |  |
| RF-05 |  | ● |  |  |  |
| RF-06 |  | ● |  | ● |  |
| RF-07 |  |  | ● |  |  |
| RF-08 |  |  | ● |  |  |
| RF-09 |  |  |  | ● |  |
| RF-10 |  |  |  | ● |  |
| RF-11 | ● |  | ● |  |  |
| RF-12 |  |  | ● |  |  |
| RF-13 |  | ● |  |  |  |
| RNF-01 |  |  |  | ● |  |
| RNF-02 |  |  |  | ● |  |
| RNF-03 | ● |  |  |  |  |
| RNF-04 | ● |  |  |  |  |
| RNF-05 |  | ● |  |  |  |
| RNF-06 | ● |  |  |  |  |
| RNF-07 |  |  |  | ● |  |
| **Cobertura** | 6 | 5 | 4 | 6 | 2 |

**Resumen:** 13 requerimientos funcionales y 7 no funcionales; 12 con prioridad Must. Ninguna necesidad queda sin cubrir.
