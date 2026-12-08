# Plantilla · Guía de diagramas como código

> **Cómo usarla.** Esta guía no se copia entera: úsala como **lista de control** cada vez que escribas un diagrama en `proyecto/diagramas/<nombre>.mmd` del repositorio de tu equipo.
> Se usa desde la **semana 2** (contexto y casos de uso) y sobre todo en la **semana 14** (diagramas de diseño del documento de arquitectura).
> Cada tipo trae para qué sirve, buenas prácticas, errores típicos, un **ejemplo mínimo** en Mermaid que se dibuja en GitHub y el enlace al diagrama real del Equipo Puente en la rama [`semana-14`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-14/proyecto/diagramas).
> Ejemplo lleno del documento que reúne los diagramas: [documento de arquitectura del caso guía](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/07-arquitectura/documento-arquitectura.md).

| Campo | Valor |
|---|---|
| Archivo | `proyecto/diagramas/<tipo>-<tema>.mmd` (por ejemplo, `secuencia-venta.mmd`) |
| Primera línea | Un comentario `%% <qué muestra, semana y requerimientos o decisiones relacionados>` |
| Autor y revisor | `<quién lo escribió>` · `<quién lo revisó en el pull request>` |
| Dónde se enlaza | En la tabla de vistas del documento de arquitectura, con **para quién** es y **qué pregunta** responde |

## Reglas para todos los diagramas

1. **Una pregunta por diagrama.** Antes de dibujar, escribe en el comentario `%%` qué pregunta responde y para quién (la idea de vistas e interesados de ISO/IEC/IEEE 42010).
2. **De lo general a lo particular.** Empieza por el contexto y baja de nivel solo si alguien lo necesita (niveles del modelo C4: contexto, contenedores, componentes, código).
3. **Usa los nombres del caso.** Actores, entidades y estados con los nombres de la matriz y el diccionario de datos (`REGISTRADA`, no `Activa`; `Supervisora`, no `Usuario2`).
4. **Traza.** Si el diagrama muestra un requerimiento o una decisión, cítalo (`RF-06`, `DA-03`) en el comentario o en una nota.
5. **Mermaid sin sorpresas.** Pon entre comillas dobles las etiquetas con paréntesis, dos puntos o símbolos; usa `<br/>` para saltar de línea; en `classDiagram` y `erDiagram`, nombres sin espacios. Revisa la vista previa de GitHub antes del commit.
6. **Versiona como código.** Un `.mmd` se compara con `git diff` y se revisa en el pull request; una imagen pegada no.

> [!NOTE]
> Los nombres de los tipos de diagrama siguen el uso habitual de UML. La especificación oficial de UML todavía no está entre las [fuentes verificadas del curso](../curso/fuentes.md) (PENDIENTE); por eso esta guía no cita sus reglas de notación y se limita a buenas prácticas de uso. Mermaid tampoco implementa todos los símbolos de UML (por ejemplo, no tiene notación propia de casos de uso).

| Diagrama | Pregunta que responde | Para quién (en el caso) | Diagrama real |
|---|---|---|---|
| Casos de uso | ¿Qué hace cada actor con el sistema? | Analyst, Tester | [`casos-uso.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/casos-uso.mmd) |
| Actividades | ¿Cómo es el proceso de negocio, paso a paso? | Analyst, Tester | [`actividades-venta.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/actividades-venta.mmd) |
| Dominio | ¿Qué conceptos del negocio hay y cómo se relacionan? | Todo el equipo, patrocinadora | [`dominio.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/dominio.mmd) |
| Clases | ¿Qué responsabilidades se programarán? | Developers | [`clases.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/clases.mmd) |
| Secuencia | ¿Cómo colaboran las partes en un escenario? | Developers, Tester | [`secuencia-venta.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/secuencia-venta.mmd) |
| Estados | ¿Por qué estados pasa un objeto? | Developers, Tester | [`estados-venta.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/estados-venta.mmd) |
| Componentes | ¿Cómo se divide el software? | Developers | [`componentes.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/componentes.mmd) |
| Despliegue | ¿Dónde se ejecuta cada parte? | Quien instala, patrocinadora | [`despliegue.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/despliegue.mmd) |
| Entidad-relación | ¿Cómo se guardan los datos? | Developers | [`er.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/er.mmd) |
| Navegación | ¿Cómo se pasa de una pantalla a otra? | Usuarios, Tester | [`navegacion.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/navegacion.mmd) |

