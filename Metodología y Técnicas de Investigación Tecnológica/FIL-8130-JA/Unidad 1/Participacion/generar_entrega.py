"""Genera la entrega de Participación (Agente IA Evaluador) en Word.

Uso, desde esta carpeta:  python generar_entrega.py
Solo necesita python-docx. Las rutas son relativas al repositorio.
"""
from pathlib import Path

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

AQUI = Path(__file__).resolve().parent
REPO = AQUI.parents[3]
LOGO = REPO / "Visualización de Datos I" / "INF-8240-C2" / "Unidad I" / "Practica 1" / "recursos" / "uasd_logo.png"
CAPTURA = AQUI / "recursos" / "informe_ejemplo.png"
SALIDA = AQUI / "Entrega_Participacion_Agente_IA_Evaluador.docx"

BASE = "https://github.com/marlenis-concepcion/CienciaDatosUasd2026"
AGENTE = (BASE + "/{tipo}/main/Metodolog%C3%ADa%20y%20T%C3%A9cnicas%20de%20Investigaci%C3%B3n%20Tecnol%C3%B3gica"
          "/FIL-8130-JA/Unidad%201/Agente_Evaluador_Anteproyectos")
ENLACES = [
    ("Repositorio completo", BASE),
    ("Agente evaluador (carpeta del proyecto)", AGENTE.format(tipo="tree")),
    ("Documentación en español (README)", AGENTE.format(tipo="blob") + "/README.es.md"),
    ("Documentación en inglés (README)", AGENTE.format(tipo="blob") + "/README.md"),
    ("Agente sin instalación, en español (instrucciones para cualquier asistente de IA)", AGENTE.format(tipo="blob") + "/AGENT_PROMPT.es.md"),
    ("Agente sin instalación, en inglés", AGENTE.format(tipo="blob") + "/AGENT_PROMPT.md"),
]
AZUL = RGBColor(0x12, 0x45, 0x5E)


def enlace(parrafo, texto, url):
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), parrafo.part.relate_to(url, RT.HYPERLINK, is_external=True))
    r = OxmlElement("w:r")
    pr = OxmlElement("w:rPr")
    for tag, val in (("w:color", "126782"), ("w:u", "single")):
        e = OxmlElement(tag)
        e.set(qn("w:val"), val)
        pr.append(e)
    r.append(pr)
    t = OxmlElement("w:t")
    t.text = texto
    r.append(t)
    h.append(r)
    parrafo._p.append(h)


