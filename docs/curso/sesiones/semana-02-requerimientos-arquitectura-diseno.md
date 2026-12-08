# Semana 2 · SWEBOK: Requerimientos, Arquitectura y Diseño

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 1. Cuerpo de Conocimiento de Ingeniería de Software | 2 de 16 | 22/03–28/03/2027 | [`semana-01`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-01) | [`semana-02`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-02) | 4 h académicas (2 h teoría + 2 h práctica) + 2 h autónomas |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Pronto para oír

**Lectura:** Santiago 1:19

**Idea central del pasaje:** Santiago aconseja un orden sencillo para las relaciones: escuchar con rapidez, hablar con calma y no dejarse llevar por el enojo. Quien escucha primero entiende mejor y se equivoca menos.

La mayoría de los proyectos de software que fracasan no lo hacen por un error de programación, sino porque el equipo construyó con mucho esfuerzo algo que nadie había pedido. Levantar requerimientos es, ante todo, un ejercicio de escucha. Cuando la gerente del minimarket dice «quiero que el sistema sea rápido», el ingeniero apurado ya está pensando en la base de datos; el ingeniero que escucha pregunta: «¿rápido para quién, en qué momento, cuántos segundos?». Ser «pronto para oír» significa resistir la tentación de proponer la solución antes de entender el problema. Significa también escuchar al vendedor que atiende la caja, y no solo al jefe. Escuchar así es una forma de respeto: le dices a la otra persona que su experiencia vale. Y es, además, la técnica de ingeniería más barata que existe, porque un malentendido corregido en una entrevista cuesta minutos y el mismo malentendido descubierto en producción cuesta semanas.

**Para dialogar:** Recuerda una vez en que respondiste antes de entender la pregunta. ¿Qué te costó?

**Aplicación práctica:** En la entrevista de esta semana, por cada requerimiento que anotes, haz al menos una pregunta de aclaración antes de escribir la versión final.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Al terminar la sesión, tu equipo tendrá **tres artefactos** nuevos en su repositorio:

1. El **registro de la entrevista** con el usuario o patrocinador de tu organización: preguntas, respuestas y observaciones.
2. El **enunciado del problema de negocio**: qué problema resuelve el sistema, a quién afecta, qué necesidades hay detrás y qué queda fuera del alcance.
3. La **matriz de requerimientos** funcionales y no funcionales, priorizados con MoSCoW, con criterio de aceptación y **trazados a las necesidades**.

Como apoyo, dibujarás dos diagramas sencillos como código: el **diagrama de contexto** y el **diagrama de casos de uso**. Todo esto alimenta el Project Charter de la Unidad 1: sin un problema claro y unos requerimientos verificables no hay alcance que planificar.

## 🔥 Reto de arranque

Lee esta frase. La dijo de verdad la patrocinadora del caso guía en su entrevista (pregunta 8):

> **"Que sea rápido y fácil de usar."**

En grupos de tres, durante **5 minutos**:

1. Imagina que eres quien probará el sistema al final del semestre. ¿Cómo decides si el sistema **cumple** o **no cumple** esa frase?
2. Escribe **dos** versiones de la frase que alguien pueda comprobar con un cronómetro o con una prueba, sin discutir opiniones.
3. ¿Qué preguntas le harías a la patrocinadora para completar tus versiones? (¿rápido para quién?, ¿rápido haciendo qué?, ¿con cuántas cajas a la vez?)

> [!NOTE]
> Acabas de hacer **ingeniería de requerimientos**: convertir un deseo en un enunciado **verificable**. El Equipo Puente partió esta frase en dos requerimientos no funcionales, RNF-03 y RNF-04. Al final del taller compararás tu versión con la suya.

## 🗺️ Ruta de la sesión

<!-- gen:ruta -->
| Bloque | Duración | Reloj |
|---|:---:|:---:|
| Meditación y reto de arranque | 15 min | 0:00 – 0:15 |
| Teoría en corto + explicación interactiva | 60 min | 0:15 – 1:15 |
| Taller guiado sobre el caso | 60 min | 1:15 – 2:15 |
| Ahora tu proyecto | 50 min | 2:15 – 3:05 |
| Dinámica de equipo | 25 min | 3:05 – 3:30 |
| Retos por niveles | 15 min | 3:30 – 3:45 |
| Autoevaluación y cierre | 15 min | 3:45 – 4:00 |
<!-- /gen:ruta -->

## 📚 Teoría en corto

