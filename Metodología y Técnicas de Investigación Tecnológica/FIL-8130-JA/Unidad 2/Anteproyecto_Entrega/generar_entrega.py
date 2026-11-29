"""Anteproyecto de tesis para entregar, con el orden del modelo del Mtro. José Ml. Amado.

Uso, desde esta carpeta:  python generar_entrega.py
Requiere python-docx, pymupdf y LibreOffice (soffice).

Toma el contenido de contenido.py (el tema 1, con alcance global) y lo ordena así: portada, índice,
resumen, tema, I. Planteamiento del problema, II. Formulación del problema, III. Objetivos,
IV. Contexto e importancia, V. Alcances y límites, VI. Operacionalización de las variables y referencias.
El marco teórico, la metodología, el esquema temático, el cronograma y el presupuesto son de los avances siguientes.

El índice se calcula: se genera el PDF, se buscan las páginas de cada título y se genera de nuevo con esos números.
"""
import subprocess
import sys
from pathlib import Path

from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

AQUI = Path(__file__).resolve().parent
TRES_TEMAS = AQUI.parent / "Anteproyectos_Tres_Temas"
sys.path[:0] = [str(TRES_TEMAS), str(AQUI)]
from generar_anteproyectos import AUTORA, LOGO, documento_base  # noqa: E402
import contenido as tema1  # noqa: E402  (tema 1 con alcance global)

ASESOR = "Mtro. José Ml. Amado"
ASIGNATURA = "FIL-8130-JA · Metodología y Técnicas de Investigación Tecnológica"
FECHA = "29 de noviembre de 2026"
SALIDA = AQUI / "Anteproyecto_Tesis_Marlenis_Concepcion.docx"


def bloques_de(titulo_h1: str) -> list:
    """Los bloques de tema1.CUERPO que van debajo de un título de nivel 1, hasta el siguiente."""
    dentro, out = False, []
    for tipo, valor in tema1.CUERPO:
        if tipo == "h1":
            dentro = valor == titulo_h1
            continue
        if dentro:
            out.append((tipo, valor))
    return out


planteamiento = bloques_de("Planteamiento del problema")
DELIMITACION = planteamiento.pop()              # el último párrafo delimita el estudio: va en «Alcances y límites»
preguntas = bloques_de("Preguntas de investigación")
preguntas[0] = ("h2", "Interrogante general")
preguntas[2] = ("h2", "Interrogantes específicas")
TIPO = bloques_de("Tipo de investigación")
HIPOTESIS = bloques_de("Hipótesis")[0]
FUENTES = bloques_de("Fuentes de información")[1]

RESUMEN = (
    "Las empresas de software incorporan herramientas de inteligencia artificial generativa en las pruebas y, para reducir "
    "costos, muchas fusionan el rol de QA con otros en un solo puesto: automatización, desarrollo, DevOps, análisis de "
    "negocios o gestión de proyectos. Las ofertas de empleo ya "
    "piden perfiles que dominen varias funciones y la inteligencia artificial. Este anteproyecto propone "
    "analizar cómo la inteligencia artificial está transformando el aseguramiento y el control de la calidad del software, en "
    "particular el ciclo de pruebas y los roles de los profesionales de QA como empleados de organizaciones de distintos "
    "países, en el período 2026-2027. La "
    "investigación tendrá un enfoque mixto, de alcance exploratorio y descriptivo con un componente correlacional, y combinará "
    "una revisión sistemática de la literatura, una encuesta a profesionales de QA y entrevistas a líderes de equipo y gerentes "
    "de calidad. Se espera mostrar, fase por fase, qué tareas de prueba automatiza la inteligencia artificial, cuáles cambian y "
    "cuáles aparecen; describir los cambios en las funciones, las competencias y la carga de trabajo, y formular "
    "recomendaciones para organizar los roles de QA dentro de la organización sin perder calidad ni supervisión humana.")
PALABRAS_CLAVE = ("inteligencia artificial, aseguramiento de la calidad, control de la calidad, pruebas de software, "
                  "roles de QA, DevOps")

