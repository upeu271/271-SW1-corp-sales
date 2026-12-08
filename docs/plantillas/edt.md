# Plantilla · Estructura de desglose del trabajo (EDT)

> **Cómo usarla.** Copia este archivo a `proyecto/04-charter/edt.md` en el repositorio de tu equipo y reemplaza cada texto entre `< >`.
> Se llena en la **semana 4**, antes de estimar el presupuesto del [Project Charter](project-charter.md), porque la estimación se hace sobre la EDT.
> Ejemplo lleno: [EDT del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-04/proyecto/04-charter/edt.md).

| Campo | Valor |
|---|---|
| Proyecto | `<nombre del sistema y organización>` |
| Fecha | `<dd/mm/aaaa> (semana 4)` |
| Versión | 1.0 |
| Regla | Cada paquete de trabajo es un **entregable** (sustantivo), no una actividad; la suma de los hijos es el 100 % del padre |

## Tres reglas antes de dibujar

1. **Regla del 100 %.** Los hijos de cada caja suman exactamente su trabajo: no falta ningún entregable prometido en el enunciado del trabajo (manual, capacitación, informe…) y no aparece nada que esté *fuera del alcance*.
2. **Entregables, no actividades.** Cada caja es un **sustantivo** que alguien puede revisar: "Matriz de requerimientos", no "Levantar requerimientos"; "Reporte de ejecución", no "Ejecutar pruebas".
3. **Paquetes de trabajo con dueño.** El último nivel son los paquetes de trabajo; cada uno tiene un criterio de terminado, un responsable y una semana en el diccionario.

> [!TIP]
> Una estructura de primer nivel que funciona para los proyectos del curso: **Gestión del proyecto · Requerimientos · Arquitectura y diseño · Sistema construido (un paquete por módulo) · Pruebas · Entrega**. Ajusta los módulos a los de tu enunciado del trabajo.

## Diagrama

> ✏️ Escribe la EDT como código Mermaid: GitHub la dibuja automáticamente. Usa comillas dobles en las etiquetas y `<br/>` para los saltos de línea. Reemplaza «Nombre del sistema», «Entregable» y «Módulo A/B» por los tuyos.

```mermaid
flowchart TD
    P["1.0 Nombre del sistema"]
    P --> G["1.1 Gestión del proyecto"]
    P --> R["1.2 Requerimientos"]
    P --> D["1.3 Arquitectura y diseño"]
    P --> C["1.4 Sistema construido"]
    P --> T["1.5 Pruebas"]
    P --> E["1.6 Entrega"]
    G --> G1["1.1.1 Project Charter"]
    G --> G2["1.1.2 Entregable"]
    R --> R1["1.2.1 Matriz de requerimientos"]
    D --> D1["1.3.1 Entregable"]
    C --> C1["1.4.1 Módulo A"]
    C --> C2["1.4.2 Módulo B"]
    T --> T1["1.5.1 Plan y casos de prueba"]
    E --> E1["1.6.1 Entregable"]
```

## Diccionario de la EDT

> ✏️ Una fila por **paquete de trabajo** (último nivel). Los requerimientos de los módulos de la rama 1.4 deben sumar **todos** los RF de tu línea base, sin repetir.

| Código | Paquete de trabajo | Criterio de terminado | Requerimientos | Responsable | Semana |
|---|---|---|---|---|:---:|
| 1.1.1 | Project Charter | `<aprobado y firmado por el patrocinador>` | — | `<nombre>` | 4–6 |
| `<1.x.x>` | `<sustantivo>` | `<cómo se sabe que está terminado>` | `<RF-xx, RNF-xx o "Todos">` | `<nombre>` | `<n>` |

## Ejemplo del caso guía

Extracto real del diccionario de la [EDT del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-04/proyecto/04-charter/edt.md) (6 entregables principales y 16 paquetes de trabajo):

| Código | Paquete de trabajo | Criterio de terminado | Requerimientos | Responsable | Semana |
|---|---|---|---|---|:---:|
| 1.1.1 | Project Charter | Aprobado y firmado por la patrocinadora | — | Bruno | 4–6 |
| 1.2.1 | Matriz de requerimientos | En línea base, sin necesidades sin cubrir | Todos | Ana | 2–3 |
| 1.4.1 | Módulo Catálogo | Pruebas aprobadas | RF-01, RF-02, RF-03 | Developers | 9–10 |
| 1.4.2 | Módulo Ventas | Pruebas aprobadas | RF-04, RF-05, RF-06, RF-11 | Developers | 10–13 |
| 1.4.3 | Módulo Reportes | Pruebas aprobadas | RF-07, RF-08, RF-12 | Developers | 13 |
| 1.4.4 | Módulo Seguridad | Pruebas aprobadas | RF-09, RF-10 | Developers | 11–13 |
| 1.5.2 | Reporte de ejecución | Todos los casos ejecutados con evidencia | Todos | Elena | 15 |
| 1.6.2 | Manual de usuario y capacitación | Un vendedor nuevo cumple RNF-04 | RNF-04 | Elena | 16 |

Fíjate en que los cuatro módulos de la rama 1.4 cubren RF-01 a RF-12 sin repetir ninguno, y en que la capacitación prometida en el enunciado del trabajo está dentro de 1.6.2.

> [!TIP]
> En la [explicación interactiva de la semana 4](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-04/) puedes desplegar esta EDT completa y ver el diccionario de cada paquete.

## Lista de verificación

- [ ] Todos los nombres son sustantivos (ninguno empieza con un verbo en infinitivo).
- [ ] Están todos los entregables del enunciado del trabajo y ninguno de los que están *fuera del alcance*.
- [ ] Los paquetes de la rama del sistema cubren todos los RF de la línea base, sin repetir.
- [ ] Cada paquete de trabajo tiene criterio de terminado, responsable y semana en el diccionario.
- [ ] El número de entregables y paquetes coincide con lo que dice la sección 5 del Charter.
- [ ] El diagrama Mermaid se ve correctamente en GitHub.
