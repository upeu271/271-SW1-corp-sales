# Semana 3 · SWEBOK: Construcción, Pruebas y Gestión de la Configuración

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 1. Cuerpo de Conocimiento de Ingeniería de Software | 3 de 16 | 29/03–04/04/2027 | [`semana-02`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-02) | [`semana-03`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-03) | 4 h académicas (2 h teoría + 2 h práctica) + 2 h autónomas |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Que tu sí sea sí

**Lectura:** Mateo 5:37

**Idea central del pasaje:** Jesús enseña que la palabra de una persona íntegra no necesita juramentos que la respalden: basta con que su «sí» signifique sí y su «no» signifique no. La confianza nace de la coherencia entre lo que se dice y lo que se hace.

Una línea base es exactamente eso: un «sí» del equipo y del cliente sobre qué se va a construir. Cuando aparece un cambio —y siempre aparece—, la tentación es decir «sí» de palabra en el pasillo y luego no cumplir, o cambiar el alcance en silencio para no incomodar a nadie. El control de cambios protege la palabra dada: el cambio se escribe, se analiza su impacto y se decide en voz alta, con nombre y fecha. No es burocracia; es honestidad organizada. Un equipo que respeta su línea base puede mirar a la patrocinadora a los ojos y decirle qué está incluido, qué cuesta un cambio y qué se acordó. Esa fidelidad en lo pequeño —un documento versionado, un registro actualizado— es la misma que te hará confiable como profesional y como persona.

**Para dialogar:** ¿Por qué cuesta tanto decir «no» o «todavía no» a un pedido de cambio? ¿Qué se pierde cuando decimos «sí» sin pensar?

**Aplicación práctica:** Antes de aceptar cualquier cambio en tu proyecto esta semana, regístralo en una solicitud de cambio, aunque te parezca pequeño.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Al terminar la sesión, tu equipo tendrá **bajo control** los artefactos que produjo en las semanas 1 y 2, y la información base del proyecto escrita:

1. El **plan de gestión de la configuración**: qué artefactos se controlan, cómo se nombran y versionan, cómo se trabaja con ramas y pull requests, y quién aprueba los cambios.
2. La **primera línea base** (la matriz de requerimientos que validaste la semana pasada) y el **registro de cambios**.
3. Al menos una **solicitud de cambio** analizada y decidida por el comité de control de cambios.
4. El **enunciado del trabajo** (*Statement of Work*): necesidad del negocio, alcance del producto y plan estratégico.

Con esto cierras la parte "SWEBOK" de la Unidad 1. La próxima semana, el enunciado del trabajo y la línea base serán la materia prima del **Project Charter**.

## 🔥 Reto de arranque

Lee esta conversación (hipotética, pero la vas a vivir) y discútela en parejas durante **7 minutos**:

> **Martes, 10:14 p. m.** · Mensaje de voz de la patrocinadora al grupo del equipo:
> *"Chicos, ¿se puede agregar que el sistema guarde el nombre del cliente? Es rapidito, ¿no?"*
>
> **10:16 p. m.** · Un integrante responde: *"Sí, claro, mañana lo agrego 👍"*.
>
> **Tres semanas después**, en la demostración:
>
> - La gerente pregunta por qué el reporte de ventas no muestra cuánto compra cada cliente ("¡eso fue lo que pedí!").
> - La tesorera descubre que se guardan DNI sin ningún control de quién los ve.
> - El equipo no sabe si la matriz que tiene la profesora es la de antes o la de después del cambio.
> - El Sprint se retrasó cuatro días y nadie sabe por qué.

1. ¿Qué salió mal: **el cambio** o **la manera de aceptarlo**?
2. Escribe las **tres preguntas** que el equipo debió hacer antes de responder "sí, claro".
3. ¿Quién tenía autoridad para decir "sí"? ¿El integrante que respondió?

> [!NOTE]
> El Equipo Puente recibió un mensaje de voz casi idéntico el **29/03/2027**. Hoy verás cómo lo convirtió en la solicitud de cambio **SC-001**, la analizó, la votó en comité y actualizó la línea base sin perder el rastro de nada. Los cambios no son el enemigo: lo peligroso es el cambio que nadie controla.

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

**Construcción, pruebas y configuración son las áreas que protegen al producto mientras cambia.** La semana pasada definiste *qué* construir (requerimientos) y *cómo se organiza* (arquitectura y diseño). Hoy ves tres áreas de SWEBOK v4.0 que se ocupan de que lo construido funcione, se pueda probar y no se pierda cuando cambia.

### KA 4 · Software Construction (Construcción del software)

La construcción es la creación del software funcionando: codificación, verificación unitaria, integración y depuración. SWEBOK la sostiene en principios que valen también para los documentos del proyecto:

| Principio | Qué significa | Cómo lo aplica el Equipo Puente |
|---|---|---|
| **Minimizar la complejidad** | Escribir de modo que otra persona entienda rápido lo que hiciste | Un artefacto por archivo, nombres en minúsculas con guiones, tablas en vez de párrafos largos |
| **Anticipar el cambio** | Todo va a cambiar: prepara el producto para absorberlo | IDs que no se reutilizan (`RF-xx`, `SC-xxx`), versiones `mayor.menor`, la matriz en CSV como fuente única |
| **Aplicar estándares** | Reglas comunes de nombres, formato y mensajes | Mensajes de commit en español, en imperativo y con el porqué |
| **Integrar con frecuencia** | Unir el trabajo de todos en pasos pequeños, revisados | Ramas de trabajo cortas e integración solo por **pull request** aprobado |

En este curso **no programas**: el código del Sistema de Ventas ya existe (se construyó en LP2). Lo que aplicas de la construcción es **cómo se integra el trabajo de un equipo**: la estrategia de ramas, los commits y la revisión por pares.

```mermaid
gitGraph
    commit id: "LB-01"
    branch docs/sc-001-clientes
    commit id: "Analiza SC-001"
    commit id: "Agrega RF-11 y RF-12"
    checkout main
    merge docs/sc-001-clientes id: "PR aprobado"
    commit id: "LB-01.1"
```

- **`main`** contiene siempre la versión vigente; nadie hace commits directos en ella.
- **Ramas de trabajo** con prefijo: `docs/<tema>` para documentos, `feat/<tema>` y `fix/<tema>` para código.
- **Pull request (PR)**: la petición de integrar una rama en `main`. Otro integrante lo **revisa** (lee, comenta, aprueba o pide cambios) antes de integrarlo. La revisión es la primera línea de defensa de la calidad.
- **Mensajes de commit** que explican el porqué. Compara: `"cambios"` frente a `"Resuelve la SC-001: el cliente se registra en la venta"`. Existe además una convención muy usada en la industria, *Conventional Commits* (ver [fuentes](../fuentes.md)); el Equipo Puente prefirió frases en español en imperativo.

### KA 5 · Software Testing (Pruebas del software)

Probar es **ejecutar** el software con casos diseñados para comprobar que se comporta como se espera y para encontrar defectos. Las pruebas se organizan en **niveles** (*test levels*), según el tamaño de lo que se prueba y quién lo valida:

| Nivel | Qué se prueba | Ejemplo en el Sistema de Ventas | Pregunta que responde |
|---|---|---|---|
| **Unitaria** | Una unidad aislada (un método, una clase) | El cálculo del subtotal `cantidad × precio` | ¿Esta pieza hace bien su trabajo? |
| **Integración** | La interacción entre unidades o componentes | El servicio de ventas descuenta el stock en la base de datos | ¿Las piezas se entienden entre sí? |
| **Sistema** | El sistema completo frente a los requerimientos, incluidos los no funcionales | RNF-03: 5 cajas simultáneas, 95 % de ventas en 2 s o menos | ¿El sistema cumple lo especificado? |
| **Aceptación** | El sistema frente a las necesidades reales, con el usuario | Rosa usa el sistema con las ventas reales de un día y firma el acta | ¿Es lo que el negocio necesita? |

**Verificación y validación no son lo mismo.**

- **Verificación:** ¿construimos el producto **correctamente**? Compara el producto contra su especificación (la matriz, el diseño). Las pruebas unitarias, de integración y de sistema son, sobre todo, verificación.
- **Validación:** ¿construimos el producto **correcto**? Compara el producto contra la necesidad real del usuario. La prueba de aceptación y la validación de la matriz con la patrocinadora (semana 2) son validación.

El vocabulario general de las pruebas (proceso de prueba, nivel de prueba, caso de prueba) está normalizado en **ISO/IEC/IEEE 29119-1:2022**, *Software testing — Part 1: General concepts* (ver [fuentes](../fuentes.md)). Hoy no escribes casos de prueba: los escribirás y ejecutarás en la semana 15. Lo que sí haces hoy es comprobar que **cada criterio de aceptación de tu matriz se pueda probar** y en qué nivel.

```mermaid
flowchart TB
    A["Aceptación<br/>¿es lo que el negocio necesita?<br/>(validación)"] --> S["Sistema<br/>¿cumple los RF y RNF?"]
    S --> I["Integración<br/>¿las piezas se entienden?"]
    I --> U["Unitaria<br/>¿cada pieza funciona?<br/>(muchas, rápidas y baratas)"]
```

### KA 8 · Software Configuration Management (Gestión de la configuración)

La gestión de la configuración del software (GCS) responde en todo momento a cuatro preguntas: **¿qué** artefactos tenemos?, **¿en qué versión** está cada uno?, **¿quién** cambió qué, **cuándo** y **por qué**?, y **¿coincide** lo que decimos que tenemos con lo que de verdad hay? SWEBOK organiza el área en actividades; estas son las que usarás:

| Actividad | Qué es | Artefacto del caso guía |
|---|---|---|
| **Identificación de la configuración** | Decidir qué artefactos son **elementos de configuración** (EC), cómo se nombran y cómo se versionan | Tabla de EC-01 a EC-08 del plan GCS |
| **Línea base** | Conjunto de EC revisados y aprobados formalmente que **solo cambia mediante el control de cambios** | `lineas-base.md`: LB-01 y LB-01.1 |
| **Control de cambios** | Registrar, analizar, decidir (con un **comité de control de cambios**, CCC) e implementar cada cambio a la línea base | `solicitudes/SC-001.md` |
| **Registro del estado** (*status accounting*) | Llevar la cuenta de cada solicitud y de cada versión | `registro-cambios.csv` |
| **Auditoría de la configuración** | Verificar que lo que está en la línea base es lo aprobado y que todo cambio tiene su solicitud | Lista de verificación del plan GCS (semanas 5, 11 y 16) |

