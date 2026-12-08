# Semana 4 · SWEBOK: Operaciones y Mantenimiento · Project Charter

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 1. Cuerpo de Conocimiento de Ingeniería de Software | 4 de 16 | 05/04–11/04/2027 | [`semana-03`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-03) | [`semana-04`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-04) | 4 h académicas (2 h teoría + 2 h práctica) + 2 h autónomas |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Calcular el costo antes de edificar

**Lectura:** Lucas 14:28-30

**Idea central del pasaje:** Jesús usa la imagen de alguien que quiere construir una torre: antes de empezar se sienta a calcular si tiene con qué terminarla, para no dejarla a medias y quedar en ridículo. Comprometerse en serio exige pensar antes de actuar.

El Project Charter es ese momento de sentarse a calcular. Antes de escribir una sola historia de usuario, el equipo y la patrocinadora acuerdan para qué existe el proyecto, qué objetivos persigue, qué entra y qué no, cuánto costará, quiénes participan y qué riesgos podrían hacerlo fracasar. Parece lento, pero la torre a medio construir es la imagen exacta de un proyecto que arrancó con entusiasmo y sin cálculo: mucho esfuerzo, poco valor y un equipo desanimado. Calcular no es desconfiar de Dios ni del equipo; es mayordomía responsable del tiempo, del dinero y de la confianza de quien nos encarga el trabajo. Y hay una libertad en ello: cuando sabes con qué cuentas, puedes decir con serenidad qué sí puedes prometer.

**Para dialogar:** ¿Qué «torres a medio construir» has visto (proyectos, trabajos, propósitos personales)? ¿Qué cálculo faltó al principio?

**Aplicación práctica:** En el Charter de tu proyecto, escribe al menos un riesgo que de verdad te preocupe y una acción concreta para reducirlo.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Al terminar la sesión, tu equipo tendrá en `proyecto/04-charter/` el **primer borrador completo** de tres artefactos:

1. El **Project Charter** (acta de constitución del proyecto): propósito, objetivos SMART trazados a los requerimientos, alcance, hitos, equipo, interesados, presupuesto, riesgos, supuestos, criterios de éxito y aprobación.
2. La **EDT** (estructura de desglose del trabajo) con su **diccionario**.
3. El **registro de riesgos** con probabilidad, impacto, nivel y respuesta.

El Charter es el **producto de la Unidad 1**: la próxima semana lo expones en la evaluación. Todo lo que hiciste desde la semana 1 (acta, mapa SWEBOK, matriz de requerimientos, línea base, enunciado del trabajo) desemboca aquí.

> [!NOTE]
> Hoy también cierras el recorrido por las áreas del ciclo de desarrollo de SWEBOK con **Operaciones** (KA 6) y **Mantenimiento** (KA 7). Las verás solo a nivel **conceptual**: en este curso no generan artefactos y el Charter las deja explícitamente **fuera del alcance**.

## 🔥 Reto de arranque

Lee este caso (hipotético, pero muy frecuente en proyectos de estudiantes y de empresas pequeñas) y discútelo en grupos de tres durante **7 minutos**:

> Un equipo acordó "de palabra" con la dueña de una librería hacerle un sistema de inventario. Empezaron a programar el mismo día. A las seis semanas:
>
> - La dueña preguntó cuándo estaría lista "la parte de facturación electrónica". El equipo nunca pensó hacerla; ella siempre la dio por incluida.
> - Dos integrantes trabajaron una semana en lo mismo, porque nadie había repartido el trabajo.
> - La dueña cambió de opinión tres veces sobre los reportes y el equipo rehízo todo cada vez.
> - El servidor gratuito que usaban dejó de funcionar y nadie lo había previsto.
> - Al final, la dueña dijo "esto no es lo que yo quería" y no hubo forma de demostrar qué se había prometido.

1. ¿Qué **documento** habría evitado la discusión sobre la facturación electrónica? ¿En qué parte de ese documento debía estar escrita?
2. ¿Qué herramienta habría evitado que dos personas hicieran lo mismo?
3. ¿Cuál de los problemas era un **riesgo** que se pudo prever? ¿Cómo lo redactarías?
4. ¿Cómo se habría podido decir, objetivamente, si el proyecto tuvo éxito?

> [!TIP]
> Las respuestas son, en orden: el **alcance** del Project Charter (con su columna *Fuera del alcance*), la **EDT** con responsables, el **registro de riesgos** y los **criterios de éxito** con objetivos medibles. Hoy construyes las cuatro cosas.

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

### Después de la entrega: Operaciones (KA 6) y Mantenimiento (KA 7)

**Operaciones estudia cómo se pone y se mantiene el software funcionando.** *Software Engineering Operations* es un área nueva en SWEBOK v4.0. Trata de planificar la operación, preparar los ambientes, desplegar y entregar versiones, monitorear el sistema en uso, atender incidentes y respaldar y recuperar datos. En el Minimarket El Puente sería, por ejemplo, decidir dónde corre el servidor, cómo se instala una versión nueva sin detener las cajas y qué se hace si se cae la conexión.

