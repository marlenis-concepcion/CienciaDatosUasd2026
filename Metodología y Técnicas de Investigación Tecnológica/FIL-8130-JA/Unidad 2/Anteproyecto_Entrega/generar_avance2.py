"""Entregable de la tarea «Anteproyecto: Subir aquí avance 2» (UASDVirtual, FIL-8130-JA).

Uso, desde esta carpeta y después de generar_entrega.py:  python generar_avance2.py
Requiere python-docx, pymupdf, LibreOffice (soffice) y el agente HIPATIA de la Unidad 1.

Produce un solo PDF: una nota de entrega (consigna, contenido, resultado de HIPATIA y enlaces al agente y al
anteproyecto) seguida del anteproyecto completo, con marcadores por capítulo. Los números de HIPATIA no se
escriben a mano: se obtienen ejecutando el agente sobre el anteproyecto.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

AQUI = Path(__file__).resolve().parent
AGENTE_DIR = AQUI.parents[1] / "Unidad 1" / "Agente_Evaluador_Anteproyectos"
sys.path[:0] = [str(AQUI), str(AGENTE_DIR)]
import generar_entrega as ge  # noqa: E402
from evaluator import agent  # noqa: E402
from evaluator.models import load_rubric  # noqa: E402

ANTEPROYECTO_PDF = ge.SALIDA.with_suffix(".pdf")
SALIDA = AQUI / "Avance2_Anteproyecto_Marlenis_Concepcion.pdf"
FECHA = "29 de noviembre de 2026"
CONSIGNA = ("Siguiendo el modelo de anteproyecto suministrado desarrollarlo hasta la parte de Hipótesis o Aporte de la "
            "investigación.")

BASE = "https://github.com/marlenis-concepcion/CienciaDatosUasd2026"
CURSO = "Metodolog%C3%ADa%20y%20T%C3%A9cnicas%20de%20Investigaci%C3%B3n%20Tecnol%C3%B3gica/FIL-8130-JA"
AGENTE = f"{CURSO}/Unidad%201/Agente_Evaluador_Anteproyectos"
ENTREGA = f"{CURSO}/Unidad%202/Anteproyecto_Entrega"
ENLACES = [
    ("Agente evaluador HIPATIA: documentación y guía de uso", f"{BASE}/blob/main/{AGENTE}/README.es.md"),
    ("HIPATIA sin instalación (instrucciones para cualquier asistente de IA)", f"{BASE}/blob/main/{AGENTE}/AGENT_PROMPT.es.md"),
    ("Código del agente HIPATIA", f"{BASE}/tree/main/{AGENTE}"),
    ("Este anteproyecto en GitHub (PDF y Word)", f"{BASE}/tree/main/{ENTREGA}"),
]


def enlace(parrafo, texto, url):
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), parrafo.part.relate_to(url, RT.HYPERLINK, is_external=True))
    r = OxmlElement("w:r")
    pr = OxmlElement("w:rPr")
    for tag, val in (("w:color", "1F3A93"), ("w:u", "single")):
        e = OxmlElement(tag)
        e.set(qn("w:val"), val)
        pr.append(e)
    r.append(pr)
    t = OxmlElement("w:t")
    t.text = texto
    r.append(t)
    h.append(r)
    parrafo._p.append(h)


def evaluar() -> dict:
    """Evalúa el anteproyecto con HIPATIA (sin IA: estructura, APA 7 y formato)."""
    r = agent.evaluate(ge.SALIDA, load_rubric(), use_ai=False, lang="es")
    refs, cits = r.apa_result.references, r.apa_result.citations
    secciones = list(r.sections.values())
    return {
        "apa": r.apa_score,
        "conteo": r.counts(),
        "secciones": (sum(s.found for s in secciones), len(secciones)),
        "citas": (sum(c.reference is not None for c in cits), len(cits)),
        "referencias": (sum(x.cited for x in refs), len(refs)),
    }


def nota(paginas: dict, h: dict, salida: Path):
    d = docx.Document()
    s = d.sections[0]
    s.page_width, s.page_height = Cm(21.59), Cm(27.94)
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2.54)
    normal = d.styles["Normal"]
    normal.font.name, normal.font.size = "Times New Roman", Pt(12)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    normal.paragraph_format.space_after, normal.paragraph_format.line_spacing = Pt(6), 1.15
    cp = d.core_properties
    cp.author, cp.last_modified_by, cp.title = ge.AUTORA, "", "Anteproyecto de tesis: avance 2"

    def p(texto="", negrita=False, centro=False, tam=12, antes=0):
        par = d.add_paragraph()
        par.paragraph_format.space_before = Pt(antes)
        if centro:
            par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        if texto:
            run = par.add_run(texto)
            run.bold, run.font.size = negrita, Pt(tam)
        return par

    def subtitulo(texto):
        par = p(texto, negrita=True, antes=10)
        par.paragraph_format.keep_with_next = True

    def tabla(filas, anchos):
        t = d.add_table(rows=0, cols=len(anchos))
        t.style, t.alignment, t.autofit = "Table Grid", WD_TABLE_ALIGNMENT.CENTER, False
        for i, fila in enumerate(filas):
            celdas = t.add_row().cells
            for j, v in enumerate(fila):
                celdas[j].text, celdas[j].width = v, Cm(anchos[j])
                for run in celdas[j].paragraphs[0].runs:
                    run.font.size, run.bold = Pt(10.5), i == 0 or (j == 0 and len(anchos) == 2)
                celdas[j].paragraphs[0].paragraph_format.space_after = Pt(1)
        for j, ancho in enumerate(anchos):                # LibreOffice usa el ancho de la columna, no el de la celda
            t.columns[j].width = Cm(ancho)
        fijo = OxmlElement("w:tblLayout")
        fijo.set(qn("w:type"), "fixed")
        t._tbl.tblPr.append(fijo)

    if ge.LOGO.exists():
        p(centro=True).add_run().add_picture(str(ge.LOGO), width=Cm(2.0))
    p("Universidad Autónoma de Santo Domingo (UASD)", negrita=True, centro=True)
    p("Maestría en Ciencia de Datos e Inteligencia Artificial", centro=True)
    p("Anteproyecto de tesis · Avance 2", negrita=True, centro=True, tam=16, antes=6)

    tabla([["Asignatura", ge.ASIGNATURA],
           ["Docente", ge.ASESOR],
           ["Estudiante", ge.AUTORA],
           ["Tarea", "Anteproyecto: Subir aquí avance 2"],
           ["Tema", ge.tema1.TITULO],
           ["Fecha", FECHA]], (3.5, 13.0))

    subtitulo("Consigna")
    p(f"«{CONSIGNA}»").runs[0].italic = True

    subtitulo("Qué contiene este archivo")
    p("A partir de la página siguiente está el anteproyecto completo, con el orden del modelo para la formulación de "
      "anteproyectos de tesis para maestrías en tecnología. Está desarrollado hasta el capítulo VIII. Hipótesis; los "
      "capítulos IX a XII y XIV aparecen marcados «En proceso» para los próximos avances.")
    capitulos = [(t, n) for t, n in ge.entradas() if n == 1]
    filas = [["Sección", "Página", "Estado"]]
    for texto, _ in capitulos:
        estado = "En proceso" if texto in ge.tema1.EN_PROCESO else "Desarrollada"
        filas.append([texto, ge.numero_visible(paginas[texto], paginas["Introducción"]), estado])
    tabla(filas, (10.5, 2.0, 4.0))

    subtitulo("Revisión con el agente evaluador HIPATIA")
    p("Antes de entregarlo, el anteproyecto se revisó con HIPATIA, el agente evaluador de anteproyectos desarrollado en la "
      "Unidad 1. HIPATIA comprueba la estructura según el modelo del Mtro. Amado, las normas APA 7 de las citas y las "
      "referencias, y el formato del documento. Resultado de la revisión automática:")
    errores, advertencias, sugerencias = (h["conteo"][k] for k in ("error", "warning", "suggestion"))
    tabla([["Aspecto revisado", "Resultado"],
           ["Puntuación APA 7", f"{h['apa']:.0f}/100"],
           ["Secciones del modelo detectadas", f"{h['secciones'][0]} de {h['secciones'][1]}"],
           ["Citas en el texto con su referencia", f"{h['citas'][0]} de {h['citas'][1]}"],
           ["Referencias citadas en el texto", f"{h['referencias'][0]} de {h['referencias'][1]}"],
           ["Errores, advertencias y sugerencias", f"{errores}, {advertencias} y {sugerencias}"]], (10.5, 6.0))
    p("La revisión automática orienta la mejora del documento; no sustituye la evaluación del docente.", tam=10).runs[0].italic = True

    subtitulo("Enlaces")
    for texto, url in ENLACES:
        par = d.add_paragraph(style="List Bullet")
        enlace(par, texto, url)
    d.save(str(salida))


def construir():
    import pymupdf

    paginas = ge.buscar_paginas(ANTEPROYECTO_PDF)
    h = evaluar()
    with tempfile.TemporaryDirectory() as tmp:
        docx_nota = Path(tmp) / "nota_de_entrega.docx"
        nota(paginas, h, docx_nota)
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, str(docx_nota)],
                       check=True, capture_output=True)
        final = pymupdf.open(docx_nota.with_suffix(".pdf"))
    n_nota = final.page_count
    with pymupdf.open(ANTEPROYECTO_PDF) as ante:
        final.insert_pdf(ante)
    marcadores = [[1, "Nota de entrega y revisión con HIPATIA", 1], [1, "Anteproyecto de tesis", n_nota + 1]]
    marcadores += [[2, texto, n_nota + paginas[texto]] for texto, nivel in ge.entradas() if nivel == 1]
    final.set_toc(marcadores)
    final.set_metadata({"title": f"Anteproyecto de tesis (avance 2): {ge.tema1.TITULO}", "author": ge.AUTORA})
    final.save(str(SALIDA))
    print(f"Creado: {SALIDA.name} ({final.page_count} páginas: {n_nota} de nota y {final.page_count - n_nota} del anteproyecto)")
    print("HIPATIA:", h)


if __name__ == "__main__":
    construir()