SWEBOK incluye también la gestión de las entregas (*release management*) y las herramientas de GCS; en este curso la herramienta es **Git + GitHub**.

```mermaid
flowchart LR
    A["1. Solicitud<br/>registrada (SC-xxx)"] --> B["2. Análisis<br/>de impacto"]
    B --> C{"3. Comité de<br/>control de cambios"}
    C -->|"Aprobada"| D["4. Actualizar artefactos<br/>(pull request)"]
    C -->|"Rechazada"| F["Se archiva<br/>con el motivo"]
    C -->|"Diferida"| G["Se reevalúa en<br/>una fecha acordada"]
    D --> E["5. Nueva versión<br/>de la línea base"]
    E --> R["Registro de estado<br/>actualizado"]
```

**La regla de oro:** ningún cambio de alcance se implementa sin una solicitud aprobada, **aunque lo pida la patrocinadora por mensaje**. No es desconfianza: es que un cambio tiene costo (días), riesgo y efectos sobre otros requerimientos, y alguien con autoridad debe decidir sabiendo eso.

### El enunciado del trabajo (*Statement of Work*, SOW)

El enunciado del trabajo es la **información base** del proyecto: describe **qué** se va a entregar y **por qué**, antes de planificar **cómo**. Tiene tres partes centrales:

| Parte | Pregunta | En el caso guía |
|---|---|---|
| **Necesidad del negocio** | ¿Por qué se hace el proyecto? | Ventas a mano, stock desconocido, cierres de 40 minutos que no cuadran |
| **Descripción del alcance del producto** | ¿Qué características tendrá el producto? | 4 módulos trazados a RF-01…RF-12 y RNF-01…RNF-07 |
| **Plan estratégico** | ¿Con qué objetivo de la organización se alinea? | Abrir dos cajas más en 2028 sin perder el control |

El Equipo Puente lo completó con entregables, supuestos, restricciones, exclusiones y criterios de aceptación. Es la entrada directa del Project Charter de la semana 4.

> [!NOTE]
> PENDIENTE: la estructura "necesidad del negocio · alcance del producto · plan estratégico" proviene de la tradición de la guía PMBOK del Project Management Institute como entrada para desarrollar el acta del proyecto. Falta agregar la referencia verificada (edición y página) a [fuentes.md](../fuentes.md).

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 3:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-03/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-03/index.html`](../../interactivo/semana-03/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

Trabaja con la rama `semana-03` del caso guía. Todo lo nuevo de esta semana está en `proyecto/03-configuracion/` y en `proyecto/02-requerimientos/enunciado-trabajo.md`.

### Bloque A · Construcción: la historia contada por los commits

- [ ] Actualiza las ramas y mira qué commits trajo la semana 3:

  ```bash
  git fetch origin
  git log --oneline origin/semana-02..origin/semana-03
  ```

  Verás tres commits, uno por cada artefacto lógico:

  | Commit | Mensaje |
  |---|---|
  | 1 | Define el plan de gestión de la configuración y la línea base LB-01 |
  | 2 | Resuelve la SC-001: el cliente se registra en la venta |
  | 3 | Redacta el enunciado del trabajo con la información base del proyecto |

- [ ] Lee el **cuerpo** completo de los mensajes (no solo el título):

  ```bash
  git log origin/semana-02..origin/semana-03
  ```

  Fíjate en el segundo: *"El comité aprueba RF-11 (Should) y RF-12 (Could) y agrega RNF-07 por la privacidad de los datos del cliente. La matriz pasa a la versión 1.1 y nace la línea base LB-01.1. El cambio entró por un mensaje de voz y se formalizó antes de tocar un solo artefacto."* Un compañero que no estuvo en la reunión entiende **qué** cambió y **por qué** sin preguntar a nadie.

- [ ] Abre la sección 4 del [plan GCS](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-03/proyecto/03-configuracion/plan-gcs.md) y copia en tu cuaderno las cuatro reglas de ramas y commits del equipo.
- [ ] Ejercicio rápido: reescribe estos mensajes malos como lo haría el Equipo Puente.

  | ❌ Mensaje | ✅ Tu versión |
  |---|---|
  | `update` | |
  | `arreglos varios` | |
  | `matriz final final v2` | |

> [!IMPORTANT]
> **Punto de control A.** Puedes explicar por qué el Equipo Puente hizo **tres commits** y no uno solo con todo, y qué gana el equipo con que `main` solo reciba cambios por pull request revisado. (Cada commit cuenta una decisión; si algo sale mal, se puede revisar o revertir sin arrastrar lo demás.)

### Bloque B · Gestión de la configuración: elementos, identificación y línea base

Abre el [plan de gestión de la configuración](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-03/proyecto/03-configuracion/plan-gcs.md).

- [ ] **Elementos de configuración.** Revisa la tabla de la sección 2. Por ejemplo:

  | ID | Elemento de configuración | Ubicación | Responsable | Entra en línea base |
  |---|---|---|---|---|
  | EC-01 | Acta de constitución del equipo | `proyecto/00-equipo/acta-equipo.md` | Bruno | — (documento interno) |
  | EC-04 | Matriz de requerimientos | `proyecto/02-requerimientos/matriz-requerimientos.csv` (y su vista `.md`) | Ana | LB-01 |
  | EC-08 | Código fuente del sistema | Repositorio de LP2 (`sales-backend`, `sales-frontend`) | Developers | Por versión liberada |

  Responde: ¿por qué el acta **no** entra en la línea base y la matriz **sí**? (El acta es un acuerdo interno; la matriz es un compromiso con la patrocinadora.)

- [ ] **Identificación y versiones.** Lee la sección 3. Anota las dos reglas que más te sirven: las versiones `mayor.menor` (cambio aprobado → sube la menor: 1.0 → 1.1) y los IDs que **no se reutilizan** (un requerimiento eliminado conserva su ID con estado *Retirado*).
- [ ] **Línea base.** Abre [`lineas-base.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-03/proyecto/03-configuracion/lineas-base.md):

  | Línea base | Elementos (versión) | Motivo | Aprobación | Fecha |
  |---|---|---|---|---|
  | **LB-01** Requerimientos | Problema de negocio 1.0 · Matriz de requerimientos 1.0 (10 RF, 6 RNF) · Diagramas de contexto y casos de uso | Validación de la matriz con la patrocinadora | Rosa y Ana | 25/03/2027 |
  | **LB-01.1** Requerimientos | Matriz de requerimientos 1.1 (12 RF, 7 RNF) · Casos de uso con CU-09 | SC-001 aprobada | Comité de control de cambios | 31/03/2027 |

