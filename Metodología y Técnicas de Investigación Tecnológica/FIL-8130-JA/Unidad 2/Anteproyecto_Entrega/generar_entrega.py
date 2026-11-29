"""Anteproyecto de tesis para entregar, con el orden del modelo del Mtro. José Ml. Amado.

Uso, desde esta carpeta:  python generar_entrega.py
Requiere python-docx, pymupdf y LibreOffice (soffice).

Toma el contenido de contenido.py (el tema 1, con alcance global) y lo ordena así: portada, índice,
resumen, tema, I. Planteamiento del problema, II. Formulación del problema, III. Objetivos,
IV. Contexto e importancia, V. Alcances y límites, VI. Operacionalización de las variables y referencias.
Llega hasta VIII. Hipótesis, como pidió el Prof. Amado; los capítulos IX a XII y XIV aparecen con la nota «En proceso».

El índice se calcula: se genera el PDF, se buscan las páginas de cada título y se genera de nuevo con esos números.
"""
import subprocess
import sys
from pathlib import Path

from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

AQUI = Path(__file__).resolve().parent
TRES_TEMAS = AQUI.parent / "Anteproyectos_Tres_Temas"
sys.path[:0] = [str(TRES_TEMAS), str(AQUI)]
from generar_anteproyectos import AUTORA, LOGO, documento_base  # noqa: E402
import contenido as tema1  # noqa: E402  (tema 1 con alcance global)

ASESOR = "Mtro. José Ml. Amado"
ASIGNATURA = "FIL-8130-JA · Metodología y Técnicas de Investigación Tecnológica"
MES_ANIO = "Noviembre 2026"
NOMBRE_GOTICO = AQUI / "recursos" / "uasd_nombre_gotico.png"   # UnifrakturMaguntia (licencia OFL), convertida en imagen
NOTA_RESPONSABILIDAD = ("Los conceptos emitidos en el presente anteproyecto son de la exclusiva responsabilidad de la "
                        "sustentante.")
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
    "países, en el período 2025-2027, en comparación con la etapa anterior a la pandemia y con la pandemia. La "
    "investigación tendrá un enfoque mixto, de alcance exploratorio y descriptivo con un componente correlacional, y combinará "
    "una revisión sistemática de la literatura, una encuesta a profesionales de QA y entrevistas a líderes de equipo y gerentes "
    "de calidad. Se espera mostrar, fase por fase, qué tareas de prueba automatiza la inteligencia artificial, cuáles cambian y "
    "cuáles aparecen; describir los cambios en las funciones, las competencias y la carga de trabajo, y formular "
    "recomendaciones para organizar los roles de QA dentro de la organización sin perder calidad ni supervisión humana.")
PALABRAS_CLAVE = ("inteligencia artificial, aseguramiento de la calidad, control de la calidad, pruebas de software, "
                  "ciclo de vida del desarrollo de software (SDLC), ciclo de vida de las pruebas (STLC), Scrum, DevOps, "
                  "roles de QA, pandemia de COVID-19")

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
    ("p", "Las variables se derivan de la hipótesis de trabajo, que se presenta en la sección VIII."),
    ("p", "La Tabla 2 define cada variable y muestra sus indicadores y el instrumento con que se medirán."),
    ("leyenda", "Operacionalización de las variables"),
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
    ("p", "Además de la encuesta y las entrevistas, los indicadores se completarán con las fuentes de datos secundarios de "
          "la Tabla 3."),
    ("leyenda", "Fuentes de datos secundarios"),
    FUENTES,
]

# (título del índice y del documento, nivel, bloques). Nivel 1 empieza en página nueva.
ABSTRACT = (
    "Software companies are adding generative artificial intelligence tools to testing and, to cut costs, many merge the QA "
    "role with others in a single position: automation, development, DevOps, business analysis or project management. Job "
    "postings already ask for profiles that master several functions and artificial intelligence. This thesis proposal aims to "
    "analyze how artificial intelligence is transforming software quality assurance and quality control, particularly the "
    "testing life cycle and the roles of QA professionals as employees of organizations in different countries, in the "
    "2025-2027 period, compared with the stage before the pandemic and with the pandemic itself. The research will follow a mixed-methods approach, exploratory and descriptive in scope with a "
    "correlational component, combining a systematic literature review, a survey of QA professionals and interviews with team "
    "leads and quality managers. It is expected to show, phase by phase, which testing tasks artificial intelligence automates, "
    "which ones change and which ones emerge; to describe the changes in functions, skills and workload; and to make "
    "recommendations for organizing QA roles within the organization without losing quality or human oversight.")
