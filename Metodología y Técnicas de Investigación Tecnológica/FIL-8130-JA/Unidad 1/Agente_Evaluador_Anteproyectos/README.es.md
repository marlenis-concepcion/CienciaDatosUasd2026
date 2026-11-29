# HIPATIA · Agente evaluador de anteproyectos de tesis · APA 7 + IA

[English](README.md) · **Español**

**Asignatura:** Metodología y Técnicas de Investigación Tecnológica · FIL-8130-JA · Maestría en Ciencia de Datos · UASD
**Unidad 1:** Conceptos fundamentales sobre metodología de la investigación científica

**HIPATIA** significa *Herramienta Inteligente de Preevaluación de Anteproyectos de Tesis con IA y APA 7*. Lleva el nombre de Hipatia de Alejandría (c. 370–415), matemática, astrónoma y maestra en la Biblioteca de Alejandría.

El agente revisa un anteproyecto de tesis y devuelve un informe con una nota estimada, la calificación de cada criterio de la rúbrica y una lista de correcciones concretas. Funciona **en español o en inglés**: usted elige el idioma de la interfaz y del informe, y el agente reconoce anteproyectos escritos en cualquiera de los dos.

Combina tres revisiones y arma sola la lista de referencias:

1. **Estructura:** comprueba que estén las secciones del esquema y revisa los objetivos (verbo en infinitivo, verbos medibles y cantidad), las preguntas y el título.
2. **Normas APA 7.ª edición, con reglas automáticas:** revisa referencias, citas en el texto y, en documentos Word, el formato. Cada hallazgo indica el párrafo donde está y cómo corregirlo.
3. **Calidad y coherencia, con IA (Claude):**
   - califica cada criterio de 1 a 4 citando una frase del documento como evidencia;
   - valora la coherencia entre problema, preguntas, objetivos y metodología;
   - señala problemas de APA que una regla no puede ver.
