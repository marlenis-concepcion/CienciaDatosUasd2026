"""Create example proposals, in English and Spanish, to try the agent.

- proposal_<lang>_correct.docx: complete structure and APA 7 (format, citations, references).
- proposal_<lang>_with_errors.docx: same topic with typical structure and APA errors.

The content is illustrative; the references are real works.
In REFERENCES, «*text*» marks the part that goes in italics.
"""
from pathlib import Path

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

HERE = Path(__file__).resolve().parent

REFERENCES = [
    "American Psychological Association. (2020). *Publication manual of the American Psychological Association* ({ed}). https://doi.org/10.1037/0000165-000",
    "Breiman, L. (2001). Random forests. *Machine Learning, 45*(1), 5–32. https://doi.org/10.1023/A:1010933404324",
    "Chawla, N. V., Bowyer, K. W., Hall, L. O., {y} Kegelmeyer, W. P. (2002). SMOTE: Synthetic minority over-sampling technique. *Journal of Artificial Intelligence Research, 16*, 321–357. https://doi.org/10.1613/jair.953",
    "Chen, T., {y} Guestrin, C. (2016). XGBoost: A scalable tree boosting system. {In} *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining* (pp. 785–794). ACM. https://doi.org/10.1145/2939672.2939785",
    "Hernández-Sampieri, R., {y} Mendoza Torres, C. P. (2018). *Metodología de la investigación: Las rutas cuantitativa, cualitativa y mixta*. McGraw-Hill Interamericana.",
    "Lundberg, S. M., {y} Lee, S.-I. (2017). A unified approach to interpreting model predictions. {In} *Advances in Neural Information Processing Systems 30* (pp. 4765–4774). Curran Associates.",
    "Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., {y} Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830.",
    "Romero, C., {y} Ventura, S. (2020). Educational data mining and learning analytics: An updated survey. *WIREs Data Mining and Knowledge Discovery, 10*(3), {Article} e1355. https://doi.org/10.1002/widm.1355",
    "Tinto, V. (1975). Dropout from higher education: A theoretical synthesis of recent research. *Review of Educational Research, 45*(1), 89–125. https://doi.org/10.3102/00346543045001089",
]

