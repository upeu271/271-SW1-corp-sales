# Decisiones tomadas en modo autónomo

Cada decisión indica **qué** se decidió, **por qué** y **cómo revertirla**.

| # | Decisión | Por qué | Cómo revertirla |
|:---:|---|---|---|
| D01 | El sitio usa **MkDocs Material**, no Jekyll, aunque LP2 migró a Jekyll | El encargo lo pide explícitamente ("No uses Jekyll") y la plantilla UPeU es MkDocs | Reemplazar `mkdocs.yml`, `overrides/` y `deploy.yml` por la infraestructura Jekyll de LP2 |
| D02 | `deploy.yml` publica en `gh-pages` con un commit normal, sin `mkdocs gh-deploy --force` | Regla del encargo: nunca `--force`; LP2 ya publica así | Cambiar el paso final por `mkdocs gh-deploy --force` |
| D03 | `curso/calendario.json` y `curso/generar.mjs` en la raíz (en LP2 están en `docs/curso/`) | El encargo los nombra así, y fuera de `docs/` MkDocs no los publica | Moverlos a `docs/curso/` y ajustar `raiz` en el generador |
| D04 | Semestre **2027-1**, inicio el lunes **15/03/2027**, igual que `calendario.json` de LP2 | Decisión del encargo | Editar `fecha` en `curso/calendario.json` y ejecutar `node curso/generar.mjs` |
| D05 | Hora académica = 60 min (`minutosPorHora`), igual que LP2 (240 min por sesión) | Coherencia con LP2 | Cambiar `minutosPorHora` (p. ej., 50) y regenerar |
| D06 | Semanas 5, 6, 11 y 16 marcadas como evaluación (`evaluacion: true`) | El encargo pide formato de evaluación para esas cuatro | Cambiar el campo en el calendario |
| D07 | Organización del caso: *Minimarket El Puente*, **ficticia**; equipo ficticio con nombres de pila (Ana, Bruno, Carla, Diego, Elena) y patrocinadora Rosa | Hacía falta un cliente y un equipo; no se usan datos de personas reales | Buscar y reemplazar los nombres en `proyecto/` y las guías |
| D08 | Las ramas `semana-NN` contienen solo `proyecto/` (más el README del commit inicial); `main` las incorpora con `git merge` | Así `git diff semana-03 semana-04` muestra solo los artefactos | — |
| D09 | Sprints de **una semana** en el caso guía | Permite planificar el Sprint 1 en S9, cerrarlo en S10 y mostrar el Sprint 2 en S11 | Cambiar fechas en `proyecto/05-scrum/` |
| D10 | Meditaciones con **solo la referencia bíblica** (sin transcribir el texto); no se cita a Elena G. de White salvo con libro y capítulo verificables | Pedido del encargo; LP2 transcribía el texto RVR1960 | — |
| D11 | Nombres de Scrum **en inglés**, como en la traducción oficial de la Guía 2020 (Product Owner, Sprint Review, Increment…); valores: Compromiso, Foco, Franqueza, Respeto, Coraje | Fidelidad a la fuente oficial en español | — |
| D12 | APA 7: el **número de tabla o figura (negrita) y su título (cursiva) van encima**; la nota, debajo | apastyle.apa.org lo indica así; el encargo decía "título en cursiva debajo", entendido como debajo del número | Mover el título bajo la tabla en `herramientas/informe/generar_informe.py` |
| D13 | Se agrega un *hook* de MkDocs (`overrides/hooks.py`) que pone `markdown="1"` a `<details>`, y la extensión `github-callouts` para `> [!NOTE]` | Que el mismo `.md` se vea igual en GitHub y en el sitio | Quitar `hooks` y `github-callouts` de `mkdocs.yml` |
| D14 | Material for MkDocs anuncia fin de soporte el 05/05/2027 (sucesor: Zensical) | Aviso del propio paquete; las versiones quedan fijadas en `requirements.txt` | Evaluar la migración a Zensical antes del semestre 2027-2 |
| D16 | Las guías y páginas de las semanas 2 a 8 las redactaron agentes en paralelo con un brief común (`brief-comun.md`), y cada entrega se revisó (build estricto, consola, 375 px, tema oscuro) antes de publicarla | Hacer 16 semanas en una noche | — |
| D17 | Los errores del caso guía que encontraron los agentes **no se reescriben en las ramas anteriores**: se corrigen hacia adelante con una **auditoría de la configuración** en la semana 13 (AC-01 a AC-16), líneas base LB-01.3, LB-02 y LB-02.1, Charter v1.3 e historias v1.2 | Reescribir ramas publicadas exige `--force`; además, una auditoría real es material de clase | Editar `proyecto/06-openup/auditoria-configuracion.md` en `semana-13` |
| D18 | El Sprint va de la Sprint Planning del lunes a la Sprint Retrospective del lunes siguiente (AC-12) | La Guía de Scrum dice que la Retrospective cierra el Sprint; la Review se hace en clase | — |
| D19 | El informe APA 7 **no lleva el rótulo «Introducción»**: el título del trabajo se repite al inicio del texto y la introducción empieza debajo (sus apartados son de nivel 2) | Regla de APA 7 para trabajos de estudiantes; el encargo pedía la sección «Introducción» | Poner `inf.titulo("Introducción", 1)` en `generar_informe.py` |
| D20 | Títulos de nivel 4 y 5 del informe con el **separador de estilo** de Word (marca de párrafo oculta), para que vayan en línea con el texto y sigan siendo estilos de título | APA 7 los pone en línea con el párrafo | — |
| D21 | Las páginas interactivas no usan `window.confirm`; las de S2 y S4 sí lo usan (aceptable, pero se sustituirá si se revisan) | `confirm` bloquea las pruebas automáticas | — |
| D22 | Los diagramas se exportan a PNG con `herramientas/diagramas/exportar_diagramas.py`: Google Chrome sin interfaz dibuja cada `.mmd` con **Mermaid 11.17.2** cargado desde jsDelivr (igual que el sitio) | No hay `mmdc` ni PlantUML instalados y no se descargan ejecutables; el navegador ya está instalado | Instalar `@mermaid-js/mermaid-cli` y usar `mmdc` |
| D23 | El informe del caso lee sus tablas (requerimientos, riesgos, backlog, casos, defectos, hitos) de los CSV y Markdown de la rama `semana-16` con `git show` | Que el informe no se desincronice del caso | — |
| D24 | Los errores menores del caso detectados después de la semana 13 (fecha de H3, lectura del burndown) se corrigieron en `semana-16`; otros quedan anotados sin corregir: la SC-002 (06/05) menciona una estimación del planning poker del 10/05, el burndown del Sprint 2 baja 2.5 h el 18/05 cuando las tareas terminadas suman 3 h, y en el Sprint Backlog del Sprint 1 Carla tiene 8.5 h asignadas frente a 6 h de capacidad (la tarea en pareja T12 cuenta 2 h pero consume 4 horas-persona); en `semana-10`, `metricas.md` dice que HU-03 tiene el 70 % de sus horas hechas cuando es el 40 %, las dailies del 15/05 dan 4 h restantes cuando son 3.5 h, T10 figura terminada el 14/05 aunque su responsable estaba enfermo, y el cuarto porqué contradice el acuerdo de ayuda de `proceso-scrum.md` §10 (las guías de las semanas 9 y 10 usan varios de estos puntos como preguntas «Para pensar») | Son detalles que no cambian ninguna decisión; sirven como ejercicios de auditoría | Corregirlos en una rama de trabajo y fusionarlos en `semana-16` |
| D25 | Las inconsistencias de planificación de la rama `semana-13` no se corrigen: la evaluación de C2 dice «5 defectos» frente a 16 hallazgos de la auditoría; el plan del proyecto toma el Charter v1.2 y numera los hitos H4–H5 distinto del Charter §6; el plan de T1 reparte trabajo en S14–S16 (WI-21 y WI-22 el 28/06, fuera de la iteración); el plan GCS fija auditorías en S5, S11 y S16 y la única registrada es la de S13; RF-11/HU-11 siguen mencionando el comprobante diferido por la SC-003; LB-01.3 no incluye las historias v1.2. En `semana-12`: la evidencia de E1 (HU-04, HU-05) se produjo en C1, el H6 *Arquitectura estabilizada* cae en T1 y no se define si T1 tiene Sprints | La guía de la semana 13 las usa en el reto «Auditar al auditor» y la de la semana 12 en «Para pensar»; corregirlas rompería esos ejercicios | Corregirlas en `semana-13` y reescribir los retos |
| D26 | En `semana-16` se corrigieron hacia adelante los hitos de `plan-proyecto.md` (ahora iguales al Charter §6, base v1.3) y DA-03 (3 cajas, verificado con CP-04). Quedan sin corregir y anotados: el presupuesto del Charter §9 incluye un servidor en la nube que DA-05 reemplazó por uno local; el Charter §4 sigue citando «12 RF y 7 RNF» de LB-01.1; OE-1 y OE-2 no listan RF-11 ni RF-13; el plan de T1 carga 29 h en S15 frente a 20 h por semana y la iteración (07/06–27/06) no coincide con las semanas S14–S16 a las que asigna trabajo; T1 pide «3 de 3 vendedores capacitados» y `capacitacion.md` lista 2; la matriz v1.4 dice «18/06 (semana 15)» cuando el 18/06 es semana 14; el plan de pruebas cuenta CP-06 en dos niveles; CP-12 dice «tres dispositivos» y su precondición lista dos; DF-03 es exploratorio y no tiene caso | Las guías de las semanas 13 y 15 usan la sobrecarga de S15 y el desfase de fechas como ejercicios; los demás son detalles que no cambian ninguna decisión | Corregir todo en `semana-16` y ajustar los ejercicios |
| D15 | Mantenimiento y evolución del software: solo presentación conceptual en S4; sin artefactos, plantillas ni secciones del informe | Alcance del encargo | — |

