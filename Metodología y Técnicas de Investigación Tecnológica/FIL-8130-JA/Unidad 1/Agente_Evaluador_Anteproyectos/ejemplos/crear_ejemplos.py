"""Genera dos anteproyectos de ejemplo para probar el agente.

- anteproyecto_correcto.docx: estructura completa y APA 7 (formato, citas y referencias).
- anteproyecto_con_errores.docx: el mismo tema con errores típicos de estructura y APA.

El contenido es ilustrativo; las referencias son obras reales.
En REFERENCIAS, «*texto*» indica la parte que va en cursiva.
"""
from pathlib import Path

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

AQUI = Path(__file__).resolve().parent

TITULO = "Predicción de la deserción estudiantil en la UASD mediante aprendizaje automático"

REFERENCIAS = [
    "American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7.ª ed.). https://doi.org/10.1037/0000165-000",
    "Breiman, L. (2001). Random forests. *Machine Learning, 45*(1), 5–32. https://doi.org/10.1023/A:1010933404324",
    "Chawla, N. V., Bowyer, K. W., Hall, L. O., y Kegelmeyer, W. P. (2002). SMOTE: Synthetic minority over-sampling technique. *Journal of Artificial Intelligence Research, 16*, 321–357. https://doi.org/10.1613/jair.953",
    "Chen, T., y Guestrin, C. (2016). XGBoost: A scalable tree boosting system. En *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining* (pp. 785–794). ACM. https://doi.org/10.1145/2939672.2939785",
    "Hernández-Sampieri, R., y Mendoza Torres, C. P. (2018). *Metodología de la investigación: Las rutas cuantitativa, cualitativa y mixta*. McGraw-Hill Interamericana.",
    "Lundberg, S. M., y Lee, S.-I. (2017). A unified approach to interpreting model predictions. En *Advances in Neural Information Processing Systems 30* (pp. 4765–4774). Curran Associates.",
    "Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., y Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830.",
    "Romero, C., y Ventura, S. (2020). Educational data mining and learning analytics: An updated survey. *WIREs Data Mining and Knowledge Discovery, 10*(3), Artículo e1355. https://doi.org/10.1002/widm.1355",
    "Tinto, V. (1975). Dropout from higher education: A theoretical synthesis of recent research. *Review of Educational Research, 45*(1), 89–125. https://doi.org/10.3102/00346543045001089",
]

CUERPO = {
    "Planteamiento del problema": [
        "La deserción estudiantil afecta la eficiencia de las universidades y las trayectorias de los estudiantes. Tinto (1975) la explica como el resultado de una integración académica y social insuficiente, y la minería de datos educativos permite hoy identificar a los estudiantes en riesgo antes de que abandonen (Romero y Ventura, 2020).",
        "En la Universidad Autónoma de Santo Domingo no existe un sistema que estime el riesgo de abandono a partir de los datos académicos disponibles. Esta investigación se delimita a los estudiantes de grado de la Facultad de Ciencias que ingresaron entre 2019 y 2023.",
    ],
    "Preguntas de investigación": [
        "¿Qué variables académicas y sociodemográficas se asocian con la deserción en el primer año?",
        "¿Qué modelo de aprendizaje automático predice mejor el riesgo de deserción?",
        "¿Qué factores explican las predicciones del modelo seleccionado?",
    ],
    "Objetivos": [
        "Objetivo general",
        "Desarrollar un modelo de aprendizaje automático que estime el riesgo de deserción de los estudiantes de primer año de la Facultad de Ciencias de la UASD.",
        "Objetivos específicos",
        "Identificar las variables académicas y sociodemográficas asociadas con la deserción.",
        "Comparar el desempeño de los modelos de bosque aleatorio y XGBoost.",
        "Explicar las predicciones del mejor modelo mediante valores SHAP.",
    ],
    "Justificación": [
        "Un modelo de alerta temprana permitirá a la universidad orientar las tutorías hacia quienes más las necesitan. El estudio es viable porque usa registros académicos anonimizados ya existentes y herramientas de código abierto.",
    ],
    "Marco teórico": [
        "El modelo de integración de Tinto (1975) sigue siendo la base conceptual para estudiar el abandono. En el plano técnico, los bosques aleatorios (Breiman, 2001) y el refuerzo de gradiente (Chen y Guestrin, 2016) ofrecen buen desempeño con datos tabulares, y el desbalance de clases puede tratarse con sobremuestreo sintético (Chawla et al., 2002).",
        "Para interpretar los modelos se usarán los valores SHAP propuestos por Lundberg y Lee (2017), que asignan a cada variable su contribución a una predicción.",
    ],
    "Metodología": [
        "El estudio tiene un enfoque cuantitativo, de alcance predictivo y diseño no experimental longitudinal retrospectivo (Hernández-Sampieri y Mendoza Torres, 2018). La población está formada por los estudiantes que ingresaron entre 2019 y 2023; se usará el censo de registros disponibles.",
        "Los modelos se entrenarán con scikit-learn (Pedregosa et al., 2011) y se compararán con validación cruzada estratificada usando el área bajo la curva ROC, la sensibilidad y la precisión. El documento sigue las normas de la American Psychological Association (2020).",
    ],
    "Cronograma": [
        "Meses 1 y 2: revisión de literatura y obtención de datos. Meses 3 y 4: limpieza y análisis exploratorio. Meses 5 y 6: modelado y validación. Mes 7: redacción y defensa.",
    ],
}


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