CONTENT = {
    "es": {
        "fill": {"ed": "7.ª ed.", "y": "y", "In": "En", "Article": "Artículo"},
        "cover": ("Universidad Autónoma de Santo Domingo", "Maestría en Ciencia de Datos"),
        "title": "Predicción de la deserción estudiantil en la UASD mediante aprendizaje automático",
        "long_title": "Un estudio exploratorio y comparativo sobre la predicción de la deserción estudiantil en la UASD mediante aprendizaje automático en el contexto dominicano actual",
        "subtitle": "Anteproyecto de tesis · 2026",
        "list_title": ("Referencias", "Bibliografía"),
        "framework": "Marco teórico de referencia",
        "drop": "Cronograma",
        "sections": {
            "Resumen": [
                "Este anteproyecto propone un modelo de aprendizaje automático para estimar el riesgo de deserción de los estudiantes de primer año de la Facultad de Ciencias de la UASD. Con registros académicos anonimizados de las cohortes 2019 a 2023 se compararán dos algoritmos, se explicarán sus predicciones y se entregará a la universidad una herramienta de alerta temprana para orientar las tutorías."],
            "Planteamiento del problema": [
                "La deserción estudiantil afecta la eficiencia de las universidades y las trayectorias de los estudiantes. Tinto (1975) la explica como el resultado de una integración académica y social insuficiente, y la minería de datos educativos permite hoy identificar a los estudiantes en riesgo antes de que abandonen (Romero y Ventura, 2020).",
                "En la Universidad Autónoma de Santo Domingo no existe un sistema que estime el riesgo de abandono a partir de los datos académicos disponibles. Esta investigación se delimita a los estudiantes de grado de la Facultad de Ciencias que ingresaron entre 2019 y 2023."],
            "Formulación del problema": [
                "¿Qué variables académicas y sociodemográficas se asocian con la deserción en el primer año?",
                "¿Qué modelo de aprendizaje automático predice mejor el riesgo de deserción?",
                "¿Qué factores explican las predicciones del modelo seleccionado?"],
            "Objetivos de la investigación": [
                "Objetivo general",
                "Desarrollar un modelo de aprendizaje automático que estime el riesgo de deserción de los estudiantes de primer año de la Facultad de Ciencias de la UASD.",
                "Objetivos específicos",
                "Identificar las variables académicas y sociodemográficas asociadas con la deserción.",
                "Comparar el desempeño de los modelos de bosque aleatorio y XGBoost.",
                "Explicar las predicciones del mejor modelo mediante valores SHAP."],
            "Contexto e importancia de la investigación": [
                "Un modelo de alerta temprana permitirá a la universidad orientar las tutorías hacia quienes más las necesitan. El estudio es viable porque usa registros académicos anonimizados ya existentes y herramientas de código abierto."],
            "Alcances y límites": [
                "El estudio abarca a los estudiantes de grado de primer año de la Facultad de Ciencias, cohortes 2019 a 2023, y usa solo los datos académicos y sociodemográficos que la universidad ya registra. No incluye entrevistas ni otras facultades. Su principal límite es la calidad de los registros históricos, que puede tener datos faltantes."],
            "Operacionalización de las variables": [
                "La variable dependiente es la deserción, medida como la ausencia de inscripción en los dos semestres siguientes al primer año (sí o no). Las variables independientes son el índice académico del primer semestre, las asignaturas reprobadas, la edad, la provincia de origen y la modalidad de ingreso, cada una con su indicador y su escala de medición en una tabla del documento."],
            "Marco teórico de referencia": [
                "El modelo de integración de Tinto (1975) sigue siendo la base conceptual para estudiar el abandono. En el plano técnico, los bosques aleatorios (Breiman, 2001) y el refuerzo de gradiente (Chen y Guestrin, 2016) ofrecen buen desempeño con datos tabulares, y el desbalance de clases puede tratarse con sobremuestreo sintético (Chawla et al., 2002).",
                "Para interpretar los modelos se usarán los valores SHAP propuestos por Lundberg y Lee (2017), que asignan a cada variable su contribución a una predicción."],
            "Metodología y técnicas de investigación": [
                "El estudio tiene un enfoque cuantitativo, de alcance predictivo y diseño no experimental longitudinal retrospectivo (Hernández-Sampieri y Mendoza Torres, 2018). La población está formada por los estudiantes que ingresaron entre 2019 y 2023; se usará el censo de registros disponibles.",
                "Los modelos se entrenarán con scikit-learn (Pedregosa et al., 2011) y se compararán con validación cruzada estratificada usando el área bajo la curva ROC, la sensibilidad y la precisión. El documento sigue las normas de la American Psychological Association (2020)."],
            "Esquema temático (índice tentativo)": [
                "Introducción; capítulo uno sobre la deserción estudiantil y sus factores; capítulo dos sobre los modelos de aprendizaje automático para predecirla; capítulo tres con la metodología; capítulo cuatro con los resultados y su discusión; conclusiones, recomendaciones, referencias y anexos."],
            "Cronograma": [
                "Meses 1 y 2: revisión de literatura y obtención de datos. Meses 3 y 4: limpieza y análisis exploratorio. Meses 5 y 6: modelado y validación. Mes 7: redacción y defensa."],
            "Presupuesto": [
                "Los recursos son una computadora personal, software libre (Python y scikit-learn) y acceso a internet. El costo estimado es de RD$ 30,000 para conectividad, impresión y encuadernación, cubierto por la sustentante."],
        },
        "errors": [("Romero y Ventura, 2020", "Romero et al., 2020"), ("Chawla et al., 2002", "Chawla, Bowyer, Hall y Kegelmeyer, 2002"),
                   ("Lundberg y Lee (2017)", "Lundberg y Lee (2018)"), ("Desarrollar un modelo", "Un modelo"),
                   ("Identificar las variables", "Conocer las variables")],
        "quote": " Como afirma Tinto, «la deserción refleja la interacción entre el individuo y la institución» (Tinto, 1975).",
        "weak": "Wikipedia. (2024). Deserción escolar. Recuperado de https://es.wikipedia.org/wiki/Deserci%C3%B3n_escolar.",
    },
    "en": {
        "fill": {"ed": "7th ed.", "y": "&", "In": "In", "Article": "Article"},
        "cover": ("Universidad Autónoma de Santo Domingo", "Master's Program in Data Science"),
        "title": "Predicting student dropout at UASD with machine learning",
        "long_title": "An exploratory and comparative study on the prediction of student dropout at UASD by means of machine learning in the current Dominican context",
        "subtitle": "Thesis proposal · 2026",
        "list_title": ("References", "Bibliography"),
        "framework": "Theoretical framework",
        "drop": "Timeline",
        "sections": {
            "Abstract": [
                "This proposal develops a machine learning model to estimate the dropout risk of first-year students of the Faculty of Sciences at UASD. Using anonymized academic records of the 2019 to 2023 cohorts, it will compare two algorithms, explain their predictions and give the university an early warning tool to direct tutoring."],
            "Problem statement": [
                "Student dropout reduces university efficiency and harms students' trajectories. Tinto (1975) explains it as the result of insufficient academic and social integration, and educational data mining now makes it possible to identify at-risk students before they leave (Romero & Ventura, 2020).",
                "The Universidad Autónoma de Santo Domingo has no system that estimates dropout risk from the academic data it already holds. This research is limited to undergraduate students of the Faculty of Sciences who enrolled between 2019 and 2023."],
            "Research questions": [
                "Which academic and sociodemographic variables are associated with first-year dropout?",
                "Which machine learning model best predicts dropout risk?",
                "Which factors explain the predictions of the selected model?"],
            "Objectives": [
                "General objective",
                "To develop a machine learning model that estimates the dropout risk of first-year students of the Faculty of Sciences at UASD.",
                "Specific objectives",
                "To identify the academic and sociodemographic variables associated with dropout.",
                "To compare the performance of random forest and XGBoost models.",
                "To explain the predictions of the best model with SHAP values."],
            "Context and importance of the research": [
                "An early warning model will help the university direct tutoring to the students who need it most. The study is feasible because it uses existing anonymized academic records and open-source tools."],
            "Scope and limitations": [
                "The study covers first-year undergraduate students of the Faculty of Sciences, cohorts 2019 to 2023, and uses only the academic and sociodemographic data the university already records. It does not include interviews or other faculties. Its main limitation is the quality of the historical records, which may have missing data."],
            "Operationalization of variables": [
                "The dependent variable is dropout, measured as no enrollment in the two semesters after the first year (yes or no). The independent variables are the first-semester grade point average, failed courses, age, province of origin and admission type, each with its indicator and measurement scale in a table of the document."],
            "Theoretical framework": [
                "Tinto's (1975) integration model remains the conceptual basis for studying dropout. On the technical side, random forests (Breiman, 2001) and gradient boosting (Chen & Guestrin, 2016) perform well on tabular data, and class imbalance can be handled with synthetic oversampling (Chawla et al., 2002).",
                "To interpret the models, the study will use the SHAP values proposed by Lundberg and Lee (2017), which assign each variable its contribution to a prediction."],
            "Methodology": [
                "The study follows a quantitative approach with a predictive scope and a non-experimental, retrospective longitudinal design (Hernández-Sampieri & Mendoza Torres, 2018). The population is the students who enrolled between 2019 and 2023; all available records will be used.",
                "Models will be trained with scikit-learn (Pedregosa et al., 2011) and compared with stratified cross-validation using the area under the ROC curve, recall and precision. The document follows the style of the American Psychological Association (2020)."],
            "Tentative outline": [
                "Introduction; chapter one on student dropout and its factors; chapter two on machine learning models to predict it; chapter three with the methodology; chapter four with the results and their discussion; conclusions, recommendations, references and annexes."],
            "Timeline": [
                "Months 1 and 2: literature review and data collection. Months 3 and 4: cleaning and exploratory analysis. Months 5 and 6: modeling and validation. Month 7: writing and defense."],
            "Budget": [
                "The resources are a personal computer, open-source software (Python and scikit-learn) and internet access. The estimated cost is RD$ 30,000 for connectivity, printing and binding, paid by the student."],
        },
        "errors": [("Romero & Ventura, 2020", "Romero et al., 2020"), ("Chawla et al., 2002", "Chawla, Bowyer, Hall & Kegelmeyer, 2002"),
                   ("Lundberg and Lee (2017)", "Lundberg and Lee (2018)"), ("To develop a machine", "A machine"),
                   ("To identify the academic", "To understand the academic")],
        "quote": " As Tinto puts it, «dropout reflects the interaction between the individual and the institution» (Tinto, 1975).",
        "weak": "Wikipedia. (2024). Dropping out. Retrieved from https://en.wikipedia.org/wiki/Dropping_out.",
    },
}


