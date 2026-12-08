# Semana 8 · Scrum: roles y eventos

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 2. Metodología ágil Scrum | 8 de 16 | 03/05–09/05/2027 | [`semana-07`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-07) | [`semana-08`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-08) | 4 h académicas (2 h teoría + 2 h práctica) + 2 h autónomas |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Diversidad de dones, un mismo propósito

**Lectura:** 1 Corintios 12:4-7

**Idea central del pasaje:** Pablo explica que en la comunidad hay dones, servicios y maneras de actuar diferentes, pero todos provienen del mismo Espíritu y se dan para el bien de todos. La diferencia no divide: completa.

Scrum define tres responsabilidades: el Product Owner, que maximiza el valor del producto; el Scrum Master, que ayuda al equipo a ser efectivo; y los Developers, que construyen el incremento. Ninguno es más importante que otro, y ninguno funciona solo. Lo mismo pasa con las historias de usuario: cada una nace de una persona distinta —la gerente, el vendedor, el supervisor— con necesidades diferentes, y todas apuntan al mismo producto. Pablo habla de dones distintos para un fin común; Scrum habla de responsabilidades distintas para un mismo Objetivo del Producto. En tu equipo hay alguien que escucha bien, alguien que ordena, alguien que resuelve problemas técnicos. Reconocer esos dones —y no pedirle a todos que sean iguales— es el primer paso para que cada uno sirva desde lo que es.

**Para dialogar:** ¿Qué don ves en un compañero de equipo que él o ella quizá no reconoce? Díselo hoy.

**Aplicación práctica:** Al escribir tus historias de usuario, verifica que cada una nombre a una persona real del negocio («Como vendedor…», «Como supervisora…») y no a «el usuario» genérico.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Al terminar la sesión, tu equipo sabrá **quién hace qué y cuándo** en un Sprint, y tendrá en su repositorio los insumos del Product Backlog:

1. Las **historias de usuario** del proyecto (`proyecto/05-scrum/historias-usuario.md` y su `.csv`): cada una con rol, acción, beneficio, criterios de aceptación **Dado / Cuando / Entonces** y los requerimientos que cubre.
2. La **verificación INVEST** de cada historia, con las dependencias y reescrituras anotadas.
3. La **matriz de requerimientos con la columna `HU`**: cada RF y RNF trazado a la historia que lo cubre (o con una justificación si no tiene).

Además, dejarás lista la **plantilla de acta de la Daily Scrum** para usarla cuando arranquen tus Sprints.

> [!NOTE]
> La semana pasada diseñaste el **proceso** con Scrum (`proceso-scrum.md`). Hoy lo miras por dentro: las tres **responsabilidades** y los cinco **eventos**, con su propósito y su duración máxima. Y empiezas a llenar el Product Backlog con su materia prima: las historias de usuario. Estimarlas y ordenarlas es trabajo de la semana 9.

## 🔥 Reto de arranque

Lee este caso (hipotético, pero muy común en equipos que «dicen» que hacen Scrum) y discútelo en grupos de tres durante **8 minutos**:

> Un equipo de cinco estudiantes anuncia: «Ya usamos Scrum». Esto es lo que hacen:
>
> - La dueña de la tienda es la *Product Owner*: cada mañana le escribe a cada programador qué tarea hacer.
> - El *Scrum Master* es el que más sabe programar; él decide qué entra en cada entrega.
> - La «Daily» dura una hora, una vez por semana, y en ella cada uno le reporta su avance al *Scrum Master*.
> - Al final de cada mes muestran unas diapositivas con lo que «casi» terminaron. No hay retrospectiva: «no hay tiempo».
> - Su backlog tiene entradas como: «Crear la tabla VENTA en Oracle», «Sistema seguro» y «Gestionar todo el inventario».

1. ¿Qué **responsabilidades** de Scrum están mal asignadas o mal entendidas? ¿Quién debería ordenar el backlog y quién decide **cómo** se hace el trabajo?
2. ¿Qué **evento** está deformado y cuál falta? ¿Qué se pierde con cada uno?
3. ¿Por qué ninguna de las tres entradas del backlog es una buena historia de usuario?

> [!TIP]
> Guarda tus respuestas: al final de la sesión las vas a corregir con lo que aprendas. Pista: en Scrum el Product Owner **no asigna tareas**, la Daily es **para los Developers** y dura **15 minutos**, en la Sprint Review se inspecciona un **Increment terminado** (no diapositivas), y una historia se escribe desde el **usuario** y su **beneficio**.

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

**Scrum es un marco de trabajo ligero, no una metodología completa.** *La Guía de Scrum* (Schwaber y Sutherland, 2020) define solo lo mínimo: un equipo con tres responsabilidades, cinco eventos y tres artefactos con sus compromisos. Todo lo demás (cómo escribir requerimientos, cómo probar, qué herramientas usar) lo decide el equipo. Por eso hoy combinas Scrum con una técnica que no es de Scrum: las **historias de usuario**.