Hoy recorres las tres primeras áreas de SWEBOK v4.0: **KA 1 Software Requirements**, **KA 2 Software Architecture** (nueva en la v4) y **KA 3 Software Design**. El peso de la sesión está en requerimientos; arquitectura y diseño se presentan para que veas a dónde van los requerimientos (las retomarás en la semana 14).

### Requerimientos (KA 1)

**Un requerimiento es una condición o capacidad que el software debe cumplir** para resolver un problema o satisfacer una necesidad de alguien. No describe *cómo* se programa, sino *qué* debe lograr el sistema y bajo qué condiciones.

**Hay dos grandes tipos:**

| Tipo | Pregunta que responde | Ejemplo del caso guía |
|---|---|---|
| **Funcional (RF)** | ¿Qué debe **hacer** el sistema? | RF-05: Descontar el stock al registrar una venta y rechazarla si algún producto no tiene stock suficiente |
| **No funcional (RNF)** | ¿Con qué **calidad o restricción** debe hacerlo? (rendimiento, seguridad, usabilidad, integridad, compatibilidad…) | RNF-03: Registrar una venta responde en 2 segundos o menos (percentil 95) con 5 cajas simultáneas |

Un truco: si puedes escribirlo como "el usuario *hace* X y el sistema *responde* Y", suele ser funcional. Si describe *cuán bien*, *cuán rápido*, *cuán seguro* o *en qué entorno*, suele ser no funcional.

**Un buen requerimiento se puede verificar.** La norma ISO/IEC/IEEE 29148:2018 (ingeniería de requerimientos) describe las características de un requerimiento bien escrito. En el curso nos quedamos con las que más fallan en los proyectos de estudiantes:

<!-- PENDIENTE: contrastar la lista de características con el texto de la norma ISO/IEC/IEEE 29148:2018 (de pago); la lista completa de la edición 2018 es: necesario, apropiado, no ambiguo, completo, singular, factible, verificable, correcto y conforme. -->

| Característica | Qué significa | Señal de alarma |
|---|---|---|
| **Necesario** | Si lo quitas, falta algo que alguien necesita | No puedes decir qué necesidad lo justifica |
| **No ambiguo** | Solo se puede entender de una manera | Palabras como "rápido", "fácil", "amigable", "etc." |
| **Singular** | Expresa una sola cosa | Muchos "y" que mezclan funciones distintas |
| **Factible** | Se puede construir con el tiempo y la tecnología disponibles | "El sistema nunca fallará" |
| **Verificable** | Existe una prueba que dice *sí cumple* o *no cumple* | No hay número, condición ni criterio de aceptación |

Además, el **conjunto** de requerimientos debe ser **trazable**: cada requerimiento apunta a la necesidad que lo origina (y a la fuente que lo pidió), y cada necesidad está cubierta por al menos un requerimiento. Esa doble relación es la **trazabilidad necesidad → requerimiento**, y más adelante se extiende a casos de prueba y cambios.

**Los requerimientos se obtienen, no se inventan.** Las técnicas de obtención (*elicitation*) más usadas en un proyecto pequeño son:

| Técnica | Para qué sirve | En el caso guía |
|---|---|---|
| **Entrevista** (semiestructurada) | Conocer objetivos, problemas y reglas del negocio de boca del interesado | 8 preguntas a Rosa, la patrocinadora |
| **Observación** | Ver cómo se trabaja de verdad (lo que la gente hace, no lo que dice que hace) | 30 minutos mirando la caja en el turno de tarde |
| Revisión de documentos | Entender formularios, listas de precios y reportes existentes | La lista de precios impresa con correcciones a mano |
| Taller o lluvia de ideas | Poner de acuerdo a varios interesados a la vez | Lo usarás en la dinámica de hoy |

**Priorizar con MoSCoW.** No todo pesa igual. La técnica MoSCoW clasifica cada requerimiento en:

- **Must** (imprescindible): sin esto el sistema no sirve.
- **Should** (importante): duele no tenerlo, pero hay una alternativa temporal.
- **Could** (deseable): mejora la experiencia si sobra tiempo.
- **Won't** (no en esta versión): se acuerda explícitamente que no entra ahora.

**El proceso de requerimientos tiene cinco actividades** que se repiten a lo largo del proyecto (el curso las resume así a partir de la KA 1):

```mermaid
flowchart LR
    O["1. Obtener<br/>entrevista, observación"] --> A["2. Analizar<br/>necesidades, conflictos,<br/>ambigüedades"]
    A --> E["3. Especificar<br/>matriz con ID, tipo,<br/>prioridad y criterio"]
    E --> V["4. Validar<br/>¿es lo que el negocio<br/>necesita?"]
    V --> G["5. Gestionar y trazar<br/>necesidad → requerimiento,<br/>cambios controlados"]
    G -. "nuevas necesidades<br/>o cambios" .-> O
```

