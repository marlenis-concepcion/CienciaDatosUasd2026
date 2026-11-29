"""Contenido del anteproyecto para entregar: el tema 1, con alcance global y la evidencia del mercado laboral."""

TITULO = ('Aseguramiento y control de calidad del software con inteligencia artificial: implicaciones para '
          'el ciclo de pruebas y los roles organizacionales')

CUERPO = [('h1', 'Planteamiento del problema'),
 ('h2', 'Orígenes'),
 ('p',
  'Las pruebas de software son una de las etapas más costosas y decisivas del ciclo de vida del desarrollo de software (SDLC, '
  'por sus siglas en inglés), porque de ellas depende detectar los defectos antes de que lleguen a los usuarios (Myers et al., '
  '2011). Las normas internacionales organizan esta actividad como un ciclo de vida propio, el ciclo de vida de las pruebas de '
  'software (STLC), con fases definidas: la planificación y el diseño de las pruebas, su ejecución, la evaluación de los '
  'resultados y el cierre (International Organization for Standardization, 2022). En los equipos ágiles que trabajan con '
  'Scrum, esas fases se repiten en cada sprint y las pruebas forman parte de la definición de terminado del incremento '
  '(Schwaber y Sutherland, 2020). Tradicionalmente, ese '
  'trabajo se repartía entre dos perfiles: el analista de QA manual, que diseña y ejecuta pruebas desde la perspectiva del '
  'usuario, y el ingeniero de QA de automatización, que programa pruebas repetibles. Decidir qué automatizar y cuándo hacerlo ya '
  'era un desafío para los equipos antes de la inteligencia artificial (Garousi y Mäntylä, 2016).'),
 ('p',
  'La llegada de los grandes modelos de lenguaje transformó la ingeniería de software (Fan et al., 2023; Hou et al., 2024). En '
  'las pruebas, estos modelos generan casos de prueba y pruebas unitarias, crean datos de prueba, reparan pruebas que fallan y '
  'ayudan a analizar defectos (Wang et al., 2024). Los estudios muestran que pueden generar pruebas unitarias con una cobertura '
  'competitiva (Schäfer et al., 2024) y mejorar las herramientas de generación automática (Lemieux et al., 2023), y grandes '
  'empresas de tecnología ya los usan, aunque con filtros y revisión humana (Alshahwan et al., 2024).'),
 ('h2', 'Descripción'),
 ('p',
  'Estos cambios no solo afectan a las herramientas, sino también a los puestos de trabajo. Desde la economía, la automatización '
  'se entiende como un desplazamiento de tareas: la tecnología sustituye algunas tareas de una ocupación y crea otras nuevas '
  '(Acemoglu y Restrepo, 2019). Los modelos de lenguaje están expuestos a una parte importante de las tareas de las ocupaciones '
  'relacionadas con la información y la programación (Eloundou et al., 2024), aumentan la productividad de quienes los usan '
  '(Brynjolfsson et al., 2023) y obligan a las empresas a renovar las habilidades de su personal (World Economic Forum, 2023). '
  'Así como la pandemia de COVID-19 transformó las operaciones de las empresas de tecnología y la forma de trabajar, la '
  'inteligencia artificial está redefiniendo hoy los puestos de QA.'),
 ('p',
  'Para entender el cambio actual conviene compararlo con las etapas anteriores. En una investigación previa sobre empresas TIC '
  'internacionales en la pospandemia (2022-2024), la autora encontró que la pandemia aceleró la transformación digital: el '
  'trabajo híbrido y remoto (81 %) y la automatización de procesos (57.8 %) fueron las principales estrategias de innovación, '
  'y el 17 % de los encuestados señaló despidos masivos entre las medidas que tomaron las empresas (Concepción Cuevas, 2024). '
  'Este estudio continúa esa línea en el período 2025-2027, cuando la inteligencia artificial generativa añade un nuevo cambio. '
  'La Tabla 1 resume las cuatro etapas.'),
 ('leyenda', 'Trabajo y roles de QA antes, durante y después de la pandemia, y con la inteligencia artificial generativa'),
 ('tabla3',
  [['Etapa', 'Organización del trabajo', 'Roles de QA'],
   ['Antes de la pandemia (hasta 2019)',
    'Trabajo mayormente presencial; equipos ágiles con Scrum; la automatización se centra en las pruebas de regresión (Garousi '
    'y Mäntylä, 2016).',
    'Roles separados: QA manual, QA de automatización y SDET (Page et al., 2008; Whittaker et al., 2012).'],
   ['Pandemia (2020-2021)',
    'Trabajo remoto obligado y transformación digital acelerada (Concepción Cuevas, 2024).',
    'Pruebas y coordinación a distancia; más automatización para sostener las entregas.'],
   ['Pospandemia (2022-2024)',
    'Trabajo híbrido y remoto, automatización de procesos y olas de despidos en el sector (Concepción Cuevas, 2024; Lee, s.f.).',
    'Reasignación de tareas, nuevos perfiles y primeras fusiones de roles.'],
   ['Inteligencia artificial generativa (2025-2027)',
    'Adopción de la inteligencia artificial en el desarrollo y en las pruebas (Microsoft y LinkedIn, 2024; Stack Overflow, 2024).',
    'Fusión del rol de QA con automatización, desarrollo, DevOps, análisis de negocios o gestión de proyectos; objeto de este '
    'estudio.']]),
 ('p',
  'La forma de contratar también cambió. Desde 2022, los registros públicos de despidos en el sector tecnológico, como '
  'Layoffs.fyi, documentan olas de recortes en empresas de tecnología de todo el mundo (Lee, s.f.), y las organizaciones '
  'reorganizan sus equipos para hacer más con menos personal. En las pruebas, esto se refleja en perfiles que combinan funciones '
  'antes separadas. El ingeniero de desarrollo en pruebas (SDET, por sus siglas en inglés), que surgió en empresas como '
  'Microsoft y Google para unir la programación y las pruebas (Page et al., 2008; Whittaker et al., 2012), se ha convertido en '
  'el modelo de un puesto que diseña, ejecuta y automatiza pruebas. La combinación ya no se limita a la programación: con '
  'DevOps, las pruebas se integran en la entrega continua y el profesional de QA mantiene también los flujos de integración y '
  'despliegue (Forsgren et al., 2018); y en los equipos ágiles se le pide además definir requisitos y criterios de aceptación, '
  'tareas propias del analista de negocios (International Institute of Business Analysis, 2015), o coordinar entregas y '
  'riesgos, propias de la gestión de proyectos (Project Management Institute, 2021). Las estadísticas laborales presentan en un mismo perfil '
  'ocupacional a los desarrolladores de software, los analistas de aseguramiento de la calidad y los probadores (U.S. Bureau of '
  'Labor Statistics, s.f.), y los informes del sector señalan una adopción creciente de la inteligencia artificial en el '
  'desarrollo y en las pruebas (Capgemini et al., 2023; Stack Overflow, 2024; World Economic Forum, 2025).'),
 ('p',
  'Las ofertas de empleo muestran cómo piden las empresas ahora. Un estudio con casi todas las vacantes publicadas en línea en '
  'Estados Unidos encontró que los establecimientos más expuestos a la inteligencia artificial redujeron la contratación en '
  'puestos no relacionados con ella y cambiaron las habilidades que exigen en las vacantes restantes (Acemoglu et al., 2022). '
  'La proporción de ofertas de empleo de Estados Unidos que piden habilidades de inteligencia artificial pasó de 1.4 % en 2023 '
  'a 1.8 % en 2024 (Maslej et al., 2025). LinkedIn estima que hacia 2030 cambiará el 70 % de las habilidades que se usan en la '
  'mayoría de los empleos (LinkedIn Economic Graph, 2025), y tres de cada cuatro trabajadores del conocimiento ya usan la '
  'inteligencia artificial en su trabajo (Microsoft y LinkedIn, 2024).'),
 ('p',
  'Los efectos se concentran en quienes empiezan su carrera. Con datos de nómina, el empleo de los trabajadores de 22 a 25 años '
  'en las ocupaciones más expuestas a la inteligencia artificial, entre ellas el desarrollo de software, cayó en relación con '
  'el de sus pares menos expuestos (Brynjolfsson et al., 2025). Con currículos de LinkedIn y ofertas de empleo de decenas de '
  'millones de trabajadores, las empresas que adoptan la inteligencia artificial generativa contratan menos personal junior '
  'mientras siguen contratando personal senior (Hosseini Maasoum y Lichtinger, 2025). Para los puestos de QA, cuyas tareas de '
  'entrada son las más fáciles de automatizar, esto significa perfiles más completos desde el primer día.'),
 ('p',
  'Conviene distinguir los conceptos. El aseguramiento de la calidad (QA) se orienta a los procesos y busca dar confianza en que '
  'se cumplirán los requisitos, mientras que el control de la calidad (QC) verifica que el producto los cumpla (International '
  'Organization for Standardization, 2015). En el software, las pruebas son una forma de control de la calidad, y el '
  'aseguramiento abarca la mejora de todo el proceso de desarrollo (International Software Testing Qualifications Board, 2023). '
  'Cuando un solo profesional debe encargarse de las pruebas manuales, la automatización y la mejora del proceso, esta '
  'distinción puede perderse.'),
 ('p',
  'En la práctica profesional se observa que muchas empresas, para reducir costos, fusionan el rol de QA con otros en un solo '
  'puesto: QA con automatización, QA con desarrollo, QA con DevOps, o QA con análisis de negocios o gestión de proyectos. El '
  'empleado diseña, ejecuta y automatiza pruebas, asume además las tareas del otro rol y debe dominar herramientas de '
  'inteligencia artificial. No está claro qué efectos tiene esa fusión en las fases del ciclo de pruebas, en la carga de trabajo '
  'y las competencias de los profesionales, ni en la calidad del software. La literatura sobre inteligencia artificial en '
  'pruebas se centra en las técnicas y advierte que las pruebas generadas pueden ser incorrectas o verificar poco (Schäfer et '
  'al., 2024; Wang et al., 2024), pero estudia menos a las personas que las supervisan, y los estudios sobre el empleo usan '
  'datos agregados que no muestran cómo cambia, tarea por tarea, el trabajo de los equipos de QA.'),
 ('p',
  'Esta investigación se delimita a profesionales de QA y de perfiles combinados (QA con automatización, desarrollo, DevOps, '
  'análisis de negocios o gestión de proyectos) que trabajan en '
  'empresas de software y departamentos de tecnología de distintos países, con participación a distancia mediante una encuesta '
  'en línea y entrevistas virtuales; a las herramientas de inteligencia artificial generativa disponibles entre 2023 y 2026, y '
  'al período 2025-2027, que se comparará con la etapa anterior a la pandemia (hasta 2019) y con la pandemia y la pospandemia '
  '(2020-2024).'),
 ('h1', 'Preguntas de investigación'),
 ('h2', 'Pregunta general'),
 ('p',
  '¿Cómo está transformando la inteligencia artificial el aseguramiento y el control de la calidad del software, en particular '
  'el ciclo de pruebas y los roles que desempeñan los profesionales de QA como empleados dentro de las organizaciones?'),
 ('h2', 'Preguntas específicas'),
 ('li', '¿Qué técnicas y herramientas de inteligencia artificial se aplican en cada fase del ciclo de pruebas?'),
 ('li',
  '¿Cómo han cambiado las funciones, las competencias y la carga de trabajo de los profesionales de QA cuando su puesto se '
  'combina con automatización, desarrollo, DevOps, análisis de negocios o gestión de proyectos, en comparación con la etapa '
  'anterior a la pandemia y con la pandemia?'),
 ('li', '¿Qué factores organizacionales, entre ellos la reducción de costos, impulsan la fusión del rol de QA con otros roles?'),
 ('li',
  '¿Cuánto cambian el tiempo del ciclo de desarrollo y pruebas, la cobertura y la calidad del software antes y después de la '
  'inteligencia artificial, y qué riesgos aparecen cuando se usa sin la supervisión de un profesional experto?'),
 ('li',
  '¿Qué recomendaciones permitirían organizar los roles y las tareas de QA con inteligencia artificial sin perder calidad ni '
  'supervisión humana?'),
 ('h1', 'Objetivos'),
 ('h2', 'Objetivo general'),
 ('p',
  'Analizar cómo la inteligencia artificial está transformando el aseguramiento y el control de la calidad del software, en '
  'particular el ciclo de pruebas y los roles de los profesionales de QA como empleados de organizaciones de distintos países, '
  'en el período 2025-2027.'),
 ('h2', 'Objetivos específicos'),
 ('li',
  'Identificar las técnicas y herramientas de inteligencia artificial aplicadas en cada fase del ciclo de pruebas mediante una '
  'revisión sistemática de la literatura.'),
 ('li',
  'Describir los cambios en las funciones, las competencias y la carga de trabajo de los profesionales de QA cuando su puesto '
  'se combina con automatización, desarrollo, DevOps, análisis de negocios o gestión de proyectos, en comparación con la etapa '
  'anterior a la pandemia y con la pandemia.'),
 ('li',
  'Determinar los factores organizacionales, entre ellos la reducción de costos, que impulsan la fusión del rol de QA con otros roles.'),
 ('li',
  'Evaluar, mediante una demostración práctica antes y después de la inteligencia artificial y la percepción de los '
  'profesionales y los líderes de equipo, los efectos en el tiempo del ciclo de desarrollo y pruebas, la cobertura y la '
  'calidad del software, incluidos los riesgos de usarla sin supervisión experta.'),
 ('li',
  'Formular recomendaciones para organizar los roles y las tareas de QA con inteligencia artificial, manteniendo la calidad y la '
  'supervisión humana.'),
 ('h1', 'Justificación'),
 ('h2', 'Importancia'),
 ('p',
  'Las pruebas determinan la calidad del software que usan las personas en los servicios financieros, de salud, de gobierno y de '
  'educación. Comprender cómo la inteligencia artificial y la fusión de roles modifican ese trabajo permite anticipar riesgos '
  'para la calidad y para los profesionales, en un momento en que las empresas adoptan estas herramientas con rapidez.'),
 ('h2', 'Relevancia'),
 ('p',
  'El tema es actual: la inteligencia artificial generativa empezó a usarse de forma masiva en el desarrollo de software a '
  'partir de 2023 y las empresas están redefiniendo sus equipos. Los resultados servirán a los gerentes y líderes de calidad '
  'para tomar decisiones informadas sobre cómo organizar los roles de QA, qué tareas automatizar y dónde mantener el control '
  'humano.'),
 ('h2', 'Novedad'),
 ('p',
  'El estudio une dos líneas que suelen investigarse por separado: la inteligencia artificial aplicada a las pruebas de software '
  '(Hou et al., 2024; Wang et al., 2024) y la economía del trabajo basada en tareas (Acemoglu y Restrepo, 2019). Además, estudia '
  'a los propios profesionales de QA con una muestra internacional, cuando la evidencia sobre el empleo y la inteligencia '
  'artificial se basa sobre todo en datos agregados de Estados Unidos (Acemoglu et al., 2022; Brynjolfsson et al., 2025).'),
 ('h2', 'Aportes'),
 ('p',
  'La investigación aportará una caracterización del ciclo de pruebas tarea por tarea, que muestra qué parte del trabajo de QA '
  'automatiza la inteligencia artificial, qué parte cambia y qué parte nueva aparece; evidencia sobre las competencias y la '
  'carga de trabajo de los profesionales; y recomendaciones prácticas para empresas, profesionales e instituciones de '
  'formación.'),
 ('h2', 'Motivos'),
 ('p',
  'La autora trabaja en el área de QA manual y de automatización, y vive de primera mano la fusión de roles que describe este '
  'estudio.'),
 ('p',
  'En noviembre de 2024 presentó en la Escuela de Economía de la Facultad de Ciencias Económicas y Sociales de la Universidad '
  'Autónoma de Santo Domingo su tesis de la Maestría en Negocios y Relaciones Económicas Internacionales, titulada *Análisis del '
  'efecto de la innovación en los cambios operativos de las empresas de Tecnología de Información y Comunicación (TIC) '
  'internacionales postpandemia, período 2022-2024* (Concepción Cuevas, 2024). Ese estudio analizó, mediante una encuesta a '
  'profesionales de empresas TIC internacionales, cómo la pandemia de COVID-19 aceleró la transformación digital y obligó a '
  'las empresas a cambiar su forma de operar. Concluyó que las empresas que invirtieron en innovación ganaron agilidad '
  'operativa y capacidad de respuesta, que el trabajo híbrido y remoto y la automatización de procesos fueron sus principales '
  'estrategias, y que la inteligencia artificial, el aprendizaje automático y la nube ganaban terreno para optimizar los '
  'procesos. También advirtió que la fuerza laboral necesita nuevas competencias digitales para aprovechar esas innovaciones.'),
 ('p',
  'Esta investigación continúa esa línea: pasa de las operaciones de la empresa a los puestos de trabajo, y del período '
  '2022-2024 al período 2025-2027, en el que la inteligencia artificial generativa transforma el aseguramiento y el control de '
  'la calidad del software y los roles de QA.'),
 ('h1', 'Tipo de investigación'),
 ('p',
  'La investigación tiene un enfoque mixto, que combina datos cuantitativos y cualitativos (Hernández-Sampieri y Mendoza Torres, '
  '2018). Su nivel es exploratorio y descriptivo, con un componente correlacional para relacionar la adopción de la inteligencia '
  'artificial con los cambios en los roles. Se usarán una revisión sistemática de la literatura, una encuesta estructurada a '
  'profesionales de QA y entrevistas en profundidad a líderes de equipo y gerentes de calidad.'),
 ('h1', 'Hipótesis'),
 ('p',
  'H1: En las empresas de software, un mayor nivel de adopción de inteligencia artificial en la automatización '
  'de pruebas se asocia con la fusión del rol de QA con otros roles (automatización, desarrollo, DevOps, análisis de negocios o '
  'gestión de proyectos), y con un aumento de la carga de trabajo y '
  'de las competencias exigidas a cada profesional.'),
 ('h2', 'Variables e indicadores'),
 ('tabla',
  [['Variable', 'Indicadores'],
   ['Independiente: nivel de adopción de inteligencia artificial en la automatización de pruebas',
    'Fases del ciclo de pruebas que usan IA; proporción de casos o scripts de prueba generados con IA; frecuencia de uso de las '
    'herramientas; inversión en herramientas de IA.'],
   ['Dependiente: transformación de los roles de QA',
    'Roles combinados en el puesto; número de funciones por puesto; proporción del tiempo dedicado a pruebas manuales, a '
    'automatización y a las tareas del otro rol; horas de trabajo '
    'semanales; competencias exigidas en las ofertas de empleo; percepción de la calidad (defectos que llegan a producción).'],
   ['Control',
    'Tamaño de la empresa; sector; años de experiencia del profesional; metodología de desarrollo (ágil o tradicional).']]),
 ('h1', 'Fuentes de información'),
 ('p',
  'Además de la encuesta y las entrevistas propias, la investigación usará las siguientes fuentes de datos secundarios, todas '
  'incluidas en las referencias.'),
 ('tabla',
  [['Fuente', 'Datos que aporta y uso en el estudio'],
   ['Layoffs.fyi (Lee, s.f.)',
    'Despidos en empresas de tecnología por fecha, empresa y número de empleados. Contexto de la reducción de personal y de la '
    'presión por reducir costos.'],
   ['Occupational Outlook Handbook (U.S. Bureau of Labor Statistics, s.f.)',
    'Funciones, formación, salarios y proyecciones de empleo de desarrolladores, analistas de QA y probadores. Definición y '
    'comparación de los puestos.'],
   ['Ofertas de empleo de QA, QA de automatización, SDET, QA con DevOps y QA con análisis de negocios o gestión de proyectos',
    'Funciones y competencias que piden las empresas en LinkedIn y otros portales de empleo internacionales. Evidencia directa '
    'de la fusión de roles y de la forma de contratar.'],
   ['Work Change Report y Work Trend Index (LinkedIn Economic Graph, 2025; Microsoft y LinkedIn, 2024)',
    'Habilidades que cambian en los perfiles y en las ofertas de LinkedIn; uso de la inteligencia artificial en el trabajo. '
    'Cambios en las competencias y en la forma de contratar.'],
   ['AI Index Report (Maslej et al., 2025)',
    'Proporción de ofertas de empleo que exigen habilidades de inteligencia artificial, por país. Demanda de esas habilidades.'],
   ['Estudios con vacantes, nóminas y currículos (Acemoglu et al., 2022; Brynjolfsson et al., 2025; Hosseini Maasoum y '
    'Lichtinger, 2025)',
    'Efecto de la inteligencia artificial en la contratación, por ocupación y por nivel de experiencia. Comparación con los '
    'resultados de la encuesta.'],
   ['World Quality Report (Capgemini et al., 2023)',
    'Tendencias de la calidad del software, la automatización y la inteligencia artificial en las empresas. Situación del sector '
    'de QA.'],
   ['Developer Survey (Stack Overflow, 2024)',
    'Uso de herramientas de inteligencia artificial por los desarrolladores. Nivel de adopción de la IA.'],
   ['The Future of Jobs Report (World Economic Forum, 2023, 2025)',
    'Empleos y habilidades que crecen o disminuyen. Cambios en las competencias exigidas.'],
   ['ISO 9000 e ISTQB (International Organization for Standardization, 2015; International Software Testing Qualifications '
    'Board, 2023)',
    'Definiciones de aseguramiento de la calidad, control de la calidad y pruebas. Marco conceptual de los roles.']])]