**El Scrum Team tiene tres responsabilidades** (*accountabilities*). La Guía 2020 ya no habla de «roles», sino de responsabilidades, y dice que el equipo suele tener **10 personas o menos**, sin subequipos ni jerarquías:

| Responsabilidad | Es responsable de… | No es… |
|---|---|---|
| **Product Owner** | Maximizar el valor del producto: formular y comunicar el **Objetivo del Producto**, crear y ordenar los elementos del **Product Backlog** y mantenerlo transparente. Es **una persona**, no un comité | Un jefe que asigna tareas ni un «secretario» del cliente |
| **Scrum Master** | Que Scrum se aplique como lo define la Guía: facilita los eventos, ayuda a eliminar impedimentos y enseña Scrum al equipo y a la organización. Es un líder que sirve | Quien decide el alcance ni quien da órdenes técnicas |
| **Developers** | Crear un Increment utilizable en cada Sprint: planifican el **Sprint Backlog**, cuidan la calidad con la **Definición de Terminado** y adaptan su plan cada día hacia el **Objetivo del Sprint** | «Los programadores» únicamente: en Scrum, Developer es quien crea el Increment, también quien prueba o documenta |

**Los cinco eventos tienen un propósito y una duración máxima** (*timebox*). Cada evento es una oportunidad formal de **inspeccionar y adaptar** un artefacto. La Guía fija los máximos para un Sprint de un mes y aclara que, en Sprints más cortos, los eventos suelen ser más cortos:

| Evento | Propósito | Máx. (Sprint de 1 mes) | Equipo Puente (Sprint de 1 semana) | Participan | Inspecciona |
|---|---|:---:|:---:|---|---|
| **Sprint** | Contenedor de todos los demás eventos; convierte ideas en valor | 1 mes | 1 semana | Scrum Team | Avance hacia el Objetivo del Producto |
| **Sprint Planning** | Inicia el Sprint: **por qué** es valioso (Objetivo del Sprint), **qué** se puede terminar y **cómo** se hará | 8 h | 2 h | Scrum Team | Product Backlog → crea el Sprint Backlog |
| **Daily Scrum** | Inspeccionar el avance hacia el Objetivo del Sprint y adaptar el plan del día | 15 min | 15 min | Developers | Sprint Backlog |
| **Sprint Review** | Inspeccionar el resultado del Sprint con los interesados y decidir adaptaciones futuras | 4 h | 1 h | Scrum Team e interesados | Increment → adapta el Product Backlog |
| **Sprint Retrospective** | Planificar formas de aumentar la calidad y la efectividad; **cierra el Sprint** | 3 h | 45 min | Scrum Team | Personas, interacciones, procesos, herramientas y Definición de Terminado |