**Mantenimiento estudia las modificaciones después de la entrega.** *Software Maintenance* (KA 7) parte de una realidad: el software se sigue cambiando cuando ya está en uso. SWEBOK clasifica el mantenimiento en cuatro categorías:

| Categoría | Para qué se modifica el software | Ejemplo en el Sistema de Ventas (hipotético) |
|---|---|---|
| **Correctivo** | Corregir fallas descubiertas después de la entrega | El total del día suma una venta anulada y hay que corregirlo |
| **Adaptativo** | Mantenerlo usable en un entorno que cambió | El minimarket queda obligado a emitir comprobantes electrónicos y el sistema debe conectarse con ese servicio |
| **Perfectivo** | Mejorar el rendimiento, la mantenibilidad u otros atributos, o atender nuevas necesidades del usuario | La gerente pide un reporte de ventas por hora del día |
| **Preventivo** | Detectar y corregir fallas latentes antes de que se conviertan en fallas reales | Actualizar una biblioteca con una vulnerabilidad conocida antes de que alguien la explote |

> [!IMPORTANT]
> **En este curso, Operaciones y Mantenimiento no generan artefactos.** El curso cubre el **desarrollo**; el mantenimiento y la evolución se estudian en otro curso. Por eso el Charter del caso guía las deja fuera del alcance en su sección 12: *«La operación diaria del sistema la asume el minimarket con el manual de usuario. El mantenimiento y la evolución del sistema quedan fuera del alcance de este proyecto: si la patrocinadora los necesita, se formularán como un proyecto nuevo.»* Escribirlo evita que alguien suponga que el equipo seguirá corrigiendo y mejorando el sistema gratis después de la semana 16.

### Gestión (KA 9) y Economía (KA 15): el Project Charter

**El Project Charter es el documento que da origen formal al proyecto.** Dice por qué existe el proyecto, qué va a lograr, qué incluye y qué no, quién lo hace, cuánto cuesta, qué puede salir mal y quién lo autoriza. En la literatura de dirección de proyectos del Project Management Institute (la guía PMBOK) se le llama *acta de constitución del proyecto*: el documento con el que el patrocinador autoriza el proyecto y le da al equipo autoridad para usar recursos. En SWEBOK, este trabajo corresponde a la **iniciación y definición del alcance** dentro de *Software Engineering Management* (KA 9), y la estimación de costos y el análisis de riesgos se apoyan en *Software Engineering Economics* (KA 15).

**El Charter no se escribe desde cero: se arma con lo que ya tienes.**

```mermaid
flowchart LR
    P["Problema de negocio<br/>N-01 … N-05 (S2)"] --> M["Matriz de requerimientos<br/>RF y RNF · LB-01.1 (S2–S3)"]
    P --> E["Enunciado del trabajo<br/>alcance, entregables,<br/>supuestos (S3)"]
    M --> O["Objetivos SMART<br/>OE-1 … OE-5"]
    E --> A["Alcance<br/>dentro / fuera"]
    E --> T["EDT + diccionario"]
    T --> H["Hitos y equipo"]
    T --> C["Estimación y<br/>presupuesto"]
    T --> R["Registro de riesgos<br/>P × I"]
    O --> CH["PROJECT CHARTER v1.0"]
    A --> CH
    H --> CH
    C --> CH
    R --> CH
    CH --> AP["Aprobación de la<br/>patrocinadora (S5)"]
```

**Las 14 secciones del Charter del caso guía y la pregunta que responde cada una:**

| # | Sección | Pregunta que responde |
|:---:|---|---|
| 1 | Propósito y justificación | ¿Por qué vale la pena hacer este proyecto ahora? |
| 2 | Problema | ¿Qué duele hoy en la organización? |
| 3 | Objetivos | ¿Qué resultados medibles vamos a lograr y con qué requerimientos? |
| 4 | Alcance | ¿Qué incluye y, sobre todo, qué **no** incluye? |
| 5 | Entregables y EDT | ¿Qué productos concretos se entregan? |
| 6 | Hitos | ¿Cuáles son los momentos de control y sus fechas? |
| 7 | Equipo | ¿Quién hace qué y con qué dedicación? |
| 8 | Interesados | ¿A quién le importa el proyecto y cómo lo atendemos? |
| 9 | Estimación y presupuesto | ¿Cuánto esfuerzo y dinero representa? |
| 10 | Riesgos principales | ¿Qué puede salir mal y qué haremos? |
| 11 | Supuestos y restricciones | ¿Qué damos por cierto y qué nos limita? |
| 12 | Después de la entrega | ¿Quién opera y quién mantiene el sistema? |
| 13 | Criterios de éxito | ¿Cómo sabremos que el proyecto salió bien? |
| 14 | Aprobación | ¿Quién autoriza el proyecto? |

### Objetivos SMART y trazabilidad

**Un objetivo SMART es específico, medible, alcanzable, relevante y con plazo** (*Specific, Measurable, Achievable, Relevant, Time-bound*). La prueba rápida: si al final del semestre no puedes responder «sí, se cumplió» o «no, se cumplió solo en parte» con un número, el objetivo no es medible.