MARCO_TEORICO = [
 ('h2', 'Antecedentes'),
 ('p',
  'Los antecedentes de esta investigación se agrupan en tres líneas: la inteligencia artificial aplicada a las pruebas de '
  'software, el efecto de la inteligencia artificial en el empleo y en los roles, y la transformación de las empresas de '
  'tecnología después de la pandemia.'),
 ('h3', 'La inteligencia artificial en las pruebas de software'),
 ('p',
  'Antes de los modelos de lenguaje, Garousi y Mäntylä (2016) revisaron la literatura académica y la literatura gris sobre '
  'cuándo y qué automatizar en las pruebas, y concluyeron que la decisión depende de factores del sistema bajo prueba, de las '
  'propias pruebas, de las herramientas y de las personas y la organización. Con la llegada de los grandes modelos de '
  'lenguaje, Fan et al. (2023) y Hou et al. (2024) revisaron su uso en la ingeniería de software y señalaron las pruebas como '
  'una de sus áreas de aplicación más activas, junto con problemas abiertos como las respuestas incorrectas. Wang et al. '
  '(2024) se centraron en las pruebas y clasificaron los estudios según la tarea: la generación de pruebas unitarias, de '
  'entradas y de oráculos de prueba, la depuración y la reparación de programas.'),
 ('p',
  'Los estudios empíricos muestran resultados prometedores, pero con límites. Schäfer et al. (2024) generaron pruebas '
  'unitarias para paquetes de JavaScript con un modelo de lenguaje y obtuvieron una cobertura competitiva con la de las '
  'herramientas tradicionales; Lemieux et al. (2023) usaron un modelo de lenguaje para que una herramienta de generación de '
  'pruebas saliera de las mesetas de cobertura, y Alshahwan et al. (2024) aplicaron en Meta una herramienta que mejora pruebas '
  'existentes con modelos de lenguaje, descarta las que no compilan o no aumentan la cobertura y deja la decisión final a los '
  'ingenieros. En los tres casos la revisión humana sigue siendo necesaria.'),
 ('h3', 'La inteligencia artificial, el empleo y los roles'),
 ('p',
  'Acemoglu y Restrepo (2019) explicaron la automatización como un proceso que desplaza unas tareas y crea otras, lo que '
  'cambia el contenido de cada puesto. Con datos de vacantes en línea, Acemoglu et al. (2022) observaron que las empresas '
  'expuestas a la inteligencia artificial cambian las habilidades que piden, y Eloundou et al. (2024) estimaron que una parte '
  'importante de las tareas de las ocupaciones de información y programación está expuesta a los modelos de lenguaje. '
  'Brynjolfsson et al. (2023) midieron en un centro de atención al cliente que un asistente de inteligencia artificial '
  'generativa aumentó la productividad, sobre todo la de los trabajadores con menos experiencia, mientras que Brynjolfsson et '
  'al. (2025) y Hosseini Maasoum y Lichtinger (2025) encontraron que la contratación de jóvenes y de personal junior se '
  'reduce en las ocupaciones y las empresas más expuestas.'),
 ('h3', 'La transformación de las empresas de tecnología después de la pandemia'),
 ('p',
  'El antecedente más cercano es la tesis de maestría de Concepción Cuevas (2024), que analizó, mediante una encuesta a '
  'profesionales de empresas TIC internacionales, el efecto de la innovación en sus cambios operativos en la pospandemia '
  '(2022-2024). Encontró que el trabajo híbrido y remoto y la automatización de procesos fueron las principales estrategias '
  'de innovación, que la inteligencia artificial, el aprendizaje automático y la nube ganaban terreno para optimizar los '
  'procesos, y que la fuerza laboral necesita nuevas competencias digitales. Esta investigación parte de esos hallazgos y se '
  'concentra en los puestos de QA.'),
 ('h2', 'Marco conceptual'),
 ('p',
  '*Aseguramiento de la calidad (QA).* Parte de la gestión de la calidad orientada a proporcionar confianza en que se '
  'cumplirán los requisitos de la calidad (International Organization for Standardization, 2015). En el software abarca los '
  'procesos de todo el ciclo de desarrollo, no solo las pruebas (International Software Testing Qualifications Board, 2023).'),
 ('p',
  '*Control de la calidad (QC).* Parte de la gestión de la calidad orientada al cumplimiento de los requisitos de la calidad '
  '(International Organization for Standardization, 2015). En el software se realiza sobre todo mediante pruebas que '
  'verifican el producto.'),
 ('p',
  '*Ciclo de vida del desarrollo de software (SDLC).* Conjunto de procesos por los que pasa un sistema de software desde su '
  'concepción hasta su retiro, como los requisitos, el diseño, la construcción, las pruebas, el despliegue y el '
  'mantenimiento (International Organization for Standardization, 2017).'),
 ('p',
  '*Ciclo de vida de las pruebas de software (STLC).* Proceso de pruebas con fases propias: la planificación, el análisis y '
  'el diseño, la implementación y la ejecución, la evaluación de los resultados y el cierre (International Organization for '
  'Standardization, 2022; International Software Testing Qualifications Board, 2023).'),
 ('p',
  '*Automatización de pruebas.* Uso de herramientas de software para ejecutar pruebas, comparar los resultados obtenidos con '
  'los esperados e informar de ellos con menos intervención manual (International Software Testing Qualifications Board, '
  '2023).'),
 ('p',
  '*Inteligencia artificial generativa y modelos de lenguaje.* Sistemas entrenados con grandes volúmenes de texto y de código '
  'que generan contenido nuevo a partir de instrucciones; en la ingeniería de software producen código, pruebas y '
  'documentación (Fan et al., 2023; Hou et al., 2024).'),
 ('p',
  '*Scrum.* Marco de trabajo ágil en el que un equipo entrega valor en ciclos cortos llamados sprints, con tres '
  'responsabilidades: el dueño del producto, el Scrum Master y los desarrolladores (Schwaber y Sutherland, 2020).'),
 ('p',
  '*DevOps.* Conjunto de prácticas técnicas, de gestión y culturales que unen el desarrollo y las operaciones para entregar '
  'software con frecuencia y de forma confiable, mediante la integración y la entrega continuas (Forsgren et al., 2018).'),
 ('p',
  '*Ingeniero de desarrollo en pruebas (SDET).* Profesional que combina la programación y las pruebas: diseña y construye '
  'pruebas automatizadas y herramientas para probar (Page et al., 2008; Whittaker et al., 2012).'),
 ('p',
  '*Análisis de negocios.* Práctica de habilitar el cambio en una organización definiendo sus necesidades y recomendando '
  'soluciones que aporten valor (International Institute of Business Analysis, 2015).'),
 ('p',
  '*Gestión de proyectos.* Aplicación de conocimientos, habilidades, herramientas y técnicas a las actividades de un proyecto '
  'para cumplir sus requisitos (Project Management Institute, 2021).'),
 ('p',
  '*Fusión de roles.* En este estudio, asignación a un mismo puesto de las tareas de dos o más roles que antes estaban '
  'separados, como QA y automatización, desarrollo, DevOps, análisis de negocios o gestión de proyectos. Se interpreta como '
  'una reorganización de tareas en el sentido de Acemoglu y Restrepo (2019).'),
]