Los máximos del Equipo Puente salen del [Charter, sección 16.3](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-08/proyecto/04-charter/project-charter.md#16-marco-de-trabajo-scrum-previsto). Fíjate en que son la cuarta parte de los de un mes (8 h → 2 h, 4 h → 1 h, 3 h → 45 min), salvo la Daily, que siempre dura 15 minutos. La proporción es una **decisión del equipo**: la Guía no da una fórmula.

**Tres aclaraciones que evitan errores frecuentes:**

- La **Daily Scrum** es de los Developers. Si el Product Owner o el Scrum Master trabajan activamente en elementos del Sprint Backlog, participan como Developers. La Guía 2020 **no exige** las «tres preguntas» (¿qué hice?, ¿qué haré?, ¿qué me bloquea?): el equipo elige la estructura, siempre que se enfoque en el Objetivo del Sprint.
- El **refinamiento** del Product Backlog (dividir, detallar y ordenar elementos) es una **actividad continua**, no un evento.
- El Sprint **no se alarga** para «terminar lo que falta». Durante el Sprint no se hacen cambios que pongan en riesgo el Objetivo del Sprint, y solo el **Product Owner** puede cancelarlo si ese objetivo pierde sentido.

```mermaid
flowchart LR
    PB[("Product Backlog<br/>Objetivo del Producto")] --> SP["Sprint Planning<br/>Scrum Team · máx. 2 h"]
    SP --> SB[("Sprint Backlog<br/>Objetivo del Sprint")]
    SB --> DS["Daily Scrum<br/>Developers · 15 min"]
    DS -->|"cada día"| DS
    DS --> IN[("Increment<br/>Definición de Terminado")]
    IN --> SR["Sprint Review<br/>Scrum Team + Rosa · máx. 1 h"]
    SR --> RE["Sprint Retrospective<br/>Scrum Team · máx. 45 min"]
    SR -->|"adapta"| PB
    RE -->|"mejoras al siguiente Sprint"| SP
```

**Las historias de usuario son la materia prima del Product Backlog.** No las inventó Scrum: el formato más difundido lo popularizó Mike Cohn en *User stories applied* (Cohn, 2004). Una historia describe una funcionalidad **desde el punto de vista de quien obtiene valor**:

> **Como** &lt;rol&gt;, **quiero** &lt;acción&gt;, **para** &lt;beneficio&gt;.

Una historia es una **promesa de conversación**, no una especificación completa: el detalle se acuerda entre el Product Owner y los Developers, y se fija en los **criterios de aceptación**. En el curso los escribes como escenarios **Dado / Cuando / Entonces**:

| Parte | Responde a | Ejemplo real (HU-05, criterio 2) |
|---|---|---|
| **Dado** | El contexto o estado inicial | Dado «Pan de molde» con stock 2 |
| **Cuando** | La acción o el evento | cuando intento vender 3 |
| **Entonces** | El resultado observable que se verifica | entonces la venta se rechaza y el stock sigue en 2 |

Un criterio sirve si alguien puede decir **sí o no** al comprobarlo. «El sistema responde rápido» no sirve; «la venta de 3 productos tarda 2 minutos o menos» sí.

**INVEST resume qué hace buena a una historia** (Wake, 2003):

| Letra | Criterio | Pregunta para revisar | Señal de alarma |
|:---:|---|---|---|
| **I** | Independiente | ¿Se puede desarrollar sin esperar a otra historia? | «Después de HU-04…» (se acepta si la dependencia se anota y se ordena) |
| **N** | Negociable | ¿Describe la necesidad y deja abierto el cómo? | «…con un botón rojo en Angular» |
| **V** | Valiosa | ¿Un usuario o el negocio obtiene un beneficio? | «Como desarrollador quiero crear la tabla VENTA» |
| **E** | Estimable | ¿Los Developers pueden decir cuánto esfuerzo cuesta? | «Quiero un sistema seguro» |
| **S** | Pequeña (*Small*) | ¿Cabe holgadamente en un Sprint? | «Quiero gestionar todo el inventario» |
| **T** | Testable | ¿Tiene criterios que se pueden verificar? | «Entonces funciona correctamente» |

**Las historias no reemplazan la matriz de requerimientos: se trazan a ella.** La matriz (línea base LB-01.1) sigue siendo la fuente controlada de *qué* debe hacer el sistema; las historias lo expresan en unidades de trabajo que el equipo puede planificar y demostrar. Por eso cada historia indica sus requerimientos y la matriz gana una columna `HU`. Esta cadena continuará en la semana 15, cuando cada criterio de aceptación se convierta en un caso de prueba.

```mermaid
flowchart LR
    N["Necesidad<br/>N-01 cobrar rápido"] --> R["Requerimientos<br/>RF-04 · RNF-03 · RNF-04"]
    R --> H["Historia de usuario<br/>HU-04 Registrar una venta"]
    H --> C["Criterios de aceptación<br/>Dado / Cuando / Entonces"]
    C --> P["Casos de prueba<br/>(semana 15)"]
    H --> B[("Product Backlog<br/>(semana 9)")]
```

Fuentes y terminología: [fuentes verificadas del curso](../fuentes.md).

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 8:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-08/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-08/index.html`](../../interactivo/semana-08/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

El Equipo Puente escribió sus historias de usuario en la rama `semana-08`. Primero mira qué cambió respecto de la semana anterior:

```bash
git switch semana-08
git diff --stat semana-07 semana-08 -- proyecto
git log --oneline semana-07..semana-08
```

Verás dos commits: *Escribe doce historias de usuario con criterios Dado/Cuando/Entonces* y *Traza la matriz de requerimientos a las historias de usuario*. Cambian cinco archivos: dos nuevos en `proyecto/05-scrum/` (`historias-usuario.md` y `historias-usuario.csv`), las dos vistas de la matriz y el `README.md` del proyecto.

### Bloque A · Quién hace qué en el Equipo Puente

Abre la [sección 16 del Charter](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-08/proyecto/04-charter/project-charter.md#16-marco-de-trabajo-scrum-previsto) y el [proceso Scrum](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-08/proyecto/05-scrum/proceso-scrum.md) (semana 7).

- [ ] Ubica las tres responsabilidades y qué **decide** y qué **no hace** cada una (sección 4 del proceso):

  | Responsabilidad | Integrante | Decide | No hace |
  |---|---|---|---|
  | Product Owner | Ana | El orden del Product Backlog y si un elemento del Increment se acepta | Asignar tareas a los Developers |
  | Scrum Master | Bruno | Cómo facilitar los eventos y a quién escalar un impedimento | Decidir el alcance ni dar órdenes técnicas |
  | Developers | Carla, Diego, Elena | Cómo convertir el Sprint Backlog en un Increment terminado | Cambiar el Objetivo del Sprint sin hablar con el PO |

- [ ] Comprueba por qué Ana es buena candidata a Product Owner: en el [acta del equipo](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-08/proyecto/00-equipo/acta-equipo.md) declaró que conoce el negocio del minimarket y quiere aprender a **priorizar requerimientos**, y desde la semana 1 es el enlace con la patrocinadora.
- [ ] Lee la línea clave del Charter: *«Rosa, la patrocinadora, **no es parte del Scrum Team**: es la principal interesada (stakeholder) y participa en la Sprint Review»*. Rosa no prioriza el backlog: le explica a Ana qué le da valor, y Ana ordena.
- [ ] Fíjate en que las responsabilidades del Charter (sección 7) **se mantienen**: Carla sigue a cargo de la configuración y Elena de las pruebas, ahora como Developers. Una responsabilidad de Scrum no borra las demás.

> [!IMPORTANT]
> **Punto de control A.** Sabes responder: si Rosa le escribe a Diego «agrega un reporte de ventas por hora para mañana», ¿qué debe hacer Diego? (Agradecer y derivarlo a **Ana**: es una idea para el Product Backlog. Si cambia la línea base, además, requiere una solicitud de cambio, como la SC-001.)

### Bloque B · Los eventos en el calendario del Sprint 1

Lee la sección 16.3 (*Eventos*) y 16.4 (*Calendario previsto de Sprints*) del Charter, y la sección 5 del proceso Scrum. El **Sprint 1** está previsto del **10/05 al 16/05/2027**, con el objetivo tentativo *«Catálogo y venta básica»*. Así se reparte la semana:

| Día | Evento | Hora | Máx. | Participan | Artefacto que se inspecciona |
|---|---|---|---|---|---|
| Lun 10/05 | Sprint Planning (en la sesión de clase) | — | 2 h | Scrum Team | Product Backlog → Sprint Backlog con Objetivo del Sprint |
| Mar 11/05 a vie 14/05 | Daily Scrum (virtual) | 21:00 | 15 min | Developers (PO y SM si hace falta) | Sprint Backlog: avance hacia el Objetivo del Sprint |
| Sáb 15/05 y dom 16/05 | Sin eventos: trabajo y revisión de pull requests | — | — | Developers | — |
| Cierre | Sprint Review | 19:00 | 1 h | Scrum Team y Rosa | Increment → Product Backlog actualizado |
| Cierre | Sprint Retrospective | 20:00 | 45 min | Scrum Team | Datos del Sprint (burndown, impedimentos) → una o dos mejoras |

- [ ] Cuenta las Dailies del Sprint 1: **cuatro** (martes a viernes). El lunes no hay Daily porque ese día se hace la Planning.
- [ ] Ubica la reunión semanal con la patrocinadora del [plan de comunicación](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-08/proyecto/04-charter/project-charter.md#15-plan-de-comunicación) (jueves, 20 min, Bruno). **No es un evento de Scrum**: es comunicación con un interesado. No la confundas con la Sprint Review.
- [ ] Mira dónde cae el **cierre**. El Charter dice *«Domingo, o lunes antes de la Planning»*; el proceso Scrum fija la Review el **lunes a las 19:00**, en la sesión de clase, y el hito H4 *Sprint 1 cerrado* es el **17/05/2027**. Recuerda que, según la Guía, la Review y la Retrospective **forman parte** del Sprint y la Retrospective lo **cierra**. Discute con tu grupo: si se hacen el lunes 17/05, ¿cuándo termina realmente el Sprint 1? (Lo retomarás en el reto avanzado.)
- [ ] Recorre la semana día por día en el **simulador de la línea de tiempo** de la explicación interactiva y predice, antes de revelar, quién participa en cada evento.

> [!IMPORTANT]
> **Punto de control B.** Puedes decir, para cada evento del Sprint 1, **qué artefacto** se inspecciona y **qué sale** de él. Si dudas, vuelve al diagrama de la Teoría: Planning → Sprint Backlog; Daily → plan de las siguientes 24 horas; Review → Product Backlog adaptado; Retrospective → mejoras para el siguiente Sprint.

### Bloque C · Anatomía de una historia: HU-04

Abre [`historias-usuario.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-08/proyecto/05-scrum/historias-usuario.md). Las doce historias están agrupadas por módulo (Catálogo, Ventas, Reportes, Seguridad). Lee la HU-04:

> **HU-04 · Registrar una venta**
>
> **Como** vendedor, **quiero** registrar una venta con varios productos y ver el total calculado, **para** cobrar sin errores de cálculo.
> Requerimientos: RF-04, RNF-03, RNF-04.
>
> 1. **Dado** que agrego 2 «Leche entera 1 L» (S/ 4.80) y 1 «Pan de molde» (S/ 7.50), **cuando** reviso la venta, **entonces** el total es **S/ 17.10**.
> 2. **Dado** una venta con productos, **cuando** cambio una cantidad, **entonces** el subtotal y el total se recalculan al instante.
> 3. **Dado** una venta de 3 productos, **cuando** la registra un vendedor capacitado 15 minutos, **entonces** tarda 2 minutos o menos.

- [ ] **Rol:** *vendedor*, un usuario real del minimarket (no «usuario» a secas ni «el sistema»).
- [ ] **Beneficio:** *cobrar sin errores de cálculo*. Responde «¿para qué?» y conecta con la necesidad N-01 de la matriz.
- [ ] **Criterio 1:** rehaz la cuenta: 2 × 4.80 + 1 × 7.50 = 9.60 + 7.50 = **17.10**. Un criterio con **datos concretos** se puede probar sin interpretar nada.
- [ ] **Criterio 3:** compáralo con **RNF-04** en la [matriz](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-08/proyecto/02-requerimientos/matriz-requerimientos.md) (*un vendedor nuevo, tras 15 minutos de capacitación, registra una venta de 3 productos en 2 minutos o menos*). Así un **requerimiento no funcional** entra en una historia: como criterio de aceptación, no como historia aparte.
- [ ] Revisa el [`historias-usuario.csv`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-08/proyecto/05-scrum/historias-usuario.csv). Tiene seis columnas: `id, rol, quiero, para, requerimientos, criterios`. La última es el **número** de criterios (HU-04 tiene 3); los requerimientos múltiples se separan con `;` (`RF-04;RNF-03;RNF-04`).

