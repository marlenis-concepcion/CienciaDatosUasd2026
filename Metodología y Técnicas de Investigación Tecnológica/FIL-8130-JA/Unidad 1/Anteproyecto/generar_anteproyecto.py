"""Genera «Tres temas y Avance 1» del anteproyecto en Word, con formato APA 7 (trabajo estudiantil).

Uso, desde esta carpeta:  python generar_anteproyecto.py
En REFERENCIAS, «*texto*» marca la parte que va en cursiva.
"""
from pathlib import Path

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

AQUI = Path(__file__).resolve().parent
SALIDA = AQUI / "Anteproyecto_Tres_Temas_y_Avance_1_Marlenis_Concepcion.docx"
LOGO = AQUI.parents[3] / "Visualización de Datos I" / "INF-8240-C2" / "Unidad I" / "Practica 1" / "recursos" / "uasd_logo.png"
FECHA = "28 de noviembre de 2026"
DOCENTE = ""   # escriba aquí el nombre del docente para que aparezca en la portada
TITULO = "Automatización de software con inteligencia artificial: implicaciones para el ciclo de pruebas y los roles de QA"

# Tres propuestas, todas del área de la autora (QA manual y QA de automatización), con la
# estructura de su tesis de maestría. Van en tablas para no confundirse con el avance 1.
TEMAS = [
    {"titulo": TITULO, "seleccionado": True,
     "Planteamiento": "La inteligencia artificial generativa ya automatiza tareas de prueba y muchas empresas, para reducir costos, "
                      "fusionan los roles de QA manual y de automatización en un solo perfil. No se conocen bien los efectos de esa "
                      "fusión en el ciclo de pruebas, en los profesionales y en la calidad del software.",
     "Pregunta de investigación": "¿Cómo está transformando la automatización de pruebas basada en inteligencia artificial el ciclo "
                                  "de pruebas de software y los roles de los profesionales de QA manual y de automatización?",
     "Objetivo general": "Analizar cómo la automatización de pruebas basada en inteligencia artificial está transformando el ciclo "
                         "de pruebas de software y los roles de los profesionales de QA manual y de automatización.",
     "Objetivos específicos": "Identificar las herramientas de IA usadas en cada fase del ciclo de pruebas. Describir los cambios en "
                              "las funciones y la carga de trabajo de QA. Determinar los factores, entre ellos la reducción de costos, "
                              "que impulsan la fusión de roles. Evaluar sus efectos en la calidad. Formular recomendaciones.",
     "Justificación": "Une la ingeniería de software y la economía del trabajo; aporta evidencia local sobre un cambio que las "
                      "empresas ya están aplicando sin estudios que lo respalden.",
     "Metodología sugerida": "Enfoque mixto: revisión sistemática de la literatura, encuesta a profesionales de QA y entrevistas en "
                             "profundidad a líderes de calidad de Santo Domingo.",
     "Viabilidad": "Literatura reciente disponible; la autora trabaja en QA manual y de automatización, lo que facilita el acceso a "
                   "profesionales y empresas."},
    {"titulo": "Del QA manual al QA de automatización: competencias que exige el mercado laboral dominicano ante la inteligencia artificial",
     "Planteamiento": "Las ofertas de empleo de QA piden cada vez más programación, herramientas de automatización e inteligencia "
                      "artificial, mientras muchos profesionales vienen de las pruebas manuales. Se desconoce cuál es la brecha entre "
                      "las competencias que se exigen y las que tienen los profesionales dominicanos.",
     "Pregunta de investigación": "¿Qué competencias exigen las empresas de software de la República Dominicana a los profesionales "
                                  "de QA ante la inteligencia artificial y cuál es la brecha con las que estos poseen?",
     "Objetivo general": "Determinar la brecha entre las competencias que exigen las empresas de software dominicanas a los "
                         "profesionales de QA ante la inteligencia artificial y las que estos poseen.",
     "Objetivos específicos": "Identificar las competencias solicitadas en las ofertas de empleo de QA. Medir las competencias "
                              "declaradas por los profesionales. Comparar ambas para estimar la brecha. Formular recomendaciones de "
                              "formación y reconversión.",
     "Justificación": "Orienta a los profesionales que pasan de QA manual a automatización y a las universidades e institutos que "
                      "los forman; aporta datos para políticas de empleo en el sector tecnológico.",
     "Metodología sugerida": "Enfoque mixto: análisis de contenido de ofertas de empleo publicadas, encuesta de autoevaluación de "
                             "competencias y entrevistas a reclutadores.",
     "Viabilidad": "Las ofertas de empleo son públicas y la población de profesionales de QA es accesible desde la red profesional "
                   "de la autora."},
    {"titulo": "Uso de inteligencia artificial generativa para diseñar casos de prueba: productividad y calidad frente al diseño manual",
     "Planteamiento": "Los equipos de QA empiezan a usar asistentes de inteligencia artificial para redactar casos de prueba a partir "
                      "de los requisitos, pero no hay evidencia local de si ahorran tiempo sin perder cobertura de los requisitos ni "
                      "capacidad de encontrar defectos.",
     "Pregunta de investigación": "¿Qué diferencias de productividad y calidad existen entre los casos de prueba diseñados con "
                                  "inteligencia artificial generativa y los diseñados manualmente por profesionales de QA?",
     "Objetivo general": "Comparar la productividad y la calidad de los casos de prueba diseñados con inteligencia artificial "
                         "generativa frente a los diseñados manualmente por profesionales de QA.",
     "Objetivos específicos": "Medir el tiempo de diseño con y sin IA. Evaluar la cobertura de requisitos y los defectos detectados. "
                              "Identificar los errores típicos de los casos generados. Formular pautas de revisión humana.",
     "Justificación": "Da a los equipos de QA datos objetivos para decidir cuándo usar la inteligencia artificial en el diseño de "
                      "pruebas y cómo revisar lo que genera.",
     "Metodología sugerida": "Enfoque cuantitativo con diseño cuasiexperimental: dos grupos de profesionales diseñan casos de prueba "
                             "para los mismos requisitos, con y sin asistente de IA.",
     "Viabilidad": "Se puede realizar con requisitos de una aplicación de prueba y voluntarios de la comunidad de QA local."},
]