| ❌ Objetivo vago | ✅ Objetivo SMART del caso guía |
|---|---|
| "Agilizar las ventas" | OE-1 · Venta de 6 productos en **≤ 1 min** (hoy 3 min 40 s), medido en la semana 16 |
| "Mejorar el control del inventario" | OE-2 · **0** ventas registradas con stock insuficiente |
| "Dar seguridad al sistema" | OE-4 · **100 %** de anulaciones con usuario y motivo registrados |

**La trazabilidad une todo.** Cada objetivo específico nace de una **necesidad** (N-xx) del problema de negocio y se cumple mediante **requerimientos** (RF/RNF). Si un requerimiento no está trazado a ningún objetivo, sobra o falta un objetivo; si un objetivo no tiene requerimientos, nadie lo va a construir.

### Alcance, EDT y diccionario

**El alcance tiene dos columnas, y la segunda es la que evita conflictos.** *Fuera del alcance* deja por escrito lo que alguien podría suponer incluido (en el caso: facturación electrónica ante la SUNAT, compras a proveedores, venta en línea, mantenimiento posterior, balanzas y lectores de código de barras).

**La EDT descompone el trabajo total en entregables cada vez más pequeños.** Tres reglas:

1. **Regla del 100 %:** la suma de los hijos es exactamente el trabajo del padre; nada falta y nada sobra. Si el enunciado promete una capacitación, algún paquete debe incluirla.
2. **Entregables, no actividades:** cada caja es un **sustantivo** que se puede revisar ("Matriz de requerimientos"), no un verbo ("Levantar requerimientos").
3. **Paquetes de trabajo:** el último nivel; cada uno tiene responsable y criterio de terminado.

**El diccionario de la EDT** describe cada paquete en una tabla: código, criterio de terminado, requerimientos que cubre, responsable y semana. Sin diccionario, la EDT es solo un dibujo.

### Hitos, equipo e interesados

**Un hito es un momento de control con fecha y criterio verificable**, no una tarea: "H1 · Charter aprobado · 12/04/2027 · firma de la patrocinadora". La sección de equipo indica responsabilidades y **dedicación** (horas por semana), que es la base de la estimación. La de interesados (*stakeholders*) dice qué le interesa a cada uno y qué **estrategia** seguirá el equipo con él.

### Estimación y presupuesto (KA 15)

**Estimar es predecir con incertidumbre, y por eso se declara el método.** El caso guía usa **juicio de expertos** sobre la EDT: 5 integrantes × 6 h/semana × 13 semanas = 390 horas-persona. El presupuesto valoriza ese esfuerzo, suma los recursos (servidor, materiales) y agrega una **reserva de contingencia** (10 %) para los riesgos identificados. Aunque el equipo no cobre, el presupuesto muestra a la patrocinadora el valor del trabajo: es una decisión económica.

### Riesgos

**Un riesgo es un evento incierto que, si ocurre, afecta a un objetivo.** Se redacta con la forma **«Si _causa o evento_, entonces _consecuencia_»**. Se califica con **probabilidad (P)** e **impacto (I)** en escala de 1 a 5, y el **puntaje** es P × I:

| Puntaje P × I | Nivel | Qué se hace |
|:---:|---|---|
| 1 a 5 | **Bajo** | Se acepta y se vigila |
| 6 a 11 | **Medio** | Respuesta planificada y responsable |
| 12 a 25 | **Alto** | Respuesta inmediata; aparece en el Charter |

| Respuesta | Idea | Ejemplo del caso |
|---|---|---|
| **Evitar** | Cambiar el plan para que el riesgo no pueda ocurrir | R-06: no usar datos reales de clientes en las pruebas |
| **Mitigar** | Bajar la probabilidad o el impacto | R-02: todo cambio pasa por solicitud y comité |
| **Transferir** | Pasar el impacto a un tercero (seguro, proveedor, contrato) | Contratar un hosting con garantía de disponibilidad (no se usó en el caso) |
| **Aceptar** | Asumirlo, a veces con un plan de contingencia | R-04: usar 50 productos de prueba hasta recibir la lista real |

### Supuestos, criterios de éxito y aprobación