KEYWORDS = ("artificial intelligence, quality assurance, quality control, software testing, software development life cycle "
            "(SDLC), software testing life cycle (STLC), Scrum, DevOps, QA roles, COVID-19 pandemic")

INTRODUCCION = [
    ("p", "La inteligencia artificial está cambiando la forma en que las organizaciones aseguran y controlan la calidad del "
          "software, y con ella las tareas que se esperan de quienes trabajan en QA. Este anteproyecto propone estudiar ese "
          "cambio desde dos ángulos: las fases del ciclo de pruebas y los roles que desempeña el profesional de QA como "
          "empleado dentro de una organización."),
    ("p", "El documento sigue el modelo de anteproyecto de tesis de la asignatura. La sección I plantea el problema, con sus "
          "orígenes y su descripción; la sección II formula las interrogantes a responder; la sección III presenta el "
          "objetivo general y los específicos; la sección IV expone el contexto y la importancia de la investigación; la "
          "sección V define sus alcances y límites, y la sección VI operacionaliza las variables a partir de la hipótesis de "
          "trabajo; la sección VII presenta el marco teórico de referencia, con los antecedentes y el marco conceptual, y la "
          "sección VIII, la hipótesis. La sección XIII reúne las referencias. Las secciones IX a XII y XIV están marcadas "
          "«En proceso»: la metodología, el esquema temático, el "
          "cronograma, el presupuesto y los anexos se desarrollarán en los avances siguientes."),
]

SECCIONES = [
    ("Introducción", 1, INTRODUCCION),
    ("I. Planteamiento del problema", 1, planteamiento),
    ("II. Formulación del problema: interrogantes a responder", 1, preguntas),
    ("III. Objetivos de la investigación", 1, bloques_de("Objetivos")),
    ("IV. Contexto e importancia de la investigación", 1, bloques_de("Justificación")),
    ("V. Alcances y límites", 1, ALCANCES),
    ("VI. Operacionalización de las variables", 1, OPERACIONALIZACION),
    ("VII. Marco teórico de referencia", 1, tema1.MARCO_TEORICO),
    ("VIII. Hipótesis", 1, tema1.HIPOTESIS_SECCION),
    *((capitulo, 1, [("en_proceso", contenido)]) for capitulo, contenido in tema1.EN_PROCESO.items() if "Anexos" not in capitulo),
]
REFERENCIAS = "XIII. Referencias"     # «Bibliografía preliminar» en el modelo; APA 7 la titula «Referencias»
ANEXOS = "XIV. Anexos"


def centrado(d, texto, tam=12, negrita=False, antes=0, despues=0, fuente="Arial"):
    p = d.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(antes), Pt(despues)
    r = p.add_run(texto)
    r.font.name, r.font.size, r.bold = fuente, Pt(tam), negrita
    r._element.rPr.rFonts.set(qn("w:eastAsia"), fuente)


def nueva_seccion(d, formato: str, inicio: int):
    """Salto de sección con su propia numeración: «lowerRoman» en las páginas preliminares, «decimal» desde la introducción."""
    d.add_section(WD_SECTION.NEW_PAGE)
    sectpr = d.sections[-1]._sectPr
    for viejo in sectpr.findall(qn("w:pgNumType")):
        sectpr.remove(viejo)
    num = OxmlElement("w:pgNumType")
    num.set(qn("w:fmt"), formato)
    num.set(qn("w:start"), str(inicio))
    sectpr.append(num)


