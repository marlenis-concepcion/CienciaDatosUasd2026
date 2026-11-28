"""Genera los tres anteproyectos (uno por tema), cada uno con portada UASD, y los une en un solo PDF.

Uso, desde esta carpeta:  python generar_anteproyectos.py
Requiere python-docx, pymupdf y LibreOffice (soffice) para convertir a PDF.
El contenido de cada tema está en contenido/tema1.py, tema2.py y tema3.py.
En las referencias, «*texto*» marca la parte que va en cursiva.
"""
import importlib
import subprocess
import sys
from pathlib import Path

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI / "contenido"))
LOGO = AQUI.parents[3] / "Visualización de Datos I" / "INF-8240-C2" / "Unidad I" / "Practica 1" / "recursos" / "uasd_logo.png"
AUTORA = "Marlenis Judith Concepción Cuevas"
ASIGNATURA = "FIL-8130-JA · Metodología y Técnicas de Investigación Tecnológica"
FECHA = "28 de noviembre de 2026"
DOCENTE = ""   # escriba aquí el nombre del docente para que aparezca en las portadas
PDF_FINAL = AQUI / "Anteproyectos_Tres_Temas_Marlenis_Concepcion.pdf"


def numero_de_pagina(seccion):
    p = seccion.header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = p.add_run()
    for tipo, texto in (("begin", None), (None, "PAGE"), ("end", None)):
        if tipo:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), tipo)
        else:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = texto
        run._r.append(el)


def documento_base():
    d = docx.Document()
    s = d.sections[0]
    s.page_width, s.page_height = Cm(21.59), Cm(27.94)
    s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Cm(2.54)
    numero_de_pagina(s)
    normal = d.styles["Normal"]
    normal.font.name, normal.font.size = "Times New Roman", Pt(12)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    pf = normal.paragraph_format
    pf.line_spacing_rule, pf.space_after, pf.space_before = WD_LINE_SPACING.DOUBLE, Pt(0), Pt(0)
    for nombre in ("Heading 1", "Heading 2"):
        st = d.styles[nombre]
        st.font.name, st.font.size, st.font.bold, st.font.color.rgb = "Times New Roman", Pt(12), True, RGBColor(0, 0, 0)
        fuentes = st.element.rPr.rFonts
        for atributo in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            fuentes.attrib.pop(qn(atributo), None)      # sin esto Word usa la fuente del tema (Calibri)
        for atributo in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            fuentes.set(qn(atributo), "Times New Roman")
        st.paragraph_format.space_before, st.paragraph_format.space_after = Pt(0), Pt(0)
    return d


def portada(d, numero, titulo):
    """Portada UASD, con el mismo formato que las entregas de Ciencia de Datos II."""
    def linea(texto, tam, negrita=False, antes=0, despues=0):
        p = d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(antes), Pt(despues)
        r = p.add_run(texto)
        r.font.name, r.font.size, r.bold = "Arial", Pt(tam), negrita
        r._element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")

    if LOGO.exists():
        p = d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p.add_run().add_picture(str(LOGO), width=Cm(3.17))
    linea("UNIVERSIDAD AUTÓNOMA DE SANTO DOMINGO", 15, True, antes=6)
    linea("UASD", 14, True)
    linea("Primada de América", 11, despues=6)
    linea("Maestría en Ciencia de Datos", 11, despues=30)
    linea("ANTEPROYECTO DE TESIS", 20, True, despues=12)
    linea(titulo, 16, True, despues=6)
    linea(f"Propuesta {numero} de 3", 11, despues=36)
    linea("Asignatura", 11, True)
    linea(ASIGNATURA, 12, despues=18)
    linea("Presentado por", 11, True)
    linea(AUTORA, 12, despues=18)
    if DOCENTE:
        linea("Docente", 11, True)
        linea(DOCENTE, 12, despues=18)
    linea("Santo Domingo, República Dominicana", 11, antes=36)
    linea(FECHA, 11)
    d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def cuerpo(d, titulo, bloques, referencias):
    def centrado(texto):
        p = d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run(texto).bold = True

    def encabezado(texto, nivel):
        p = d.add_heading(texto, level=nivel)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if nivel == 1 else WD_ALIGN_PARAGRAPH.LEFT

    def tabla(filas, anchos=(5.5, 11)):
        t = d.add_table(rows=0, cols=len(anchos))
        t.style, t.alignment, t.autofit = "Table Grid", WD_TABLE_ALIGNMENT.CENTER, False
        for r, fila in enumerate(filas):
            celdas = t.add_row().cells
            for i, v in enumerate(fila):
                celdas[i].text = v
                celdas[i].width = Cm(anchos[i])
                for p in celdas[i].paragraphs:
                    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
                    for run in p.runs:
                        run.font.size, run.bold = Pt(10.5), r == 0
        for i, ancho in enumerate(anchos):
            t.columns[i].width = Cm(ancho)

    centrado(titulo)
    for tipo, valor in bloques:
        if tipo in ("h1", "h2"):
            encabezado(valor, int(tipo[1]))
        elif tipo == "p":
            d.add_paragraph(valor).paragraph_format.first_line_indent = Cm(1.27)
        elif tipo == "li":
            d.add_paragraph(valor, style="List Bullet")
        elif tipo == "tabla":
            tabla(valor)

    d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    encabezado("Referencias", 1)
    for ref in referencias:
        p = d.add_paragraph()
        p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(1.27), Cm(-1.27)
        for i, trozo in enumerate(ref.split("*")):
            if trozo:
                p.add_run(trozo).italic = i % 2 == 1


def construir():
    import pymupdf

    pdfs = []
    for n in (1, 2, 3):
        tema = importlib.import_module(f"tema{n}")
        d = documento_base()
        cp = d.core_properties
        cp.author, cp.last_modified_by, cp.title = AUTORA, "", tema.TITULO
        portada(d, n, tema.TITULO)
        cuerpo(d, tema.TITULO, tema.CUERPO, tema.REFERENCIAS)
        salida = AQUI / f"Anteproyecto_{n}.docx"
        d.save(str(salida))
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(AQUI), str(salida)],
                       check=True, capture_output=True)
        pdfs.append((salida.with_suffix(".pdf"), tema.TITULO))
        print("Creado:", salida.name)

    final = pymupdf.open()
    marcadores = []
    for n, (pdf, titulo) in enumerate(pdfs, 1):
        marcadores.append([1, f"Anteproyecto {n}: {titulo}", final.page_count + 1])
        with pymupdf.open(pdf) as parte:
            final.insert_pdf(parte)
        pdf.unlink()                                   # solo se conserva el PDF unido
    final.set_toc(marcadores)
    final.set_metadata({"title": "Anteproyectos de tesis: tres temas", "author": AUTORA})
    final.save(str(PDF_FINAL))
    print(f"PDF unido: {PDF_FINAL.name} ({final.page_count} páginas)")


if __name__ == "__main__":
    construir()