- [ ] Comprueba con Git **exactamente** qué cambió entre ambas líneas base:

  ```bash
  git diff origin/semana-02 origin/semana-03 -- proyecto/02-requerimientos/matriz-requerimientos.csv
  ```

  Busca las filas nuevas (RF-11, RF-12, RNF-07, con `version` 1.1) y otro cambio que afecta a **todas** las filas: la columna `estado` pasó de *Propuesto* a *Aprobado*.

> [!IMPORTANT]
> **Punto de control B.** Sin mirar, define *línea base* con tus palabras e incluye la frase "solo cambia mediante…". Y di cuántos RF y RNF tiene la LB-01.1 (12 y 7).

### Bloque C · Control de cambios: el viaje de la SC-001

Abre la [solicitud SC-001](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-03/proyecto/03-configuracion/solicitudes/SC-001.md) y recórrela por secciones. Te conviene tener abierta, al mismo tiempo, la explicación interactiva (el recorrido anima este mismo flujo).

- [ ] **1. Del mensaje de voz a la solicitud.** La tabla inicial registra el *canal original*: "Mensaje de voz al grupo del equipo, formalizado en esta solicitud por Ana". El cambio no se rechazó por llegar por WhatsApp: se **formalizó**.
- [ ] **2. Descripción y justificación.** La descripción copia las palabras de Rosa; la justificación explica el valor (las bodegas necesitan nombre y RUC en el comprobante; conocer a los clientes frecuentes permite ofrecer promociones).
- [ ] **3. Análisis de impacto por dimensión.** Esta es la parte que el "sí, claro" del reto de arranque se saltó:

  | Dimensión | Impacto |
  |---|---|
  | **Requerimientos** | +2: **RF-11** Registrar clientes y asociarlos opcionalmente a una venta. **RF-12** Reporte de ventas por cliente en un periodo |
  | **Requerimientos existentes** | RF-04 (registrar venta) agrega un campo opcional; RF-07 no cambia |
  | **Esfuerzo estimado** | RF-11: 3 días-persona · RF-12: 2 días-persona |
  | **Cronograma** | +3 días si se aprueban ambos; +2 días solo con RF-11 en la primera entrega |
  | **Riesgos** | Se registran datos personales (DNI): exige cuidar la privacidad (ver RNF-07) |
  | **Calidad** | Un campo opcional mal validado puede bloquear ventas rápidas en caja |

  Observa que el análisis **descubrió un requerimiento nuevo** que nadie pidió: RNF-07 (privacidad). Eso solo pasa cuando alguien se sienta a analizar.

- [ ] **4. Alternativas.** El análisis no termina en "sí o no": propone A (todo como Should), B (RF-11 Should y RF-12 Could) y C (rechazar), con ventajas y desventajas.
- [ ] **5. Decisión del comité.** Revisa los votos:

  | Integrante | Rol en el comité | Voto |
  |---|---|:---:|
  | Rosa | Patrocinadora: decide sobre alcance, costo y plazo | B |
  | Ana | Enlace con el negocio | B |
  | Bruno | Coordinador: impacto en el cronograma | B |
  | Carla | Gestión de la configuración | A |

  Gana B (3 a 1). Fíjate en el ajuste: el cliente es **opcional**, para que una venta sin cliente se registre igual de rápido (protege **RNF-04**, usabilidad).