## 1. Casos de uso

**Para qué sirve:** mostrar los objetivos que cada actor cumple con el sistema y la frontera del sistema.

**Buenas prácticas**

- Un caso de uso es un **objetivo** del actor, con verbo en infinitivo: «Registrar venta», «Anular venta».
- Cada actor es un **rol** del negocio (Vendedor, Supervisora, Gerente), no una persona ni «Usuario».
- Cada caso de uso se traza a al menos un RF; cada RF a un caso de uso.

**Errores típicos**

- Casos de uso que son pantallas o pasos («Presionar Guardar», «Pantalla de login»).
- Actores que no se conectan con todo lo que hacen (en el caso, la Supervisora y el Gerente también inician sesión).
- Usar `«include»` y `«extend»` para todo, como si fuera un diagrama de flujo.

```mermaid
flowchart LR
    V(["Vendedor"])
    subgraph SIS["Sistema de Ventas"]
        CU1(["CU-01 Iniciar sesión"])
        CU2(["CU-02 Buscar producto"])
        CU3(["CU-03 Registrar venta"])
    end
    V --- CU1
    V --- CU3
    CU3 -. "«include»" .-> CU2
```

Diagrama real: [`casos-uso.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/casos-uso.mmd) (diez casos de uso, tres actores, un `«include»` y un `«extend»`).

## 2. Actividades

**Para qué sirve:** contar un proceso de negocio con sus decisiones y repeticiones, tal como lo vive la persona.

**Buenas prácticas**

- Un inicio y un fin claros; cada decisión con todas sus salidas etiquetadas («Sí», «No»).
- Hablar en el idioma del negocio: «Vendedor busca el producto», no «SELECT * FROM producto».
- Mostrar el camino de error (sin stock, producto no encontrado).

**Errores típicos**

- Mezclar lo que hace la persona con lo que hace la base de datos o el código.
- Decisiones con una sola salida o ciclos sin salida.
- Querer meter todo el sistema en un solo diagrama de actividades.

```mermaid
flowchart TD
    A(["Cliente llega a caja"]) --> B["Vendedor busca el producto"]
    B --> C{"¿Hay más productos?"}
    C -- "Sí" --> B
    C -- "No" --> D{"¿Stock suficiente?"}
    D -- "No" --> E["Ajusta la cantidad"] --> C
    D -- "Sí" --> F(["Venta registrada"])
```

Diagrama real: [`actividades-venta.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/actividades-venta.mmd) (el proceso de venta en caja, con cuatro decisiones).

## 3. Modelo de dominio

**Para qué sirve:** fijar el vocabulario del negocio: qué conceptos existen y cómo se relacionan, **sin** decisiones de implementación.

**Buenas prácticas**

- Conceptos que la patrocinadora reconoce (Venta, Producto, Cliente); atributos sin tipos de programación.
- Multiplicidades en cada asociación («1», «0..*», «0..1») y un nombre que se lea como frase («Categoria agrupa Producto»).
- Indicar de dónde salió un concepto nuevo (en el caso, Cliente llega por la SC-001).

**Errores típicos**

- Llenarlo de clases técnicas (`VentaController`, `VentaDTO`, `VentaRepository`).
- Poner métodos y tipos (`BigDecimal`): eso es el diagrama de clases de diseño.
- Olvidar las multiplicidades: «una venta tiene productos», ¿cuántos?