> [!IMPORTANT]
> **Punto de control C.** Escribe un **cuarto criterio** para la HU-04 con el formato Dado / Cuando / Entonces y datos del caso (por ejemplo, qué pasa si intento registrar una venta sin productos). Pide a un compañero que diga si se puede verificar con **sí o no**.

### Bloque D · La verificación INVEST del equipo

Lee la sección *Verificación INVEST* de `historias-usuario.md`:

| Historia | I | N | V | E | S | T | Observación |
|---|:---:|:---:|:---:|:---:|:---:|:---:|---|
| HU-01 a HU-03, HU-07, HU-08, HU-10, HU-12 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | — |
| HU-04 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | Se separó de HU-05: primero el total, después el stock |
| HU-05 | ◐ | ✔ | ✔ | ✔ | ✔ | ✔ | Depende de HU-04 (necesita ventas). Se acepta y se ordena después de HU-04 |
| HU-06 | ◐ | ✔ | ✔ | ✔ | ✔ | ✔ | Depende de HU-05 (reponer stock) |
| HU-09 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | La historia original "como usuario quiero un sistema seguro" se reescribió: no era estimable ni testable |
| HU-11 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | Proviene de la SC-001 |

- [ ] **Pequeña (S).** La HU-04 se **separó** de la HU-05: registrar la venta con su total por un lado; descontar el stock y rechazar la venta sin stock por otro. Así cada una cabe en un Sprint y se puede demostrar por separado.
- [ ] **Independiente (I).** El símbolo ◐ significa *cumple con una dependencia aceptada*. La HU-05 necesita ventas (HU-04) y la HU-06 necesita reponer stock (HU-05). No siempre se puede eliminar una dependencia: lo profesional es **anotarla** para ordenar bien el backlog la próxima semana.
- [ ] **Estimable y Testable (E, T).** Compara la historia original con la reescrita:

  | ❌ Versión original | ✅ HU-09 reescrita |
  |---|---|
  | Como usuario quiero un sistema seguro | **Como** vendedor, **quiero** iniciar sesión con mi usuario y contraseña, **para** que nadie más registre ventas a mi nombre |
  | (sin criterios) | Dado una contraseña incorrecta, cuando intento ingresar, entonces veo «Usuario o contraseña incorrectos», sin indicar cuál falló |

  «Seguro» no se puede estimar ni probar; «iniciar sesión, con un mensaje que no revela qué dato falló» sí.
- [ ] **Valiosa (V).** Busca en las doce historias un rol técnico («desarrollador», «base de datos»). No hay ninguno: todas hablan de gerente, supervisora o vendedor.
- [ ] **Para pensar.** Lee el criterio 1 de la HU-11: *«Dado una venta sin cliente, cuando la registro, entonces se guarda igual de rápido que antes»*. ¿Se puede verificar con sí o no? ¿Qué número le agregarías? (Pista: RNF-03 fija 2 segundos en el percentil 95.)
- [ ] Pega una historia en el **taller de historias de usuario** de la explicación interactiva y mira qué letras de INVEST marca el verificador.

> [!IMPORTANT]
> **Punto de control D.** Sabes explicar por qué el equipo aceptó dos historias con ◐ en la **I** en lugar de reescribirlas: algunas dependencias son propias del negocio (no se repone stock de una venta que no existe). La regla no es «cero dependencias», sino «dependencias **visibles** y pocas».

### Bloque E · La matriz con la columna `HU`

Abre la [matriz de requerimientos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-08/proyecto/02-requerimientos/matriz-requerimientos.md) y su [CSV](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-08/proyecto/02-requerimientos/matriz-requerimientos.csv). Mira solo el cambio de esta semana:

```bash
git diff semana-07 semana-08 -- proyecto/02-requerimientos/matriz-requerimientos.csv
```