- [ ] **6. Implementación y registro.** La sección 6 tiene cuatro casillas marcadas (matriz 1.1 por PR revisado por Ana, CU-09 en el diagrama, LB-01.1, registro). Ahora abre el [registro de cambios](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-03/proyecto/03-configuracion/registro-cambios.csv) y ubica la única fila:

  ```csv
  id,fecha,solicitante,titulo,linea_base,impacto_dias,decision,fecha_decision,estado,artefactos_afectados
  SC-001,2027-03-29,Rosa (patrocinadora),Registrar al cliente en la venta,LB-01,2,Aprobada con ajuste: RF-11 Should; RF-12 Could; nuevo RNF-07,2027-03-31,Implementada,matriz-requerimientos v1.1; casos-uso.mmd
  ```

- [ ] Mira el efecto en el [diagrama de casos de uso](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-03/proyecto/diagramas/casos-uso.mmd): el nuevo **CU-09 Registrar cliente** *extiende* a CU-03 Registrar venta (es opcional, como decidió el comité).

> [!IMPORTANT]
> **Punto de control C.** Puedes contar la SC-001 en seis pasos sin mirar (voz → solicitud → impacto → alternativas → comité → PR y LB-01.1) y explicar por qué el registro dice `impacto_dias = 2` y no 3. (Porque se eligió B: RF-12 quedó como Could, fuera de la primera entrega.)

### Bloque D · Pruebas: ¿cada criterio de aceptación se puede probar?

Todavía no hay plan de pruebas (llega en la semana 15), pero la matriz ya contiene la semilla de cada prueba: su **criterio de aceptación**. Abre la [matriz v1.1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-03/proyecto/02-requerimientos/matriz-requerimientos.md).

- [ ] Clasifica en qué **nivel** se probaría cada criterio y si es **verificación** o **validación**:

  | ID | Criterio de aceptación (de la matriz) | Nivel | ¿V o V? |
  |---|---|---|---|
  | RF-04 | El total es la suma de cantidad × precio de cada línea, sin intervención manual | | |
  | RF-05 | Con stock 2 y una venta de 3 unidades, la venta se rechaza y el stock sigue en 2 | | |
  | RNF-05 | Si falla el descuento de stock, la venta no queda registrada | | |
  | RNF-03 | Prueba con 5 usuarios simultáneos: 95 % de las ventas en 2 s o menos | | |
  | RF-10 | Un VENDEDOR no ve las opciones de anular ventas ni de editar precios | | |
  | RNF-04 | Prueba con un vendedor que no usó el sistema: 2 min o menos | | |
  | RF-11 | Una venta sin cliente se registra igual; con cliente, el comprobante muestra su nombre y documento | | |

- [ ] Compara con tu vecino. Hay filas discutibles (RF-05 se puede probar como unitaria con un repositorio simulado o como integración con la base de datos real): lo importante es que **sepas justificar** tu elección.
- [ ] Practica la clasificación con el simulador B de la explicación interactiva.

> [!IMPORTANT]
> **Punto de control D.** Explica la diferencia entre verificación y validación con un ejemplo del Sistema de Ventas. (Verificación: comprobar que RNF-03 se cumple con 5 usuarios simultáneos. Validación: Rosa usa el sistema con las ventas reales de un día y confirma que le sirve.)

### Bloque E · El enunciado del trabajo

Abre el [enunciado del trabajo](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-03/proyecto/02-requerimientos/enunciado-trabajo.md).

- [ ] Ubica sus tres partes centrales y la **línea base** en la que se apoya (tabla inicial: "Base: Línea base LB-01.1 de requerimientos"). El enunciado se escribió **después** de resolver la SC-001, por eso ya incluye RF-11, RF-12 y RNF-07.
- [ ] Revisa cómo el alcance del producto se **traza** a la matriz:

  | Módulo | Requerimientos | Resultado visible |
  |---|---|---|
  | Ventas | RF-04, RF-05, RF-06, RF-11 | Venta con varios productos, total automático, descuento de stock, anulación controlada y cliente opcional |
  | Reportes | RF-07, RF-08, RF-12 | Ventas por fecha, productos más vendidos y ventas por cliente |

- [ ] Lee las **exclusiones**: "Facturación electrónica ante la SUNAT, compras a proveedores, venta en línea, y el mantenimiento posterior a la entrega". Una exclusión escrita hoy es un argumento para el comité mañana: si alguien pide facturación electrónica, ya está fuera del alcance acordado.
- [ ] Revisa los **criterios de aceptación del producto**: "Todos los requerimientos *Must* de la línea base vigente están implementados y probados". La línea base aparece otra vez: es la referencia de todo.

> [!IMPORTANT]
> **Punto de control E.** Para cada parte central del enunciado (necesidad, alcance, plan estratégico) puedes citar una frase del caso guía y explicar por qué es "información base" del Project Charter.

## 🚀 Ahora tu proyecto

Repite el taller con el proyecto de tu equipo. Parte de la matriz de requerimientos que validaste la semana pasada.