```mermaid
classDiagram
    direction LR
    class Venta {
        fecha
        total
        estado
    }
    class LineaDeVenta {
        cantidad
        precioUnitario
    }
    class Producto {
        nombre
        precio
        stock
    }
    Venta "1" *-- "1..*" LineaDeVenta : contiene
    LineaDeVenta "0..*" --> "1" Producto : se refiere a
```

Diagrama real: [`dominio.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/dominio.mmd) (siete conceptos del negocio).

## 4. Clases de diseño

**Para qué sirve:** mostrar las responsabilidades que se programarán: atributos con tipo, operaciones y dependencias de una parte del sistema.

**Buenas prácticas**

- Decir **qué parte** del sistema muestra (en el caso: «capa de dominio y servicio de ventas»).
- Operaciones con nombre de negocio (`descontar`, `anular`, `calcularTotal`), no solo *getters* y *setters*.
- Enumeraciones para los valores cerrados (`EstadoVenta`, `Rol`), iguales a los del diccionario de datos.

**Errores típicos**

- Dibujar todas las clases del código: nadie lo lee y queda desactualizado en una semana.
- Atributos públicos sin motivo, o relaciones sin multiplicidad.
- Que el nombre de una clase no coincida con el del dominio sin explicar por qué (`LineaDeVenta` en el dominio, `DetalleVenta` en el diseño: está bien si lo dices).

```mermaid
classDiagram
    class Venta {
        -Long id
        -EstadoVenta estado
        +calcularTotal() BigDecimal
        +anular(Usuario u, String motivo)
    }
    class EstadoVenta {
        <<enumeration>>
        REGISTRADA
        ANULADA
    }
    class Usuario {
        -String nombreUsuario
    }
    Venta --> EstadoVenta
    Venta "0..*" --> "1" Usuario : vendedor
```

Diagrama real: [`clases.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/clases.mmd) (siete clases, dos enumeraciones y `VentaService`).

## 5. Secuencia

**Para qué sirve:** mostrar cómo colaboran el actor y las partes del sistema, en orden, durante **un** escenario.

**Buenas prácticas**

- Un escenario por diagrama, con nombre: «registrar una venta», no «el sistema».
- Mostrar el camino de error con `alt`/`else` o terminar el flujo con `break` cuando corresponde.
- Numerar los mensajes (`autonumber`) para poder citarlos en una revisión o en un caso de prueba.

**Errores típicos**

- Querer mostrar todos los caminos en un solo diagrama.
- Que el camino de error **siga** como si nada hubiera pasado (por ejemplo, revertir la transacción y después guardar la venta).
- Participantes que no aparecen en la vista de componentes.

```mermaid
sequenceDiagram
    autonumber
    actor V as Vendedor
    participant API as API de ventas
    participant BD as Base de datos
    V->>API: Confirmar venta
    API->>BD: Inicia la transacción
    API->>BD: Lee el stock
    break stock insuficiente
        API->>BD: Revierte
        API-->>V: Stock insuficiente
    end
    API->>BD: Descuenta el stock y guarda la venta
    API->>BD: Confirma
    API-->>V: Venta registrada
```

Diagrama real: [`secuencia-venta.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/secuencia-venta.mmd) (cinco participantes; muestra DA-03 y DA-04). El documento de arquitectura incluye además una versión corta en su sección 3.1.

## 6. Estados

**Para qué sirve:** mostrar el ciclo de vida de **un** objeto: sus estados, los eventos que lo hacen cambiar y las reglas de cada transición.

**Buenas prácticas**

- Estados como **situaciones** (`Registrada`, `Anulada`), transiciones como **eventos** («anula con motivo»).
- Un estado inicial y, si aplica, uno o más finales.
- Coherencia con la base de datos: si un estado no se guarda (por ejemplo, `EnEdicion`), dilo.

**Errores típicos**

- Confundir estados con acciones («Guardando», «Validando»).
- Transiciones sin evento ni condición.
- Estados que no coinciden con los valores permitidos en el diccionario de datos.

```mermaid
stateDiagram-v2
    [*] --> Registrada: confirma la venta
    Registrada --> Anulada: supervisora anula con motivo
    Anulada --> [*]
    note right of Anulada
        Devuelve el stock (RF-06)
    end note
```

Diagrama real: [`estados-venta.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/estados-venta.mmd) (estados `EnEdicion`, `Registrada` y `Anulada`).