def numero_visible(pagina: int, introduccion: int) -> str:
    """Número impreso de una página física: romano antes de la introducción, arábigo desde ella."""
    if pagina >= introduccion:
        return str(pagina - introduccion + 1)
    valores = ((10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i"))
    out = ""
    for valor, letra in valores:
        while pagina >= valor:
            out, pagina = out + letra, pagina - valor
    return out


def salto(d):
    d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def portada(d):
    """Portada de tesis UASD (como las de la Escuela de Informática): Times New Roman en negrita y el nombre en letra gótica."""
    def linea(texto, tam=12, antes=0):
        centrado(d, texto, tam, True, antes=antes, fuente="Times New Roman")

    if NOMBRE_GOTICO.exists():
        p = d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p.add_run().add_picture(str(NOMBRE_GOTICO), width=Cm(10.5))
    else:
        linea("Universidad Autónoma de Santo Domingo", 16)
    linea("Primada de América")
    linea("Fundada el 28 de octubre de 1538")
    linea("Facultad de Ciencias", antes=34)
    linea("Escuela de Informática")
    linea("Vicerrectoría de Investigación y Posgrado", antes=34)
    for i, parte in enumerate(tema1.TITULO.split(": ", 1)):
        linea(parte[0].upper() + parte[1:] + (":" if i == 0 else ""), antes=34 if i == 0 else 0)
    linea("Anteproyecto de tesis para optar por el título de:", antes=34)
    linea("Magíster en Ciencia de Datos")
    linea("Sustentante:", antes=34)
    linea(AUTORA)
    linea("Asesor:", antes=28)
    linea(ASESOR)

    # Escudo al centro y nota de responsabilidad a la derecha, en una tabla sin bordes.
    t = d.add_table(rows=1, cols=3)
    t.alignment, t.autofit = WD_TABLE_ALIGNMENT.CENTER, False
    for celda, ancho in zip(t.rows[0].cells, (5.0, 6.5, 5.0)):
        celda.width = Cm(ancho)
        celda.paragraphs[0].paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    escudo = t.rows[0].cells[1].paragraphs[0]
    escudo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    escudo.paragraph_format.space_before = Pt(14)
    if LOGO.exists():
        escudo.add_run().add_picture(str(LOGO), width=Cm(3.2))
    nota = t.rows[0].cells[2]
    nota.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.BOTTOM
    r = nota.paragraphs[0].add_run(NOTA_RESPONSABILIDAD)
    r.font.name, r.font.size = "Arial", Pt(8)
    marco = OxmlElement("w:pBdr")                     # recuadro solo alrededor del texto
    for lado in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{lado}")
        for k, v in (("w:val", "single"), ("w:sz", "6"), ("w:space", "4"), ("w:color", "000000")):
            el.set(qn(k), v)
        marco.append(el)
    nota.paragraphs[0]._p.get_or_add_pPr().append(marco)
    nota.paragraphs[0].paragraph_format.left_indent = nota.paragraphs[0].paragraph_format.right_indent = Cm(0.25)

    linea("Santo Domingo, D. N., República Dominicana", antes=30)
    linea(MES_ANIO)
    nueva_seccion(d, "lowerRoman", 2)     # la portada cuenta como «i», pero no lleva número


def bordes(propiedades, etiqueta, lados):
    """Línea sencilla en los lados indicados (tablas APA: solo líneas horizontales)."""
    caja = OxmlElement(etiqueta)
    for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{lado}")
        el.set(qn("w:val"), "single" if lado in lados else "nil")
        el.set(qn("w:sz"), "6")
        el.set(qn("w:color"), "000000")
        caja.append(el)
    propiedades.append(caja)


def titulo(d, texto, nivel):
    p = d.add_heading(texto, level=nivel)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if nivel == 1 else WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.keep_with_next = True


def indice(d, paginas: dict):
    titulo(d, "Índice", 1)
    for texto, nivel in entradas():
        p = d.add_paragraph()
        p.paragraph_format.left_indent = Cm(0 if nivel == 1 else 1.0)
        p.paragraph_format.line_spacing = 1.15         # el índice cabe en una página
        p.paragraph_format.tab_stops.add_tab_stop(Cm(16.5), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        n = paginas.get(texto)
        visible = numero_visible(n, paginas["Introducción"]) if n else ""
        p.add_run(f"{texto}\t{visible}").bold = nivel == 1
    salto(d)


def entradas():
    yield "Resumen", 1
    yield "Abstract", 1
    yield "Tema", 1
    for texto, nivel, bloques in SECCIONES:
        yield texto, nivel
        yield from ((v, 2) for tipo, v in bloques if tipo == "h2")
    yield REFERENCIAS, 1
    yield ANEXOS, 1


def leyenda(d, numero: int, texto: str):
    """Número de tabla en negrita y título en cursiva, encima de la tabla (APA 7, 7.10)."""
    for contenido, negrita, cursiva in ((f"Tabla {numero}", True, False), (texto, False, True)):
        p = d.add_paragraph()
        p.paragraph_format.keep_with_next = True
        r = p.add_run(contenido)
        r.bold, r.italic = negrita, cursiva


def tabla(d, filas, anchos):
    t = d.add_table(rows=0, cols=len(anchos))
    t.alignment, t.autofit = WD_TABLE_ALIGNMENT.CENTER, False
    bordes(t._tbl.tblPr, "w:tblBorders", ("top", "bottom"))
    for r, fila in enumerate(filas):
        fila_xml = t.add_row()
        fila_xml._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))   # ninguna fila se parte entre dos páginas
        celdas = fila_xml.cells
        for i, v in enumerate(fila):
            celdas[i].text, celdas[i].width = v, Cm(anchos[i])
            for p in celdas[i].paragraphs:
                p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
                p.paragraph_format.keep_with_next = r == 0
                for run in p.runs:
                    run.font.size, run.bold = Pt(10), r == 0
        if r == 0:                                      # línea bajo los encabezados
            for celda in celdas:
                bordes(celda._tc.get_or_add_tcPr(), "w:tcBorders", ("bottom",))
    d.add_paragraph()


def cursiva(p, texto: str):
    """«*texto*» marca la parte en cursiva (títulos de obras y de revistas, APA 7)."""
    for i, trozo in enumerate(texto.split("*")):
        if trozo:
            p.add_run(trozo).italic = i % 2 == 1


def bloques(d, lista, tablas: list):
    for tipo, valor in lista:
        if tipo == "leyenda":
            tablas.append(valor)
            leyenda(d, len(tablas), valor)
        elif tipo == "h2":
            titulo(d, valor, 2)
        elif tipo == "h3":                              # APA 7, nivel 3: negrita cursiva, alineado a la izquierda
            p = d.add_paragraph()
            p.paragraph_format.keep_with_next = True
            r = p.add_run(valor)
            r.bold = r.italic = True
        elif tipo == "en_proceso":
            p = d.add_paragraph()
            p.paragraph_format.first_line_indent = Cm(1.27)
            p.add_run("En proceso. ").bold = True
            p.add_run(f"Esta sección se desarrollará en el próximo avance e incluirá {valor}.")
        elif tipo == "p":
            p = d.add_paragraph()
            p.paragraph_format.first_line_indent = Cm(1.27)
            cursiva(p, valor)
        elif tipo == "li":
            d.add_paragraph(valor, style="List Bullet")
        elif tipo == "tabla":
            tabla(d, valor, (5.5, 11))
        elif tipo == "tabla3":
            tabla(d, valor, (3.6, 6.8, 6.1))
        elif tipo == "tabla4":
            tabla(d, valor, (3.6, 4.6, 5.0, 3.3))


def pagina_del_tema(d):
    """Como en el modelo de tesis UASD: «Tema» y el título, centrados a media página."""
    for _ in range(9):                                # LibreOffice ignora el espacio anterior al inicio de página
        d.add_paragraph()
    titulo(d, "Tema", 1)
    d.add_paragraph(tema1.TITULO).alignment = WD_ALIGN_PARAGRAPH.CENTER


def resumen(d, encabezado, texto, etiqueta, palabras):
    """Resumen APA 7: un párrafo sin sangría y, debajo, las palabras clave con sangría y la etiqueta en cursiva."""
    titulo(d, encabezado, 1)
    d.add_paragraph(texto)
    p = d.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(1.27)
    p.add_run(etiqueta).italic = True
    p.add_run(palabras)


def construir(paginas: dict):
    d = documento_base()
    cp = d.core_properties
    cp.author, cp.last_modified_by, cp.title = AUTORA, "", tema1.TITULO
    portada(d)                    # orden del modelo de Amado: portada, resumen, tema y los capítulos
    indice(d, paginas)
    resumen(d, "Resumen", RESUMEN, "Palabras clave: ", PALABRAS_CLAVE)
    salto(d)
    resumen(d, "Abstract", ABSTRACT, "Keywords: ", KEYWORDS)
    salto(d)
    pagina_del_tema(d)
    tablas = []
    for texto, nivel, lista in SECCIONES:
        if texto == "Introducción":
            nueva_seccion(d, "decimal", 1)
        else:
            salto(d)
        titulo(d, texto, nivel)
        bloques(d, lista, tablas)
    salto(d)
    titulo(d, REFERENCIAS, 1)
    for ref in tema1.REFERENCIAS:
        p = d.add_paragraph()
        p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(1.27), Cm(-1.27)
        cursiva(p, ref)
    salto(d)
    titulo(d, ANEXOS, 1)
    bloques(d, [("en_proceso", tema1.EN_PROCESO[ANEXOS])], tablas)
    for i, seccion in enumerate(d.sections):      # solo la primera página de la portada va sin número
        seccion.different_first_page_header_footer = i == 0
    d.save(str(SALIDA))
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(AQUI), str(SALIDA)],
                   check=True, capture_output=True)
    return SALIDA.with_suffix(".pdf")


def buscar_paginas(pdf: Path) -> dict:
    """Página de cada título, buscando en orden a partir de la página del resumen (el índice no cuenta)."""
    import pymupdf

    with pymupdf.open(pdf) as doc:
        textos = [" ".join(pg.get_text().split()) for pg in doc]
    paginas, desde = {}, 2                     # la portada y el índice no cuentan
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