ALCANCES = [
    ("h2", "Alcances"),
    DELIMITACION,
    ("p", "El estudio abarcará todas las fases del ciclo de pruebas, desde la planificación y el diseño hasta la ejecución, la "
          "evaluación de los resultados y el cierre (International Organization for Standardization, 2022), y las funciones, "
          "competencias y carga de trabajo de los profesionales que las realizan."),
    *TIPO,
    ("h2", "Límites"),
    ("li", "No se evaluará el desempeño técnico de herramientas concretas de inteligencia artificial: el estudio se centra en "
           "las personas y en la organización del trabajo."),
    ("li", "La muestra será no probabilística, por lo que los resultados describirán a los participantes y no podrán "
           "generalizarse a todos los países ni a todas las empresas."),
    ("li", "La participación dependerá del acceso a internet y del alcance de las redes profesionales, por lo que algunos países "
           "y sectores pueden quedar menos representados que otros."),
    ("li", "Parte de los datos serán percepciones de los profesionales y de los líderes de equipo, que pueden tener sesgos; se "
           "contrastarán con las ofertas de empleo y con las fuentes secundarias."),
    ("li", "Las herramientas de inteligencia artificial cambian con rapidez, por lo que los resultados reflejarán la situación "
           "del período estudiado."),
    ("li", "Algunas empresas pueden reservarse información sobre costos, despidos o procesos internos por confidencialidad."),
]

OPERACIONALIZACION = [
    ("p", "Las variables se derivan de la hipótesis de trabajo:"),
    HIPOTESIS,
    ("tabla4", [
        ["Variable", "Definición conceptual", "Indicadores", "Instrumento"],
        ["Independiente: nivel de adopción de inteligencia artificial en la automatización de pruebas",
         "Grado en que un equipo usa herramientas de inteligencia artificial para diseñar, generar, ejecutar o mantener "
         "pruebas de software (Wang et al., 2024).",
         "Fases del ciclo de pruebas que usan IA; proporción de casos o scripts de prueba generados con IA; frecuencia de uso "
         "de las herramientas; inversión en herramientas de IA.",
         "Encuesta a profesionales de QA; entrevistas a líderes de equipo."],
        ["Dependiente: transformación de los roles de QA",
         "Cambio en las tareas, las competencias y la carga de trabajo de los puestos de QA, incluida su combinación con "
         "otros roles, entendido como desplazamiento y "
         "creación de tareas (Acemoglu y Restrepo, 2019).",
         "Roles combinados en el puesto; número de funciones; proporción del tiempo dedicado a pruebas manuales, a "
         "automatización y a las tareas del otro rol; horas de "
         "trabajo semanales; competencias exigidas en las ofertas de empleo; defectos que llegan a producción.",
         "Encuesta; análisis de ofertas de empleo; entrevistas."],
        ["Control",
         "Características de la empresa y del profesional que pueden influir en la relación entre las variables.",
         "Tamaño de la empresa; sector; años de experiencia; metodología de desarrollo (ágil o tradicional).",
         "Preguntas de perfil de la encuesta."],
    ]),
    ("p", "Además de la encuesta y las entrevistas, los indicadores se completarán con las siguientes fuentes de datos "
          "secundarios."),
    FUENTES,
]

# (título del índice y del documento, nivel, bloques). Nivel 1 empieza en página nueva.
SECCIONES = [
    ("Tema", 1, [("p", tema1.TITULO)]),
    ("I. Planteamiento del problema", 1, planteamiento),
    ("II. Formulación del problema: interrogantes a responder", 1, preguntas),
    ("III. Objetivos de la investigación", 1, bloques_de("Objetivos")),
    ("IV. Contexto e importancia de la investigación", 1, bloques_de("Justificación")),
    ("V. Alcances y límites", 1, ALCANCES),
    ("VI. Operacionalización de las variables", 1, OPERACIONALIZACION),
]


def centrado(d, texto, tam=12, negrita=False, antes=0, despues=0, fuente="Arial"):
    p = d.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(antes), Pt(despues)
    r = p.add_run(texto)
    r.font.name, r.font.size, r.bold = fuente, Pt(tam), negrita
    r._element.rPr.rFonts.set(qn("w:eastAsia"), fuente)


def salto(d):
    d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def portada(d):
    if LOGO.exists():
        p = d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p.add_run().add_picture(str(LOGO), width=Cm(3.17))
    centrado(d, "UNIVERSIDAD AUTÓNOMA DE SANTO DOMINGO", 15, True, antes=6)
    centrado(d, "UASD", 14, True)
    centrado(d, "Primada de América", 11, despues=6)
    centrado(d, "Vicerrectoría de Investigación y Posgrado", 11)
    centrado(d, "Maestría en Ciencia de Datos", 11, despues=30)
    centrado(d, "ANTEPROYECTO DE TESIS", 20, True, despues=4)
    centrado(d, "para optar por el título de Magíster en Ciencia de Datos", 11, despues=18)
    centrado(d, tema1.TITULO, 16, True, despues=36)
    for etiqueta, valor in (("Sustentante", AUTORA), ("Asesor", ASESOR), ("Asignatura", ASIGNATURA)):
        centrado(d, etiqueta, 11, True)
        centrado(d, valor, 12, despues=14)
    centrado(d, "Santo Domingo, D. N., República Dominicana", 11, antes=30)
    centrado(d, FECHA, 11)
    salto(d)