## 7. Componentes

**Para qué sirve:** mostrar cómo se divide el software en partes con responsabilidades claras y quién depende de quién (niveles 2 y 3 del modelo C4).

**Buenas prácticas**

- Cada componente con un nombre y su responsabilidad entre paréntesis.
- Flechas en el sentido de la dependencia («Ventas usa Catálogo») y, si cruzan la red, con el protocolo («HTTPS + JSON»).
- Si mezclas niveles C4 (contenedores y componentes), dilo en el comentario.

**Errores típicos**

- Flechas sin sentido claro o dependencias circulares.
- Un componente «Utilidades» o «Común» del que depende todo.
- Que una decisión del documento no se vea en el diagrama (si la caché se invalida al vender, ¿qué componente lo hace?).

```mermaid
flowchart LR
    FE["Aplicación web"]
    subgraph API["API"]
        VEN["Ventas<br/>(registro, anulación)"]
        CAT["Catálogo<br/>(productos, stock)"]
    end
    BD[("Base de datos")]
    FE -- "HTTPS + JSON" --> VEN
    VEN --> CAT
    VEN --> BD
    CAT --> BD
```

Diagrama real: [`componentes.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/componentes.mmd) (navegador, cinco módulos de la API, base de datos y caché; muestra DA-01, DA-02 y DA-06).

## 8. Despliegue

**Para qué sirve:** mostrar en qué equipos físicos o virtuales se ejecuta cada parte, cómo se comunican y cómo se respaldan.

**Buenas prácticas**

- Dibujar los **dispositivos reales** (en el caso: PC de caja, tableta, mini PC en la trastienda).
- Indicar la red («Red local (Wi-Fi/cable)») y el respaldo («Respaldo diario» a un disco externo).
- Que el número de equipos coincida con los requerimientos (cajas, usuarios simultáneos).

**Errores típicos**

- Olvidar la red, el respaldo o la tableta.
- Confundir el despliegue con los componentes: aquí importa **dónde** corre, no **qué** hace.
- Llamar «contenedor» a cosas distintas sin aclarar si es un contenedor de Docker o un contenedor del modelo C4.

```mermaid
flowchart TB
    subgraph Caja["PC de caja"]
        N1["Navegador"]
    end
    subgraph Servidor["Servidor en el local"]
        B["Backend (API)"]
        D[("Base de datos")]
    end
    N1 -- "Red local" --> B
    B --> D
    D -. "Respaldo diario" .-> U[("Disco externo")]
```

Diagrama real: [`despliegue.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/despliegue.mmd) (mini PC con Docker Compose y cuatro contenedores; muestra DA-05).

## 9. Entidad-relación

**Para qué sirve:** mostrar las tablas, sus claves y las cardinalidades de sus relaciones; el detalle de cada columna va en el **diccionario de datos**.

**Buenas prácticas**

- Claves primarias (`PK`), foráneas (`FK`) y únicas (`UK`) marcadas.
- Cardinalidades que se lean como frase: «una VENTA contiene uno o más DETALLE_VENTA».
- Si dos tablas se relacionan dos veces, nombra cada relación (en el caso, USUARIO registra y anula ventas).

**Errores típicos**

- Cardinalidades que no coinciden con el diccionario (una FK «opcional» dibujada como obligatoria).
- Relaciones de muchos a muchos sin tabla intermedia.
- Tablas sin requerimiento que las justifique.