**Un supuesto es algo que se da por cierto sin haberlo comprobado; una restricción es un límite que no se puede cambiar.** Cada supuesto es una fuente de riesgo: el caso supone "conexión a internet estable" y por eso registra R-05. Los **criterios de éxito** dicen cómo se juzgará el proyecto al final, y la **aprobación** es la firma del patrocinador: sin ella, el Charter es solo una propuesta.

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 4:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-04/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-04/index.html`](../../interactivo/semana-04/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

El Equipo Puente formuló su Charter en la rama `semana-04`. Tres artefactos nuevos aparecen en `proyecto/04-charter/`. Primero mira qué cambió respecto de la semana anterior:

```bash
git switch semana-04
git diff --stat semana-03 semana-04 -- proyecto
git log --oneline semana-03..semana-04
```

Verás tres commits: la EDT con su diccionario, los siete riesgos y el Charter.

### Bloque A · Del enunciado del trabajo al propósito

Abre lado a lado el [enunciado del trabajo](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-04/proyecto/02-requerimientos/enunciado-trabajo.md) (semana 3) y el [Project Charter](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-04/proyecto/04-charter/project-charter.md).

- [ ] Ubica de dónde salió cada sección del Charter:

  | Enunciado del trabajo (S3) | Charter (S4) |
  |---|---|
  | 1. Necesidad del negocio | 1. Propósito y justificación · 2. Problema |
  | 2. Descripción del alcance del producto (módulos) | 4. Alcance · 5. EDT (1.4.1 a 1.4.4) |
  | 3. Entregables | 5. EDT (1.6 Entrega) |
  | 5. Supuestos y restricciones | 11. Supuestos y restricciones |
  | 6. Exclusiones | 4. Fuera del alcance · 12. Después de la entrega |
  | 7. Criterios de aceptación del producto | 13. Criterios de éxito |

- [ ] Lee la sección 1. Fíjate en que la justificación tiene un **número**: el cierre de caja de 40 minutos diarios equivale a unas **20 horas al mes** de trabajo de la supervisora. Una justificación sin datos ("el sistema será útil") no convence a nadie.
- [ ] Busca qué secciones del Charter **no** vienen del enunciado (objetivos SMART, hitos, equipo, presupuesto, riesgos, aprobación). Esas son el trabajo nuevo de hoy.

> [!IMPORTANT]
> **Punto de control A.** Puedes explicar en una oración la diferencia entre el enunciado del trabajo y el Charter: el enunciado dice **qué** se entrega y **por qué**; el Charter, además, dice **cómo se medirá**, **cuándo**, **con quién**, **cuánto cuesta**, **qué puede fallar** y **quién lo autoriza**.

### Bloque B · Objetivos SMART trazados a los requerimientos

Lee la sección 3 del Charter. El objetivo general es: *«implementar un sistema web de ventas que registre las ventas con descuento automático de stock, controle el acceso por roles y entregue reportes de ventas, al 28/06/2027»*. Los objetivos específicos son:

| ID | Objetivo específico (SMART) | Indicador y meta | Necesidad | Requerimientos |
|---|---|---|---|---|
| OE-1 | Reducir el tiempo de registro de una venta | Venta de 6 productos en **≤ 1 min** (hoy 3 min 40 s) | N-01 | RF-03, RF-04, RNF-03, RNF-04, RNF-06 |
| OE-2 | Mantener el stock actualizado en tiempo real | **0** ventas registradas con stock insuficiente | N-02 | RF-02, RF-05, RF-06, RNF-05 |
| OE-3 | Entregar información para decidir compras | Reporte diario y de más vendidos en **≤ 5 s** | N-03 | RF-07, RF-08, RF-11, RF-12 |
| OE-4 | Controlar las operaciones sensibles por rol | **100 %** de anulaciones con usuario y motivo registrados | N-04 | RF-06, RF-09, RF-10, RNF-01, RNF-02, RNF-07 |
| OE-5 | Ordenar el catálogo de productos | **350** productos cargados con categoría, precio y stock | N-05 | RF-01, RF-02 |

- [ ] Verifica la letra **M** de cada objetivo: ¿tiene un número y una forma de medirlo? (Sí: minutos, cantidad de ventas, segundos, porcentaje y cantidad de productos.)
- [ ] Verifica la letra **T**: el plazo está en el objetivo general (28/06/2027) y en el criterio de éxito 1 (*medida en la semana 16*).
- [ ] **Verificación clave de trazabilidad.** Abre la [matriz de requerimientos v1.1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-04/proyecto/02-requerimientos/matriz-requerimientos.md) (línea base LB-01.1, 12 RF y 7 RNF) y marca, uno por uno, en qué objetivo aparece cada requerimiento:

  | Requerimiento | Objetivo(s) | Requerimiento | Objetivo(s) |
  |---|---|---|---|
  | RF-01 | OE-5 | RF-11 | OE-3 |
  | RF-02 | OE-2, OE-5 | RF-12 | OE-3 |
  | RF-03 | OE-1 | RNF-01 | OE-4 |
  | RF-04 | OE-1 | RNF-02 | OE-4 |
  | RF-05 | OE-2 | RNF-03 | OE-1 |
  | RF-06 | OE-2, OE-4 | RNF-04 | OE-1 |
  | RF-07 | OE-3 | RNF-05 | OE-2 |
  | RF-08 | OE-3 | RNF-06 | OE-1 |
  | RF-09 | OE-4 | RNF-07 | OE-4 |
  | RF-10 | OE-4 | | |

- [ ] Comprueba la coherencia con la matriz: cada requerimiento está en el objetivo de **una de sus necesidades**. Por ejemplo, RF-06 tiene las necesidades N-02 y N-04 en la matriz, y por eso aparece en OE-2 y OE-4. RF-11 tiene N-01 y N-03, y el equipo lo ubicó en OE-3.

> [!IMPORTANT]
> **Punto de control B (clave).** Los **19 requerimientos** (RF-01 a RF-12 y RNF-01 a RNF-07) están trazados a **al menos un** objetivo específico, y cada OE-1 a OE-5 tiene al menos un requerimiento. En el caso guía, **todos lo están**. Si en tu proyecto queda un requerimiento huérfano, decide: ¿sobra el requerimiento o falta un objetivo?

### Bloque C · Alcance y EDT

- [ ] Lee la sección 4 (*Alcance*) y cuenta las exclusiones: son cinco, entre ellas *Mantenimiento y evolución después de la entrega*. Compara con las exclusiones del enunciado del trabajo: el Charter agregó una nueva (*Integración con balanzas o lectores de código de barras*).
- [ ] Abre la [EDT](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-04/proyecto/04-charter/edt.md). Tiene **6 entregables principales** y **16 paquetes de trabajo**. Este es su primer nivel, con la rama 1.4 desplegada:

```mermaid
flowchart TD
    P["1.0 Sistema de Ventas"] --> G["1.1 Gestión del proyecto"]
    P --> R["1.2 Requerimientos"]
    P --> D["1.3 Arquitectura y diseño"]
    P --> C["1.4 Sistema construido"]
    P --> T["1.5 Pruebas"]
    P --> E["1.6 Entrega"]
    C --> C1["1.4.1 Módulo Catálogo"]
    C --> C2["1.4.2 Módulo Ventas"]
    C --> C3["1.4.3 Módulo Reportes"]
    C --> C4["1.4.4 Módulo Seguridad"]