- [ ] **1. Crea la carpeta `proyecto/03-configuracion/`** (con la subcarpeta `solicitudes/`) y copia la [plantilla del plan de gestión de la configuración](../../plantillas/plan-gcs.md).
- [ ] **2. Identifica tus elementos de configuración:** todos los artefactos de las semanas 1 y 2, con su ID `EC-xx`, ubicación, responsable y si entran o no en la línea base.
- [ ] **3. Acuerda las reglas de ramas y commits** y configúralas en GitHub: protege `main` (*Settings → Branches*) para que solo reciba cambios por pull request con una aprobación.
- [ ] **4. Declara tu línea base LB-01** en `lineas-base.md`: la matriz que validó tu patrocinador, con su versión y fecha de aprobación.
- [ ] **5. Crea el registro de cambios** `registro-cambios.csv` con el mismo encabezado del caso guía.
- [ ] **6. Tramita tu primera solicitud de cambio** con la [plantilla de solicitud de cambio](../../plantillas/solicitud-cambio.md). Usa un cambio real (algo que tu patrocinador pidió después de validar la matriz) o, si aún no lo hay, la solicitud que tu equipo trabajó en la dinámica de hoy. Haz el análisis de impacto por dimensión, propone al menos dos alternativas y registra los votos.
- [ ] **7. Si la solicitud se aprueba**, actualiza la matriz (sube la versión menor y marca las filas nuevas), el diagrama afectado y la línea base, **en una rama y con pull request**.
- [ ] **8. Redacta el enunciado del trabajo** con la [plantilla del enunciado del trabajo](../../plantillas/enunciado-trabajo.md) en `proyecto/02-requerimientos/enunciado-trabajo.md` (esta es la actividad autónoma; empiézala en clase).

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo |
|---|---|
| `proyecto/03-configuracion/plan-gcs.md` | EC identificados, reglas de identificación y versiones, ramas y commits, líneas base, comité con quórum, flujo, registro y auditoría |
| `proyecto/03-configuracion/lineas-base.md` | LB-01 con elementos, versión, aprobación y fecha (y LB-01.1 si aprobaste un cambio) |
| `proyecto/03-configuracion/registro-cambios.csv` | Una fila por solicitud, con estado actualizado |
| `proyecto/03-configuracion/solicitudes/SC-001.md` | Solicitud completa: descripción, justificación, impacto por dimensión, alternativas, votos, implementación |
| `proyecto/02-requerimientos/enunciado-trabajo.md` | Necesidad del negocio, alcance del producto trazado a la matriz, plan estratégico, entregables, supuestos, restricciones, exclusiones |
| Historial de GitHub | Al menos un pull request revisado y aprobado por otro integrante, con mensajes de commit que expliquen el porqué |

## 🤝 Dinámica de equipo: "El comité de control de cambios" (25 min)

**Objetivo:** vivir un comité de control de cambios desde adentro, con presión de tiempo y opiniones encontradas, para que tu equipo sepa cómo tramitar los cambios de su propio proyecto.

**La solicitud simulada (no forma parte del caso guía; solo existe en esta clase):**

> **SC-S01 · Alerta de stock mínimo.** Rosa envía un audio: *"Ayer se nos acabó el aceite en pleno sábado y nadie se dio cuenta. Quiero que el sistema me avise cuando un producto baje de 5 unidades. Ah, y que me llegue un mensaje al celular."*

| Rol | Quién | Qué hace |
|---|---|---|
| **Solicitante** (Rosa) | 1 integrante | Defiende el cambio: por qué lo necesita, qué pasa si no se hace. Puede ceder en partes, no en todo |
| **Analista de impacto** | 1 o 2 integrantes | Estima el impacto por dimensión: requerimientos nuevos y afectados (RF-02, RF-05, N-02), esfuerzo, días, riesgos y calidad. Propone alternativas A, B y C |
| **Comité de control de cambios** | 2 integrantes (más Rosa, que también vota) | Pregunta, compara las alternativas y vota. Necesita quórum: Rosa y dos integrantes |
| **Gestor de la configuración** | 1 integrante | Registra la solicitud con su ID, controla el tiempo, anota los votos y dice qué artefactos cambiarían y a qué versión pasaría la línea base |

1. **(3 min)** El gestor de la configuración lee la solicitud en voz alta, le asigna un ID simulado y llena la tabla inicial de la [plantilla de solicitud de cambio](../../plantillas/solicitud-cambio.md) (fecha, solicitante, canal original, línea base afectada).
2. **(5 min)** La solicitante explica el valor del cambio. El comité solo puede hacer preguntas, no opinar todavía.
3. **(7 min)** Los analistas llenan la tabla de impacto por dimensión y proponen tres alternativas. Pista: ¿la alerta "dentro del sistema" y el "mensaje al celular" cuestan lo mismo? ¿El mensaje al celular choca con alguna exclusión o restricción del enunciado del trabajo (sin presupuesto para licencias)?
4. **(5 min)** El comité discute y vota en voz alta, uno por uno. El gestor anota cada voto y la decisión (aprobada, aprobada con ajuste, rechazada o diferida).
5. **(5 min)** El gestor de la configuración cierra: qué fila nueva tendría el registro de cambios, qué ID tendría el nuevo requerimiento, qué versión tendría la matriz y cuál sería la nueva línea base. El equipo anota **una** lección para su propio plan GCS.