```mermaid
erDiagram
    VENTA ||--|{ DETALLE_VENTA : contiene
    PRODUCTO ||--o{ DETALLE_VENTA : "se vende en"
    VENTA {
        number id PK
        varchar estado
    }
    DETALLE_VENTA {
        number id PK
        number venta_id FK
        number producto_id FK
        number precio_unitario
    }
    PRODUCTO {
        number id PK
        number stock
    }
```

Diagrama real: [`er.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/er.mmd) (seis tablas) y su [diccionario de datos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/07-arquitectura/diccionario-datos.md).

## 10. Navegación

**Para qué sirve:** mostrar cómo se pasa de una pantalla a otra y qué pantallas ve cada rol.

**Buenas prácticas**

- Empezar en el inicio de sesión y pasar por el menú principal.
- Distinguir las pantallas que solo ve un rol (con color o con una nota) y explicar la leyenda.
- Una pantalla por nodo, con el nombre que verá el usuario.

**Errores típicos**

- Pantallas sin salida o a las que no se llega desde ningún lado.
- Mostrar una opción a un rol que no puede usarla (contradice RF-10).
- Colores sin leyenda: nadie sabe qué significa el amarillo.

```mermaid
flowchart LR
    L["Inicio de sesión"] --> M["Menú principal<br/>(según el rol)"]
    M --> V["Nueva venta"]
    M --> H["Historial de ventas"]
    H --> HA["Anular venta<br/>(solo supervisión)"]
    V --> VR["Venta registrada"]
```

Diagrama real: [`navegacion.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/diagramas/navegacion.mmd) (quince pantallas; colorea las de administración y supervisión).

## Ejemplo del caso guía

El Equipo Puente agregó nueve diagramas en un solo commit de la rama `semana-14` (*Modela el sistema con nueve diagramas como código*) y los enlazó en la tabla de vistas de su documento de arquitectura. Cada archivo empieza con un comentario que dice qué muestra:

```text
%% Diagrama de secuencia: registrar una venta (HU-04 y HU-05; RNF-05 operación atómica)
%% Vista de componentes (estilo C4, nivel 2 y 3)
%% Vista de despliegue en el minimarket (DA-05)
%% Modelo entidad-relación (semana 14); detalle en 07-arquitectura/diccionario-datos.md
```

Extracto de la tabla de vistas del [documento de arquitectura](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-14/proyecto/07-arquitectura/documento-arquitectura.md):

| Vista | Diagrama | Para quién | Pregunta que responde |
|---|---|---|---|
| Comportamiento | `secuencia-venta.mmd` · `estados-venta.mmd` | Developers, Tester | ¿Cómo se registra una venta y qué estados tiene? |
| Despliegue | `despliegue.mmd` | Carla (instalación), Rosa | ¿Dónde se ejecuta cada parte? |
| Datos | `er.mmd` · Diccionario de datos | Developers | ¿Cómo se guardan los datos? |

Fuentes: Brown, S. (s. f.). *The C4 model for visualising software architecture*; ISO/IEC/IEEE 42010:2022, *Architecture description*; Washizaki, H. (Ed.). (2024). *SWEBOK Guide* v4.0 (áreas *Software Architecture* y *Software Design*). Referencias completas en [fuentes verificadas](../curso/fuentes.md).

## Lista de verificación

- [ ] Cada `.mmd` empieza con un comentario `%%` que dice qué muestra y a qué requerimientos o decisiones se refiere.
- [ ] Cada diagrama responde **una** pregunta y aparece en la tabla de vistas con **para quién** es.
- [ ] Los nombres (actores, entidades, estados, roles) son los de la matriz y el diccionario de datos.
- [ ] El dominio no tiene clases técnicas; el diagrama de clases dice qué parte del sistema muestra.
- [ ] Los diagramas de secuencia y actividades muestran el camino de error y este no continúa como si nada.
- [ ] El ER coincide con el diccionario de datos (claves, opcionalidad, cardinalidades).
- [ ] El despliegue tiene la cantidad real de dispositivos, la red y el respaldo.
- [ ] Todos los diagramas se dibujan sin errores en la vista previa de GitHub.