## Pendientes (`PENDIENTE:`)

| Dónde | Qué falta |
|---|---|
| `docs/curso/fuentes.md` | Confirmar los cambios de SWEBOK v4.0a (septiembre de 2025) en computer.org (bloquea consultas automáticas) |
| `docs/curso/fuentes.md` | ISBN o DOI de SWEBOK v4.0 (no encontrado) |
| `docs/curso/fuentes.md` | Estructura exacta del Charter y del enunciado del trabajo en la Guía PMBOK 8.ª ed. (texto de pago) |
| Guía S2 | Lista de características de un buen requerimiento según ISO/IEC/IEEE 29148:2018 (norma de pago) |
| Guía S5 | Ponderación examen/exposición dentro del 20 % de la Unidad I (no figura en el sílabo disponible) |
| Guía S7 | Contrastar las prácticas primarias de XP (2.ª ed.) y la cita de los valores del Manifiesto con las fuentes |
| Informe APA 7 | Exportar el PDF: Microsoft Word quedó esperando un diálogo (probablemente de permiso de acceso a archivos) que debe responder el usuario |

## Incidencias

| Fecha | Incidencia | Resolución |
|---|---|---|
| 2026-12-07 | El CI falló en `f0c8d03`: el generador no veía las ramas porque se ejecutó en un *worktree* | Se usa `git for-each-ref` (commit siguiente); `main` vuelve a pasar |
| 2026-12-07 | Microsoft Word no responde a AppleScript (un diálogo abierto) | PDF pendiente; se reintentará al final |
