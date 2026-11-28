"""Anteproyecto 3: inteligencia artificial generativa para diseñar casos de prueba."""

TITULO = ("Uso de inteligencia artificial generativa para diseñar casos de prueba: productividad y calidad "
          "frente al diseño manual")

CUERPO = [
    ("h1", "Planteamiento del problema"),
    ("h2", "Orígenes"),
    ("p", "El diseño de casos de prueba es una de las tareas centrales del analista de QA. Un buen caso de prueba es el que tiene "
          "una alta probabilidad de revelar un defecto todavía no descubierto (Myers et al., 2011), y las normas internacionales "
          "lo sitúan dentro de un proceso que parte de los requisitos y define técnicas de diseño, como la partición de "
          "equivalencia o el análisis de valores límite (International Organization for Standardization, 2022; International "
          "Software Testing Qualifications Board, 2023). En los equipos ágiles, esos requisitos se escriben como historias de "
          "usuario con criterios de aceptación (Cohn, 2004), y el analista los convierte manualmente en casos de prueba en cada "
          "ciclo de desarrollo. Ese trabajo consume mucho tiempo y su calidad depende de la experiencia de cada persona (Garousi y "
          "Mäntylä, 2016)."),
    ("h2", "Descripción"),
    ("p", "Los grandes modelos de lenguaje permiten generar en segundos un conjunto de casos de prueba a partir del texto de una "
          "historia de usuario. Su uso en la ingeniería de software crece con rapidez (Fan et al., 2023; Hou et al., 2024), y en "
          "las pruebas ya se emplean para generar casos, pruebas unitarias y datos de prueba (Wang et al., 2024). Los estudios "
          "muestran resultados alentadores en pruebas unitarias (Schäfer et al., 2024; Lemieux et al., 2023), y las empresas que "
          "los adoptan mantienen filtros y revisión humana antes de aceptar lo generado (Alshahwan et al., 2024). Además, el uso "
          "de estas herramientas aumenta la productividad de los trabajadores en otras ocupaciones (Brynjolfsson et al., 2023) y "
          "se extiende entre los desarrolladores (Stack Overflow, 2024)."),
    ("p", "Sin embargo, los modelos de lenguaje pueden producir contenido que suena correcto pero no lo es, un fenómeno conocido "
          "como alucinación (Ji et al., 2023). En el diseño de pruebas, esto se traduce en casos que inventan reglas que no están "
          "en la historia, omiten escenarios negativos o de borde, o describen resultados esperados incorrectos. La literatura se "
          "concentra en las pruebas unitarias y estudia menos las pruebas funcionales derivadas de requisitos en lenguaje natural "
          "(Wang et al., 2024). Por eso los equipos de QA no saben cuánto tiempo ahorran realmente, cuánta cobertura pierden o "
          "ganan, ni cuánto esfuerzo de revisión necesitan."),
    ("p", "Esta investigación se delimita a casos de prueba funcionales diseñados a partir de historias de usuario de aplicaciones "
          "web, incluidas reglas típicas de plataformas de pagos digitales, por profesionales de QA de Santo Domingo, con "
          "herramientas de inteligencia artificial generativa disponibles en 2026 y durante el período 2026-2027."),
    ("h1", "Preguntas de investigación"),
    ("h2", "Pregunta general"),
    ("p", "¿Qué diferencias de productividad y calidad existen entre los casos de prueba diseñados con inteligencia artificial "
          "generativa y los diseñados manualmente por profesionales de QA?"),
    ("h2", "Preguntas específicas"),
    ("li", "¿Cuánto tiempo toma diseñar los casos de prueba de una historia de usuario con y sin inteligencia artificial?"),
    ("li", "¿Qué proporción de los criterios de aceptación y de los escenarios negativos y de borde cubre cada método?"),
    ("li", "¿Cuántos defectos sembrados en una aplicación de prueba detecta cada conjunto de casos?"),
    ("li", "¿Qué proporción de los casos generados con inteligencia artificial es incorrecta o inventa reglas, y cuánto cuesta revisarlos?"),
    ("li", "¿Qué pautas de uso y de revisión humana mejoran la calidad de los casos generados?"),
    ("h1", "Objetivos"),
    ("h2", "Objetivo general"),
    ("p", "Comparar la productividad y la calidad de los casos de prueba diseñados con inteligencia artificial generativa frente "
          "a los diseñados manualmente por profesionales de QA de Santo Domingo, en el período 2026-2027."),
    ("h2", "Objetivos específicos"),
    ("li", "Medir el tiempo de diseño de los casos de prueba con y sin inteligencia artificial."),
    ("li", "Evaluar la cobertura de los criterios de aceptación y de los escenarios negativos y de borde de cada método."),
    ("li", "Determinar la cantidad de defectos sembrados que detecta cada conjunto de casos de prueba."),
    ("li", "Identificar los tipos de error de los casos generados con inteligencia artificial y el esfuerzo de revisión que requieren."),
    ("li", "Formular pautas para el uso supervisado de la inteligencia artificial en el diseño de casos de prueba."),
    ("h1", "Justificación"),
    ("h2", "Importancia"),
    ("p", "El diseño de casos de prueba determina qué defectos se encuentran antes de que el software llegue a los usuarios. Si "
          "los equipos adoptan la inteligencia artificial sin medir su efecto, pueden ganar velocidad a costa de perder cobertura, "
          "algo especialmente grave en sistemas con reglas de negocio sensibles, como los pagos."),
    ("h2", "Relevancia"),
    ("p", "Los equipos de QA ya usan asistentes de inteligencia artificial para redactar casos de prueba. Los resultados les darán "
          "datos objetivos para decidir cuándo usarlos, cómo pedirles los casos y cómo revisar lo que generan."),
    ("h2", "Novedad"),
    ("p", "El estudio se centra en las pruebas funcionales derivadas de historias de usuario, menos estudiadas que las pruebas "
          "unitarias (Wang et al., 2024), y compara el trabajo real de profesionales de QA con y sin inteligencia artificial."),
    ("h2", "Aportes"),
    ("p", "La investigación aportará mediciones de tiempo, cobertura y detección de defectos, una clasificación de los errores "
          "típicos de los casos generados y una guía de uso supervisado para los equipos de QA."),
    ("h2", "Motivos"),
    ("p", "La autora diseña casos de prueba en su trabajo de QA y ha empezado a usar asistentes de inteligencia artificial sin "
          "una medida clara de su efecto. El estudio responde a una pregunta que su equipo y muchos otros se hacen hoy."),
    ("h1", "Tipo de investigación"),
    ("p", "La investigación tiene un enfoque cuantitativo, con un componente cualitativo para analizar los errores de los casos "
          "generados (Hernández-Sampieri y Mendoza Torres, 2018). Su nivel es explicativo, con un diseño cuasiexperimental: dos "
          "grupos de profesionales de QA diseñan casos de prueba para las mismas historias de usuario, uno con asistente de "
          "inteligencia artificial y otro sin él, siguiendo las pautas de la experimentación en ingeniería de software (Wohlin et "
          "al., 2012). Los casos se ejecutan sobre una aplicación de prueba con defectos sembrados."),
    ("h1", "Hipótesis"),
    ("p", "H1: Los casos de prueba diseñados con inteligencia artificial generativa requieren menos tiempo de elaboración que los "
          "diseñados manualmente y alcanzan una cobertura similar de los criterios de aceptación, pero contienen una mayor "
          "proporción de casos incorrectos que exigen revisión humana."),
    ("h2", "Variables e indicadores"),
    ("tabla", [
        ["Variable", "Indicadores"],
        ["Independiente: método de diseño de los casos de prueba (con IA generativa o manual)",
         "Grupo asignado; herramienta y modelo utilizados; instrucciones empleadas."],
        ["Dependiente: productividad y calidad de los casos de prueba",
         "Minutos por historia de usuario; porcentaje de criterios de aceptación cubiertos; escenarios negativos y de borde "
         "identificados; defectos sembrados detectados; porcentaje de casos incorrectos o con reglas inventadas; minutos de revisión."],
        ["Control", "Años de experiencia del profesional; complejidad de la historia de usuario; dominio de la aplicación."],
    ]),
    ("h1", "Fuentes de información"),
    ("p", "Los datos provendrán principalmente del cuasiexperimento. Como apoyo se usarán las siguientes fuentes, incluidas en "
          "las referencias."),
    ("tabla", [
        ["Fuente", "Datos que aporta y uso en el estudio"],
        ["ISO/IEC/IEEE 29119 e ISTQB (International Organization for Standardization, 2022; International Software Testing "
         "Qualifications Board, 2023)", "Técnicas de diseño de pruebas. Criterios para evaluar la calidad de los casos."],
        ["Historias de usuario de una aplicación de prueba", "Insumo común para ambos grupos, con reglas típicas de pagos digitales, "
         "redactado sin datos de ninguna empresa."],
        ["Literatura sobre modelos de lenguaje en pruebas (Wang et al., 2024; Hou et al., 2024)", "Técnicas y métricas usadas en "
         "estudios previos. Comparación de resultados."],
        ["Developer Survey (Stack Overflow, 2024)", "Uso de herramientas de inteligencia artificial. Contexto de adopción."],
    ]),
]