### Arquitectura (KA 2) y Diseño (KA 3)

**La arquitectura son las decisiones estructurales de alto nivel**: qué partes grandes tiene el sistema, cómo se comunican y por qué se eligió esa organización. Para el Sistema de Ventas, el mapa SWEBOK del equipo ya anticipó tres piezas: un **cliente web**, una **API REST** y una **base de datos**. Esas decisiones se justifican con los requerimientos: por ejemplo, RNF-03 (5 cajas simultáneas en 2 s o menos) obliga a que todas las cajas trabajen contra una misma base de datos central, y RNF-05 (venta y stock juntos o nada) exige transacciones en esa base de datos. La norma ISO/IEC/IEEE 42010:2022 trata la descripción de arquitecturas; la usarás en la semana 14.

**El diseño descompone cada parte en elementos más pequeños** y define cómo colaboran: módulos (catálogo, ventas, reportes, seguridad), clases como `Venta` y `DetalleVenta`, tablas y mensajes. Si la arquitectura dice *"hay una API"*, el diseño dice *"la API tiene estos recursos y estas clases los atienden"*.

**Dos diagramas conectan requerimientos con arquitectura y diseño:**

- El **diagrama de contexto** muestra el sistema como una **caja negra** y a quién intercambia información con él. Fija la frontera: lo que está dentro se construye; lo que está fuera, no.
- El **diagrama de casos de uso** (UML) muestra los **actores** y los **objetivos** que cada uno logra con el sistema. Cada caso de uso se apoya en uno o más requerimientos funcionales.

```mermaid
flowchart TB
    N["Necesidad<br/>N-02: conocer el stock real"] --> R["Requerimiento<br/>RF-05: descontar stock al vender"]
    R --> CU["Caso de uso<br/>CU-03: Registrar venta"]
    R --> AR["Arquitectura<br/>API REST + base de datos central"]
    AR --> D["Diseño<br/>Venta, DetalleVenta, Producto.stock"]
    R --> P["Prueba (semana 15)<br/>stock 2, venta de 3 → rechazada"]
```

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 2:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-02/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-02/index.html`](../../interactivo/semana-02/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

Sigues con el **Sistema de Ventas del Minimarket El Puente** (organización ficticia). Esta semana el Equipo Puente entrevistó a la patrocinadora, escribió el problema de negocio, armó la matriz de requerimientos y dibujó dos diagramas. Todo está en la rama `semana-02`.

```bash
git switch semana-02
git diff semana-01 semana-02 --stat -- proyecto
ls proyecto/02-requerimientos proyecto/diagramas
```

### Bloque A · Obtener: la entrevista y la observación

Abre [`proyecto/02-requerimientos/entrevista-01.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-02/proyecto/02-requerimientos/entrevista-01.md).

- [ ] Fíjate en el encabezado: el equipo combinó **dos técnicas** (entrevista semiestructurada y observación de la caja durante 30 minutos) y repartió roles: Ana conduce y Elena toma notas.
- [ ] Lee las ocho preguntas. Cada una apunta a algo distinto del negocio:

  | # | Pregunta | Qué buscaba el equipo |
  |:---:|---|---|
  | 1 | ¿Cómo registran hoy una venta? | La situación actual |
  | 2 | ¿Qué problema le preocupa más? | El dolor principal ("No sé cuánto tengo en el almacén") |
  | 5 | ¿Quiénes usarían el sistema? | Los interesados y los futuros roles |
  | 6 | ¿Qué no debería poder hacer un vendedor? | Reglas de seguridad |
  | 7 | ¿Cuántas cajas atienden a la vez? | Datos para un requerimiento de rendimiento (hasta 3 hoy, 2 más el próximo año) |

- [ ] Ahora lee las **observaciones en caja**. Ninguna de ellas la dijo la patrocinadora: el equipo las **vio**.
  - Una venta de 6 productos tomó **3 min 40 s** con doble suma en calculadora.
  - La lista de precios impresa tiene correcciones a mano.
  - Una devolución se tachó en el cuaderno **sin registrar quién ni por qué**.

> [!IMPORTANT]
> **Punto de control A.** Explica con un ejemplo del caso por qué la observación aporta algo que la entrevista no da. (Pista: la gerente nunca dijo que las anulaciones no tuvieran responsable; el equipo lo vio en el cuaderno.)

### Bloque B · Analizar: del problema a las necesidades

