"""Informe final del caso guía (Equipo Puente), lleno con los artefactos de la rama semana-16.

Las tablas se leen de los CSV del proyecto con `git show`, así el informe no se desincroniza del repositorio.
Las figuras se exportan antes con herramientas/diagramas/exportar_diagramas.py.
"""
import csv
import io
import subprocess
from pathlib import Path

from apa import Informe
from secciones import REFERENCIAS

RAIZ = Path(__file__).resolve().parents[2]
RAMA = "semana-16"
FIG = Path(__file__).resolve().parent / "figuras"


def leer(ruta):
    return subprocess.run(["git", "-C", str(RAIZ), "show", f"{RAMA}:{ruta}"],
                          capture_output=True, text=True, check=True).stdout


def csv_filas(ruta):
    return list(csv.DictReader(io.StringIO(leer(ruta))))


def fig(nombre):
    p = FIG / f"{nombre}.png"
    return p if p.exists() else None


def informe_caso():
    inf = Informe()
    titulo = "Gestión del Proyecto del Sistema de Ventas del Minimarket El Puente con SWEBOK, Scrum y OpenUP"
    from generar_informe import portada
    portada(inf, titulo, "Ana, Bruno, Carla, Diego y Elena (Equipo Puente)", "28 de junio de 2027")
    p = inf.doc.add_paragraph(style="Portada dato")
    p.add_run("Caso guía ficticio del curso: la organización y las personas no son reales.").italic = True

    inf.indice()

    # ------------------------------------------------------------ Resumen
    inf.rotulo("Resumen")
    inf.parrafo(
        "El Minimarket El Puente registraba sus ventas a mano, sin control de stock, con cierres de caja de 40 minutos que no cuadraban. "
        "Este informe presenta la gestión del proyecto que llevó su Sistema de Ventas desde la necesidad hasta la entrega. El equipo aplicó "
        "las áreas de conocimiento de la Guía SWEBOK v4.0 para definir requerimientos trazables, controlar cambios y documentar la arquitectura; "
        "gestionó la construcción con Scrum en Sprints de una semana y ubicó ese trabajo en el ciclo de vida de OpenUP, con sus cuatro fases e hitos. "
        "Se especificaron 13 requerimientos funcionales y 7 no funcionales, se gestionaron tres solicitudes de cambio y siete líneas base, y se "
        "terminaron 13 historias de usuario (49 puntos) con una velocidad media de 12.25 puntos por Sprint. Las pruebas ejecutaron 19 casos: "
        "17 pasaron en la primera ejecución y 2 tras corregir sus defectos. Los cinco objetivos del Project Charter se cumplieron; por ejemplo, "
        "una venta de seis productos pasó de 3 min 40 s a 52 s. Se concluye que la trazabilidad y la revisión cruzada pesaron más en la calidad "
        "del resultado que la elección del marco de trabajo.", "Sin sangría")
    p = inf.doc.add_paragraph(style="Normal")
    p.add_run("Palabras clave:").italic = True
    p.add_run(" ingeniería de software, Scrum, OpenUP, trazabilidad de requerimientos, sistema de ventas")

    inf.rotulo(titulo)
    # ------------------------------------------------------------ Introducción (sin rótulo, APA 7)
    inf.parrafo(
        "El Minimarket El Puente vende abarrotes, bebidas y artículos de limpieza con hasta tres cajas simultáneas, una supervisora por turno "
        "y cuatro vendedores, y maneja alrededor de 350 productos. El sistema que lo atiende se programó en el curso de Lenguaje de Programación II; "
        "este informe no trata del código, sino de cómo se gestionó el proyecto como lo haría un equipo profesional.")
    inf.titulo("Contexto de la Organización", 2)
    inf.parrafo(
        "Antes del proyecto, las ventas se anotaban en un cuaderno por caja y los totales se pasaban a una hoja de cálculo al cierre del día. "
        "El stock se controlaba con un conteo mensual y los precios estaban en una lista impresa con correcciones a mano. La información se "
        "obtuvo en una entrevista con la gerente y patrocinadora, Rosa, el 18 de marzo de 2027, y con observación directa en caja.")
    inf.titulo("Problema", 2)
    inf.parrafo(
        "El problema de registrar las ventas a mano y sin control de stock afecta a la gerente, la supervisora y los vendedores; su impacto son "
        "errores de cálculo en caja, cierres de 40 minutos que no cuadran, productos agotados sin aviso y compras decididas a ojo. Se identificaron "
        "cinco necesidades (N-01 a N-05) a las que se traza cada requerimiento.")
    inf.titulo("Objetivos", 2)
    inf.parrafo(
        "El objetivo general fue implementar un sistema web de ventas que registre las ventas con descuento automático de stock, controle el acceso "
        "por roles y entregue reportes de ventas, al 28 de junio de 2027. La Tabla 1 presenta los objetivos específicos con sus indicadores.")
    charter = leer("proyecto/04-charter/project-charter.md")
    filas = [l.split("|")[1:-1] for l in charter.splitlines() if l.startswith("| OE-")]
    inf.tabla("Objetivos Específicos del Project Charter y Requerimientos que los Cumplen",
              ["ID", "Objetivo", "Indicador y meta", "Requerimientos"],
              [[f[0].strip(), f[1].strip(), f[2].strip(), f[4].strip()] for f in filas],
              nota="Tomado del Project Charter v1.3 (sección 3). Cada objetivo se traza a una necesidad N-01 a N-05.")
    inf.titulo("Alcance", 2)
    inf.parrafo(
        "El proyecto incluyó el catálogo de categorías y productos, la venta con descuento de stock y cliente opcional, la anulación controlada, "
        "los reportes, el inicio de sesión con roles y la entrega con manuales y capacitación. Quedaron fuera la facturación electrónica, las compras "
        "a proveedores, la venta en línea, la integración con lectores de código de barras y el soporte posterior a la entrega.")
    inf.titulo("Justificación", 2)
    inf.parrafo(
        "Para el minimarket, el sistema reduce el tiempo de atención y el de cierre de caja, y da información para decidir compras. Para el equipo, "
        "el proyecto es la oportunidad de aplicar un cuerpo de conocimiento y dos marcos de trabajo a un caso completo, con evidencia de cada decisión.")

    # ------------------------------------------------------------ Marco de trabajo
    inf.titulo("Marco de Trabajo", 1)
    inf.parrafo(
        f"El equipo usó tres referencias complementarias: la Guía SWEBOK v4.0 ({cita('swebok')}) para saber qué áreas de la ingeniería de software "
        f"intervenían; la Guía de Scrum ({cita('scrum')}) para organizar el trabajo en Sprints; y OpenUP ({cita('openup')}; {cita('kroll')}) para "
        "ubicar ese trabajo en un ciclo de vida con fases e hitos.")
    inf.titulo("Áreas de SWEBOK Aplicadas", 2)
    mapa = leer("proyecto/01-swebok/mapa-swebok.md")
    ka = [l.split("|")[1:-1] for l in mapa.splitlines() if l[:3] in ("| 1", "| 2", "| 3", "| 4", "| 5", "| 6", "| 7", "| 8", "| 9")]
    ka = [k for k in ka if len(k) >= 4 and k[0].strip().isdigit()]
    inf.parrafo("La Tabla 2 resume las 18 áreas de conocimiento, la intensidad con que se aplicaron y el artefacto que lo evidencia.")
    inf.tabla("Áreas de Conocimiento de SWEBOK v4.0 Aplicadas al Proyecto",
              ["KA", "Área", "Intensidad", "Evidencia"],
              [[k[0].strip(), k[1].strip(), k[2].strip().replace("**", ""), k[3].strip()] for k in ka],
              nota="Operaciones y Mantenimiento se trataron solo de forma conceptual; quedan fuera del alcance.")
    inf.titulo("Scrum", 2)
    inf.parrafo(
        "Ana fue Product Owner, Bruno Scrum Master, y Carla, Diego y Elena Developers. Los Sprints duraron una semana: de la Sprint Planning del lunes "
        "a la Sprint Retrospective del lunes siguiente, con Daily Scrum de 15 minutos de martes a viernes. Los compromisos fueron el Objetivo del "
        "Producto, un Objetivo por Sprint y la Definición de Terminado v1.0.")
    inf.titulo("OpenUP", 2)
    inf.parrafo(
        "El proyecto se ubicó en las cuatro fases de OpenUP: Inicio (I1), Elaboración (E1), Construcción (C1 y C2, cada una con dos Sprints) y "
        "Transición (T1). Cada fase terminó con su hito: Objetivos del ciclo de vida, Arquitectura del ciclo de vida, Capacidad operativa inicial y "
        "Liberación del producto.")
    inf.titulo("Justificación de la Elección", 2)
    inf.parrafo(
        f"Una comparación ponderada dio 48 puntos a Scrum, 43 a XP y 32 a Kanban: Scrum ofrecía eventos fijos que encajaban con las sesiones de clase. "
        f"Del enfoque Kanban se tomó el límite de trabajo en curso ({cita('anderson')}) y de XP la programación en pareja y la integración frecuente "
        f"({cita('beck')}). OpenUP se agregó porque Scrum no indica cuándo estabilizar la arquitectura ni cuándo entregar.")

    # ------------------------------------------------------------ Organización
    inf.titulo("Organización del Proyecto", 1)
    inf.titulo("Conformación del Equipo y Roles", 2)
    inf.parrafo("El equipo se constituyó el 15 de marzo de 2027. La Tabla 3 muestra los roles de cada integrante en Scrum y en OpenUP.")
    inf.tabla("Roles del Equipo en Scrum y en OpenUP",
              ["Integrante", "Fortaleza declarada", "Scrum", "OpenUP"],
              [["Ana", "Comunicación con usuarios", "Product Owner", "Analyst"],
               ["Bruno", "Organización y seguimiento", "Scrum Master", "Project Manager"],
               ["Carla", "Backend en LP2", "Developer", "Architect y Developer"],
               ["Diego", "Frontend en LP2", "Developer", "Developer"],
               ["Elena", "Pruebas y redacción", "Developer", "Tester"],
               ["Rosa", "Gerente del minimarket", "Interesada", "Stakeholder"]],
              nota="Un rol no es una persona: Carla cumplió dos roles en OpenUP.")
    inf.titulo("Acuerdos de Trabajo", 2)
    inf.parrafo(
        "El acta fijó siete acuerdos, entre ellos la revisión cruzada de todo artefacto mediante un pull request aprobado y la regla de decidir con "
        "datos. La retrospectiva del Sprint 1 corrigió el acuerdo de ayuda: desde entonces el Scrum Master asigna una pareja de apoyo en la misma "
        "Daily en que se reporta un bloqueo.")
    inf.titulo("Matriz de Responsabilidades", 2)
    inf.parrafo("La Tabla 4 asigna cada entregable de la EDT con la convención R (responsable), A (aprueba), C (consultado) e I (informado).")
    inf.tabla("Matriz de Responsabilidades por Entregable",
              ["Entregable", "Ana", "Bruno", "Carla", "Diego", "Elena", "Rosa"],
              [["1.1 Gestión del proyecto", "C", "R", "C", "I", "C", "A"],
               ["1.2 Requerimientos", "R", "I", "C", "C", "C", "A"],
               ["1.3 Arquitectura y diseño", "I", "I", "R", "C", "C", "I"],
               ["1.4 Sistema construido", "A", "I", "R", "R", "C", "I"],
               ["1.5 Pruebas", "C", "I", "C", "C", "R", "A"],
               ["1.6 Entrega", "R", "R", "R", "C", "R", "A"]])
    inf.titulo("Plan de Comunicación", 2)
    inf.parrafo(
        "La patrocinadora recibió un avance semanal de 20 minutos los jueves (Bruno hasta la semana 8 y Ana desde el Sprint 1), el equipo usó el "
        "tablero del repositorio y la Daily, y el docente recibió las evidencias en las semanas 5, 6, 11 y 16.")

    # ------------------------------------------------------------ Gestión del proyecto
    inf.titulo("Gestión del Proyecto", 1)
    inf.titulo("Project Charter", 2)
    inf.parrafo(
        "El Charter v1.0 se expuso el 12 de abril; la v1.1 levantó cinco observaciones de la evaluación y la firmó Rosa el 14 de abril (línea base "
        "LB-02); la v1.2 agregó el marco Scrum y la v1.3 corrigió porcentajes y el calendario de Sprints tras la auditoría de la semana 13.")
    inf.titulo("Estructura de Desglose del Trabajo", 2)
    inf.parrafo("La Figura 1 muestra la EDT con seis entregables y 16 paquetes de trabajo, todos nombrados como sustantivos.")
    inf.figura("Estructura de Desglose del Trabajo del Proyecto", fig("edt"),
               nota="Elaborada por el equipo en Mermaid (proyecto/04-charter/edt.md). El diccionario de la EDT está en el repositorio.")
    inf.titulo("Cronograma e Hitos", 2)
    inf.parrafo("La Tabla 5 compara la fecha prevista y la real de cada hito.")
    plan = leer("proyecto/06-openup/plan-proyecto.md")
    hitos = [l.split("|")[1:-1] for l in plan.splitlines() if l.startswith("| H") and l[3].isdigit()]
    inf.tabla("Hitos del Proyecto: Fecha Prevista y Real", ["Hito", "Iteración", "Prevista", "Real"],
              [[h[0].strip(), h[1].strip(), h[2].strip(), h[3].strip().replace(" ✅", "")] for h in hitos])
    inf.titulo("Estimación y Costos", 2)
    inf.parrafo(
        "Se estimaron 390 horas-persona (5 integrantes, 6 h por semana, 13 semanas) por juicio de expertos sobre la EDT, con un presupuesto "
        "referencial de S/ 6 754.00 que incluye contingencia. El registro real fue de 388 horas (ver Apéndice E).")
    inf.titulo("Registro de Riesgos", 2)
    riesgos = csv_filas("proyecto/04-charter/riesgos.csv")
    inf.parrafo("La Tabla 6 muestra los ocho riesgos con su nivel inicial y su estado al cierre.")
    inf.tabla("Registro de Riesgos al Cierre del Proyecto", ["ID", "Riesgo", "P×I", "Nivel", "Respuesta", "Estado final"],
              [[r["id"], r["riesgo"], r["puntaje"], r["nivel"], r["respuesta"], r["estado"]] for r in riesgos],
              nota="P = probabilidad; I = impacto, ambos de 1 a 5. Alto ≥ 12; Medio 6–11; Bajo ≤ 5.")

    # ------------------------------------------------------------ Requerimientos
    inf.titulo("Requerimientos", 1)
    inf.titulo("Técnicas de Obtención", 2)
    inf.parrafo(
        "Se usaron una entrevista semiestructurada de ocho preguntas con la patrocinadora, la observación de una venta en caja y la revisión de la "
        "lista de precios impresa. La expresión ambigua «rápido y fácil de usar» se dividió en dos requerimientos verificables (RNF-03 y RNF-04), "
        f"porque un buen requerimiento debe ser no ambiguo y verificable ({cita('iso29148')}).")
    inf.titulo("Requerimientos Funcionales y No Funcionales", 2)
    mat = csv_filas("proyecto/02-requerimientos/matriz-requerimientos.csv")
    inf.parrafo("La Tabla 7 presenta los 20 requerimientos de la línea base LB-01.4 con su trazabilidad.")
    inf.tabla("Requerimientos con su Trazabilidad a Necesidades, Historias y Casos de Prueba",
              ["ID", "Requerimiento", "Prioridad", "Necesidad", "HU", "Caso"],
              [[r["id"], r["requerimiento"], r["prioridad"], r["necesidad"], r.get("historia", ""), r.get("caso_prueba", "").replace(";", ", ")] for r in mat],
              nota="Prioridad MoSCoW. RNF-06 no tiene historia porque es una restricción transversal; se verifica con CP-12.")
    inf.titulo("Historias de Usuario", 2)
    inf.parrafo(
        f"Los requerimientos se expresaron en 13 historias con el formato Como/Quiero/Para y criterios Dado/Cuando/Entonces ({cita('cohn')}), "
        f"revisadas con INVEST ({cita('wake')}). Por ejemplo, HU-04: como vendedor, quiero registrar una venta con varios productos, para cobrar el "
        "total correcto sin calcular a mano.")
    inf.titulo("Matriz de Trazabilidad", 2)
    inf.parrafo(
        "La trazabilidad se mantuvo de punta a punta. Un ejemplo completo: la necesidad N-03 (saber cuánto se vende) originó RF-07, que se implementó "
        "en HU-07 y se verificó con CP-08; ese caso detectó el defecto DF-02, que de otro modo habría dado reportes falsos a la gerente.")
    inf.titulo("Control de Cambios", 2)
    sc = csv_filas("proyecto/03-configuracion/registro-cambios.csv")
    inf.parrafo("La Tabla 8 resume las tres solicitudes de cambio y la decisión del comité.")
    cols = list(sc[0].keys())
    inf.tabla("Solicitudes de Cambio y Decisión del Comité", ["ID", "Fecha", "Cambio", "Decisión", "Estado"],
              [[r[cols[0]], r[cols[1]], r[cols[3]], r[cols[6]], r[cols[8]]] for r in sc],
              nota="Además de las solicitudes, la auditoría de la configuración de la semana 13 corrigió 16 defectos de redacción y trazabilidad sin cambiar el alcance.")

    # ------------------------------------------------------------ Análisis y diseño
    inf.titulo("Análisis y Diseño", 1)
    inf.parrafo(
        f"Los diagramas se escribieron como código en Mermaid y se versionaron en el repositorio. Siguen la idea de describir la arquitectura con "
        f"vistas para interesados concretos ({cita('iso42010')}) y de ir del contexto al detalle ({cita('brown')}).")
    inf.titulo("Casos de Uso y Actividades", 2)
    inf.parrafo("La Figura 2 muestra los casos de uso y la Figura 3 el flujo de una venta en caja.")
    inf.figura("Diagrama de Casos de Uso del Sistema de Ventas", fig("casos-uso"), ancho_cm=14,
               nota="CU-09 llegó con la SC-001; los actores de CU-01 y CU-04 y el CU-10 se corrigieron en la auditoría de la semana 13.")
    inf.figura("Diagrama de Actividades del Proceso de Venta en Caja", fig("actividades-venta"), ancho_cm=8)
    inf.titulo("Modelo de Dominio y Diagrama de Clases", 2)
    inf.parrafo("La Figura 4 presenta los conceptos del negocio y la Figura 5 su refinamiento en clases de diseño.")
    inf.figura("Modelo de Dominio", fig("dominio"))
    inf.figura("Diagrama de Clases de Diseño", fig("clases"))
    inf.titulo("Diagramas de Secuencia y de Estados", 2)
    inf.parrafo("La Figura 6 muestra cómo se registra una venta en una sola transacción y la Figura 7 los estados de una venta.")
    inf.figura("Diagrama de Secuencia: Registrar una Venta", fig("secuencia-venta"),
               nota="Si una línea no tiene stock suficiente, toda la venta se revierte (decisión DA-03, RNF-05).")
    inf.figura("Diagrama de Estados de una Venta", fig("estados-venta"), ancho_cm=12)
    inf.titulo("Componentes y Despliegue", 2)
    inf.parrafo("Las Figuras 8 y 9 muestran cómo se divide el software y dónde se ejecuta.")
    inf.figura("Vista de Componentes", fig("componentes"))
    inf.figura("Vista de Despliegue en el Minimarket", fig("despliegue"), ancho_cm=10,
               nota="El servidor es local porque la conexión a internet del minimarket es inestable (riesgo R-05, decisión DA-05).")
    inf.titulo("Arquitectura: Vistas y Decisiones", 2)
    inf.parrafo(
        "Se registraron seis decisiones con sus alternativas: aplicación web con frontend y API separados (DA-01), backend por módulos de negocio "
        "(DA-02), venta y stock en una sola transacción (DA-03), control de acceso en la API y no solo en la interfaz (DA-04), servidor local con "
        "respaldo diario (DA-05) y caché solo para reportes (DA-06).")
    inf.titulo("Modelo Entidad-Relación y Diccionario de Datos", 2)
    inf.parrafo("La Figura 10 presenta el modelo de datos; la Tabla 9 resume el diccionario de datos.")
    inf.figura("Modelo Entidad-Relación", fig("er"), ancho_cm=12)
    dicc = leer("proyecto/07-arquitectura/diccionario-datos.md")
    dfilas = [l.split("|")[1:-1] for l in dicc.splitlines() if l.startswith("| ") and l.split("|")[1].strip().isupper() and l.split("|")[1].strip() not in ("TABLA",)]
    inf.tabla("Diccionario de Datos", ["Tabla", "Columna", "Tipo", "Restricción", "Requerimiento"],
              [[d[0].strip(), d[1].strip(), d[2].strip(), d[3].strip(), d[5].strip()] for d in dfilas if len(d) >= 6],
              nota="PK = clave primaria; FK = clave foránea. El precio unitario se copia en el detalle para conservar el precio cobrado.")

    # ------------------------------------------------------------ Prototipos
    inf.titulo("Prototipos", 1)
    inf.titulo("Mapa de Navegación", 2)
    inf.parrafo("La Figura 11 muestra las pantallas del sistema según el rol.")
    inf.figura("Mapa de Navegación del Sistema", fig("navegacion"), ancho_cm=13,
               nota="En amarillo, funciones solo del administrador; en azul, de la supervisora y la gerente.")
    inf.titulo("Wireframes y Prototipo de Alta Fidelidad", 2)
    inf.parrafo(f"Las pantallas se revisaron con las heurísticas de usabilidad de {cita('nielsen')} antes de probarlas con usuarios. La Figura 12 corresponde a la pantalla de venta.")
    inf.figura("Pantalla de Venta del Sistema", None,
               marcador="Captura de la pantalla Nueva venta con una venta de ejemplo (2 × Leche entera 1 L + 1 × Pan de molde = S/ 17.10).")
    inf.titulo("Validación con Usuarios", 2)
    inf.parrafo(
        "Un vendedor que no conocía el sistema registró una venta de tres productos en 1 min 50 s durante el Sprint 1 y en 1 min 35 s en la prueba "
        "CP-19. En la Sprint Review, la gerente pidió ver el total en letra más grande, porque el vendedor lo dicta en voz alta; el ajuste se hizo en el Sprint 2.")

    # ------------------------------------------------------------ Construcción
    inf.titulo("Construcción", 1)
    inf.titulo("Estándares de Código", 2)
    inf.parrafo("El código se construyó en el curso de Lenguaje de Programación II con las convenciones de Java y Angular; en este proyecto el equipo exigió revisión de cada cambio por otro integrante.")
    inf.titulo("Estrategia de Ramas y Convención de Commits", 2)
    inf.parrafo(
        f"Se trabajó con una rama principal protegida y ramas cortas por historia o documento ({cita('chacon')}); los mensajes de commit indican qué "
        f"cambia y por qué ({cita('commits')}).")
    inf.titulo("Pull Requests y Revisión de Código", 2)
    inf.parrafo("Cada pull request usó la plantilla del repositorio (qué cambia, por qué, cómo se verificó). La Figura 13 muestra un ejemplo.")
    inf.figura("Pull Request con Revisión de Código Aprobada", None,
               marcador="Captura: GitHub → Pull requests → un PR cerrado → Conversation, con la plantilla llena, el comentario del revisor y los estados Approved y Merged.")
    inf.titulo("Integración Continua", 2)
    inf.parrafo("En cada cambio se compiló y probó el sistema automáticamente; un cambio con la verificación en rojo no se integraba (Figura 14).")
    inf.figura("Ejecución de la Integración Continua", None,
               marcador="Captura: GitHub → Actions → la ejecución del flujo de ese PR con todos los pasos en verde.")

    # ------------------------------------------------------------ Gestión ágil
    inf.titulo("Gestión Ágil", 1)
    inf.titulo("Product Backlog y Sprint Backlog", 2)
    pb = csv_filas("proyecto/05-scrum/product-backlog.csv")
    inf.parrafo("El Product Backlog se estimó con planning poker usando HU-02 (3 puntos) como referencia. La Tabla 10 muestra el orden final.")
    inf.tabla("Product Backlog Ordenado y Estimado", ["Orden", "Historia", "Título", "Puntos", "Valor", "Sprint"],
              [[r["orden"], r["id"], r["titulo"], r["puntos"], r["valor"], r["sprint"]] for r in pb],
              nota="Total: 49 puntos, todos terminados al cierre de la iteración C2.")
    inf.titulo("Tablero y Eventos", 2)
    inf.parrafo(
        "El tablero tuvo cuatro columnas y un límite de tres tareas en curso (Figura 15). Las Daily duraron entre 11 y 15 minutos; las Sprint Review "
        "se hicieron con la patrocinadora; las retrospectivas produjeron cuatro acciones de mejora (AM-01 a AM-04).")
    inf.figura("Tablero del Sprint 1", None,
               marcador="Captura del tablero (GitHub Projects) a mitad del Sprint 1 con las columnas Por hacer, En curso (máx. 3), En revisión y Terminado.")
    inf.titulo("Métricas", 2)
    inf.parrafo("La Figura 16 compara el ritmo ideal y el real del Sprint 1; la Figura 17 muestra la velocidad de los dos primeros Sprints.")
    inf.figura("Burndown del Sprint 1 (Horas Restantes)", fig("burndown-sprint-1"), ancho_cm=11,
               nota="Primera línea: ritmo ideal; segunda: real. La línea real no llega a cero: 1.5 h correspondían a HU-03, que no se terminó.")
    inf.figura("Velocidad por Sprint (Puntos Terminados)", fig("velocidad"), ancho_cm=11,
               nota="Los Sprints 3 y 4 terminaron 11 y 13 puntos; la velocidad media del proyecto fue 12.25.")
    inf.titulo("Mejora Continua", 2)
    inf.parrafo(
        "El análisis de cinco porqués de la primera retrospectiva llevó del síntoma (HU-03 sin terminar) a la causa (el acuerdo de ayuda no decía "
        "quién asignaba la pareja). Las tres acciones se cumplieron en el Sprint 2, que terminó el 100 % de lo pronosticado.")

    # ------------------------------------------------------------ OpenUP
    inf.titulo("Adaptación a OpenUP", 1)
    inf.titulo("Fases, Iteraciones e Hitos", 2)
    inf.parrafo("La Figura 18 ubica las iteraciones del proyecto en las fases de OpenUP.")
    inf.figura("Ciclo de Vida del Proyecto con Fases e Hitos de OpenUP", fig("ciclo-openup"),
               nota="La Elaboración fue corta porque la arquitectura se heredó del curso de LP2 y se validó con las historias de mayor riesgo.")
    inf.titulo("Entregables por Disciplina", 2)
    inf.parrafo("La Tabla 11 relaciona cada categoría de OpenUP con sus productos de trabajo y el artefacto del caso.")
    inf.tabla("Entregables del Proyecto por Categoría de OpenUP", ["Categoría", "Producto de trabajo", "Artefacto del caso"],
              [["Requirements", "Vision, System-Wide Requirements, Use-Case Model", "Problema, matriz v1.4, casos de uso, historias"],
               ["Architecture", "Architecture Notebook", "Documento de arquitectura"],
               ["Development", "Design, Implementation, Build", "Diagramas de diseño, código y pull requests"],
               ["Test", "Test Case, Test Log", "Casos de prueba y reporte de ejecución"],
               ["Project Management", "Project Plan, Iteration Plan, Work Items List, Risk List", "Plan del proyecto, plan de T1, elementos de trabajo, riesgos"],
               ["Deployment", "Material de usuario y de soporte", "Manuales, capacitación e instalación"]])
    inf.titulo("Seguimiento", 2)
    inf.parrafo(
        "El plan de iteración T1 asignó nueve elementos de trabajo (58 h estimadas, 60 h reales). Su evaluación confirmó los cuatro criterios y el hito "
        "Liberación del producto el 28 de junio de 2027.")

    # ------------------------------------------------------------ Pruebas
    inf.titulo("Pruebas", 1)
    inf.titulo("Plan de Pruebas", 2)
    inf.parrafo(
        f"El plan definió niveles de integración, sistema y aceptación ({cita('iso29119')}), un ambiente igual al de producción con datos ficticios "
        "y un criterio de salida: todos los requerimientos Must con un caso que pasa y ningún defecto crítico o alto abierto.")
    inf.titulo("Casos de Prueba y Resultados", 2)
    cp = csv_filas("proyecto/08-pruebas/casos-prueba.csv")
    inf.parrafo("La Tabla 12 presenta los 19 casos con sus dos ejecuciones.")
    inf.tabla("Resultados de la Ejecución de los Casos de Prueba", ["ID", "Caso", "Requerimiento", "Ejecución 1", "Ejecución 2"],
              [[r["id"], r["titulo"], r["requerimiento"], r["ejecucion_1"], r["ejecucion_2"]] for r in cp])
    inf.titulo("Registro de Defectos", 2)
    df = csv_filas("proyecto/08-pruebas/registro-defectos.csv")
    inf.parrafo("La primera ejecución encontró tres defectos (Tabla 13); el más grave, DF-02, se corrigió y se repitió la regresión de la venta.")
    inf.tabla("Registro de Defectos", ["ID", "Caso", "Descripción", "Severidad", "Estado"],
              [[r["id"], r["caso"], r["descripcion"], r["severidad"], r["estado"]] for r in df])
    inf.titulo("Criterios de Aceptación", 2)
    inf.parrafo("Los 12 requerimientos Must pasaron sus casos y no quedó ningún defecto crítico o alto abierto; DF-03 (baja) fue aceptado por la patrocinadora.")

    # ------------------------------------------------------------ Despliegue
    inf.titulo("Despliegue y Entrega", 1)
    inf.titulo("Ambientes", 2)
    inf.parrafo("La Tabla 14 describe los tres ambientes del sistema.")
    inf.tabla("Ambientes del Sistema", ["Ambiente", "Dónde", "Uso"],
              [["Desarrollo", "Equipos de los Developers", "Construcción de cada historia"],
               ["Pruebas", "Mini PC de pruebas del equipo", "Plan de pruebas de la semana 15"],
               ["Producción", "Mini PC del minimarket", "Uso diario desde el 28/06/2027"]])
    inf.titulo("Instalación", 2)
    inf.parrafo(
        "El 25 de junio se instaló el sistema con contenedores en el mini PC del local, se probó la restauración del respaldo (8 minutos) y se registró "
        "una venta con internet desconectado. Se capacitó a dos vendedores, la supervisora y la gerente; todos completaron su tarea sin ayuda.")
    inf.titulo("Acta de Aceptación", 2)
    inf.parrafo(
        "Rosa firmó el acta el 27 de junio de 2027 tras verificar los entregables y los criterios de éxito del Charter. Quedaron registrados como "
        "pendientes aceptados DF-03 y la SC-003 diferida.")

    # ------------------------------------------------------------ Conclusiones
    inf.titulo("Conclusiones, Recomendaciones y Lecciones Aprendidas", 1)
    inf.titulo("Conclusiones", 2)
    inf.parrafo("La Tabla 15 muestra que los cinco objetivos específicos se cumplieron con mediciones en uso real.")
    acta = leer("proyecto/10-integrador/acta-aceptacion.md")
    oe = [l.split("|")[1:-1] for l in acta.splitlines() if l.startswith("| OE-")]
    inf.tabla("Cumplimiento de los Objetivos Específicos", ["Objetivo", "Meta", "Medición", "Cumple"],
              [[o[0].strip(), o[1].strip(), o[2].strip(), "Sí"] for o in oe])
    inf.vinetas([
        "La trazabilidad de punta a punta permitió encontrar el defecto de mayor impacto (DF-02) antes de la entrega.",
        "La combinación de Scrum y OpenUP fue útil: Scrum ordenó el trabajo semanal y OpenUP dio los hitos para estabilizar y entregar.",
        "El control de cambios evitó que una solicitud tardía (SC-003) pusiera en riesgo la entrega.",
    ])
    inf.titulo("Recomendaciones", 2)
    inf.vinetas([
        "Para el minimarket: revisar cada semana el aviso de respaldo y evaluar la SC-003 como parte de una nueva versión del sistema.",
        "Para futuros equipos: hacer revisión cruzada antes de cada línea base y una auditoría de la configuración al cierre de cada unidad.",
    ])
    inf.titulo("Lecciones Aprendidas", 2)
    lec = leer("proyecto/10-integrador/lecciones-aprendidas.md")
    for l in lec.splitlines():
        if l.startswith("| ") and l.split("|")[1].strip().isdigit():
            c = l.split("|")[1:-1]
            inf.en_linea(f"Lección {c[0].strip()}", f"{c[1].strip()}. {c[2].strip()}; {c[3].strip().lower()}.", nivel=4)

    # ------------------------------------------------------------ Referencias
    claves = ["apa", "anderson", "beck", "brown", "chacon", "cohn", "commits", "iso29148", "iso29119", "iso42010",
              "kroll", "nielsen", "openup", "scrum", "swebok", "wake"]
    inf.referencias([REFERENCIAS[k] for k in claves])

    # ------------------------------------------------------------ Apéndices
    ap = [("Manual de Usuario", "proyecto/09-entrega/manual-usuario.md"),
          ("Manual Técnico", "proyecto/09-entrega/manual-tecnico.md"),
          ("Acta de Aceptación", "proyecto/10-integrador/acta-aceptacion.md"),
          ("Glosario", None),
          ("Distribución de Horas por Persona", "proyecto/10-integrador/horas-por-persona.md")]
    for i, (nombre, ruta) in enumerate(ap):
        letra = "ABCDE"[i]
        inf.rotulo(f"Apéndice {letra}")
        inf.parrafo(nombre, "Rótulo de sección").paragraph_format.page_break_before = False
        if ruta:
            markdown_simple(inf, leer(ruta))
        else:
            for t, d in GLOSARIO:
                inf.en_linea(t, d, nivel=4)
    return inf


