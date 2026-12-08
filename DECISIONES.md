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
| D15 | Mantenimiento y evolución del software: solo presentación conceptual en S4; sin artefactos, plantillas ni secciones del informe | Alcance del encargo | — |

## Pendientes (`PENDIENTE:`)

| Dónde | Qué falta |
|---|---|
| `docs/curso/fuentes.md` | Confirmar los cambios de SWEBOK v4.0a (septiembre de 2025) en computer.org (bloquea consultas automáticas) |
| `docs/curso/fuentes.md` | ISBN o DOI de SWEBOK v4.0 (no encontrado) |

## Incidencias

_Ninguna por ahora._