REFERENCIAS = [
    "Alshahwan, N., Chheda, J., Finogenova, A., Gokkaya, B., Harman, M., Harper, I., Marginean, A., Sengupta, S., y Wang, E. (2024). Automated unit test improvement using large language models at Meta. En *Companion Proceedings of the 32nd ACM International Conference on the Foundations of Software Engineering* (pp. 185–196). Association for Computing Machinery. https://doi.org/10.1145/3663529.3663839",
    "Brynjolfsson, E., Li, D., y Raymond, L. R. (2023). *Generative AI at work* (NBER Working Paper No. 31161). National Bureau of Economic Research. https://doi.org/10.3386/w31161",
    "Cohn, M. (2004). *User stories applied: For agile software development*. Addison-Wesley.",
    "Fan, A., Gokkaya, B., Harman, M., Lyubarskiy, M., Sengupta, S., Yoo, S., y Zhang, J. M. (2023). Large language models for software engineering: Survey and open problems. En *2023 IEEE/ACM International Conference on Software Engineering: Future of Software Engineering (ICSE-FoSE)* (pp. 31–53). IEEE. https://doi.org/10.1109/ICSE-FoSE59343.2023.00008",
    "Garousi, V., y Mäntylä, M. V. (2016). When and what to automate in software testing? A multi-vocal literature review. *Information and Software Technology, 76*, 92–117. https://doi.org/10.1016/j.infsof.2016.04.015",
    "Hernández-Sampieri, R., y Mendoza Torres, C. P. (2018). *Metodología de la investigación: Las rutas cuantitativa, cualitativa y mixta*. McGraw-Hill Interamericana.",
    "Hou, X., Zhao, Y., Liu, Y., Yang, Z., Wang, K., Li, L., Luo, X., Lo, D., Grundy, J., y Wang, H. (2024). Large language models for software engineering: A systematic literature review. *ACM Transactions on Software Engineering and Methodology, 33*(8), Artículo 220. https://doi.org/10.1145/3695988",
    "International Organization for Standardization. (2022). *Software and systems engineering — Software testing — Part 1: General concepts* (ISO/IEC/IEEE 29119-1:2022).",
    "International Software Testing Qualifications Board. (2023). *Certified Tester Foundation Level syllabus* (versión 4.0). https://www.istqb.org/",
    "Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., Madotto, A., y Fung, P. (2023). Survey of hallucination in natural language generation. *ACM Computing Surveys, 55*(12), Artículo 248. https://doi.org/10.1145/3571730",
    "Lemieux, C., Inala, J. P., Lahiri, S. K., y Sen, S. (2023). CodaMosa: Escaping coverage plateaus in test generation with pre-trained large language models. En *2023 IEEE/ACM 45th International Conference on Software Engineering (ICSE)* (pp. 919–931). IEEE. https://doi.org/10.1109/ICSE48619.2023.00085",
    "Myers, G. J., Sandler, C., y Badgett, T. (2011). *The art of software testing* (3.ª ed.). John Wiley & Sons.",
    "Schäfer, M., Nadi, S., Eghbali, A., y Tip, F. (2024). An empirical evaluation of using large language models for automated unit test generation. *IEEE Transactions on Software Engineering, 50*(1), 85–105. https://doi.org/10.1109/TSE.2023.3334955",
    "Stack Overflow. (2024). *2024 Developer Survey*. https://survey.stackoverflow.co/2024/",
    "Wang, J., Huang, Y., Chen, C., Liu, Z., Wang, S., y Wang, Q. (2024). Software testing with large language models: Survey, landscape, and vision. *IEEE Transactions on Software Engineering, 50*(4), 911–936. https://doi.org/10.1109/TSE.2024.3368208",
    "Wohlin, C., Runeson, P., Höst, M., Ohlsson, M. C., Regnell, B., y Wesslén, A. (2012). *Experimentation in software engineering*. Springer. https://doi.org/10.1007/978-3-642-29044-2",
]