> [!WARNING]
> No agregues la SC-S01 a los artefactos del caso guía ni a tu matriz, salvo que tu equipo decida usar una solicitud parecida en su propio proyecto. Es un ensayo: el objetivo es practicar el flujo, no cambiar el alcance del Sistema de Ventas.

> [!TIP]
> Si el comité aprueba "todo, tal cual" en dos minutos, el analista de impacto debe pedir la palabra: ¿cuántos días se agregan?, ¿quién los absorbe?, ¿qué requerimiento *Must* se retrasa? Un comité que nunca dice "no" o "todavía no" no está controlando nada.

## 🆘 ¿Te atascaste?

<details>
<summary><b>No sabemos qué artefactos son "elementos de configuración"</b></summary>

Pregúntate: *si este archivo cambia sin que nadie se entere, ¿alguien sale perjudicado?* Si la respuesta es sí (la patrocinadora, el docente, otro integrante), es un elemento de configuración. En la práctica, todo lo que está en `proyecto/` lo es. Lo que distingue a cada uno es si **entra o no en una línea base**: entran los compromisos con el cliente (problema, matriz, diagramas de requerimientos); los documentos internos (acta, mapa SWEBOK) se controlan, pero no se congelan.
</details>

<details>
<summary><b>Nuestro patrocinador todavía no pidió ningún cambio, ¿qué ponemos en la SC-001?</b></summary>

Tienes dos opciones honestas: (1) vuelve a revisar la entrevista y la validación de la semana 2; casi siempre hay un "y también quisiera…" que quedó fuera de la matriz; o (2) usa la solicitud que trabajaron en la dinámica, adaptada a tu proyecto, y anótalo en el canal original ("ejercicio de clase"). Lo que **no** vale es inventar un pedido del patrocinador que nunca existió.
</details>

<details>
<summary><b>¿Cada corrección de una tilde necesita una solicitud de cambio?</b></summary>

No. El control de cambios formal es para cambios que afectan a la **línea base**: alcance, prioridades, criterios de aceptación. Una errata se corrige con un pull request normal, revisado por otro integrante. Escribe esa diferencia en tu plan GCS para que nadie tenga que adivinarla.
</details>

<details>
<summary><b>Git me dice <i>protected branch hook declined</i> al hacer push a main</b></summary>

¡Funciona! Protegiste `main`. Crea una rama (`git switch -c docs/plan-gcs`), haz `git push -u origin docs/plan-gcs` y abre el pull request en GitHub. Otro integrante lo revisa y lo integra.
</details>

<details>
<summary><b>No sabemos cuántos días ponerle al análisis de impacto</b></summary>

Estima en **días-persona** por requerimiento nuevo o afectado y explica el supuesto ("3 días-persona: una pantalla, una tabla y su validación"). No necesitas precisión: necesitas que el comité compare alternativas con el mismo criterio. En la semana 4 aprenderás a estimar con más técnica para el Project Charter.
</details>

<details>
<summary><b>¿El enunciado del trabajo no es lo mismo que el problema de negocio?</b></summary>

No. El problema de negocio (semana 2) describe la **situación actual** y las necesidades. El enunciado del trabajo agrega **qué se va a entregar**: el alcance del producto trazado a la matriz, los entregables, los supuestos, las restricciones y las exclusiones. Puedes resumir el problema en la necesidad del negocio y enlazarlo, como hace el caso guía.
</details>

## 🏆 Retos por niveles

### 🥉 Básico · La SC-001 en una tira cómica

Dibuja (a mano o en una herramienta) la SC-001 en seis viñetas: el mensaje de voz, la solicitud, el análisis, las alternativas, la votación y la nueva línea base. Cada viñeta debe nombrar el **artefacto** que se produce en ese momento.

<details>
<summary>Pista</summary>

Los artefactos son: el mensaje de voz (no es artefacto todavía), `SC-001.md` (secciones 1 a 5), `matriz-requerimientos.csv` v1.1, `casos-uso.mmd` con CU-09, `lineas-base.md` y `registro-cambios.csv`.
</details>

### 🥈 Intermedio · Auditoría de la configuración del caso guía

Ejecuta la auditoría de la sección 8 del plan GCS sobre la rama `semana-03` del caso guía: verifica, con `git show` y `git diff`, cada casilla de la lista. Escribe un informe de media página con lo que encontraste, incluidas las diferencias o huecos que detectes entre los artefactos.

<details>
<summary>Pista</summary>

Compara las versiones que declara `lineas-base.md` con la tabla inicial de cada artefacto y con la columna `version` del CSV. Revisa también si cada requerimiento nuevo tiene su caso de uso en el diagrama, y en qué rama la columna `estado` de la matriz pasó a *Aprobado*.
</details>

### 🥇 Avanzado · Una regla automática para el repositorio

