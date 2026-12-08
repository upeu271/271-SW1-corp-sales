# Informe del proyecto en formato APA 7

El informe final del proyecto integrador se entrega en **Word y PDF** con el formato de la 7.ª edición de APA para **trabajos de estudiantes**.

| Archivo | Para qué sirve |
|---|---|
| [`plantilla-informe-apa7.docx`](plantilla-informe-apa7.docx) | Plantilla vacía: estilos de Word listos y un recuadro azul de instrucciones en cada sección |
| [`informe-caso-guia.docx`](informe-caso-guia.docx) | El informe del caso guía (Equipo Puente) completamente lleno, como ejemplo |
| `plantilla-informe-apa7.pdf` · `informe-caso-guia.pdf` | Versión PDF (PENDIENTE: se exporta con Microsoft Word; ver `DECISIONES.md`) |

> [!NOTE]
> Los dos `.docx` se generan con un script reproducible: `pip install -r herramientas/informe/requirements.txt` y luego
> `python herramientas/informe/generar_informe.py` (agrega `--pdf` en macOS con Word para exportar los PDF).
> Los diagramas se exportan antes con `python herramientas/diagramas/exportar_diagramas.py`.

## Cómo usar la plantilla

- [ ] **1. Copia** `plantilla-informe-apa7.docx` al repositorio de tu equipo (`proyecto/10-integrador/informe.docx`).
- [ ] **2. Escribe con los estilos**, no con formato a mano: *Título 1* para cada sección, *Título 2* para sus apartados y *Normal* para el texto. Así el índice se genera solo.
- [ ] **3. Llena cada sección la semana indicada** en su recuadro azul (por ejemplo, Requerimientos desde la semana 2). No esperes a la semana 16.
- [ ] **4. Inserta tablas y figuras** debajo de su número y título (ya están los rótulos con numeración automática). Menciónalas en el texto **antes** de que aparezcan.
- [ ] **5. Exporta los diagramas** desde `proyecto/diagramas/` (Mermaid) como PNG y pégalos en su figura.
- [ ] **6. Toma las capturas** que piden los marcadores punteados (pull request, Actions, tablero, pantalla de venta).
- [ ] **7. Actualiza el índice**: clic derecho → *Actualizar campo* → *Actualizar toda la tabla*.
- [ ] **8. Borra todos los recuadros azules** de instrucciones.
- [ ] **9. Exporta a PDF** (*Archivo → Guardar como → PDF*) y revisa que el PDF tenga el mismo número de páginas que el Word.

## Qué define la plantilla (APA 7, trabajos de estudiantes)

| Elemento | Formato | Cómo está resuelto en la plantilla |
|---|---|---|
| Página | Carta, márgenes de 2.54 cm | Configurada en la sección del documento |
| Letra | Times New Roman 12 | Estilo *Normal* |
| Interlineado | Doble en todo el documento, sin espacio extra entre párrafos | Todos los estilos |
| Párrafo | Alineado a la izquierda, sangría de primera línea de 1.27 cm | Estilo *Normal* |
| Encabezado | Solo el número de página arriba a la derecha; **sin** encabezado corto | Campo PAGE |
| Portada | Título en negrita, autores, afiliación, curso, docente y fecha | Estilos *Portada título* y *Portada dato* |
| Títulos | Cinco niveles | *Título 1* a *Título 5* (los niveles 4 y 5 van en línea con el párrafo) |
| Tablas | Número en negrita y título en cursiva **encima**; sin líneas verticales; nota debajo | Estilos *Número de tabla o figura*, *Título de tabla o figura* y *Nota de tabla o figura* |
| Figuras | Igual que las tablas | Mismos estilos |
| Referencias | Orden alfabético, sangría francesa de 1.27 cm, DOI o URL | Estilo *Referencia* |
| Apéndices | Apéndice A, B, C…, cada uno en página nueva | Estilo *Rótulo de sección* |

> [!IMPORTANT]
> En APA 7 la introducción **no lleva el título «Introducción»**: el título del trabajo se repite al inicio del texto y la introducción empieza debajo.
> La plantilla ya lo hace así. Tampoco se numeran los títulos (nada de «1.», «1.1.»).

## Errores frecuentes de APA 7

| Error | Corrección |
|---|---|
| Poner el título de la tabla o figura **debajo** | Número (negrita) y título (cursiva) van **encima**; debajo solo va la *Nota.* |
| Tablas con todas las líneas (cuadrícula) | Solo tres líneas horizontales: arriba, bajo el encabezado y abajo |
| Pegar una figura sin mencionarla en el texto | Escribe «como muestra la Figura 3» **antes** de la figura |
| Encabezado corto (*running head*) en un trabajo de estudiante | Solo número de página |
| Espacio extra entre párrafos (6 pt o 10 pt) | 0 pt antes y después; el doble espacio basta |
| Justificar el texto | Alineado a la izquierda |
| Títulos con formato a mano (negrita y tamaño 14) | Usa los estilos *Título 1* a *Título 5*: si no, el índice no los ve |
| Citas sin año o con año distinto al de la referencia | Cita autor-fecha: (Schwaber y Sutherland, 2020) y la misma fecha en la lista |
| Referencias sin DOI o URL cuando existen | Agrega el DOI como `https://doi.org/...` o la URL |
| Referencia en la lista que nunca se citó (o al revés) | Cada cita tiene su referencia y cada referencia su cita |
| Dos obras del mismo autor y año sin letra | 2022a y 2022b, en el texto y en la lista |
| Usar «et al.» con dos autores | Con dos autores se nombran ambos siempre |
| Capturas ilegibles o con datos personales reales | Captura solo la ventana necesaria y oculta datos personales |

## Diagramas para el informe

Los diagramas se escriben como código en `proyecto/diagramas/` (Mermaid) y se exportan a PNG. La guía de buenas prácticas por tipo de diagrama está en
[Guía de diagramas](../guia-diagramas.md).

## Fuentes

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7.ª ed.). https://doi.org/10.1037/0000165-000
- Formato de trabajos en [apastyle.apa.org](https://apastyle.apa.org/style-grammar-guidelines/paper-format), también en [Fuentes verificadas](../../curso/fuentes.md).