def titulo(d, texto, nivel):
    p = d.add_heading(texto, level=nivel)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if nivel == 1 else WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.keep_with_next = True


def indice(d, paginas: dict):
    titulo(d, "Índice", 1)
    for texto, nivel in entradas():
        p = d.add_paragraph()
        p.paragraph_format.left_indent = Cm(0 if nivel == 1 else 1.0)
        p.paragraph_format.line_spacing = 1.5          # el índice cabe en una página
        p.paragraph_format.tab_stops.add_tab_stop(Cm(16.5), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        p.add_run(f"{texto}\t{paginas.get(texto, '')}").bold = nivel == 1
    salto(d)


def entradas():
    yield "Resumen", 1
    for texto, nivel, bloques in SECCIONES:
        yield texto, nivel
        yield from ((v, 2) for tipo, v in bloques if tipo == "h2")
    yield "Referencias", 1


def tabla(d, filas, anchos):
    t = d.add_table(rows=0, cols=len(anchos))
    t.style, t.alignment, t.autofit = "Table Grid", WD_TABLE_ALIGNMENT.CENTER, False
    for r, fila in enumerate(filas):
        celdas = t.add_row().cells
        for i, v in enumerate(fila):
            celdas[i].text, celdas[i].width = v, Cm(anchos[i])
            for p in celdas[i].paragraphs:
                p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
                for run in p.runs:
                    run.font.size, run.bold = Pt(10), r == 0
    d.add_paragraph()


def bloques(d, lista):
    for tipo, valor in lista:
        if tipo == "h2":
            titulo(d, valor, 2)
        elif tipo == "p":
            d.add_paragraph(valor).paragraph_format.first_line_indent = Cm(1.27)
        elif tipo == "li":
            d.add_paragraph(valor, style="List Bullet")
        elif tipo == "tabla":
            tabla(d, valor, (5.5, 11))
        elif tipo == "tabla4":
            tabla(d, valor, (3.6, 4.6, 5.0, 3.3))


def construir(paginas: dict):
    d = documento_base()
    cp = d.core_properties
    cp.author, cp.last_modified_by, cp.title = AUTORA, "", tema1.TITULO
    portada(d)
    indice(d, paginas)
    titulo(d, "Resumen", 1)
    d.add_paragraph(RESUMEN)
    p = d.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(1.27)
    p.add_run("Palabras clave: ").italic = True
    p.add_run(PALABRAS_CLAVE)
    for texto, nivel, lista in SECCIONES:
        salto(d)
        titulo(d, texto, nivel)
        bloques(d, lista)
    salto(d)
    titulo(d, "Referencias", 1)
    for ref in tema1.REFERENCIAS:
        p = d.add_paragraph()
        p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(1.27), Cm(-1.27)
        for i, trozo in enumerate(ref.split("*")):
            if trozo:
                p.add_run(trozo).italic = i % 2 == 1
    d.save(str(SALIDA))
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(AQUI), str(SALIDA)],
                   check=True, capture_output=True)
    return SALIDA.with_suffix(".pdf")


def buscar_paginas(pdf: Path) -> dict:
    """Página de cada título, buscando en orden a partir de la página del resumen (el índice no cuenta)."""
    import pymupdf

    with pymupdf.open(pdf) as doc:
        textos = [" ".join(pg.get_text().split()) for pg in doc]
    paginas, desde = {}, 2
    for texto, _ in entradas():
        for n in range(desde, len(textos)):
            if " ".join(texto.split()) in textos[n]:
                paginas[texto], desde = n + 1, n
                break
    return paginas


if __name__ == "__main__":
    pdf = construir({})
    paginas = buscar_paginas(pdf)
    pdf = construir(paginas)
    assert buscar_paginas(pdf) == paginas, "el índice cambió la paginación"
    faltan = [t for t, _ in entradas() if t not in paginas]
    print("Creado:", SALIDA.name, "y", pdf.name, "· títulos sin página:", faltan or "ninguno")