Diseña (no hace falta programarla) una regla que impida integrar en `main` un cambio a `matriz-requerimientos.csv` si no hay una fila nueva o actualizada en `registro-cambios.csv`. Describe dónde la pondrías (protección de ramas, plantilla de pull request, revisión obligatoria por la responsable de la configuración en un archivo `CODEOWNERS`, una verificación automática) y qué ventajas y riesgos tiene cada opción.

<details>
<summary>Pista</summary>

GitHub permite exigir la revisión de personas concretas según la ruta del archivo modificado (`CODEOWNERS`) y exigir que pasen verificaciones antes de integrar. Piensa también en el costo: una regla demasiado estricta hace que el equipo la evite.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Qué es una línea base y cómo se cambia?</b></summary>

Es un conjunto de elementos de configuración **revisados y aprobados formalmente** que sirve de referencia para el trabajo posterior y que **solo cambia mediante el control de cambios**. En el caso guía, la LB-01 (matriz 1.0) pasó a LB-01.1 (matriz 1.1) solo después de que el comité aprobó la SC-001.
</details>

<details>
<summary><b>2. Rosa es la patrocinadora y pidió el cambio. ¿Por qué el equipo no lo implementó de inmediato?</b></summary>

Porque todo cambio tiene impacto en requerimientos, cronograma, riesgos y calidad que hay que conocer antes de decidir. El análisis de la SC-001 descubrió dos cosas que Rosa no había pedido: un riesgo de privacidad (que dio origen a RNF-07) y un efecto sobre la rapidez en caja (por eso el cliente quedó opcional). Rosa sí tiene autoridad para decidir, pero **en el comité y con la información del análisis**.
</details>

<details>
<summary><b>3. "Con 5 usuarios simultáneos, el 95 % de las ventas responde en 2 s o menos." ¿Qué nivel de prueba es y es verificación o validación?</b></summary>

Es una prueba de **sistema** (el sistema completo frente a un requerimiento no funcional, RNF-03) y es **verificación**: compara el producto con su especificación. La validación sería que la gerente confirme, usando el sistema, que la caja ya no se atasca.
</details>

<details>
<summary><b>4. ¿Qué diferencia hay entre el registro de cambios y la solicitud de cambio?</b></summary>

La **solicitud** (`SC-001.md`) es el expediente completo de un cambio: descripción, justificación, impacto, alternativas, votos e implementación. El **registro** (`registro-cambios.csv`) es la lista de **todas** las solicitudes con su estado actual: es el *registro del estado* de la configuración y permite saber de un vistazo qué está pendiente, aprobado, rechazado o implementado.
</details>

<details>
<summary><b>5. ¿Cuáles son las tres partes centrales del enunciado del trabajo y para qué sirve?</b></summary>

**Necesidad del negocio** (por qué), **descripción del alcance del producto** (qué) y **plan estratégico** (con qué objetivo de la organización se alinea). Sirve como información base para formular el Project Charter de la semana 4.
</details>

## 🏠 Actividad autónoma (2 h)

**Recolección de la información base (enunciado de trabajo).**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/02-requerimientos/enunciado-trabajo.md` completo, con la [plantilla del enunciado del trabajo](../../plantillas/enunciado-trabajo.md): necesidad del negocio, alcance del producto trazado a los IDs de tu matriz, plan estratégico, entregables, supuestos, restricciones, exclusiones y criterios de aceptación.
- [ ] Al menos **un dato confirmado con tu organización** para el plan estratégico (un objetivo, una meta o un plan del negocio) y anotado con su fuente ("conversación con … el dd/mm").
- [ ] Al menos **tres exclusiones** explícitas: lo que tu patrocinador podría esperar y no se hará.
- [ ] El plan GCS, la línea base, el registro de cambios y la SC-001 terminados (si no los cerraste en clase).
- [ ] Todo integrado en `main` por **pull request** revisado y aprobado por otro integrante.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Explicar los principios de la construcción (minimizar la complejidad, anticipar el cambio, aplicar estándares, integrar con frecuencia) y aplicarlos con ramas, commits y pull requests.
- [ ] Distinguir los niveles de prueba (unitaria, integración, sistema, aceptación) y la verificación de la validación.
- [ ] Identificar elementos de configuración, declarar una línea base y llevar el registro de su estado.
- [ ] Tramitar una solicitud de cambio: registro, análisis de impacto por dimensión, alternativas, decisión del comité e implementación por pull request.
- [ ] Redactar el enunciado del trabajo con necesidad del negocio, alcance del producto y plan estratégico.

**Guarda tu avance:**

```bash
git switch -c docs/semana-03-configuracion
git add proyecto/
git commit -m "Define el plan de gestión de la configuración y la línea base LB-01"
git push -u origin docs/semana-03-configuracion   # luego abre el pull request en GitHub
```

Compara con el caso guía: `git diff origin/semana-02 origin/semana-03 -- proyecto/` desde el repositorio del curso.

**La próxima semana:** verás de forma conceptual las áreas de Operaciones y Mantenimiento de SWEBOK y formularás el **Project Charter** de tu proyecto a partir del enunciado del trabajo y de la línea base que dejaste hoy. Llega con el enunciado del trabajo revisado por todo el equipo.