- [ ] En el CSV se agregó la columna `historia` al final; en la vista Markdown, la columna **HU**. Algunas filas:

  | ID | Requerimiento | Prioridad | HU |
  |---|---|:---:|---|
  | RF-04 | Registrar una venta con uno o más productos, calculando subtotales y total | Must | HU-04 |
  | RF-11 | Registrar clientes (tipo y número de documento, nombre) y asociarlos opcionalmente a una venta | Should | HU-11 |
  | RNF-03 | Registrar una venta responde en 2 segundos o menos (percentil 95) con 5 cajas simultáneas | Must | HU-04 |
  | RNF-05 | La venta y el descuento de stock se guardan juntos o no se guarda nada (operación atómica) | Must | HU-05 |
  | RNF-06 | Funciona en las versiones actuales de Chrome y Edge en pantallas desde 1366 px y en tabletas de 10 pulgadas | Could | — |

- [ ] Comprueba la **cobertura** al final de `historias-usuario.md`: los 12 RF tienen una historia cada uno (RF-01 → HU-01 … RF-12 → HU-12) y seis de los siete RNF entran como **criterios** de alguna historia.
- [ ] Lee por qué **RNF-06** no tiene historia: *«Sin historia: se verifica en las pruebas de sistema (semana 15)»*. Un requerimiento sin historia no es un error si la matriz dice **cómo** se verificará.
- [ ] Lee la nota de la línea base en la matriz: *«En la semana 8 se agregó la columna HU […]; los requerimientos no cambiaron, por eso no hubo solicitud de cambio»*. Agregar trazabilidad no altera **qué** pide la línea base.
- [ ] Revisa el `proyecto/README.md`: tiene una fila nueva para las historias de usuario (S8) y la sección *Qué viene* anuncia el Product Backlog de la semana 9.

> [!IMPORTANT]
> **Punto de control E (clave).** En tu lectura del caso, **ningún RF queda sin historia** y cada historia indica al menos un requerimiento. Si en tu proyecto una historia no se traza a ningún requerimiento, decide: ¿falta un requerimiento (y entonces va una solicitud de cambio) o la historia sobra?

## 🚀 Ahora tu proyecto

Repite el taller con el proyecto de tu equipo. Tus insumos son la matriz de requerimientos en línea base y el proceso Scrum de la semana 7.

- [ ] **1. Confirma las responsabilidades** de Scrum de tu equipo (Product Owner, Scrum Master, Developers) en tu Charter y en tu `proceso-scrum.md`: quién decide qué y quién no hace qué.
- [ ] **2. Calendario de eventos:** escribe en `proceso-scrum.md` el día, la hora y la duración máxima de cada evento para tus Sprints, y verifica que la Review y la Retrospective quedan **dentro** del Sprint.
- [ ] **3. Copia la plantilla** de [historia de usuario](../../plantillas/historia-usuario.md) a `proyecto/05-scrum/historias-usuario.md`.
- [ ] **4. Escribe una historia por cada RF** de tu línea base (como mínimo 10), con un rol real de tu organización, un beneficio y de 2 a 4 criterios **Dado / Cuando / Entonces** con datos concretos.
- [ ] **5. Lleva los RNF a los criterios** de las historias que los afectan. Si un RNF no encaja en ninguna, anota cómo se verificará.
- [ ] **6. Verifica INVEST** historia por historia y deja la tabla con ✔ / ◐ y las observaciones (dependencias, divisiones, reescrituras).
- [ ] **7. Crea el CSV** `proyecto/05-scrum/historias-usuario.csv` con las columnas `id,rol,quiero,para,requerimientos,criterios`.
- [ ] **8. Agrega la columna `historia`** a `matriz-requerimientos.csv` (y `HU` en la vista `.md`) y actualiza la fecha y la nota de versión de la matriz.
- [ ] **9. Prepara la Daily:** lee la plantilla de [acta de Daily Scrum](../../plantillas/acta-daily.md) y acuerden dónde guardarán las actas (`proyecto/05-scrum/sprint-NN/daily/`) para usarla desde el primer Sprint.

> [!TIP]
> Antes de subir, pasa tus historias por el **taller de historias de usuario** de la explicación interactiva: detecta historias técnicas, sin rol, sin beneficio, con criterios no verificables o demasiado grandes, y te entrega el Markdown con el formato del caso guía.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo |
|---|---|
| `proyecto/05-scrum/historias-usuario.md` | 10 o más historias con rol, acción, beneficio, requerimientos y 2 o más criterios Dado/Cuando/Entonces; tabla INVEST; tabla de cobertura |
| `proyecto/05-scrum/historias-usuario.csv` | Una fila por historia con las seis columnas del caso guía |
| `proyecto/02-requerimientos/matriz-requerimientos.csv` y `.md` | Columna `historia` / `HU` en todas las filas (o `—` con justificación) |
| `proyecto/05-scrum/proceso-scrum.md` | Calendario de eventos con duración máxima y participantes |
| `proyecto/README.md` | Fila nueva para las historias de usuario |

## 🤝 Dinámica de equipo: "El juicio INVEST" (25 min)

**Objetivo:** que cada historia pase por los ojos de alguien que no la escribió antes de entrar al Product Backlog.