```

- [ ] **Aplica la regla del 100 %** a la rama 1.4: los cuatro módulos del enunciado (Catálogo, Ventas, Reportes, Seguridad) cubren entre todos RF-01 a RF-12, sin repetir ninguno. Revísalo en el diccionario:

  | Código | Paquete de trabajo | Criterio de terminado | Requerimientos | Responsable | Semana |
  |---|---|---|---|---|:---:|
  | 1.4.1 | Módulo Catálogo | Pruebas aprobadas | RF-01, RF-02, RF-03 | Developers | 9–10 |
  | 1.4.2 | Módulo Ventas | Pruebas aprobadas | RF-04, RF-05, RF-06, RF-11 | Developers | 10–13 |
  | 1.4.3 | Módulo Reportes | Pruebas aprobadas | RF-07, RF-08, RF-12 | Developers | 13 |
  | 1.4.4 | Módulo Seguridad | Pruebas aprobadas | RF-09, RF-10 | Developers | 11–13 |

- [ ] Aplica la regla del 100 % a la rama 1.6: los cuatro entregables del enunciado (sistema instalado, manual, capacitación, informe) están en 1.6.1, 1.6.2 (*Manual de usuario y capacitación*) y 1.6.3.
- [ ] Comprueba que **todos** los nombres son sustantivos: "Matriz de requerimientos", no "Levantar requerimientos".

> [!IMPORTANT]
> **Punto de control C.** Sabes responder: si el Equipo Puente agregara un paquete "1.4.5 Programar la facturación electrónica", ¿qué dos reglas rompería? (Está **fuera del alcance** y está redactado como **actividad**, con un verbo.)

### Bloque D · Hitos, equipo, interesados y presupuesto

- [ ] Lee la sección 6. Son **8 hitos**, de *H1 · Charter aprobado (12/04/2027)* a *H8 · Entrega y sustentación (28/06/2027)*. Cada uno tiene un **criterio**: por ejemplo, H7 se cumple cuando *todos los casos Must están aprobados*.
- [ ] Lee la sección 7: los cinco integrantes tienen una responsabilidad y **6 h/semana** de dedicación. Los roles de Scrum se agregarán en la versión 1.2 del Charter (semana 6).
- [ ] Lee la sección 8: aparecen cuatro interesados, cada uno con una **estrategia** (por ejemplo, a los cuatro vendedores se les involucra con pruebas de usabilidad de RNF-04 y capacitación).
- [ ] **Rehaz las cuentas** del presupuesto de la sección 9:

  | Concepto | Cálculo | Monto (S/) |
  |---|---|---:|
  | Horas del equipo (costo referencial de practicante) | 390 h × S/ 15 | 5 850.00 |
  | Servidor en la nube (4 meses) | 4 × S/ 60 | 240.00 |
  | Capacitación (material impreso) | Global | 50.00 |
  | **Subtotal** | | **6 140.00** |
  | Reserva de contingencia (10 %) | | 614.00 |
  | **Total referencial** | | **6 754.00** |

> [!IMPORTANT]
> **Punto de control D.** Puedes reproducir el cálculo 5 × 6 × 13 = 390 horas-persona, explicar por qué se cuentan 13 semanas (de la semana 4 a la 16) y decir para qué sirve la reserva de contingencia (cubrir el costo de los riesgos que se materialicen).

### Bloque E · Registro de riesgos

Abre [`riesgos.csv`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-04/proyecto/04-charter/riesgos.csv). Tiene estas columnas: `id, riesgo, categoria, probabilidad, impacto, puntaje, nivel, respuesta, accion, responsable, estado`.

| ID | Riesgo | P | I | P × I | Nivel | Respuesta |
|---|---|:---:|:---:|:---:|---|---|
| R-01 | Si la patrocinadora no está disponible para validar, los requerimientos se aprueban tarde | 3 | 4 | 12 | Alto | Mitigar |
| R-02 | Si llegan cambios de alcance frecuentes, el cronograma se extiende | 4 | 3 | 12 | Alto | Mitigar |
| R-03 | Si un integrante abandona el curso, sus tareas quedan sin responsable | 2 | 4 | 8 | Medio | Mitigar |
| R-04 | Si la lista de productos llega tarde, no se puede probar con datos reales | 3 | 3 | 9 | Medio | Aceptar (plan de contingencia) |
| R-05 | Si la conexión a internet del minimarket es inestable, no se pueden registrar ventas | 3 | 5 | 15 | Alto | Mitigar |
| R-06 | Si se exponen los datos personales de los clientes, se afecta su privacidad y la reputación del negocio | 2 | 5 | 10 | Medio | Evitar |
| R-07 | Si la carga académica de fin de ciclo es alta, las tareas de las semanas 13 a 16 se atrasan | 4 | 3 | 12 | Alto | Mitigar |

- [ ] Verifica que cada riesgo está redactado como **«Si…, entonces…»** (la palabra *entonces* está implícita después de la coma).
- [ ] Recalcula los siete puntajes y comprueba los niveles con la escala Bajo ≤ 5, Medio 6–11, Alto ≥ 12.
- [ ] Comprueba que los **cuatro riesgos Altos** (R-05, R-01, R-02, R-07) son exactamente los que aparecen en la sección 10 del Charter, ordenados de mayor a menor puntaje.
- [ ] Relaciona R-05 con el supuesto del enunciado *«conexión a internet estable»*: el riesgo existe porque el supuesto podría ser falso.
- [ ] Observa que **ningún riesgo usa *Transferir***: en un proyecto académico sin presupuesto es difícil pasarle el impacto a un tercero.

> [!IMPORTANT]
> **Punto de control E.** Puedes mover mentalmente R-03 a probabilidad 3 y decir qué pasa: 3 × 4 = 12, sube a **Alto** y tendría que aparecer en la sección 10 del Charter. Practícalo con el simulador de la matriz en la explicación interactiva.

### Bloque F · Después de la entrega, éxito y aprobación

- [ ] Lee la sección 12. Relaciónala con la teoría: ¿qué categoría de mantenimiento sería atender un error que aparezca en julio? (Correctivo, y queda fuera del proyecto.)
- [ ] Lee los tres criterios de éxito de la sección 13: metas de los cinco OE medidas en la semana 16, casos *Must* aprobados y acta de aceptación firmada.
- [ ] Lee la sección 14: el coordinador firmó el 09/04/2027; la firma de Rosa está **pendiente** para la evaluación del 12/04/2027 (hito H1).

> [!IMPORTANT]
> **Punto de control F.** El Charter del caso es la **versión 1.0** y aún no está aprobado. Sabes explicar por qué eso es correcto: la aprobación es un hito (H1) que ocurre en la evaluación de la Unidad 1, después de que la patrocinadora lo revisa.

## 🚀 Ahora tu proyecto

Repite el taller con el proyecto de tu equipo. Usa como insumos tu matriz de requerimientos en línea base y tu enunciado del trabajo de la semana 3.

- [ ] **1. Crea la carpeta** `proyecto/04-charter/` y copia las tres plantillas: [Project Charter](../../plantillas/project-charter.md), [EDT](../../plantillas/edt.md) y [registro de riesgos](../../plantillas/registro-riesgos.md) (este último como `riesgos.csv`).
- [ ] **2. Propósito y problema:** redacta la justificación con **al menos un dato** de tu organización (tiempo, dinero, errores, quejas).
- [ ] **3. Objetivos:** un objetivo general con fecha y de 3 a 5 objetivos específicos, cada uno con indicador, meta numérica, necesidad (N-xx) y requerimientos.
- [ ] **4. Trazabilidad:** arma la tabla requerimiento → objetivo del Bloque B. Ningún RF ni RNF de tu línea base puede quedar sin objetivo.
- [ ] **5. Alcance:** al menos **4 exclusiones**, incluida *mantenimiento y evolución después de la entrega*.
- [ ] **6. EDT:** de 4 a 7 entregables principales; paquetes de trabajo con nombre de sustantivo, y diccionario con criterio de terminado, requerimientos, responsable y semana.
- [ ] **7. Hitos, equipo e interesados:** al menos 6 hitos con fecha del calendario del curso y criterio verificable.
- [ ] **8. Presupuesto:** método de estimación declarado, cálculo de horas, recursos y reserva de contingencia.
- [ ] **9. Riesgos:** al menos **6 riesgos** en formato «Si…, entonces…», de distintas categorías, con P, I, puntaje, nivel, respuesta, acción y responsable. Los **Altos** pasan a la sección 10 del Charter.
- [ ] **10. Sección 12, criterios de éxito y aprobación:** deja la firma del patrocinador como *Pendiente* hasta la semana 5.

> [!TIP]
> Prueba primero el **constructor de Project Charter** de la explicación interactiva: valida tus objetivos y tu alcance mientras escribes y te entrega el Markdown listo para pegar en `project-charter.md`.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo |
|---|---|
| `proyecto/04-charter/project-charter.md` | Las 14 secciones; objetivos SMART con indicador y meta; todos los RF/RNF trazados a un objetivo; alcance con exclusiones; presupuesto con contingencia; riesgos altos; firma pendiente del patrocinador |
| `proyecto/04-charter/edt.md` | Diagrama Mermaid de la EDT y diccionario completo de los paquetes de trabajo |
| `proyecto/04-charter/riesgos.csv` | 6 o más riesgos con las 11 columnas del caso guía |
| `proyecto/README.md` | Fila nueva para la carpeta `04-charter/` |

## 🤝 Dinámica de equipo: "El Charter bajo la lupa" (25 min)

**Objetivo:** que el Charter llegue a la evaluación de la semana 5 sin huecos, revisado por personas que no lo escribieron.

| Rol | Quién | Qué hace |
|---|---|---|
| Patrocinador simulado | 1 integrante | Lee el Charter como si fuera el dueño de la organización y pregunta «¿esto está incluido?» |
| Auditor de trazabilidad | 1 integrante | Comprueba que cada RF/RNF está en un objetivo y que cada paquete de la EDT es un sustantivo |
| Cazador de riesgos | 1 o 2 integrantes | Propone riesgos que el equipo no vio y los califica con P × I |
| Relator | 1 integrante | Anota las observaciones como *issues* en el repositorio del equipo |

1. **(3 min)** El relator proyecta el Charter. Cada rol lee solo las secciones que le tocan.
2. **(7 min)** El patrocinador simulado hace al menos **cinco preguntas** de alcance («¿incluye…?», «¿quién hará…?», «¿cuándo veré…?»). Cada respuesta que no esté escrita en el Charter es una observación.
3. **(7 min)** El auditor de trazabilidad recorre la matriz requerimiento por requerimiento; el cazador de riesgos propone dos riesgos nuevos y el equipo vota su probabilidad e impacto.
4. **(5 min)** El equipo decide qué observaciones se corrigen hoy y cuáles quedan para la semana 5.
5. **(3 min)** El relator abre un *issue* por observación y asigna un responsable.

> [!TIP]
> Si el patrocinador simulado pregunta por algo que **no** van a hacer, no lo discutan: escríbanlo en *Fuera del alcance*. Esa columna existe para eso.

## 🆘 ¿Te atascaste?

<details>
<summary><b>Nuestros objetivos no tienen números porque todavía no medimos nada</b></summary>

Mide la **situación actual** esta semana: cronometra un proceso, cuenta los errores de un mes en un cuaderno, pregunta cuánto tarda un cierre. El caso guía tomó *3 min 40 s* de una observación en caja. Si de verdad no hay forma de medir, usa un indicador de cumplimiento («100 % de las anulaciones con usuario y motivo») en lugar de una mejora porcentual.
</details>

<details>
<summary><b>Un requerimiento no encaja en ningún objetivo</b></summary>

Revisa su **necesidad** en la matriz: el objetivo correcto es el de esa necesidad. Si el requerimiento no tiene necesidad, probablemente sobra (o es una idea del equipo, no del cliente). Si la necesidad no tiene objetivo, agrega un objetivo específico.
</details>

<details>
<summary><b>Nuestra EDT parece un cronograma lleno de verbos</b></summary>

Pregunta, caja por caja: *«¿qué se puede revisar cuando esto termina?»*. "Diseñar la base de datos" se convierte en "Modelo de datos"; "Hacer pruebas" en "Plan y casos de prueba" y "Reporte de ejecución". Las actividades vuelven más adelante, en el Sprint Backlog.
</details>

<details>
<summary><b>No sabemos cómo estimar el presupuesto</b></summary>

Usa el método del caso: **integrantes × horas por semana × semanas** y un costo referencial por hora (declara de dónde lo sacaste). Suma recursos reales (servidor, dominio, impresiones) y una reserva de contingencia. Escribe que los montos son referenciales con fines académicos.
</details>

<details>
<summary><b>Todos nuestros riesgos salen «Alto»</b></summary>

Revisa la **probabilidad**: 5 significa "casi seguro que ocurre". Si es casi seguro, ya no es un riesgo, es un problema que debe estar en el plan. También revisa que el impacto se mida contra un objetivo del proyecto y no contra "lo que nos molestaría".
</details>

<details>
<summary><b>Nuestro cliente quiere que sigamos dándole soporte después del semestre</b></summary>

Escríbelo en la sección 12 como **fuera del alcance** de este proyecto y, si el equipo quiere, propónganlo como un proyecto nuevo con su propio acuerdo. No lo prometan dentro de este Charter: el curso cubre el desarrollo.
</details>

## 🏆 Retos por niveles

### 🥉 Básico · Clasifica el mantenimiento

Escribe cuatro solicitudes hipotéticas que la gerente del minimarket podría hacer en 2028 (una por categoría: correctivo, adaptativo, perfectivo y preventivo) y explica en una línea por qué cada una cae fuera del Charter.

<details>
<summary>Pista</summary>

Piensa en qué cambia en cada caso: un error del sistema (correctivo), algo del entorno como una ley o un navegador (adaptativo), un deseo nuevo del usuario (perfectivo) o un problema que aún no ha fallado (preventivo).
</details>

### 🥈 Intermedio · Matriz de trazabilidad completa

Construye en tu Charter una tabla **requerimiento × objetivo** (como la de la matriz de requerimientos, con ● en cada celda) y agrega una fila de **cobertura** que cuente cuántos requerimientos tiene cada objetivo.

<details>
<summary>Pista</summary>

En el caso guía, OE-4 tiene 6 requerimientos y OE-5 solo 2. Un objetivo con un único requerimiento puede ser legítimo, pero pregúntate si su meta depende de algo más que el software (por ejemplo, de que la gerente entregue la lista de 350 productos).
</details>

### 🥇 Avanzado · Riesgo con valor esperado

Para los dos riesgos Altos de tu proyecto, estima en soles el **costo si ocurre** y una probabilidad en porcentaje; calcula el **valor esperado** (probabilidad × costo) y compáralo con tu reserva de contingencia. ¿Alcanza?

<details>
<summary>Pista</summary>

Si R-05 del caso tuviera 40 % de probabilidad y montar el plan B en red local costara S/ 600, su valor esperado sería S/ 240. Suma los valores esperados de tus riesgos y compáralos con el 10 % del subtotal. Es un ejemplo de cómo *Software Engineering Economics* (KA 15) trata el riesgo como una decisión económica.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Qué tienen en común el mantenimiento adaptativo y el perfectivo, y en qué se diferencian?</b></summary>

Ambos modifican el software **después de la entrega** sin que haya una falla. El **adaptativo** responde a un cambio del **entorno** (una ley, un sistema externo, un navegador); el **perfectivo** responde a una mejora o necesidad nueva del **usuario** o a mejorar atributos como el rendimiento o la mantenibilidad.
</details>

<details>
<summary><b>2. ¿Por qué «Mejorar la atención al cliente» no es un objetivo específico SMART?</b></summary>

No es **medible** (no tiene indicador ni meta) ni tiene **plazo**. Una versión SMART sería: «Reducir el tiempo de atención en caja de una venta de 6 productos a 1 minuto o menos, medido en la semana 16», trazada a una necesidad y a requerimientos concretos.
</details>

<details>
<summary><b>3. ¿Qué es la regla del 100 % de la EDT?</b></summary>

La suma del trabajo de los elementos hijos debe ser **exactamente** el trabajo del elemento padre: no falta ningún entregable comprometido (por ejemplo, la capacitación) y no aparece nada fuera del alcance (por ejemplo, la facturación electrónica).
</details>

<details>
<summary><b>4. Un riesgo tiene probabilidad 2 e impacto 5. ¿Qué nivel tiene y qué respuesta usó el caso guía para un riesgo así?</b></summary>

Puntaje 10, nivel **Medio**. Es el caso de **R-06** (exposición de datos personales de clientes), al que el equipo respondió con **Evitar**: cumplir RNF-07 y RF-10 y no usar datos reales en las pruebas.
</details>

<details>
<summary><b>5. ¿Por qué el Charter tiene una sección «Después de la entrega» si Operaciones y Mantenimiento no generan artefactos en el curso?</b></summary>

Justamente para **dejarlo escrito**: quién opera el sistema (el minimarket, con el manual de usuario) y que el mantenimiento y la evolución quedan **fuera del alcance**. Sin esa sección, la patrocinadora podría suponer que el equipo seguirá dando soporte indefinidamente.
</details>

## 🏠 Actividad autónoma (2 h)

**Elaborar el Project Charter del proyecto del semestre.**

Completa en el repositorio de tu equipo, para exponerlo en la evaluación de la semana 5:

- [ ] `proyecto/04-charter/project-charter.md` con las **14 secciones** de la plantilla, versión 1.0.
- [ ] Tabla de trazabilidad en la que **cada RF y RNF** de tu línea base aparece en al menos un objetivo específico.
- [ ] `proyecto/04-charter/edt.md` con el diagrama Mermaid y el diccionario de **todos** los paquetes de trabajo.
- [ ] `proyecto/04-charter/riesgos.csv` con al menos 6 riesgos y sus 11 columnas.
- [ ] Las observaciones de la dinámica cerradas o registradas como *issues*.
- [ ] Un **pull request** revisado por otro integrante, y una presentación de **10 minutos** del Charter preparada para la semana 5.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Explicar qué estudian Operaciones (KA 6) y Mantenimiento (KA 7) y distinguir las cuatro categorías de mantenimiento.
- [ ] Redactar objetivos SMART y trazarlos a necesidades y requerimientos.
- [ ] Delimitar el alcance con una lista explícita de exclusiones.
- [ ] Descomponer un proyecto en una EDT de entregables que cumple la regla del 100 %, con su diccionario.
- [ ] Estimar el esfuerzo y armar un presupuesto referencial con reserva de contingencia.
- [ ] Redactar riesgos «Si…, entonces…», calificarlos con P × I y elegir una respuesta.

**Guarda tu avance:**

```bash
git switch -c semana-04-charter
git add proyecto/04-charter/ proyecto/README.md
git commit -m "Formula el Project Charter con EDT y registro de riesgos"
git push -u origin semana-04-charter   # luego abre el pull request en GitHub
```

Compara con el caso guía: `git diff origin/semana-03 origin/semana-04 -- proyecto/` desde el repositorio del curso.

**La próxima semana:** es la **evaluación de la Unidad 1**: examen teórico y exposición del Project Charter de tu equipo ante el "patrocinador". Después se levantan las observaciones del Charter.