HIPOTESIS_SECCION = [
 ('p',
  'Como el estudio tiene un componente correlacional y una demostración práctica, se plantean dos hipótesis de trabajo con '
  'sus hipótesis nulas: la primera, sobre la relación entre la adopción de la inteligencia artificial y la transformación de '
  'los roles de QA; la segunda, sobre el efecto de la inteligencia artificial en el ciclo de desarrollo y pruebas '
  '(Hernández-Sampieri y Mendoza Torres, 2018).'),
 ('p',
  'H1: En las empresas de software, un mayor nivel de adopción de inteligencia artificial en la automatización de pruebas se '
  'asocia con la fusión del rol de QA con otros roles (automatización, desarrollo, DevOps, análisis de negocios o gestión de '
  'proyectos), y con un aumento de la carga de trabajo y de las competencias exigidas a cada profesional.'),
 ('p',
  'H01: En las empresas de software, el nivel de adopción de inteligencia artificial en la automatización de pruebas no se '
  'asocia con la fusión del rol de QA con otros roles ni con cambios en la carga de trabajo y en las competencias exigidas a '
  'cada profesional.'),
 ('p',
  'H2: En la demostración práctica, el ciclo de desarrollo y pruebas después de la inteligencia artificial tarda menos y cubre '
  'más requisitos que el ciclo antes de la inteligencia artificial; sin la revisión de un profesional experto, deja escapar '
  'más defectos que con ella.'),
 ('p',
  'H02: En la demostración práctica, el ciclo después de la inteligencia artificial no difiere del ciclo antes de ella en '
  'tiempo ni en cobertura de requisitos, y la revisión experta no cambia el número de defectos que escapan.'),
 ('p', 'Las variables de las hipótesis se operacionalizan en la sección VI (Tabla 3).'),
]