Abre [`proyecto/02-requerimientos/problema.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-02/proyecto/02-requerimientos/problema.md).

- [ ] Lee el **enunciado del problema**. Tiene cuatro piezas que puedes reutilizar en tu proyecto:

  | Elemento | Descripción en el caso guía |
  |---|---|
  | **El problema de** | registrar las ventas a mano y sin control de stock |
  | **afecta a** | la gerente, la supervisora y los vendedores del minimarket |
  | **cuyo impacto es** | errores de cálculo en caja, cierres de 40 minutos que no cuadran, productos agotados sin aviso y compras decididas "a ojo" |
  | **una solución exitosa sería** | un sistema web que registre cada venta con sus productos, calcule los totales, descuente el stock al instante, controle qué puede hacer cada usuario y muestre cuánto se vende por día y por producto |

- [ ] Revisa las **cinco necesidades**. Cada una tiene una **evidencia** que sale de la entrevista o de la observación:

  | ID | Necesidad | Evidencia |
  |---|---|---|
  | N-01 | Registrar ventas rápido y sin errores de cálculo | Venta de 6 productos en 3 min 40 s con doble suma manual |
  | N-02 | Conocer el stock real de cada producto | "Me entero de que se acabó cuando un cliente lo pide" |
  | N-03 | Saber cuánto se vende por día y qué productos se venden más | Pedido explícito de la gerente para decidir compras |
  | N-04 | Controlar quién hace qué (anulaciones, precios) | Anulación tachada sin registro de quién ni por qué |
  | N-05 | Mantener ordenado el catálogo de productos y precios | Lista impresa con correcciones a mano |

- [ ] Ubica la sección **Fuera del alcance**: facturación electrónica ante la SUNAT, compras a proveedores y venta en línea. Decir qué **no** se hará también es analizar.

> [!IMPORTANT]
> **Punto de control B.** Una necesidad describe un **problema del negocio**, no una pantalla. ¿Por qué "N-02: Conocer el stock real" es una necesidad y "un botón de stock en la pantalla de ventas" no lo es?

### Bloque C · Especificar: la matriz de requerimientos

Abre [`matriz-requerimientos.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-02/proyecto/02-requerimientos/matriz-requerimientos.md) y su fuente de datos [`matriz-requerimientos.csv`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-02/proyecto/02-requerimientos/matriz-requerimientos.csv).

- [ ] Observa que el **CSV es la fuente** y el `.md` es su **vista legible**. El CSV tiene diez columnas:

  ```text
  id,requerimiento,tipo,categoria,prioridad,fuente,necesidad,criterio_aceptacion,estado,version
  ```

  Con el CSV puedes ordenar, filtrar y contar con una hoja de cálculo o un script; el `.md` es lo que lee la patrocinadora en GitHub.

- [ ] Lee una fila completa y nombra cada campo:

  | ID | Requerimiento | Categoría | Prioridad | Fuente | Necesidad | Criterio de aceptación |
  |---|---|---|---|---|---|---|
  | **RF-05** | Descontar el stock al registrar una venta y rechazarla si algún producto no tiene stock suficiente | Ventas | Must | Entrevista 01 (P2) | N-02 | Con stock 2 y una venta de 3 unidades, la venta se rechaza y el stock sigue en 2 |

  El **criterio de aceptación** es lo que hace verificable al requerimiento: describe una situación concreta y su resultado esperado.

- [ ] Compara el requerimiento ambiguo con su reformulación:

  | ❌ Lo que dijo la patrocinadora (P8) | ✅ Lo que quedó en la matriz |
  |---|---|
  | "Que sea **rápido**…" | **RNF-03** · Rendimiento · Must: Registrar una venta responde en 2 segundos o menos (percentil 95) con 5 cajas simultáneas. *Criterio:* prueba con 5 usuarios simultáneos: 95 % de las ventas en 2 s o menos. |
  | "…y **fácil de usar**" | **RNF-04** · Usabilidad · Should: Un vendedor nuevo, tras 15 minutos de capacitación, registra una venta de 3 productos en 2 minutos o menos. *Criterio:* prueba con un vendedor que no usó el sistema: 2 min o menos. |

  Fíjate en de dónde salieron los números: las **5 cajas** vienen de la pregunta 7 (3 hoy + 2 el próximo año) y los **2 minutos** se comparan con los **3 min 40 s** observados en caja.