# Estructura tomada de la tesis de maestría de la autora (UASD, Escuela de Economía):
# planteamiento (orígenes, descripción, formulación), objetivos, justificación (importancia,
# relevancia, novedad, aportes, motivos), tipo de investigación, hipótesis y variables.
# Cada elemento: ("h1"|"h2", título) · ("p", párrafo) · ("li", viñeta) · ("tabla", filas).
CUERPO = [
    ("h1", "Planteamiento del problema"),
    ("h2", "Orígenes"),
    ("p", "Las pruebas de software son una de las etapas más costosas y decisivas del ciclo de vida del software, porque de ellas "
          "depende detectar los defectos antes de que lleguen a los usuarios (Myers et al., 2011). Las normas internacionales organizan "
          "esta actividad como un proceso con fases definidas, desde la planificación y el diseño de las pruebas hasta su ejecución, "
          "la evaluación de los resultados y el cierre (International Organization for Standardization, 2022). Tradicionalmente, ese "
          "trabajo se repartía entre dos perfiles: el analista de QA manual, que diseña y ejecuta pruebas desde la perspectiva del "
          "usuario, y el ingeniero de QA de automatización, que programa pruebas repetibles. Decidir qué automatizar y cuándo hacerlo "
          "ya era un desafío para los equipos antes de la inteligencia artificial (Garousi y Mäntylä, 2016)."),
    ("p", "La llegada de los grandes modelos de lenguaje transformó la ingeniería de software (Fan et al., 2023; Hou et al., 2024). En "
          "las pruebas, estos modelos generan casos de prueba y pruebas unitarias, crean datos de prueba, reparan pruebas que fallan y "
          "ayudan a analizar defectos (Wang et al., 2024). Los estudios muestran que pueden generar pruebas unitarias con una cobertura "
          "competitiva (Schäfer et al., 2024) y mejorar las herramientas de generación automática (Lemieux et al., 2023), y grandes "
          "empresas de tecnología ya los usan, aunque con filtros y revisión humana (Alshahwan et al., 2024)."),
    ("h2", "Descripción"),
    ("p", "Estos cambios no solo afectan a las herramientas, sino también a los puestos de trabajo. Desde la economía, la automatización "
          "se entiende como un desplazamiento de tareas: la tecnología sustituye algunas tareas de una ocupación y crea otras nuevas "
          "(Acemoglu y Restrepo, 2019). Los modelos de lenguaje están expuestos a una parte importante de las tareas de las ocupaciones "
          "relacionadas con la información y la programación (Eloundou et al., 2024), aumentan la productividad de quienes los usan "
          "(Brynjolfsson et al., 2023) y obligan a las empresas a renovar las habilidades de su personal (World Economic Forum, 2023). "
          "Así como la pandemia de COVID-19 transformó las operaciones de las empresas de tecnología y la forma de trabajar, la "
          "inteligencia artificial está redefiniendo hoy los puestos de QA."),
    ("p", "La forma de contratar también cambió. Desde 2022, los registros públicos de despidos en el sector tecnológico, como "
          "Layoffs.fyi, documentan olas de recortes en empresas de tecnología de todo el mundo (Lee, s.f.), y las organizaciones "
          "reorganizan sus equipos para hacer más con menos personal. En las pruebas, esto se refleja en perfiles que combinan "
          "funciones antes separadas. El ingeniero de desarrollo en pruebas (SDET, por sus siglas en inglés), que surgió en empresas "
          "como Microsoft y Google para unir la programación y las pruebas (Page et al., 2008; Whittaker et al., 2012), se ha "
          "convertido en el modelo de un puesto que diseña, ejecuta y automatiza pruebas. Las estadísticas laborales presentan en un "
          "mismo perfil ocupacional a los desarrolladores de software, los analistas de aseguramiento de la calidad y los probadores "
          "(U.S. Bureau of Labor Statistics, s.f.), y los informes del sector señalan una adopción creciente de la inteligencia "
          "artificial en el desarrollo y en las pruebas (Capgemini et al., 2023; Stack Overflow, 2024; World Economic Forum, 2025)."),
    ("p", "Conviene distinguir los conceptos. El aseguramiento de la calidad (QA) se orienta a los procesos y busca dar confianza en "
          "que se cumplirán los requisitos, mientras que el control de la calidad (QC) verifica que el producto los cumpla "
          "(International Organization for Standardization, 2015). En el software, las pruebas son una forma de control de la "
          "calidad, y el aseguramiento abarca la mejora de todo el proceso de desarrollo (International Software Testing "
          "Qualifications Board, 2023). Cuando un solo profesional debe encargarse de las pruebas manuales, la automatización y la "
          "mejora del proceso, esta distinción puede perderse."),
    ("p", "En la práctica profesional se observa que muchas empresas, para reducir costos, fusionan los roles de QA manual y de QA de "
          "automatización en un solo perfil que diseña, ejecuta y automatiza pruebas, y que además debe dominar herramientas de "
          "inteligencia artificial. No está claro qué efectos tiene esa fusión en las fases del ciclo de pruebas, en la carga de trabajo "
          "y las competencias de los profesionales, ni en la calidad del software. La literatura sobre inteligencia artificial en "
          "pruebas se centra en las técnicas y advierte que las pruebas generadas pueden ser incorrectas o verificar poco (Schäfer et "
          "al., 2024; Wang et al., 2024), pero estudia menos a las personas que las supervisan, y se conoce poco sobre la realidad de "
          "los equipos de la República Dominicana."),
    ("p", "Esta investigación se delimita a profesionales de QA manual, de QA de automatización y de perfil mixto que trabajan en "
          "empresas de software y departamentos de tecnología de Santo Domingo, República Dominicana, a las herramientas de inteligencia "
          "artificial generativa disponibles entre 2023 y 2026, y al período 2026-2027."),
    ("h1", "Preguntas de investigación"),
    ("h2", "Pregunta general"),
    ("p", "¿Cómo está transformando la automatización de pruebas basada en inteligencia artificial el ciclo de pruebas de software y "
          "los roles de los profesionales de QA manual y de automatización?"),
    ("h2", "Preguntas específicas"),
    ("li", "¿Qué técnicas y herramientas de inteligencia artificial se aplican en cada fase del ciclo de pruebas?"),
    ("li", "¿Cómo han cambiado las funciones, las competencias y la carga de trabajo de los profesionales de QA manual y de automatización?"),
    ("li", "¿Qué factores organizacionales, entre ellos la reducción de costos, impulsan la fusión de los roles de QA?"),
    ("li", "¿Qué efectos perciben los profesionales y los líderes de equipo de la fusión de roles en el ciclo de pruebas y en la calidad del software?"),
    ("li", "¿Qué recomendaciones permitirían organizar los roles y las tareas de QA con inteligencia artificial sin perder calidad ni supervisión humana?"),
    ("h1", "Objetivos"),
    ("h2", "Objetivo general"),
    ("p", "Analizar cómo la automatización de pruebas basada en inteligencia artificial está transformando el ciclo de pruebas de "
          "software y los roles de los profesionales de QA manual y de automatización en Santo Domingo, en el período 2026-2027."),
    ("h2", "Objetivos específicos"),
    ("li", "Identificar las técnicas y herramientas de inteligencia artificial aplicadas en cada fase del ciclo de pruebas mediante una revisión sistemática de la literatura."),
    ("li", "Describir los cambios en las funciones, las competencias y la carga de trabajo de los profesionales de QA manual y de automatización."),
    ("li", "Determinar los factores organizacionales, entre ellos la reducción de costos, que impulsan la fusión de los roles de QA."),
    ("li", "Evaluar los efectos que perciben los profesionales y los líderes de equipo de la fusión de roles en el ciclo de pruebas y en la calidad del software."),
    ("li", "Formular recomendaciones para organizar los roles y las tareas de QA con inteligencia artificial, manteniendo la calidad y la supervisión humana."),
    ("h1", "Justificación"),
    ("h2", "Importancia"),
    ("p", "Las pruebas determinan la calidad del software que usan las personas en los servicios financieros, de salud, de gobierno y de "
          "educación. Comprender cómo la inteligencia artificial y la fusión de roles modifican ese trabajo permite anticipar riesgos "
          "para la calidad y para los profesionales, en un momento en que las empresas adoptan estas herramientas con rapidez."),
    ("h2", "Relevancia"),
    ("p", "El tema es actual: la inteligencia artificial generativa empezó a usarse de forma masiva en el desarrollo de software a partir "
          "de 2023 y las empresas están redefiniendo sus equipos. Los resultados servirán a los gerentes y líderes de calidad para tomar "
          "decisiones informadas sobre cómo organizar los roles de QA, qué tareas automatizar y dónde mantener el control humano."),
    ("h2", "Novedad"),
    ("p", "El estudio une dos líneas que suelen investigarse por separado: la inteligencia artificial aplicada a las pruebas de software "
          "(Hou et al., 2024; Wang et al., 2024) y la economía del trabajo basada en tareas (Acemoglu y Restrepo, 2019). Además, estudia "
          "a los profesionales de QA de la República Dominicana, un contexto del que existe poca evidencia."),
    ("h2", "Aportes"),
    ("p", "La investigación aportará una caracterización del ciclo de pruebas tarea por tarea, que muestra qué parte del trabajo de QA "
          "automatiza la inteligencia artificial, qué parte cambia y qué parte nueva aparece; evidencia sobre las competencias y la carga "
          "de trabajo de los profesionales; y recomendaciones prácticas para empresas, profesionales e instituciones de formación."),
    ("h2", "Motivos"),
    ("p", "La autora trabaja en el área de QA manual y de automatización y vive de primera mano la fusión de roles que describe este "
          "estudio. Su tesis de la Maestría en Negocios y Relaciones Económicas Internacionales analizó cómo la innovación cambió las "
          "operaciones de las empresas de tecnología después de la pandemia; esta investigación continúa esa línea, ahora centrada en el "
          "efecto de la inteligencia artificial en los puestos de QA."),
    ("h1", "Tipo de investigación"),
    ("p", "La investigación tiene un enfoque mixto, que combina datos cuantitativos y cualitativos (Hernández-Sampieri y Mendoza Torres, "
          "2018). Su nivel es exploratorio y descriptivo, con un componente correlacional para relacionar la adopción de la inteligencia "
          "artificial con los cambios en los roles. Se usarán una revisión sistemática de la literatura, una encuesta estructurada a "
          "profesionales de QA y entrevistas en profundidad a líderes de equipo y gerentes de calidad."),
    ("h1", "Hipótesis"),
    ("p", "H1: En las empresas de software de Santo Domingo, un mayor nivel de adopción de inteligencia artificial en la automatización "
          "de pruebas se asocia con la fusión de los roles de QA manual y de automatización, y con un aumento de la carga de trabajo y "
          "de las competencias exigidas a cada profesional."),
    ("h2", "Variables e indicadores"),
    ("tabla", [
        ["Variable", "Indicadores"],
        ["Independiente: nivel de adopción de inteligencia artificial en la automatización de pruebas",
         "Fases del ciclo de pruebas que usan IA; proporción de casos o scripts de prueba generados con IA; frecuencia de uso de las herramientas; inversión en herramientas de IA."],
        ["Dependiente: transformación de los roles de QA",
         "Número de funciones por puesto; proporción del tiempo dedicado a pruebas manuales y a automatización; horas de trabajo semanales; competencias exigidas en las ofertas de empleo; percepción de la calidad (defectos que llegan a producción)."],
        ["Control", "Tamaño de la empresa; sector; años de experiencia del profesional; metodología de desarrollo (ágil o tradicional)."],
    ]),
    ("h1", "Fuentes de información"),
    ("p", "Además de la encuesta y las entrevistas propias, la investigación usará las siguientes fuentes de datos secundarios, "
          "todas incluidas en las referencias."),
    ("tabla", [
        ["Fuente", "Datos que aporta y uso en el estudio"],
        ["Layoffs.fyi (Lee, s.f.)", "Despidos en empresas de tecnología por fecha, empresa y número de empleados. Contexto de la "
                                    "reducción de personal y de la presión por reducir costos."],
        ["Occupational Outlook Handbook (U.S. Bureau of Labor Statistics, s.f.)", "Funciones, formación, salarios y proyecciones de "
                                    "empleo de desarrolladores, analistas de QA y probadores. Definición y comparación de los puestos."],
        ["Ofertas de empleo de QA, QA de automatización y SDET", "Funciones y competencias que piden las empresas en portales de "
                                    "empleo nacionales e internacionales. Evidencia directa de la fusión de roles y de la forma de contratar."],
        ["World Quality Report (Capgemini et al., 2023)", "Tendencias de la calidad del software, la automatización y la inteligencia "
                                    "artificial en las empresas. Situación del sector de QA."],
        ["Developer Survey (Stack Overflow, 2024)", "Uso de herramientas de inteligencia artificial por los desarrolladores. Nivel de "
                                    "adopción de la IA."],
        ["The Future of Jobs Report (World Economic Forum, 2023, 2025)", "Empleos y habilidades que crecen o disminuyen. Cambios en las "
                                    "competencias exigidas."],
        ["ISO 9000 e ISTQB (International Organization for Standardization, 2015; International Software Testing Qualifications Board, 2023)",
         "Definiciones de aseguramiento de la calidad, control de la calidad y pruebas. Marco conceptual de los roles."],
    ]),
]

