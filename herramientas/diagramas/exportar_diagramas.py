"""Exporta los diagramas Mermaid (.mmd) de una rama del caso guía a PNG, para insertarlos en el informe.

Uso (desde la raíz del repositorio):
    python herramientas/diagramas/exportar_diagramas.py [rama] [carpeta_salida]
    # por defecto: rama semana-16 y salida herramientas/informe/figuras/

Cómo funciona: lee cada `proyecto/diagramas/*.mmd` de la rama con `git show` (sin cambiar de rama),
arma una página HTML que dibuja el diagrama con Mermaid (versión fijada) y la fotografía con
Google Chrome sin interfaz (`--headless`). Hace dos pasadas: la primera mide el diagrama y la segunda
toma la captura exacta al doble de resolución.

Requisitos: Git, Python 3 y Google Chrome. La página carga Mermaid desde jsDelivr, igual que el sitio.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MERMAID = "https://cdn.jsdelivr.net/npm/mermaid@11.17.2/dist/mermaid.esm.min.mjs"
RAIZ = Path(__file__).resolve().parents[2]
CHROME_CANDIDATOS = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    shutil.which("google-chrome") or "",
    shutil.which("chromium") or "",
    shutil.which("chrome") or "",
]

PAGINA = """<!DOCTYPE html><html><head><meta charset="utf-8">
<style>html,body{{margin:0;padding:0;background:#fff}} #d{{display:inline-block;padding:16px}}</style></head>
<body><div id="d"></div><pre id="tam">pendiente</pre>
<script type="module">
import mermaid from '{mermaid}';
mermaid.initialize({{ startOnLoad: false, theme: 'default', fontFamily: 'Arial, Helvetica, sans-serif',
  flowchart: {{ htmlLabels: true }}, securityLevel: 'strict' }});
const fuente = {fuente};
try {{
  const r = await mermaid.render('fig', fuente);
  document.getElementById('d').innerHTML = r.svg;
  // Mermaid entrega un SVG adaptable (width: 100%); se fija su tamaño real a partir del viewBox.
  const svg = document.querySelector('#d svg');
  const vb = svg.viewBox.baseVal;
  svg.removeAttribute('style');
  svg.setAttribute('width', Math.ceil(vb.width));
  svg.setAttribute('height', Math.ceil(vb.height));
  const b = document.getElementById('d').getBoundingClientRect();
  document.getElementById('tam').textContent = 'TAM ' + Math.ceil(b.width + 8) + ' ' + Math.ceil(b.height + 24);
  document.getElementById('tam').style.display = 'none';
}} catch (e) {{ document.getElementById('tam').textContent = 'ERROR ' + e.message; }}
</script></body></html>"""


# Diagramas que viven dentro de un documento Markdown: (nombre de salida, archivo, n.º de bloque mermaid)
EN_DOCUMENTOS = [
    ("edt", "proyecto/04-charter/edt.md", 0),
    ("burndown-sprint-1", "proyecto/05-scrum/sprint-01/metricas.md", 0),
    ("velocidad", "proyecto/05-scrum/reporte-avance-u2.md", 0),
    ("ciclo-openup", "proyecto/06-openup/proceso-openup.md", 0),
]


def chrome():
    for c in CHROME_CANDIDATOS:
        if c and Path(c).exists():
            return c
    sys.exit("No se encontró Google Chrome o Chromium.")


def correr(args, timeout=90):
    return subprocess.run(args, capture_output=True, text=True, timeout=timeout)


def exportar(rama="semana-16", salida=RAIZ / "herramientas" / "informe" / "figuras"):
    salida = Path(salida)
    salida.mkdir(parents=True, exist_ok=True)
    archivos = correr(["git", "-C", str(RAIZ), "ls-tree", "--name-only", f"{rama}:proyecto/diagramas"]).stdout.split()
    fuentes = {}
    for a in archivos:
        if a.endswith(".mmd"):
            fuentes[a] = correr(["git", "-C", str(RAIZ), "show", f"{rama}:proyecto/diagramas/{a}"]).stdout
    for nombre, ruta, n in EN_DOCUMENTOS:
        texto = correr(["git", "-C", str(RAIZ), "show", f"{rama}:{ruta}"]).stdout
        bloques = re.findall(r"```mermaid\n(.*?)```", texto, re.S)
        if len(bloques) > n:
            fuentes[nombre + ".mmd"] = bloques[n]
    exe = chrome()
    resultados = {}
    with tempfile.TemporaryDirectory() as tmp:
        perfil = Path(tmp) / "perfil"
        for nombre, fuente in fuentes.items():
            import json
            html = Path(tmp) / (nombre + ".html")
            html.write_text(PAGINA.format(mermaid=MERMAID, fuente=json.dumps(fuente)), encoding="utf-8")
            base = [exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={perfil}",
                    "--virtual-time-budget=15000", "--run-all-compositor-stages-before-draw"]
            dom = correr(base + ["--window-size=2400,4000", "--dump-dom", html.as_uri()]).stdout
            m = re.search(r"TAM (\d+) (\d+)", dom)
            if not m:
                err = re.search(r"ERROR ([^<]*)", dom)
                resultados[nombre] = "error: " + (err.group(1) if err else "sin respuesta")
                continue
            ancho, alto = int(m.group(1)), int(m.group(2))
            png = salida / (Path(nombre).stem + ".png")
            correr(base + [f"--window-size={ancho},{alto}", "--force-device-scale-factor=2",
                           f"--screenshot={png}", html.as_uri()])
            resultados[nombre] = f"{png.relative_to(RAIZ)} ({ancho}×{alto} px a 2x)" if png.exists() else "error: sin captura"
    for k, v in resultados.items():
        print(f"{k}: {v}")
    return resultados


if __name__ == "__main__":
    a = sys.argv[1:]
    exportar(*(a[:1] or ["semana-16"]), *(a[1:2] or []))