| Rol | Quién | Qué hace |
|---|---|---|
| Product Owner | Quien tenga esa responsabilidad en el equipo | Lee la historia en voz alta y defiende su **valor** |
| Fiscal | 1 o 2 integrantes | Busca la letra de INVEST que la historia **no** cumple y lo argumenta |
| Developers | El resto | Dicen si pueden **estimarla** y si cabe en un Sprint; proponen cómo dividirla |
| Scrum Master | Quien tenga esa responsabilidad | Controla el tiempo (2 min por historia) y anota el veredicto |

1. **(2 min)** El Scrum Master elige las **6 historias** que más dudas generan (las más largas o las que tienen menos criterios).
2. **(15 min)** Por cada historia: el PO la lee (20 s), el fiscal acusa (40 s), los Developers responden (40 s) y el equipo da el veredicto: ✔ pasa, ◐ pasa con dependencia anotada, ✘ se reescribe o se divide.
3. **(5 min)** Reescriban juntos **una** historia con veredicto ✘, delante de todos.
4. **(3 min)** El Scrum Master lee el resumen y anota en la tabla INVEST de `historias-usuario.md` cada observación.

> [!TIP]
> El fiscal no ataca a la persona que escribió la historia, sino a la historia (acuerdo de respeto). Si una acusación no se puede resolver en 2 minutos, se anota como **pregunta para la patrocinadora** y se sigue con la siguiente.

## 🆘 ¿Te atascaste?

<details>
<summary><b>Nuestras historias parecen tareas técnicas («crear la tabla», «hacer el login»)</b></summary>

Pregúntate **quién** se beneficia y **para qué**. «Crear la tabla VENTA» es una tarea que los Developers harán *dentro* de una historia como la HU-04. Las tareas técnicas aparecen en el **Sprint Backlog** (semana 9), no como historias.
</details>

<details>
<summary><b>No sabemos qué rol poner: todos son «usuario»</b></summary>

Vuelve a los interesados de tu Charter y a los actores de tus casos de uso. En el caso guía hay gerente, supervisora y vendedor; cada uno quiere cosas distintas. Si una historia sirve igual a todos (por ejemplo, iniciar sesión), elige al que más la necesita y explica el beneficio desde su punto de vista.
</details>

<details>
<summary><b>Nuestros criterios dicen «funciona correctamente» o «es rápido»</b></summary>

Reemplaza cada adjetivo por un **dato observable**: un valor esperado (total S/ 17.10), un mensaje exacto («No hay ventas en este rango»), un estado (ANULADA) o un número con unidad (2 minutos, 30 minutos). Si el número viene de un RNF, cítalo en los requerimientos de la historia.
</details>

<details>
<summary><b>Una historia nos quedó enorme (más de 6 criterios)</b></summary>

Divídela por **flujo** (primero el camino feliz, después los errores), por **regla de negocio** (como HU-04 y HU-05: total por un lado, stock por otro) o por **tipo de dato**. Cada parte debe seguir aportando valor por sí misma y tener sus propios criterios.
</details>

<details>
<summary><b>¿Agregar la columna HU a la matriz exige una solicitud de cambio?</b></summary>

Depende de tu plan de gestión de la configuración. El Equipo Puente consideró que **no**, porque ningún requerimiento cambió: solo se agregó trazabilidad. Si una historia te obliga a **modificar** o **agregar** un requerimiento, entonces sí corresponde una solicitud de cambio, como la SC-001.
</details>

## 🏆 Retos por niveles

### 🥉 Básico · Tres historias para rescatar

Reescribe estas tres entradas como historias de usuario completas del Minimarket El Puente, con al menos dos criterios Dado / Cuando / Entonces cada una: (a) «Como desarrollador quiero crear la tabla CLIENTE en Oracle»; (b) «Reportes»; (c) «Como usuario quiero que el sistema sea fácil».

<details>
<summary>Pista</summary>

Busca en la matriz qué requerimiento hay detrás de cada una: (a) se parece a RF-11, (b) a RF-07, RF-08 o RF-12 y (c) a RNF-04. Compara tu versión con la historia real del caso (HU-11, HU-07 y HU-04) y anota en qué se diferencian.
</details>

### 🥈 Intermedio · Dividir sin perder valor

La patrocinadora pide: *«Como gerente, quiero gestionar a mis clientes, ver cuánto compra cada uno, enviarles promociones por WhatsApp y que el sistema me avise cuando un cliente deja de venir»*. Divide este pedido en historias que cumplan INVEST, indica cuáles ya están cubiertas por historias del caso (HU-11, HU-12) y cuáles requerirían una **solicitud de cambio** porque no están en la línea base.

<details>
<summary>Pista</summary>

Recorre la matriz: RF-11 y RF-12 cubren registrar clientes y consultar sus ventas. Las promociones por WhatsApp y los avisos no aparecen en ningún RF: no se escriben como historias aprobadas hasta que una SC las incorpore.
</details>

### 🥇 Avanzado · ¿Cuándo termina el Sprint 1?