def construir():
    d = docx.Document()
    s = d.sections[0]
    s.page_width, s.page_height = Cm(21.59), Cm(27.94)
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2.54)
    normal = d.styles["Normal"]
    normal.font.name, normal.font.size = "Calibri", Pt(11)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.15
    cp = d.core_properties
    cp.author, cp.last_modified_by = "Marlenis Judith Concepción Cuevas", ""
    cp.title = "Participación: Agente IA evaluador de anteproyectos"

    def titulo(texto, nivel=1):
        p = d.add_heading(texto, level=nivel)
        for r in p.runs:
            r.font.color.rgb, r.font.name = AZUL, "Cambria"
        return p

    def parrafo(*partes, estilo=None):
        p = d.add_paragraph(style=estilo)
        for x in partes:
            if isinstance(x, tuple):
                p.add_run(x[0]).bold = True
            else:
                p.add_run(x)
        return p

    def tabla(encabezados, filas, anchos):
        t = d.add_table(rows=1, cols=len(encabezados))
        t.style, t.alignment, t.autofit = "Light Grid Accent 1", WD_TABLE_ALIGNMENT.CENTER, False
        for i, e in enumerate(encabezados):
            t.rows[0].cells[i].text = e
        for fila in filas:
            celdas = t.add_row().cells
            for i, v in enumerate(fila):
                celdas[i].text = str(v)
        for i, ancho in enumerate(anchos):
            t.columns[i].width = Cm(ancho)
        for fila in t.rows:
            for i, c in enumerate(fila.cells):
                c.width = Cm(anchos[i])
                for p in c.paragraphs:
                    p.paragraph_format.space_after = Pt(0)
                    for r in p.runs:
                        r.font.size = Pt(10)

    # --- Portada ---
    if LOGO.exists():
        p = d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(LOGO), width=Cm(3))
    for texto, tam, negrita in (("Universidad Autónoma de Santo Domingo (UASD)", 14, True),
                                ("Maestría en Ciencia de Datos", 12, False),
                                ("Metodología y Técnicas de Investigación Tecnológica · FIL-8130-JA", 12, False),
                                ("Unidad 1 · Conceptos fundamentales sobre metodología de la investigación científica", 11, False),
                                ("", 11, False),
                                ("Participación: Agente IA evaluador de anteproyectos", 18, True),
                                ("", 11, False),
                                ("Marlenis Judith Concepción Cuevas", 12, True),
                                ("27 de noviembre de 2026", 11, False)):
        p = d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(texto)
        r.font.size, r.bold = Pt(tam), negrita
        if tam == 18:
            r.font.color.rgb, r.font.name = AZUL, "Cambria"
    d.add_page_break()

    # --- 1. Propósito ---
    titulo("1. Propósito")
    parrafo("Como parte de las responsabilidades acordadas en el grupo, diseñé, desarrollé y probé un ",
            ("agente de inteligencia artificial que evalúa anteproyectos de tesis",),
            ". El agente revisa la estructura del anteproyecto, aplica las normas APA 7.ª edición y, con IA, valora la calidad "
            "y la coherencia entre el problema, las preguntas, los objetivos y la metodología. Devuelve un informe con una nota "
            "estimada, la calificación de cada criterio y una lista de correcciones concretas, indicando el párrafo donde está "
            "cada problema.")
    parrafo("La nota es formativa: sirve para que cada integrante mejore su anteproyecto antes de entregarlo y no sustituye "
            "la evaluación del docente.")

    # --- 2. Enlaces ---
    titulo("2. Enlaces del proyecto en GitHub")
    p = d.add_paragraph()
    p.add_run("Repositorio: ").bold = True
    enlace(p, BASE, BASE)
    parrafo("Enlaces directos (haga clic en cada nombre):")
    for nombre, url in ENLACES[1:]:
        enlace(d.add_paragraph(style="List Bullet"), nombre, url)

    # --- 3. Qué hace ---
    titulo("3. Qué hace el agente")
    tabla(["Revisión", "Qué comprueba"], [
        ["Estructura", "Que estén las secciones del esquema (título, planteamiento, preguntas, objetivos, justificación, marco "
                       "teórico, metodología, cronograma y referencias); objetivos con verbo en infinitivo y medible; preguntas "
                       "formuladas; extensión del título."],
        ["Normas APA 7 (reglas automáticas)", "Referencias: orden autor-fecha, «et al.», iniciales, cursiva, DOI, «Recuperado de», "
                       "orden alfabético, duplicados, actualidad. Citas: cada cita con su referencia y cada referencia citada, "
                       "«et al.» desde 3 autores, citas textuales con página. Formato en Word: fuente, interlineado, márgenes, "
                       "sangrías y número de página."],
        ["Calidad y coherencia (IA)", "Califica cada criterio de la rúbrica de 1 a 4 citando evidencia del documento; valora la "
                       "coherencia problema–preguntas–objetivos–metodología; señala problemas de APA que una regla no detecta."],
    ], [4.5, 12])
    parrafo("")
    parrafo(("Idioma configurable: ",), "funciona en español o en inglés. El usuario elige el idioma del informe y el agente "
            "detecta el idioma del anteproyecto para aplicar sus reglas («y» y «Referencias» en español; «&» y «References» en inglés).")

    # --- 4. Cómo usarlo ---
    titulo("4. Cómo usarlo")
    for etiqueta, texto in (
            ("Sin instalar nada: ", "abrir el archivo AGENT_PROMPT.es.md, copiarlo en Claude, ChatGPT u otro asistente y adjuntar el anteproyecto."),
            ("Aplicación web (Windows, macOS o Linux): ", "descargar el proyecto y ejecutar «py start.py --lang es» (Windows) o "
                                                           "«python3 start.py --lang es» (macOS y Linux). Se abre en el navegador; se sube el .docx y se descarga el informe en Word, HTML o JSON."),
            ("Docker: ", "«./open_agent.sh» (macOS y Linux) o «.\\open_agent.ps1» (Windows)."),
            ("Evaluación con IA: ", "opcional; requiere una clave de la API de Anthropic. Sin clave, el agente evalúa con las reglas de estructura y APA.")):
        parrafo((etiqueta,), texto, estilo="List Bullet")

    # --- 5. Evidencia ---
    titulo("5. Pruebas y evidencia de funcionamiento")
    parrafo("El proyecto incluye 29 pruebas automáticas (reglas APA, estructura, idiomas, informes y evaluación con IA simulada) "
            "y cuatro anteproyectos de ejemplo, uno correcto y uno con errores sembrados en cada idioma. Resultados de la evaluación con reglas:")
    tabla(["Anteproyecto de ejemplo", "Puntaje APA 7", "Errores", "Advertencias"], [
        ["Español, correcto", "100/100", "0", "2 (cantidad y actualidad de fuentes)"],
        ["Español, con errores sembrados", "61/100", "8", "25"],
        ["Inglés, correcto", "100/100", "0", "2 (cantidad y actualidad de fuentes)"],
        ["Inglés, con errores sembrados", "61/100", "8", "25"],
    ], [6.5, 3, 2.2, 4.8])
    parrafo("")
    parrafo("En los ejemplos con errores, el agente detecta los 20 tipos de error sembrados, entre ellos: falta el cronograma, "
            "objetivo sin infinitivo, «et al.» con dos autores, cita sin referencia, cita textual sin página, DOI con formato "
            "antiguo, lista fuera de orden alfabético, «Bibliografía» en lugar de «Referencias», fuente no académica y formato "
            "incorrecto. La figura 1 muestra el inicio del informe generado.")
    if CAPTURA.exists():
        p = d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(CAPTURA), width=Cm(14))
        c = d.add_paragraph()
        c.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = c.add_run("Figura 1. Informe del agente para el anteproyecto de ejemplo con errores (evaluación con reglas, en español).")
        r.italic, r.font.size = True, Pt(9.5)

    # --- 6. Diseño ---
    titulo("6. Diseño y buenas prácticas")
    parrafo("El agente está escrito en Python. Usa la API de Anthropic (modelo Claude) con salida estructurada y validada, y "
            "aplica los principios SOLID, DRY y KISS:")
    for x in ("Cada módulo tiene una sola responsabilidad: leer, revisar estructura, aplicar APA, consultar la IA, orquestar y generar el informe.",
              "Las reglas APA, la rúbrica y los textos de cada idioma son datos configurables, no código.",
              "Las pruebas usan un cliente de IA simulado, sin costo.",
              "El texto del anteproyecto se trata siempre como material a evaluar, nunca como instrucciones para la IA."):
        d.add_paragraph(x, style="List Bullet")

    # --- 7. Aporte al grupo ---
    titulo("7. Aporte al grupo")
    parrafo("El agente responde a la responsabilidad asignada en el grupo: diseñarlo, desarrollarlo, probarlo y explicarlo en "
            "clase. Como cada integrante desarrolla su propio anteproyecto, todos pueden usarlo para revisar el suyo antes de "
            "entregarlo; el README del proyecto incluye a los integrantes del grupo y sus responsabilidades. Además, en la "
            "exposición grupal sobre los conceptos fundamentales de la ciencia, mi parte fue presentar ejemplos de validación "
            "por la práctica, las conclusiones generales y el cierre.")

    # --- Referencias ---
    titulo("Referencias")
    for partes in (
            [("American Psychological Association. (2020). ", False), ("Publication manual of the American Psychological Association", True),
             (" (7.ª ed.). https://doi.org/10.1037/0000165-000", False)],
            [("Hernández-Sampieri, R., y Mendoza Torres, C. P. (2018). ", False),
             ("Metodología de la investigación: Las rutas cuantitativa, cualitativa y mixta", True), (". McGraw-Hill Interamericana.", False)]):
        p = d.add_paragraph()
        p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(1.27), Cm(-1.27)
        for texto, cursiva in partes:
            p.add_run(texto).italic = cursiva

    d.save(str(SALIDA))
    print("Entrega creada:", SALIDA.name)


if __name__ == "__main__":
    construir()