REFERENCIAS = [
    'Acemoglu, D., y Restrepo, P. (2019). Automation and new tasks: How technology displaces and reinstates labor. *Journal of Economic Perspectives, 33*(2), 3–30. https://doi.org/10.1257/jep.33.2.3',
    'Alshahwan, N., Chheda, J., Finogenova, A., Gokkaya, B., Harman, M., Harper, I., Marginean, A., Sengupta, S., y Wang, E. (2024). Automated unit test improvement using large language models at Meta. En *Companion Proceedings of the 32nd ACM International Conference on the Foundations of Software Engineering* (pp. 185–196). Association for Computing Machinery. https://doi.org/10.1145/3663529.3663839',
    'Brynjolfsson, E., Li, D., y Raymond, L. R. (2023). *Generative AI at work* (NBER Working Paper No. 31161). National Bureau of Economic Research. https://doi.org/10.3386/w31161',
    'Capgemini, Sogeti, y OpenText. (2023). *World Quality Report 2023-24* (15.ª ed.). https://www.capgemini.com/insights/research-library/world-quality-report-2023-24/',
    'Eloundou, T., Manning, S., Mishkin, P., y Rock, D. (2024). GPTs are GPTs: Labor market impact potential of LLMs. *Science, 384*(6702), 1306–1308. https://doi.org/10.1126/science.adj0998',
    'Fan, A., Gokkaya, B., Harman, M., Lyubarskiy, M., Sengupta, S., Yoo, S., y Zhang, J. M. (2023). Large language models for software engineering: Survey and open problems. En *2023 IEEE/ACM International Conference on Software Engineering: Future of Software Engineering (ICSE-FoSE)* (pp. 31–53). IEEE. https://doi.org/10.1109/ICSE-FoSE59343.2023.00008',
    'Garousi, V., y Mäntylä, M. V. (2016). When and what to automate in software testing? A multi-vocal literature review. *Information and Software Technology, 76*, 92–117. https://doi.org/10.1016/j.infsof.2016.04.015',
    'Hernández-Sampieri, R., y Mendoza Torres, C. P. (2018). *Metodología de la investigación: Las rutas cuantitativa, cualitativa y mixta*. McGraw-Hill Interamericana.',
    'Hou, X., Zhao, Y., Liu, Y., Yang, Z., Wang, K., Li, L., Luo, X., Lo, D., Grundy, J., y Wang, H. (2024). Large language models for software engineering: A systematic literature review. *ACM Transactions on Software Engineering and Methodology, 33*(8), Artículo 220. https://doi.org/10.1145/3695988',
    'International Organization for Standardization. (2015). *Quality management systems — Fundamentals and vocabulary* (ISO 9000:2015).',
    'International Organization for Standardization. (2022). *Software and systems engineering — Software testing — Part 1: General concepts* (ISO/IEC/IEEE 29119-1:2022).',
    'International Software Testing Qualifications Board. (2023). *Certified Tester Foundation Level syllabus* (versión 4.0). https://www.istqb.org/',
    'Lee, R. (s.f.). *Layoffs.fyi: Tech layoff tracker*. Recuperado el 28 de noviembre de 2026, de https://layoffs.fyi/',
    'Lemieux, C., Inala, J. P., Lahiri, S. K., y Sen, S. (2023). CodaMosa: Escaping coverage plateaus in test generation with pre-trained large language models. En *2023 IEEE/ACM 45th International Conference on Software Engineering (ICSE)* (pp. 919–931). IEEE. https://doi.org/10.1109/ICSE48619.2023.00085',
    'Myers, G. J., Sandler, C., y Badgett, T. (2011). *The art of software testing* (3.ª ed.). John Wiley & Sons.',
    'Page, A., Johnston, K., y Rollison, B. (2008). *How we test software at Microsoft*. Microsoft Press.',
    'Schäfer, M., Nadi, S., Eghbali, A., y Tip, F. (2024). An empirical evaluation of using large language models for automated unit test generation. *IEEE Transactions on Software Engineering, 50*(1), 85–105. https://doi.org/10.1109/TSE.2023.3334955',
    'Stack Overflow. (2024). *2024 Developer Survey*. https://survey.stackoverflow.co/2024/',
    'U.S. Bureau of Labor Statistics. (s.f.). Software developers, quality assurance analysts, and testers. En *Occupational outlook handbook*. Recuperado el 28 de noviembre de 2026, de https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm',
    'Wang, J., Huang, Y., Chen, C., Liu, Z., Wang, S., y Wang, Q. (2024). Software testing with large language models: Survey, landscape, and vision. *IEEE Transactions on Software Engineering, 50*(4), 911–936. https://doi.org/10.1109/TSE.2024.3368208',
    'Whittaker, J. A., Arbon, J., y Carollo, J. (2012). *How Google tests software*. Addison-Wesley.',
    'World Economic Forum. (2023). *The future of jobs report 2023*. https://www.weforum.org/publications/the-future-of-jobs-report-2023/',
    'World Economic Forum. (2025). *The future of jobs report 2025*. https://www.weforum.org/publications/the-future-of-jobs-report-2025/',
]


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