El Charter (16.3) define Sprints **de lunes a domingo** y el Sprint 1 del **10/05 al 16/05/2027**, pero la Review y la Retrospective se harían el **lunes 17/05**, y el hito H4 *Sprint 1 cerrado* es el 17/05. Con la Guía de Scrum en la mano (la Retrospective **cierra** el Sprint), redacta una propuesta de una página para el Equipo Puente: o bien se ajustan las fechas del Sprint, o bien se ajusta el calendario de eventos. Justifica tu propuesta y di qué artefactos habría que actualizar.

<details>
<summary>Pista</summary>

Una opción es definir el Sprint de lunes a lunes (empieza después de la Planning y termina con la Retrospective del lunes siguiente); otra, mover la Review y la Retrospective al domingo, como permite el Charter. Revisa qué secciones cambian en cada caso: Charter 16.3 y 16.4, proceso Scrum §5 y el hito H4.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Quién ordena el Product Backlog en el Equipo Puente: Rosa, Ana o Bruno?</b></summary>

**Ana**, la Product Owner. Rosa es la principal interesada: aporta lo que le da valor y participa en la Sprint Review, pero no es parte del Scrum Team. Bruno, el Scrum Master, facilita los eventos y no decide el alcance.
</details>

<details>
<summary><b>2. ¿Cuál es el propósito de la Daily Scrum y cuánto dura?</b></summary>

Inspeccionar el avance hacia el **Objetivo del Sprint** y adaptar el Sprint Backlog, produciendo un plan para el siguiente día de trabajo. Dura como máximo **15 minutos** y es para los **Developers**. No es una reunión de reporte al Scrum Master.
</details>

<details>
<summary><b>3. ¿Qué se inspecciona en la Sprint Review y qué sale de ella?</b></summary>

Se inspecciona el **Increment** (lo que se terminó según la Definición de Terminado) junto con los interesados, y sale un **Product Backlog** adaptado. En el Equipo Puente dura como máximo 1 hora y participa Rosa.
</details>

<details>
<summary><b>4. ¿Por qué «Como usuario quiero un sistema seguro» no es una buena historia y cómo la reescribió el equipo?</b></summary>

No tiene un rol concreto, no es **estimable** ni **testable**: nadie puede decir cuánto cuesta ni cuándo está terminado. El equipo la reescribió como **HU-09**: *«Como vendedor, quiero iniciar sesión con mi usuario y contraseña, para que nadie más registre ventas a mi nombre»*, con criterios verificables (mensaje genérico ante contraseña incorrecta, expiración a los 30 minutos).
</details>

<details>
<summary><b>5. RNF-06 no tiene historia de usuario en la matriz. ¿Es un error de trazabilidad?</b></summary>

No, porque la matriz y el archivo de historias dicen **cómo** se verificará: en las pruebas de sistema de la semana 15. Lo que sería un error es dejar un requerimiento sin historia **y** sin forma de verificación.
</details>

## 🏠 Actividad autónoma (2 h)

**Desarrollo del proyecto del semestre: historias de usuario.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/05-scrum/historias-usuario.md` con **10 o más historias**, cada una con rol, acción, beneficio, requerimientos y de 2 a 4 criterios Dado / Cuando / Entonces.
- [ ] La tabla **INVEST** con una observación por cada historia marcada con ◐ o reescrita.
- [ ] `proyecto/05-scrum/historias-usuario.csv` con las seis columnas.
- [ ] La matriz de requerimientos (`.csv` y `.md`) con la columna de historia en **todas** las filas.
- [ ] El calendario de eventos de tu `proceso-scrum.md` revisado, con la Review y la Retrospective dentro del Sprint.
- [ ] Un **pull request** revisado por otro integrante, con el veredicto de «El juicio INVEST» en la descripción.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Explicar las tres responsabilidades del Scrum Team y qué decide y qué no hace cada una.
- [ ] Nombrar los cinco eventos de Scrum con su propósito, su duración máxima y el artefacto que inspeccionan.
- [ ] Redactar historias de usuario con el formato Como / Quiero / Para.
- [ ] Escribir criterios de aceptación Dado / Cuando / Entonces que se verifican con sí o no.
- [ ] Revisar una historia con INVEST y dividirla cuando es demasiado grande.
- [ ] Trazar las historias a la matriz de requerimientos.

**Guarda tu avance:**

```bash
git switch -c semana-08-historias
git add proyecto/05-scrum/ proyecto/02-requerimientos/ proyecto/README.md
git commit -m "Escribe las historias de usuario y las traza a la matriz de requerimientos"
git push -u origin semana-08-historias   # luego abre el pull request en GitHub
```

Compara con el caso guía: `git diff origin/semana-07 origin/semana-08 -- proyecto/` desde el repositorio del curso.

**La próxima semana:** convertirás las historias en el **Product Backlog** ordenado y estimado, y harás la **Sprint Planning** del Sprint 1 con su Sprint Backlog y su Objetivo del Sprint.