# Capítulos del modelo que se desarrollarán en los avances siguientes.
EN_PROCESO = {
 'IX. Metodología y técnicas de investigación':
  'el enfoque, el alcance y el diseño de la investigación; la población y la muestra; las técnicas e instrumentos (revisión '
  'sistemática de la literatura, encuesta y entrevistas); el protocolo de la demostración práctica antes y después de la '
  'inteligencia artificial; el plan de análisis de los datos y las consideraciones éticas',
 'X. Esquema temático (índice tentativo)': 'el índice tentativo de la tesis, organizado en capítulos a partir de los objetivos',
 'XI. Cronograma': 'las actividades de cada etapa de la investigación y su duración',
 'XII. Presupuesto': 'los recursos humanos, técnicos y materiales, sus costos y la fuente de financiamiento',
 'XIV. Anexos': 'el cuestionario de la encuesta, la guía de entrevista y los demás instrumentos',
}

REFERENCIAS = ['Acemoglu, D., Autor, D., Hazell, J., y Restrepo, P. (2022). Artificial intelligence and jobs: Evidence from online vacancies. '
 '*Journal of Labor Economics, 40*(S1), S293–S340. https://doi.org/10.1086/718327',
 'Acemoglu, D., y Restrepo, P. (2019). Automation and new tasks: How technology displaces and reinstates labor. *Journal of '
 'Economic Perspectives, 33*(2), 3–30. https://doi.org/10.1257/jep.33.2.3',
 'Alshahwan, N., Chheda, J., Finogenova, A., Gokkaya, B., Harman, M., Harper, I., Marginean, A., Sengupta, S., y Wang, E. '
 '(2024). Automated unit test improvement using large language models at Meta. En *Companion Proceedings of the 32nd ACM '
 'International Conference on the Foundations of Software Engineering* (pp. 185–196). Association for Computing Machinery. '
 'https://doi.org/10.1145/3663529.3663839',
 'Brynjolfsson, E., Chandar, B., y Chen, R. (2025). *Canaries in the coal mine? Six facts about the recent employment effects of '
 'artificial intelligence* [Documento de trabajo]. Stanford Digital Economy Lab. '
 'https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine/',
 'Brynjolfsson, E., Li, D., y Raymond, L. R. (2023). *Generative AI at work* (NBER Working Paper No. 31161). National Bureau of '
 'Economic Research. https://doi.org/10.3386/w31161',
 'Capgemini, Sogeti, y OpenText. (2023). *World Quality Report 2023-24* (15.ª ed.). '
 'https://www.capgemini.com/insights/research-library/world-quality-report-2023-24/',
 'Concepción Cuevas, M. J. (2024). *Análisis del efecto de la innovación en los cambios operativos de las empresas de Tecnología '
 'de Información y Comunicación (TIC) internacionales postpandemia, período 2022-2024* [Tesis de maestría no publicada]. '
 'Universidad Autónoma de Santo Domingo.',
 'Eloundou, T., Manning, S., Mishkin, P., y Rock, D. (2024). GPTs are GPTs: Labor market impact potential of LLMs. *Science, '
 '384*(6702), 1306–1308. https://doi.org/10.1126/science.adj0998',
 'Fan, A., Gokkaya, B., Harman, M., Lyubarskiy, M., Sengupta, S., Yoo, S., y Zhang, J. M. (2023). Large language models for '
 'software engineering: Survey and open problems. En *2023 IEEE/ACM International Conference on Software Engineering: Future of '
 'Software Engineering (ICSE-FoSE)* (pp. 31–53). IEEE. https://doi.org/10.1109/ICSE-FoSE59343.2023.00008',
 'Forsgren, N., Humble, J., y Kim, G. (2018). *Accelerate: The science of lean software and DevOps: Building and scaling high '
 'performing technology organizations*. IT Revolution Press.',
 'Garousi, V., y Mäntylä, M. V. (2016). When and what to automate in software testing? A multi-vocal literature review. '
 '*Information and Software Technology, 76*, 92–117. https://doi.org/10.1016/j.infsof.2016.04.015',
 'Hernández-Sampieri, R., y Mendoza Torres, C. P. (2018). *Metodología de la investigación: Las rutas cuantitativa, cualitativa '
 'y mixta*. McGraw-Hill Interamericana.',
 'Hosseini Maasoum, S. M., y Lichtinger, G. (2025). *Generative AI as seniority-biased technological change: Evidence from U.S. '
 'résumé and job posting data* [Documento de trabajo]. SSRN. https://doi.org/10.2139/ssrn.5425555',
 'Hou, X., Zhao, Y., Liu, Y., Yang, Z., Wang, K., Li, L., Luo, X., Lo, D., Grundy, J., y Wang, H. (2024). Large language models '
 'for software engineering: A systematic literature review. *ACM Transactions on Software Engineering and Methodology, 33*(8), '
 'Artículo 220. https://doi.org/10.1145/3695988',
 'International Institute of Business Analysis. (2015). *A guide to the business analysis body of knowledge (BABOK guide)* (3.ª '
 'ed.).',
 'International Organization for Standardization. (2015). *Quality management systems — Fundamentals and vocabulary* (ISO '
 '9000:2015).',
 'International Organization for Standardization. (2017). *Systems and software engineering — Software life cycle processes* '
 '(ISO/IEC/IEEE 12207:2017).',
 'International Organization for Standardization. (2022). *Software and systems engineering — Software testing — Part 1: General '
 'concepts* (ISO/IEC/IEEE 29119-1:2022).',
 'International Software Testing Qualifications Board. (2023). *Certified Tester Foundation Level syllabus* (versión 4.0). '
 'https://www.istqb.org/',
 'Lee, R. (s.f.). *Layoffs.fyi: Tech layoff tracker*. Recuperado el 28 de noviembre de 2026, de https://layoffs.fyi/',
 'Lemieux, C., Inala, J. P., Lahiri, S. K., y Sen, S. (2023). CodaMosa: Escaping coverage plateaus in test generation with '
 'pre-trained large language models. En *2023 IEEE/ACM 45th International Conference on Software Engineering (ICSE)* (pp. '
 '919–931). IEEE. https://doi.org/10.1109/ICSE48619.2023.00085',
 'LinkedIn Economic Graph. (2025). *Work change report: AI is coming to work*. '
 'https://economicgraph.linkedin.com/research/work-change-report',
 'Maslej, N., Fattorini, L., Perrault, R., Gil, Y., Parli, V., Kariuki, N., Capstick, E., Reuel, A., Brynjolfsson, E., '
 'Etchemendy, J., Ligett, K., Lyons, T., Manyika, J., Niebles, J. C., Shoham, Y., Wald, R., Walsh, T., Hamrah, A., Santarlasci, '
 'L., . . . Oak, S. (2025). *Artificial Intelligence Index report 2025*. arXiv. https://doi.org/10.48550/arXiv.2504.07139',
 'Microsoft y LinkedIn. (2024). *2024 Work Trend Index annual report: AI at work is here. Now comes the hard part*. '
 'https://www.microsoft.com/en-us/worklab/work-trend-index/ai-at-work-is-here-now-comes-the-hard-part',
 'Myers, G. J., Sandler, C., y Badgett, T. (2011). *The art of software testing* (3.ª ed.). John Wiley & Sons.',
 'Page, A., Johnston, K., y Rollison, B. (2008). *How we test software at Microsoft*. Microsoft Press.',
 'Project Management Institute. (2021). *A guide to the project management body of knowledge (PMBOK guide) and the standard for '
 'project management* (7.ª ed.).',
 'Schäfer, M., Nadi, S., Eghbali, A., y Tip, F. (2024). An empirical evaluation of using large language models for automated '
 'unit test generation. *IEEE Transactions on Software Engineering, 50*(1), 85–105. https://doi.org/10.1109/TSE.2023.3334955',
 'Schwaber, K., y Sutherland, J. (2020). *The Scrum guide: The definitive guide to Scrum: The rules of the game*. '
 'https://scrumguides.org/scrum-guide.html',
 'Stack Overflow. (2024). *2024 Developer Survey*. https://survey.stackoverflow.co/2024/',
 'U.S. Bureau of Labor Statistics. (s.f.). Software developers, quality assurance analysts, and testers. En *Occupational '
 'outlook handbook*. Recuperado el 28 de noviembre de 2026, de '
 'https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm',
 'Wang, J., Huang, Y., Chen, C., Liu, Z., Wang, S., y Wang, Q. (2024). Software testing with large language models: Survey, '
 'landscape, and vision. *IEEE Transactions on Software Engineering, 50*(4), 911–936. https://doi.org/10.1109/TSE.2024.3368208',
 'Whittaker, J. A., Arbon, J., y Carollo, J. (2012). *How Google tests software*. Addison-Wesley.',
 'World Economic Forum. (2023). *The future of jobs report 2023*. '
 'https://www.weforum.org/publications/the-future-of-jobs-report-2023/',
 'World Economic Forum. (2025). *The future of jobs report 2025*. '
 'https://www.weforum.org/publications/the-future-of-jobs-report-2025/']