def page_number(section):
    p = section.header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = p.add_run()
    for kind, text in (("begin", None), (None, "PAGE"), ("end", None)):
        if kind:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), kind)
        else:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = text
        run._r.append(el)


def create(path: Path, lang: str, with_errors: bool):
    c = CONTENT[lang]
    d = docx.Document()
    s = d.sections[0]
    margin = Cm(2.0) if with_errors else Cm(2.54)
    s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = margin
    normal = d.styles["Normal"]
    normal.font.name, normal.font.size = ("Verdana", Pt(10)) if with_errors else ("Times New Roman", Pt(12))
    normal.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE if with_errors else WD_LINE_SPACING.DOUBLE
    normal.paragraph_format.space_after = Pt(0)
    if not with_errors:
        page_number(s)

    def heading(text):
        p = d.add_heading(text, level=1)
        for run in p.runs:
            run.font.name = normal.font.name

    for line in c["cover"]:
        d.add_paragraph(line).alignment = WD_ALIGN_PARAGRAPH.CENTER
    title = d.add_paragraph(c["long_title"] if with_errors else c["title"])
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.runs[0].bold = True
    d.add_paragraph(c["subtitle"]).alignment = WD_ALIGN_PARAGRAPH.CENTER

    sections = list(c["sections"].items())
    for name, paragraphs in [x for x in sections if not (with_errors and x[0] == c["drop"])]:   # error: no timeline
        heading(name)
        for i, text in enumerate(paragraphs):
            if with_errors:
                for old, new in c["errors"]:
                    text = text.replace(old, new)
                if i == 0 and name == c["framework"]:          # theoretical framework: quotation without page
                    text += c["quote"]
            p = d.add_paragraph(text)
            if not with_errors and not text.endswith("?") and len(text.split()) > 4 and not text[:1].islower():
                p.paragraph_format.first_line_indent = Cm(1.27)

    heading(c["list_title"][1] if with_errors else c["list_title"][0])
    refs = [r.format(**c["fill"]) for r in REFERENCES]
    if with_errors:
        refs[2] = refs[2].split(" (2002)")[0].split(",")[0] + ", N. V. et al. (2002)" + refs[2].split(" (2002)")[1]
        refs[1] = refs[1].replace("https://doi.org/10.1023/A:1010933404324", "doi:10.1023/A:1010933404324")
        refs[8] = refs[8].replace("Tinto, V.", "Tinto, Vincent")
        refs.insert(0, refs.pop(8))                                    # breaks alphabetical order
        refs.append(c["weak"])
    for r in refs:
        p = d.add_paragraph()
        for i, piece in enumerate(r.split("*")):
            if piece:
                p.add_run(piece).italic = (i % 2 == 1) and not with_errors
        if not with_errors:
            p.paragraph_format.left_indent = Cm(1.27)
            p.paragraph_format.first_line_indent = Cm(-1.27)
    d.save(str(path))


if __name__ == "__main__":
    for lang in CONTENT:
        create(HERE / f"proposal_{lang}_correct.docx", lang, with_errors=False)
        create(HERE / f"proposal_{lang}_with_errors.docx", lang, with_errors=True)
    print("Examples created in", HERE.name)
