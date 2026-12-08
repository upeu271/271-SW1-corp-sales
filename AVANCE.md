# Avance del trabajo

## Resumen para la mañana

**Estado:** las 16 semanas están completas y publicadas en `main`, con su rama `semana-NN`, guía, página interactiva y meditación.
La compilación estricta (`mkdocs build --strict`) pasa, el generador es idempotente (`node curso/generar.mjs --check`), los 67 diagramas Mermaid
se validaron con Mermaid 11, las 16 páginas interactivas no desbordan a 375 px y no dan errores de consola en tema claro ni oscuro,
y `git status` está limpio con las 17 ramas sincronizadas con `origin`.

### Lo que tienes que hacer tú

1. **Activar GitHub Pages:** *Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `gh-pages` / `(root)` → Save*.
   El flujo `Publicar sitio (MkDocs)` ya crea y actualiza la rama `gh-pages` en cada push a `main`.
2. **Exportar los PDF del informe:** Microsoft Word tiene un diálogo abierto que bloquea AppleScript. Ciérralo y ejecuta
   `pip install -r herramientas/informe/requirements.txt` y `python herramientas/informe/generar_informe.py --pdf`
   (o abre cada `.docx` de `docs/plantillas/informe/`, actualiza el índice con clic derecho → *Actualizar campo* y guárdalo como PDF).
3. **Revisar los `PENDIENTE:`** de `DECISIONES.md` (fuentes de pago o bloqueadas y la ponderación de las evaluaciones del sílabo).
4. **Tomar las 4 capturas** que el informe del caso deja como marcadores (pull request, Actions, tablero y pantalla de venta), si quieres el ejemplo completo.

### Ramas

`main` (sitio y caso integrado) · `semana-01` … `semana-16` (cada una con solo los artefactos del caso vigentes al final de esa semana) · `gh-pages` (la genera el CI).

### Árbol

```text
.github/                 flujo de publicación y plantilla de pull request
curso/                   calendario.json y generar.mjs (bloques gen, README, nav y calendario.js)
docs/
  curso/sesiones/        16 guías (semanas 5, 6, 11 y 16 con formato de evaluación)
  curso/meditaciones/    16 meditaciones
  curso/fuentes.md       fuentes verificadas en APA 7
  interactivo/           portada y 16 páginas interactivas (semana-NN/index.html)
  plantillas/            27 plantillas de artefactos e informe/ (plantilla .docx, informe del caso y guía APA 7)
herramientas/
  diagramas/             exportar_diagramas.py (Mermaid → PNG con Chrome sin interfaz)
  informe/               apa.py, secciones.py, caso.py, generar_informe.py y figuras/
overrides/               plantilla UPeU de MkDocs Material
proyecto/                caso guía del Equipo Puente (00-equipo … 10-integrador y diagramas/)
AVANCE.md · DECISIONES.md · PLAN.md · README.md · mkdocs.yml
```

### Decisiones principales

- **D16–D17:** las guías las redactaron agentes con un brief común y cada una se revisó antes de publicarla; los errores del caso se corrigen
  hacia adelante con la auditoría de la semana 13, no reescribiendo la historia.
- **D18:** el Sprint va de lunes a lunes (Planning a Retrospective).
- **D19–D20:** el informe sigue APA 7 de estudiantes: sin rótulo «Introducción», niveles 4 y 5 en línea con el separador de estilo.
- **D22–D23:** diagramas como código exportados con Chrome sin interfaz; el informe del caso lee sus tablas de la rama `semana-16`.
- **D24–D27:** inconsistencias del caso: unas se corrigieron en `semana-16` (hitos, DA-03, secuencia, despliegue, componentes) y otras se
  dejaron a propósito porque las guías las usan como ejercicios de auditoría.

### Inconsistencias de LP2

Están en `PLAN.md` §1 («Inconsistencias encontradas en LP2»), con la versión corregida que se usó en SW1. No se tocó el repositorio de LP2.


Estado actualizado al terminar cada sesión de trabajo. Para retomar, empieza por la primera semana sin ✅.

| Sem | Rama | Guía | Interactiva | Meditación | Verificada | Publicada |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 2 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 3 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 4 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 5 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 6 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 7 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 8 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 9 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 10 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 11 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 12 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 15 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 16 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

## Infraestructura

- [x] `mkdocs.yml`, `overrides/`, `requirements.txt`, `deploy.yml`, plantilla de pull request
- [x] `curso/calendario.json` y `curso/generar.mjs`
- [x] Assets interactivos y portada `docs/interactivo/index.html`
- [x] README, `docs/index.md`, `recorrido.svg`, fuentes verificadas
- [x] Plantillas de artefactos (27 publicadas, más la plantilla del informe)
- [x] Informe APA 7: plantilla .docx, informe del caso lleno y guía de errores frecuentes (los PDF quedan pendientes: Word bloqueado)
