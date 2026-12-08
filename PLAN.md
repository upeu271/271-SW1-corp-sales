# Plan de trabajo · Ingeniería de Software I (SW1)

## 1. Estructura detectada en el repositorio de referencia (LP2)

| Elemento de LP2 | Qué hay | Decisión en SW1 |
|---|---|---|
| `docs/curso/calendario.json` + `generar.mjs` | Fuente única de fechas; regenera índice, README, guías y `calendario.js`; modo `--check` | **Adaptado** en `curso/` (raíz): agrega rango de fechas, práctica y actividad autónoma del sílabo, menú de `mkdocs.yml` y enlaces a ramas solo cuando existen |
| `docs/interactivo/assets/curso.css` y `curso.js` | Tema claro/oscuro, progreso en `localStorage` con `try/catch`, recorrido paso a paso, quiz, navegación | **Reutilizados** con prefijo `sw1-sales:`; se agregan tablas, listas ordenables (arrastrar o teclado), tableros, pestañas, gráficos y matrices |
| `docs/interactivo/index.html` | Portada con mapa de 16 semanas y progreso | **Adaptada** (textos y enlaces) |
| Guías `semana-NN-slug.md` con bloques `<!-- gen:... -->` | Encabezado, meditación, ruta y enlaces generados | **Reutilizado el formato**; contenido nuevo con la estructura obligatoria de 14 secciones |
| Meditaciones `meditaciones/semana-NN.md` | Transcriben el versículo RVR1960 | **Adaptado**: solo la referencia (el pasaje se lee en clase) + idea central, reflexión, pregunta y aplicación |
| Ramas `semana-NN` | Código acumulativo (`sales-backend`, `sales-frontend`) | **Misma convención**; aquí contienen solo `proyecto/` (artefactos) |
| Sitio Jekyll (`_config.yml`, `_layouts/`, `Gemfile`, `pages.yml`) | LP2 migró de MkDocs a Jekyll | **No aplica**: se usa MkDocs Material, como pide la plantilla UPeU |
| `mkdocs.yml` y `overrides/main.html` (versión anterior en las ramas de LP2) | Plantilla UPeU con `{{...}}` | **Adaptados** con datos reales; se agrega un *hook* para `<details>` y alertas de GitHub |
| `deploy.yml` de la plantilla (`mkdocs gh-deploy --force`) | Publicación forzada | **Reemplazado** por publicación a `gh-pages` sin `--force` (estilo del `pages.yml` actual de LP2) |
| `docs/index.html` (simulación de arquitectura), `assets/arquitectura.svg`, `diagramas.md` | Contenido técnico de LP2 | **No se copia**; SW1 tiene `recorrido.svg` y diagramas propios en `proyecto/diagramas/` |
| `proyecto-sello/`, `PLANTILLA.md`, sílabo LP2 | Material propio de LP2 | **No aplica** |
| README con insignias, botón y tabla generada | Portal del curso | **Mismo estilo**, contenido de SW1 |

### Inconsistencias encontradas en LP2 (no replicadas; ver DECISIONES.md)

1. Las ramas `semana-NN` de LP2 conservan el `mkdocs.yml` y `docs/sesiones/S01_Tema.md` antiguos con marcadores `{{...}}`, mientras `main` usa Jekyll.
2. `.gitignore` de LP2 menciona `mkdocs gh-deploy` aunque el sitio ya es Jekyll.
3. Las meditaciones transcriben el texto bíblico RVR1960 (texto con derechos de autor); en SW1 solo va la referencia.

## 2. Ramas

`main` (infraestructura + material + caso final) y `semana-01` … `semana-16` (artefactos acumulativos del caso guía en `proyecto/`).
Las ramas nacen del commit inicial y solo tocan `proyecto/`; `main` incorpora cada rama con `git merge` cuando la semana está verificada.

## 3. Árbol objetivo