def construir():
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
    for nombre in ("Heading 1", "Heading 2", "Title"):
        st = d.styles[nombre]
        st.font.name, st.font.size, st.font.bold, st.font.color.rgb = "Times New Roman", Pt(12), True, RGBColor(0, 0, 0)
        fuentes = st.element.rPr.rFonts
        for atributo in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            fuentes.attrib.pop(qn(atributo), None)      # sin esto Word usa la fuente del tema (Calibri)
        for atributo in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            fuentes.set(qn(atributo), "Times New Roman")
        st.paragraph_format.space_before, st.paragraph_format.space_after = Pt(0), Pt(0)
    cp = d.core_properties
    cp.author, cp.last_modified_by, cp.title = "Marlenis Judith Concepción Cuevas", "", TITULO

    def centrado(texto, negrita=False):
        p = d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run(texto).bold = negrita
        return p

    def titulo_apa(texto, nivel=1):
        p = d.add_heading(texto, level=nivel)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if nivel == 1 else WD_ALIGN_PARAGRAPH.LEFT
        return p

    def parrafo(texto):
        p = d.add_paragraph(texto)
        p.paragraph_format.first_line_indent = Cm(1.27)
        return p

    def tabla_simple(filas, anchos):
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

    # --- Portada UASD (mismo formato que las entregas de Ciencia de Datos II) ---
    def linea(texto, tam, negrita=False, antes=0, despues=0):
        p = d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(antes), Pt(despues)
        r = p.add_run(texto)
        r.font.name, r.font.size, r.bold = "Arial", Pt(tam), negrita
        r._element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
        return p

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
    linea(TITULO, 16, True, despues=6)
    linea("Tres temas propuestos y avance 1", 11, despues=36)
    linea("Asignatura", 11, True)
    linea("FIL-8130-JA · Metodología y Técnicas de Investigación Tecnológica", 12, despues=18)
    linea("Presentado por", 11, True)
    linea("Marlenis Judith Concepción Cuevas", 12, despues=18)
    if DOCENTE:
        linea("Docente", 11, True)
        linea(DOCENTE, 12, despues=18)
    linea("Santo Domingo, República Dominicana", 11, antes=36)
    linea(FECHA, 11)
    d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    # --- Parte I: tres temas (en tabla) ---
    titulo_apa("Temas propuestos")
    parrafo("Se presentan tres temas de investigación vinculados con la inteligencia artificial y el trabajo de QA. "
            "Las tres se ubican en el área de la autora, QA manual y QA de automatización, y siguen la estructura de su tesis de "
            "maestría. La propuesta 1 es la seleccionada y se desarrolla en el avance 1.")
    for n, tema in enumerate(TEMAS, 1):
        cabecera = f"Propuesta {n}" + (" (seleccionada para el avance 1)" if tema.get("seleccionado") else "")
        filas = [[cabecera, tema["titulo"]]] + [[k, v] for k, v in tema.items() if k not in ("titulo", "seleccionado")]
        tabla_simple(filas, [4.2, 12.3])
        d.add_paragraph()

    d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    # --- Parte II: avance 1 ---
    centrado(TITULO, negrita=True)
    for tipo, valor in CUERPO:
        if tipo in ("h1", "h2"):
            titulo_apa(valor, nivel=int(tipo[1]))
        elif tipo == "p":
            parrafo(valor)
        elif tipo == "li":
            d.add_paragraph(valor, style="List Bullet")
        elif tipo == "tabla":
            tabla_simple(valor, [5.5, 11])

    d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    titulo_apa("Referencias")
    for r in REFERENCIAS:
        p = d.add_paragraph()
        p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(1.27), Cm(-1.27)
        for i, trozo in enumerate(r.split("*")):
            if trozo:
                p.add_run(trozo).italic = i % 2 == 1
    d.save(str(SALIDA))
    print("Documento creado:", SALIDA.name)


if __name__ == "__main__":
    construir()
