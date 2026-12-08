# Plantilla · Problema de negocio

> **Cómo usarla.** Copia este archivo a `proyecto/02-requerimientos/problema.md` en el repositorio de tu equipo y reemplaza cada texto entre `< >`.
> Se llena en la **semana 2**, después de la primera entrevista u observación (es la actividad autónoma "Determinar el problema a resolver"). Cada necesidad debe tener una **evidencia**: una frase del interesado, un dato observado o un documento.
> Ejemplo lleno: [problema de negocio del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-02/proyecto/02-requerimientos/problema.md).

| Campo | Valor |
|---|---|
| Proyecto | `<nombre del sistema y organización>` |
| Fuente | Entrevista 01 (`entrevista-01.md`) `<y otras técnicas: observación, documentos>` |
| Fecha | `<dd/mm/aaaa>` (semana 2) |
| Versión | 1.0 |

## 1. Contexto

`<Dos o tres oraciones: qué hace la organización, cuántas personas trabajan en el proceso, volumen aproximado (clientes, productos, trámites por día).>`

## 2. Situación actual

`<Cómo se trabaja hoy, sin juzgar: qué herramientas usan (cuaderno, Excel, WhatsApp, un sistema antiguo) y cómo fluye la información.>`

## 3. Enunciado del problema

| Elemento | Descripción |
|---|---|
| **El problema de** | `<el problema, en una frase, sin mencionar la solución>` |
| **afecta a** | `<quiénes lo sufren>` |
| **cuyo impacto es** | `<consecuencias concretas y, si puedes, medidas: tiempo, dinero, errores>` |
| **una solución exitosa sería** | `<qué haría la solución, en términos del negocio>` |

## 4. Necesidades identificadas

Cada requerimiento de la [matriz](matriz-requerimientos.md) se traza a una de estas necesidades.

| ID | Necesidad | Evidencia |
|---|---|---|
| N-01 | `<lo que el negocio necesita lograr (no una pantalla ni una tecnología)>` | `<frase literal, dato observado o documento>` |
| N-02 | `<…>` | `<…>` |
| N-03 | `<…>` | `<…>` |

## 5. Interesados (stakeholders)

| Interesado | Interés principal | Influencia |
|---|---|:---:|
| `<rol o nombre (patrocinador)>` | `<qué espera del sistema>` | `<Alta/Media/Baja>` |
| `<usuario directo>` | `<…>` | `<…>` |
| `<afectado indirecto>` | `<…>` | `<…>` |

## 6. Fuera del alcance

- `<algo que el interesado podría esperar, pero que este proyecto no hará>`
- `<…>`

## Ejemplo del caso guía

Extracto del problema de negocio del Equipo Puente (rama `semana-02`):

| Elemento | Descripción |
|---|---|
| **El problema de** | registrar las ventas a mano y sin control de stock |
| **afecta a** | la gerente, la supervisora y los vendedores del minimarket |
| **cuyo impacto es** | errores de cálculo en caja, cierres de 40 minutos que no cuadran, productos agotados sin aviso y compras decididas "a ojo" |
| **una solución exitosa sería** | un sistema web que registre cada venta con sus productos, calcule los totales, descuente el stock al instante, controle qué puede hacer cada usuario y muestre cuánto se vende por día y por producto |

| ID | Necesidad | Evidencia |
|---|---|---|
| N-01 | Registrar ventas rápido y sin errores de cálculo | Venta de 6 productos en 3 min 40 s con doble suma manual |
| N-02 | Conocer el stock real de cada producto | "Me entero de que se acabó cuando un cliente lo pide" |
| N-04 | Controlar quién hace qué (anulaciones, precios) | Anulación tachada sin registro de quién ni por qué |

**Fuera del alcance:** facturación electrónica ante la SUNAT; compras a proveedores y cuentas por pagar; venta en línea.

## Lista de verificación

- [ ] El enunciado del problema no menciona tecnologías ni pantallas en "El problema de".
- [ ] El impacto incluye al menos un dato concreto (tiempo, cantidad, frecuencia o costo).
- [ ] Hay entre 3 y 6 necesidades con ID (`N-01`, `N-02`…) y cada una tiene evidencia real.
- [ ] Los interesados incluyen al patrocinador y a los usuarios directos, con su influencia.
- [ ] Hay al menos dos elementos fuera del alcance.
- [ ] El documento no contiene datos personales sensibles de los entrevistados (teléfonos, DNI, direcciones).