```text
proyecto/                     # caso guía (crece por semana)
  README.md                   # estado del proyecto en esta rama
  00-equipo/  01-swebok/  02-requerimientos/  03-configuracion/  04-charter/
  05-scrum/  06-openup/  07-arquitectura/  08-pruebas/  09-integrador/  diagramas/
curso/calendario.json · curso/generar.mjs
docs/curso/sesiones/semana-NN-slug.md · docs/curso/meditaciones/semana-NN.md · docs/meditaciones.md
docs/interactivo/{index.html, assets/, semana-NN/index.html}
docs/plantillas/*.md · docs/plantillas/informe/{plantilla.docx, plantilla.pdf, informe-caso-guia.docx, .pdf, README.md}
herramientas/informe/generar_informe.py
```

## 4. Caso guía: Sistema de Ventas del *Minimarket El Puente* (organización ficticia)

- Equipo ficticio (solo nombres de pila): Ana (Product Owner), Bruno (Scrum Master), Carla, Diego y Elena (Developers). Patrocinadora: Rosa, gerente del minimarket.
- Alcance (continuidad con LP2): catálogo de categorías y productos, venta cabecera–detalle con descuento de stock, anulación, consultas y reportes, inicio de sesión y roles (ADMIN, SUPERVISOR, VENDEDOR).
- Cambios de alcance registrados: SC-001 (clientes en la venta, semana 3), SC-002 (alerta de stock mínimo, semana 9), SC-003 (comprobante imprimible, semana 13).
- Sprints de una semana (S9 planifica el Sprint 1; S10 lo cierra; S11 muestra el Sprint 2). OpenUP: Inicio (I1), Elaboración (E1), Construcción (C1–C2, equivalentes a los Sprints), Transición (T1).

| Semana | Artefactos nuevos o modificados en `proyecto/` |
|:---:|---|
| 1 | Acta de constitución del equipo; mapa de áreas SWEBOK aplicables |
| 2 | Problema de negocio; matriz de requerimientos (RF/RNF, trazabilidad) en MD + CSV; diagrama de contexto y casos de uso |
| 3 | Plan de gestión de la configuración; línea base LB-01; SC-001 resuelta; enunciado de trabajo |
| 4 | Project Charter; EDT; registro de riesgos (CSV) |
| 5 | Observaciones de la evaluación; Charter v1.1 corregido |
| 6 | Charter v1.2 con roles, artefactos y eventos Scrum previstos; guion de sustentación |
| 7 | Proceso de desarrollo con Scrum; comparación Scrum/Kanban/XP |
| 8 | Historias de usuario con criterios de aceptación |
| 9 | Product Backlog priorizado y estimado; Sprint Backlog del Sprint 1; SC-002 |
| 10 | Evidencias del Sprint 1: Daily, Review, Retrospective; métricas (burndown, velocidad) |
| 11 | Sprint 2 y reporte de avance Scrum integrado |
| 12 | Proceso adaptado a OpenUP; comparación OpenUP–Scrum |
| 13 | Formatos de seguimiento OpenUP llenos (plan del proyecto, plan de iteración, lista de elementos de trabajo, riesgos, evaluación); SC-003 |
| 14 | Documento de arquitectura y diagramas (dominio, clases, secuencia, estados, componentes, despliegue, ER) |
| 15 | Plan de pruebas, casos de prueba ejecutados, registro de defectos |
| 16 | Proyecto integrador consolidado y guion de sustentación |

## 5. Orden de ejecución

1. Infraestructura y publicación inicial.
2. Semana 1 completa (rama, guía, interactiva, meditación, verificación, push).
3. Semanas 2–6.
4. Plantillas de artefactos y plantilla del informe APA 7 (.docx + .pdf).
5. Semanas 7–11.
6. Semanas 12–16.
7. Verificación final (lista del encargo) y resumen en AVANCE.md.

## 6. Vacíos encontrados

- No hay `mkdocs`, `pandoc`, `plantuml` ni `mmdc` instalados: MkDocs se instala en un entorno virtual temporal; los diagramas se escriben en Mermaid y se exportan con Chrome (ver DECISIONES.md).
- Microsoft Word está instalado: se intentará exportar el PDF del informe con Word.
- El sílabo de SW1 no está en el repositorio de LP2; se usa como fuente el sílabo del encargo.