def crear(ruta: Path, con_errores: bool):
    d = docx.Document()
    s = d.sections[0]
    margen = Cm(2.0) if con_errores else Cm(2.54)
    s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = margen
    normal = d.styles["Normal"]
    normal.font.name, normal.font.size = ("Verdana", Pt(10)) if con_errores else ("Times New Roman", Pt(12))
    pf = normal.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE if con_errores else WD_LINE_SPACING.DOUBLE
    pf.space_after = Pt(0)
    if not con_errores:
        numero_de_pagina(s)

    def parrafo(texto, sangria=True):
        p = d.add_paragraph(texto)
        if sangria and not con_errores:
            p.paragraph_format.first_line_indent = Cm(1.27)
        return p

    def titulo(texto):
        p = d.add_heading(texto, level=1)
        for r in p.runs:
            r.font.name = normal.font.name

    for linea in ("Universidad Autónoma de Santo Domingo", "Maestría en Ciencia de Datos"):
        d.add_paragraph(linea).alignment = WD_ALIGN_PARAGRAPH.CENTER
    t = d.add_paragraph(("Un estudio exploratorio y comparativo sobre la " + TITULO.lower() + " en el contexto dominicano actual") if con_errores else TITULO)
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    t.runs[0].bold = True
    d.add_paragraph("Anteproyecto de tesis · 2026").alignment = WD_ALIGN_PARAGRAPH.CENTER

    for seccion, parrafos in CUERPO.items():
        if con_errores and seccion == "Cronograma":
            continue                                   # error: falta el cronograma
        titulo(seccion)
        for texto in parrafos:
            if con_errores:
                texto = (texto.replace("Romero y Ventura, 2020", "Romero et al., 2020")          # et al. con dos autores
                              .replace("Chawla et al., 2002", "Chawla, Bowyer, Hall y Kegelmeyer, 2002")
                              .replace("Lundberg y Lee (2017)", "Lundberg y Lee (2018)")          # año que no coincide
                              .replace("Desarrollar un modelo", "Un modelo")                      # objetivo sin infinitivo
                              .replace("Identificar las variables", "Conocer las variables"))     # verbo vago
                if seccion == "Marco teórico" and texto.startswith("El modelo"):
                    texto += " Como afirma Tinto, «la deserción refleja la interacción entre el individuo y la institución» (Tinto, 1975)."
            parrafo(texto, sangria=not texto.startswith(("Objetivo", "¿")))

    titulo("Bibliografía" if con_errores else "Referencias")
    refs = list(REFERENCIAS)
    if con_errores:
        refs[2] = refs[2].replace("Chawla, N. V., Bowyer, K. W., Hall, L. O., y Kegelmeyer, W. P.", "Chawla, N. V. et al.")
        refs[1] = refs[1].replace("https://doi.org/10.1023/A:1010933404324", "doi:10.1023/A:1010933404324")
        refs[8] = refs[8].replace("Tinto, V.", "Tinto, Vincent")
        refs.insert(0, refs.pop(8))                                                           # rompe el orden alfabético
        refs.append("Wikipedia. (2024). Deserción escolar. Recuperado de https://es.wikipedia.org/wiki/Deserci%C3%B3n_escolar.")
    for r in refs:
        p = d.add_paragraph()
        # «*texto*» marca la cursiva que exige APA 7; el ejemplo con errores la omite.
        for i, trozo in enumerate(r.split("*")):
            if trozo:
                p.add_run(trozo).italic = (i % 2 == 1) and not con_errores
        if not con_errores:
            p.paragraph_format.left_indent = Cm(1.27)
            p.paragraph_format.first_line_indent = Cm(-1.27)
    d.save(str(ruta))


if __name__ == "__main__":
    crear(AQUI / "anteproyecto_correcto.docx", con_errores=False)
    crear(AQUI / "anteproyecto_con_errores.docx", con_errores=True)
    print("Ejemplos creados en", AQUI.name)