- [ ] Cuenta los tipos y prioridades. El resumen de la matriz dice: **10 funcionales y 6 no funcionales; 11 con prioridad Must**. Verifícalo tú mismo en el CSV:

  | Prioridad | Funcionales | No funcionales | Total |
  |---|:---:|:---:|:---:|
  | Must | 8 (RF-01 a RF-05, RF-07, RF-09, RF-10) | 3 (RNF-01, RNF-03, RNF-05) | 11 |
  | Should | 2 (RF-06, RF-08) | 2 (RNF-02, RNF-04) | 4 |
  | Could | 0 | 1 (RNF-06) | 1 |
  | Won't | 0 | 0 | 0 |

  No hay ningún *Won't* en la matriz: lo que no entra en esta versión quedó en la sección **Fuera del alcance** del problema de negocio. Ambas formas son válidas; lo importante es que quede escrito.

  > [!TIP]
  > Puedes contar sin abrir una hoja de cálculo: `git show semana-02:proyecto/02-requerimientos/matriz-requerimientos.csv | grep -c ",Must,"` devuelve 11.
- [ ] Busca los requerimientos que vienen del **equipo** y no de la patrocinadora: RNF-01 (contraseñas con hash), RNF-02 (sesión de 30 minutos) y RNF-05 (venta y stock en una operación atómica). Un buen analista también aporta requerimientos que el cliente no sabe pedir, y anota esa fuente con honestidad.

> [!IMPORTANT]
> **Punto de control C.** Toma **RF-07** ("Consultar las ventas de un rango de fechas con su total") y responde: ¿qué tipo es?, ¿qué prioridad tiene?, ¿qué necesidad cubre? y ¿cómo lo probarías? (Respuesta: funcional, Must, N-03; con una venta anulada en el rango, el total no la incluye.)

### Bloque D · Validar y trazar: la cuadrícula de trazabilidad

Al final de la matriz está la **cuadrícula necesidad × requerimiento**. Este es un extracto:

| Requerimiento | N-01 | N-02 | N-03 | N-04 | N-05 |
|---|:---:|:---:|:---:|:---:|:---:|
| RF-02 |  | ● |  |  | ● |
| RF-06 |  | ● |  | ● |  |
| RF-07 |  |  | ● |  |  |
| RNF-03 | ● |  |  |  |  |
| RNF-05 |  | ● |  |  |  |
| **Cobertura (16 requerimientos)** | 5 | 4 | 2 | 5 | 2 |

- [ ] Lee la cuadrícula **por columnas**: ¿alguna necesidad tiene cobertura 0? Si así fuera, el sistema no resolvería parte del problema.
- [ ] Léela **por filas**: ¿algún requerimiento no tiene ninguna ●? Si así fuera, nadie lo pidió y es candidato a salir (o falta una necesidad).
- [ ] Observa que un requerimiento puede cubrir **varias** necesidades: RF-06 (anular venta) repone stock (N-02) y registra quién anuló (N-04).
- [ ] Ubica en la entrevista el **acuerdo de validación**: el equipo presentará la matriz a la patrocinadora el **25/03/2027** para que la valide. Validar es preguntar *"¿es esto lo que necesitas?"* antes de construir.

> [!IMPORTANT]
> **Punto de control D.** N-03 y N-05 tienen la cobertura más baja (2). ¿Es un problema? Argumenta. (No necesariamente: la cobertura no se mide por cantidad, sino porque cada necesidad quede resuelta. Lo grave es una necesidad con 0.)

### Bloque E · Arquitectura y diseño: contexto y casos de uso