4. **Referencias APA 7 automáticas, como Zotero pero sin escribir nada:** busca cada obra en Crossref y doi.org y redacta la lista en APA 7 con los datos oficiales (vea [Referencias APA 7 automáticas](#referencias-apa-7-automáticas)).

La nota es formativa: sirve para mejorar el documento antes de entregarlo y no sustituye la evaluación del docente.

> **¿No quiere instalar nada?** [AGENT_PROMPT.es.md](AGENT_PROMPT.es.md) contiene el agente completo como instrucciones: péguelo en Claude, ChatGPT u otro asistente, adjunte el anteproyecto y obtendrá la misma revisión (versión en inglés: [AGENT_PROMPT.md](AGENT_PROMPT.md)).

## Integrantes del grupo

| Integrante | Responsabilidad en el grupo |
|---|---|
| Marlenis Judith Concepción Cuevas | Diseño, desarrollo y pruebas del agente de IA para evaluar anteproyectos; explicación en clase. En la exposición: ejemplos de validación por la práctica, conclusiones y cierre |
| Oscarina Brazoban Soriano | Organización y distribución de los temas de la exposición grupal. En la exposición: la ciencia como proceso |
| Laudys Jerusi Zapata | Organización y distribución de los temas de la exposición grupal. En la exposición: introducción y la ciencia como resultado |
| Manuel Mañaná | Formato, diseño y unificación de la presentación grupal. En la exposición: relación entre ciencia como resultado y como proceso |
| Kendy Báez Santos | Exposición: estructura de la ciencia |
| Marlin García Guillén | Exposición: funciones de la ciencia |
| Lennen Santos Mejía | Exposición: función social y práctica de la ciencia |
| Dahianna Vargas | Exposición: el problema de la validez del conocimiento científico |
| Kimberly Pereyra | Exposición: la práctica como criterio de veracidad |

Según el acuerdo del grupo, cada integrante desarrolla y entrega su propio anteproyecto. Todos pueden usar el agente para revisar el suyo.

## Inicio rápido (Windows, macOS o Linux)

### 1. Obtener el código

Con Git:

```sh
git clone https://github.com/marlenis-concepcion/CienciaDatosUasd2026.git
cd "CienciaDatosUasd2026/Metodología y Técnicas de Investigación Tecnológica/FIL-8130-JA/Unidad 1/Agente_Evaluador_Anteproyectos"
```

Sin Git: en la página del repositorio, **Code → Download ZIP**, descomprima y abra una terminal en la carpeta `Agente_Evaluador_Anteproyectos`.

### 2. Iniciar el agente

Necesita **Python 3.10 o posterior** ([python.org/downloads](https://www.python.org/downloads/); en Windows marque «Add python.exe to PATH» al instalar). La misma orden funciona en todos los sistemas:

| Sistema | Orden |
|---|---|
| Windows (PowerShell o CMD) | `py start.py --lang es` |
| macOS | `python3 start.py --lang es` |
| Linux | `python3 start.py --lang es` |

La primera vez crea el entorno `.venv` e instala las dependencias (uno o dos minutos). Luego abre **http://localhost:####** en el navegador. Suba el anteproyecto (`.docx` recomendado) y descargue el informe en Word, HTML o JSON. Para detenerlo, pulse **Ctrl+C** en la terminal.

Opciones útiles:

```sh
py start.py --lang es --test   # instala, ejecuta las pruebas y evalúa los ejemplos, sin abrir la aplicación
py start.py --port ####        # usa otro puerto si el #### está ocupado
```

Sin `--lang es`, la interfaz arranca en inglés; también puede cambiar el idioma desde la aplicación.

### 3. (Opcional) Activar la evaluación con IA

Sin clave de API el agente funciona igual con las reglas de estructura y APA 7. Para añadir la revisión con IA, cree una clave en [console.anthropic.com](https://console.anthropic.com) (cada evaluación tiene un pequeño costo de uso) y configúrela **en la misma terminal** antes de iniciar:

| Sistema | Orden |
|---|---|
| Windows PowerShell | `$env:ANTHROPIC_API_KEY="su-clave"` |
| Windows CMD | `set ANTHROPIC_API_KEY=su-clave` |
| macOS / Linux | `export ANTHROPIC_API_KEY="su-clave"` |

La clave se lee del entorno y nunca se guarda en el proyecto.

### Alternativa: Docker

Con [Docker Desktop](https://www.docker.com/products/docker-desktop/) abierto (o Docker Engine en Linux), desde la carpeta del proyecto:

| Sistema | Iniciar | Detener |
|---|---|---|
| Windows (PowerShell) | `$env:AGENT_LANG="es"; .\open_agent.ps1` | `.\close_agent.ps1` |
| macOS / Linux | `AGENT_LANG=es ./open_agent.sh` | `./close_agent.sh` |

El agente se abre en **http://localhost:####**. Si Windows bloquea el script: `powershell -ExecutionPolicy Bypass -File open_agent.ps1`.

### Línea de comandos

```sh
python -m evaluator mi_anteproyecto.docx --lang es            # con IA si hay ANTHROPIC_API_KEY
python -m evaluator mi_anteproyecto.docx --lang es --no-ai    # solo reglas, sin costo
python -m evaluator *.docx --lang es --out informes           # varios archivos a la vez
python -m evaluator mi_anteproyecto.docx --lang es --references   # además, la lista de referencias APA 7 (Word)
```

Use el Python de `.venv` (`.venv\Scripts\python` en Windows, `.venv/bin/python` en macOS/Linux) o actívelo antes.

### Solución de problemas

| Problema | Solución |
|---|---|
| No se reconoce `python` / `py` | Instale Python 3.10+ y, en Windows, marque «Add python.exe to PATH». |
| macOS dice Python 3.9 | El Python del sistema es antiguo: instale 3.12 desde python.org y ejecute `python3.12 start.py --lang es`. |
| El puerto está ocupado | `start.py --port ####` |
| «No se pudo leer el documento» | Ábralo en Word, «Guardar como» `.docx` y vuelva a subirlo. |
| PowerShell bloquea `.ps1` | `powershell -ExecutionPolicy Bypass -File open_agent.ps1` |
| Falla la instalación por la red | Vuelva a ejecutar la misma orden: retoma donde quedó. |

## Idioma

| Dónde | Cómo elegirlo |
|---|---|
| Aplicación web | Selector **Language / Idioma** arriba en la barra lateral |
| `start.py` | `--lang es` o `--lang en` |
| Línea de comandos | `python -m evaluator archivo.docx --lang es` |
| Docker o cualquier modo | variable de entorno `AGENT_LANG=es` o `AGENT_LANG=en` |

Por defecto: inglés. El **idioma del informe** (lo elige usted) es independiente del **idioma del anteproyecto**, que el agente detecta solo para aplicar las reglas correctas. Por ejemplo:

- **Anteproyectos en español:** «y» entre los dos últimos autores, y la lista se titula «Referencias».
- **Anteproyectos en inglés:** «&» antes del último autor, y la lista se titula «References».

Todos los textos están en [`evaluator/i18n.py`](evaluator/i18n.py); para agregar un idioma basta con añadir sus traducciones ahí.

## Aspecto institucional

La aplicación web se organiza en tres pestañas (📘 Guía, 🔍 Evaluar y 📚 Referencias APA 7), y la guía está dividida en páginas cortas. El encabezado de la UASD queda fijo arriba aunque se baje en la página. Usa el escudo de la UASD y el azul de la universidad (`#203090`, tomado del escudo), con un encabezado de la Vicerrectoría de Investigación y Posgrado. El tema está en [`.streamlit/config.toml`](.streamlit/config.toml) y los logos en [`assets/`](assets/README.md). Para mostrar el logo de la Vicerrectoría junto al escudo, guárdelo como `assets/vrip_logo.png`. La aplicación indica que es un proyecto estudiantil y no un servicio oficial de la UASD.

## Referencias APA 7 automáticas

Mucha gente usa **Zotero** para armar las referencias. HIPATIA lo hace sola, sin que nadie tenga que escribirlas:

1. Lee las referencias y las citas del anteproyecto.
2. **Referencias con DOI:** descarga el registro oficial de doi.org.
3. **Referencias sin DOI:** las busca en **Crossref**, el registro oficial de los DOI que también usa Zotero. Solo acepta un resultado si coinciden el primer autor y el año.
4. **Citas sin referencia:** sugiere la obra, marcada «sugerida: verifíquela».
5. Redacta cada referencia en APA 7 con los datos oficiales y señala lo que no coincide con lo que escribió el estudiante (año, páginas, «et al.»).

| Estado | Significado |
|---|---|
| ✅ verificada por DOI | El DOI escrito en el anteproyecto lleva al registro oficial |
| 🔎 encontrada en Crossref | No tenía DOI; Crossref la encontró con el mismo autor y año |
| 💡 sugerida | Está citada en el texto pero falta en la lista; confírmela antes de añadirla |
| ⚠️ no encontrada | Los libros, leyes, páginas web e informes a menudo no tienen DOI; se deja como está escrita |

El formato sigue APA 7:

- hasta 20 autores, y desde 21 los primeros 19, «. . .» y el último;
- «y» o «&» según el idioma;
- cursiva en la revista y el volumen, o en el título del libro;
- «(2.ª ed.)» para las ediciones;
- «En» más los editores para los capítulos;
- autor institucional cuando no hay autor personal;
- el DOI como `https://doi.org/…`, sin punto final.

Se descarga en Word (título «Referencias» centrado, doble espacio y sangría francesa de 1.27 cm) o en texto. Si el registro oficial pone mayúscula en todas las palabras de un título, cámbielo a mayúscula solo al inicio.

**Para quienes usan Zotero:** en Zotero, **Archivo → Exportar biblioteca → CSL JSON**, y suba el archivo en la pestaña 📚. Cada elemento se convierte en una referencia APA 7. Para probarlo, use [`examples/zotero_export_example.json`](examples/zotero_export_example.json) o [`examples/zotero_export_qa_automation.json`](examples/zotero_export_qa_automation.json) (pruebas de software, automatización de QA e IA).

**Qué necesita:** internet, pero no IA ni clave de API, así que no cuesta nada y nunca inventa una referencia. A Crossref solo se envía el texto de cada referencia y, para las citas sin referencia, el autor, el año y un fragmento breve del párrafo. El código está en [`evaluator/bibliography.py`](evaluator/bibliography.py).

## Qué revisa de APA 7

| Área | Reglas |
|---|---|
| Referencias | Orden autor-fecha; «et al.» prohibido en la lista (hasta 20 autores); iniciales en lugar de nombres completos; cursiva en el título del libro o en la revista y el volumen (solo .docx); DOI como `https://doi.org/…`; sin «Recuperado de»; sin punto tras la URL; «y»/«&» según el idioma del anteproyecto; orden alfabético; duplicados; título de la lista; fuentes no académicas; cantidad mínima y actualidad (configurables) |
| Citas en el texto | Citas parentéticas y narrativas, incluidas las múltiples con «;», los apellidos compuestos y los autores corporativos; cada cita con su referencia (apellido y año) y cada referencia citada; «et al.» desde 3 autores y nunca con 2; sin «&» en citas narrativas; citas textuales con página; citas de 40 palabras o más en bloque |
| Formato (solo .docx) | Fuente aceptada por APA (Times New Roman 12, Calibri 11, Arial 11, Georgia 11…), interlineado doble, márgenes de 2.54 cm, sangría de 1.27 cm, sangría francesa en referencias y número de página |

El **puntaje APA** combina 40 % referencias bien formadas, 40 % citas emparejadas con su referencia (y referencias citadas) y 20 % formato. En PDF o texto plano no se puede leer el formato, así que su peso se reparte entre las otras dos partes.

## Rúbrica

[`evaluator/rubric.json`](evaluator/rubric.json) define:

- los criterios, sus pesos (deben sumar 100) y la escala de 1 a 4;
- las secciones del esquema, con sus nombres alternativos en los dos idiomas;
- los umbrales: palabras del título, número de objetivos, referencias mínimas y años de actualidad.

Los textos pueden ser cadenas simples o `{"en": …, "es": …}`.

La rúbrica incluida sigue el **«Modelo para la formulación de anteproyecto de tesis para maestrías en tecnología»** del Mtro. José Ml. Amado. Sus secciones obligatorias son:

- Portada, resumen y tema.
- I. Planteamiento del problema y II. Formulación del problema (interrogantes a responder).
- III. Objetivos y IV. Contexto e importancia.
- V. Alcances y límites y VI. Operacionalización de las variables.
- VII. Marco teórico de referencia y IX. Metodología y técnicas de investigación.
- X. Esquema temático, XI. Cronograma y XII. Presupuesto.
- XIII. Bibliografía preliminar.

VIII. Hipótesis (si se requiere) y XIV. Anexos son opcionales. Los títulos se reconocen con o sin números romanos y en mayúsculas o no. Si el profesor comparte los «Criterios de Evaluación Anteproyecto», copie sus pesos en ese archivo o cargue otra rúbrica en la aplicación.

Cada criterio aporta *peso × nivel ÷ 4* puntos. El criterio APA lo califican las reglas automáticas. Si falta una sección obligatoria, su criterio queda en nivel 1, aunque la IA opine otra cosa.

## Cómo funciona

```text
anteproyecto (.docx / .pdf / .txt)
        │
        ▼
reader.py ──► párrafos numerados [P1…Pn] + formato del documento + idioma detectado
        │
        ├─► structure.py ─► secciones del esquema, objetivos, preguntas, título
        ├─► apa.py ───────► referencias, citas ↔ referencias, formato  ─► puntaje APA
        ├─► ai.py ────────► Claude califica cada criterio con evidencia
        │                   (salida estructurada y validada con Pydantic)
        └─► bibliography.py ► lista de referencias APA 7 desde Crossref / doi.org o Zotero (a pedido)
        │
        ▼
agent.py ──► nota = Σ peso × nivel ÷ 4
        │
        ▼
report.py ──► informe HTML · Word · JSON, en el idioma elegido (i18n.py)
```

Sobre la evaluación con IA:

- **Modelo:** usa `claude-opus-5-5` mediante el SDK oficial de Anthropic, con salida estructurada para que la respuesta siempre tenga el formato esperado.
- **Respaldo:** si el modelo declina la solicitud, la API la reintenta con su modelo de respaldo.
- **Configuración:** las variables `AGENT_MODEL` y `AGENT_EFFORT` cambian el modelo y el nivel de esfuerzo.
- **Seguridad:** el texto del anteproyecto se trata como material a evaluar, nunca como instrucciones.
- **Privacidad:** el documento se envía a la API de Anthropic solo cuando la evaluación con IA está activada.

## Buenas prácticas de desarrollo

| Principio | Cómo se aplica |
|---|---|
| **SOLID · Responsabilidad única** | Cada módulo hace una cosa: `reader` lee, `structure` revisa secciones, `apa` aplica APA 7, `ai` llama a Claude, `bibliography` arma la lista de referencias, `agent` orquesta, `report` presenta e `i18n` guarda los textos. |
| **SOLID · Abierto/cerrado** | Las reglas de referencias APA son una tabla (`REFERENCE_RULES`): una regla nueva es una entrada más, sin modificar la función que las aplica. La rúbrica, el esquema y los textos de cada idioma son datos, no código. |
| **SOLID · Inversión de dependencias** | `agent.evaluate(..., client=...)` recibe el cliente de IA, y `bibliography.from_proposal(..., get=...)` recibe la función HTTP, así que las pruebas usan simulaciones sin llamar a la API ni a internet. |
| **DRY** | Severidades, categorías, validación de la rúbrica, nombres de nivel y todos los textos en ambos idiomas se definen una sola vez; la aplicación web, la línea de comandos y los informes los reutilizan. |
| **KISS** | Reglas legibles con expresiones regulares y funciones cortas; sin bases de datos ni servicios extra; una sola llamada a la IA con salida estructurada; un inicio rápido que solo usa la biblioteca estándar. Sin clave de API el agente sigue funcionando con las reglas. |

## Pruebas

```sh
python -m pytest -q tests       # o bien: python start.py --test
```

Las 45 pruebas cubren las reglas APA y la estructura en ambos idiomas, la configuración de idioma, los informes, la evaluación con IA mediante un cliente simulado (sin costo ni clave) y las referencias automáticas con respuestas simuladas de Crossref (sin internet).

`examples/` genera cuatro anteproyectos, uno correcto y uno con errores en cada idioma:

- los correctos obtienen 100 en APA y 0 errores;
- en los que tienen errores sembrados, el agente debe detectar los 20 tipos de error que contienen.

## Exposición grupal

La parte de la exposición a cargo de Marlenis está en [`../Exposicion`](../Exposicion): validación por la práctica con cuatro casos, conclusiones generales y cierre, con referencias en APA 7.

## Limitaciones

- **Formato en PDF:** un PDF no muestra la fuente, las sangrías, el interlineado ni las cursivas. Para la revisión completa, use el `.docx`.
- **Citas poco comunes:** las reglas reconocen las formas de cita habituales de APA 7. Una forma muy poco común puede no detectarse; el informe muestra cada cita y cada referencia para verificarlas.
- **Costo de la IA:** la evaluación con IA requiere una clave de la API de Anthropic, y cada evaluación tiene un costo de uso.