GLOSARIO = [
    ("Línea base", "versión aprobada de un conjunto de artefactos que solo cambia mediante una solicitud de cambio"),
    ("Definición de Terminado", "compromiso del Increment en Scrum: condiciones que todo elemento debe cumplir para considerarse terminado"),
    ("Hito", "punto de control al final de una fase de OpenUP que responde una pregunta de negocio"),
    ("Product Backlog", "lista ordenada de lo necesario para mejorar el producto; su compromiso es el Objetivo del Producto"),
    ("Stock mínimo", "cantidad a partir de la cual el sistema alerta que un producto debe reponerse"),
    ("Trazabilidad", "relación verificable entre necesidades, requerimientos, historias, casos de prueba y defectos"),
    ("Velocidad", "puntos de historia terminados en un Sprint; sirve para pronosticar, no como meta"),
]


def markdown_simple(inf, texto):
    """Vuelca un Markdown sencillo (títulos, párrafos, listas y tablas) al informe con estilos APA."""
    import re
    lineas = texto.splitlines()
    i = 0
    while i < len(lineas):
        l = lineas[i].rstrip()
        if not l or l.startswith("# ") or l.startswith(">"):
            i += 1
            continue
        if l.startswith("## "):
            inf.titulo(re.sub(r"^\d+\.\s*", "", l[3:]).strip(), 2)
        elif l.startswith("### "):
            inf.titulo(re.sub(r"^[\d.]+\s*", "", l[4:]).strip(), 3)
        elif l.startswith("|"):
            bloque = []
            while i < len(lineas) and lineas[i].startswith("|"):
                bloque.append([c.strip() for c in lineas[i].strip().strip("|").split("|")])
                i += 1
            filas = [b for b in bloque if not set("".join(b)) <= set("-: ")]
            if filas and filas[0][0] != "Campo":
                t = inf.doc.add_table(rows=len(filas), cols=len(filas[0]))
                inf._bordes_apa(t)
                for r, fila in enumerate(filas):
                    for c, v in enumerate(fila[:len(filas[0])]):
                        cel = t.rows[r].cells[c]
                        cel.paragraphs[0].style = inf.doc.styles["Celda de tabla"]
                        txt = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", v).replace("`", "")
                        run = cel.paragraphs[0].add_run(txt.replace("**", ""))
                        run.bold = r == 0
                inf.doc.add_paragraph(style="Sin sangría")
            continue
        elif re.match(r"^(\d+\.|-)\s", l):
            txt = re.sub(r"^(\d+\.|-)\s", "", l)
            txt = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", txt).replace("`", "")
            if l[0].isdigit():
                # Numeración escrita en el texto: las listas de Word continuarían la numeración entre apéndices.
                from docx.shared import Inches
                par = inf.doc.add_paragraph(style="Sin sangría")
                par.paragraph_format.left_indent = Inches(0.5)
                par.paragraph_format.first_line_indent = Inches(-0.25)
                inf._runs(par, l.split(" ", 1)[0] + " " + txt)
            else:
                inf._runs(inf.doc.add_paragraph(style="List Bullet"), txt)
        else:
            txt = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", l).replace("`", "")
            inf.parrafo(txt)
        i += 1


def cita(clave):
    from generar_informe import cita as c
    return c(clave)