Abre los dos diagramas como código Mermaid: [`proyecto/diagramas/contexto.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-02/proyecto/diagramas/contexto.mmd) y [`proyecto/diagramas/casos-uso.mmd`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-02/proyecto/diagramas/casos-uso.mmd).

- [ ] El **diagrama de contexto** pone al Sistema de Ventas como caja negra y muestra qué intercambia con cada usuario:

  ```mermaid
  flowchart LR
      G(["👤 Gerente<br/>(ADMIN)"])
      S(["👤 Supervisora<br/>(SUPERVISOR)"])
      V(["👤 Vendedor<br/>(VENDEDOR)"])
      SV["🖥️ Sistema de Ventas<br/>Minimarket El Puente"]
      G -- "catálogo, precios, usuarios, reportes" --> SV
      S -- "anulaciones, reportes del día" --> SV
      V -- "ventas, búsqueda de productos" --> SV
      SV -- "total de la venta, stock disponible" --> V
      SV -- "ventas por fecha, más vendidos" --> G
  ```

- [ ] En el **diagrama de casos de uso**, cuenta los ocho casos (CU-01 a CU-08) y empareja cada uno con su requerimiento. Por ejemplo: CU-03 Registrar venta ↔ RF-04 y RF-05; CU-04 Anular venta ↔ RF-06; CU-05 Consultar ventas por fecha ↔ RF-07.
- [ ] Observa la relación `«include»`: registrar una venta **siempre** incluye buscar un producto (CU-03 → CU-02).
- [ ] Mermaid no tiene notación UML de casos de uso: el equipo la aproximó con óvalos y un `subgraph` como frontera, y lo dejó escrito en un comentario del archivo. Documentar las limitaciones de una herramienta es parte del oficio.
- [ ] Vuelve a la arquitectura: el contexto muestra **tres tipos de usuarios** que trabajan a la vez desde varias cajas. Por eso el sistema es **web** (un cliente en cada caja) y habla con **una API** que usa **una base de datos** central.

> [!IMPORTANT]
> **Punto de control E.** Elige un caso de uso del diagrama que **no** tenga un requerimiento funcional claro en la matriz. ¿Qué harías? (Pista: busca CU-08 Gestionar usuarios y roles. Un hallazgo así se registra y se resuelve con control de cambios, que verás la próxima semana.)

## 🚀 Ahora tu proyecto

Repite el taller con **tu proyecto**. Necesitas haber hablado con al menos una persona real de tu organización.

- [ ] **1. Prepara la entrevista.** Crea `proyecto/02-requerimientos/` y copia la [plantilla de especificación de requerimientos](../../plantillas/especificacion-requerimientos.md); usa su guion de preguntas (mínimo 8) y reparte los roles: quien conduce y quien anota.
- [ ] **2. Entrevista y observa.** Registra preguntas, respuestas literales importantes y, si puedes, 20–30 minutos de observación del trabajo real. Guárdalo en `proyecto/02-requerimientos/entrevista-01.md`.
- [ ] **3. Escribe el problema de negocio** con la [plantilla del problema de negocio](../../plantillas/problema-negocio.md): enunciado de cuatro piezas, de 3 a 6 necesidades con evidencia, interesados y fuera del alcance.
- [ ] **4. Arma la matriz** con la [plantilla de la matriz de requerimientos](../../plantillas/matriz-requerimientos.md): primero el CSV (`matriz-requerimientos.csv`) y luego su vista `.md`. Mínimo 8 RF y 4 RNF, cada uno con prioridad MoSCoW, fuente, necesidad y criterio de aceptación.
- [ ] **5. Caza ambigüedades.** Busca en tu matriz las palabras "rápido", "fácil", "amigable", "intuitivo", "etc." y reformula cada caso con un número o una condición. Puedes revisarla con el simulador de la explicación interactiva.
- [ ] **6. Traza.** Completa la cuadrícula necesidad × requerimiento: ninguna necesidad en 0 y ningún requerimiento sin necesidad.
- [ ] **7. Dibuja** `proyecto/diagramas/contexto.mmd` y `proyecto/diagramas/casos-uso.mmd` con Mermaid.
- [ ] **8. Agenda la validación** con tu patrocinador y anótala en los acuerdos de la entrevista.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo |
|---|---|
| `proyecto/02-requerimientos/entrevista-01.md` | Fecha, técnica(s), entrevistado, 8 o más preguntas con respuesta, observaciones y acuerdos |
| `proyecto/02-requerimientos/problema.md` | Enunciado de cuatro piezas, necesidades N-xx con evidencia, interesados y fuera del alcance |
| `proyecto/02-requerimientos/matriz-requerimientos.csv` | Fuente de la matriz con las 10 columnas |
| `proyecto/02-requerimientos/matriz-requerimientos.md` | Vista legible: RF, RNF y cuadrícula de trazabilidad con fila de cobertura |
| `proyecto/diagramas/contexto.mmd` y `casos-uso.mmd` | Diagramas como código Mermaid |

## 🤝 Dinámica de equipo: "El cazador de ambigüedades" (25 min)

**Objetivo:** que todo el equipo aprenda a detectar y reformular requerimientos ambiguos, y que la matriz no dependa de una sola persona.

| Rol | Quién | Qué hace |
|---|---|---|
| Patrocinador simulado | 1 integrante | Responde como el cliente: con frases vagas al principio, más concreto si le preguntan bien |
| Entrevistadores | 2 integrantes | Hacen preguntas abiertas y de seguimiento ("¿cuánto?", "¿quién?", "¿cuándo?") |
| Cazador | 1 integrante | Levanta la mano cada vez que oye una palabra ambigua y la anota |
| Relator | 1 integrante | Escribe en vivo la reformulación verificable de cada frase cazada |

1. **(3 min)** El patrocinador simulado lee en voz alta tres deseos vagos de su organización (por ejemplo: "que sea seguro", "que no se cuelgue", "que los reportes salgan bien").
2. **(10 min)** Los entrevistadores preguntan hasta poder escribir un número o una condición para cada deseo. El cazador interrumpe cada vez que escucha "rápido", "fácil", "bonito", "etc.", "muchos" o "siempre".
3. **(7 min)** El relator lee sus reformulaciones; el equipo decide para cada una el tipo (RF o RNF), la prioridad MoSCoW y la necesidad que cubre.
4. **(5 min)** Agreguen las reformulaciones a la matriz del proyecto y anoten como fuente "Taller de equipo".

> [!TIP]
> Roten los roles si hacen la dinámica otra vez con su patrocinador real. Quien hizo de cazador suele convertirse en el mejor revisor de la matriz.

## 🆘 ¿Te atascaste?

<details>
<summary><b>No conseguimos una entrevista con nadie de la organización</b></summary>

Escribe hoy mismo a tu contacto proponiendo **dos horarios** y una duración corta (30–45 min). Mientras tanto, usa la **observación** (ir como cliente, mirar el proceso) y la **revisión de documentos** (formularios, boletas, reportes). Anota en la matriz la fuente real de cada requerimiento: nunca pongas "Entrevista" si no la hubo.
</details>

<details>
<summary><b>No sé si un requerimiento es funcional o no funcional</b></summary>

Pregúntate si describe una **acción** del sistema (registrar, buscar, anular, calcular, mostrar → funcional) o una **cualidad** de esa acción (en cuántos segundos, para cuántos usuarios, con qué seguridad, en qué navegador → no funcional). RF-09 "Iniciar y cerrar sesión" es funcional; RNF-02 "La sesión expira tras 30 minutos" es no funcional, aunque ambos sean de seguridad.
</details>

<details>
<summary><b>Nuestros requerimientos parecen una lista de pantallas</b></summary>

Cambia "Pantalla de productos" por lo que el usuario logra: "Registrar, editar, listar y eliminar productos con nombre, precio, stock y categoría" (RF-02). La pantalla es una decisión de **diseño**; el requerimiento dice **qué** debe poder hacerse.
</details>

<details>
<summary><b>Todo nos sale "Must"</b></summary>

Haz la prueba del lunes: si el sistema saliera el lunes sin ese requerimiento, ¿la organización podría trabajar igual con una alternativa manual? Si la respuesta es sí, es **Should** o **Could**. En el caso guía, anular ventas (RF-06) es Should: es importante, pero las ventas se pueden registrar sin él.
</details>

<details>
<summary><b>¿Por qué el CSV y el .md? ¿No es trabajo doble?</b></summary>

El **CSV es la fuente**: se edita en una hoja de cálculo, se ordena, se cuenta y sus cambios se ven línea por línea en un `git diff`. El **.md es la vista** que lee el patrocinador en GitHub. Si difieren, manda el CSV y se regenera la vista. La próxima semana el CSV se convierte en parte de la **línea base**.
</details>

<details>
<summary><b>El diagrama Mermaid no se ve en GitHub</b></summary>

Los archivos `.mmd` se muestran como texto. Para verlos dibujados, copia el código dentro de un bloque de código con el lenguaje `mermaid` en un `.md`, o pégalo en el editor en línea de Mermaid. Si da error, revisa que las etiquetas con espacios o símbolos estén entre comillas dobles.
</details>

## 🏆 Retos por niveles

### 🥉 Básico · Tres ambiguos, tres verificables

Escribe tres requerimientos ambiguos que hayas escuchado en tu organización (o invéntalos si aún no entrevistaste) y reformula cada uno con un **número**, una **condición** y un **criterio de aceptación**.

<details>
<summary>Pista</summary>

Sigue el patrón de RNF-03: *qué acción* + *qué medida* + *en qué condiciones*. "Los reportes cargan rápido" → "El reporte de ventas de un mes se muestra en 3 s o menos con 10 000 ventas registradas".
</details>

### 🥈 Intermedio · Matriz con cobertura completa

Carga tu matriz en el simulador B de la explicación interactiva, corrige todas las alertas y exporta el CSV. Súbelo como `proyecto/02-requerimientos/matriz-requerimientos.csv` y explica en el pull request qué alertas encontraste.

<details>
<summary>Pista</summary>

Las alertas más comunes son: un ID repetido al copiar filas, una necesidad sin ningún requerimiento y un RNF con la palabra "rápido". Corrige primero las de necesidades sin cubrir: indican que falta un requerimiento, no que sobra una necesidad.
</details>

### 🥇 Avanzado · Auditoría del caso guía

Revisa con ojo crítico los artefactos de la rama `semana-02`: compara los ocho casos de uso con los diez requerimientos funcionales y con el diagrama de contexto. Escribe al menos **dos hallazgos** (un caso de uso sin requerimiento, un actor que debería poder hacer algo y no aparece, una fuente poco precisa…) con la propuesta de corrección.

<details>
<summary>Pista</summary>

Mira qué roles pueden anular según RF-06 y qué actores están unidos a CU-04; y busca qué requerimiento respalda CU-08 Gestionar usuarios y roles. No corrijas la rama: tus hallazgos serán el insumo de una solicitud de cambio en la semana 3.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Cuál es la diferencia entre un requerimiento funcional y uno no funcional?</b></summary>

El **funcional** dice qué debe hacer el sistema (RF-04: registrar una venta con uno o más productos, calculando subtotales y total). El **no funcional** dice con qué calidad o bajo qué restricción lo hace (RNF-03: registrar una venta responde en 2 s o menos con 5 cajas simultáneas).
</details>

<details>
<summary><b>2. ¿Por qué "Que sea rápido y fácil de usar" no puede entrar tal cual en la matriz?</b></summary>

Porque es **ambiguo** y **no verificable**: no hay forma de decir sí o no al probarlo. Además no es **singular**: mezcla rendimiento y usabilidad. Por eso se dividió en RNF-03 (2 s, 5 cajas) y RNF-04 (venta de 3 productos en 2 min tras 15 min de capacitación).
</details>

<details>
<summary><b>3. ¿Qué aporta la observación que no aporta la entrevista?</b></summary>

Muestra lo que la gente **hace**, no lo que dice que hace. En el caso guía, la observación dio la medida de 3 min 40 s por venta y reveló que las anulaciones no tenían responsable: dos evidencias de N-01 y N-04.
</details>

<details>
<summary><b>4. ¿Qué indica una columna vacía en la cuadrícula de trazabilidad?</b></summary>

Que hay una **necesidad sin cubrir**: el sistema, tal como está especificado, no resuelve esa parte del problema. Falta al menos un requerimiento (o la necesidad está fuera del alcance y debe pasar a esa sección).
</details>

<details>
<summary><b>5. ¿Qué diferencia hay entre arquitectura y diseño?</b></summary>

La **arquitectura** toma las decisiones estructurales de alto nivel (cliente web, API REST, base de datos y cómo se comunican). El **diseño** descompone cada parte en elementos más pequeños y define cómo colaboran (clases `Venta` y `DetalleVenta`, tablas, mensajes).
</details>

## 🏠 Actividad autónoma (2 h)

**Determinar el problema a resolver.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/02-requerimientos/entrevista-01.md` con la entrevista realizada (y la observación, si la hubo).
- [ ] `proyecto/02-requerimientos/problema.md` con el enunciado de cuatro piezas, al menos **3 necesidades** con evidencia, la tabla de interesados y al menos **2 elementos fuera del alcance**.
- [ ] `proyecto/02-requerimientos/matriz-requerimientos.csv` y su vista `.md` con al menos 8 RF y 4 RNF, todos con criterio de aceptación y necesidad.
- [ ] La cuadrícula de trazabilidad sin necesidades en 0.
- [ ] `proyecto/diagramas/contexto.mmd` y `proyecto/diagramas/casos-uso.mmd`.
- [ ] Un **pull request** revisado por otro integrante, con un comentario que señale al menos un requerimiento ambiguo corregido.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Distinguir requerimientos funcionales y no funcionales con ejemplos reales.
- [ ] Reconocer un requerimiento ambiguo y reformularlo de forma verificable con un criterio de aceptación.
- [ ] Preparar y registrar una entrevista y una observación.
- [ ] Priorizar con MoSCoW y trazar cada requerimiento a una necesidad.
- [ ] Explicar la diferencia entre arquitectura y diseño, y dibujar diagramas de contexto y de casos de uso con Mermaid.

**Guarda tu avance:**

```bash
git switch -c semana-02-requerimientos
git add proyecto/
git commit -m "Registra la entrevista, el problema de negocio y la matriz de requerimientos"
git push -u origin semana-02-requerimientos   # luego abre el pull request en GitHub
```

Compara con el caso guía: `git diff origin/semana-01 origin/semana-02 -- proyecto/` desde el repositorio del curso.

**La próxima semana:** verás Construcción, Pruebas y Gestión de la configuración. La matriz que hoy escribiste se congelará como **línea base**, y cualquier cambio (como un requerimiento que faltaba) tendrá que pasar por una **solicitud de cambio**.
