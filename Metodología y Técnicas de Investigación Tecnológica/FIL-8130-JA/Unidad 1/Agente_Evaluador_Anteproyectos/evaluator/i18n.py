"""English and Spanish texts for findings, reports, the CLI and the web app.

Every user-facing sentence lives here, once per language. Add a language by
adding its key to each entry and to LANGUAGES.
"""
from __future__ import annotations

import os

from .models import Finding

LANGUAGES = {"en": "English", "es": "Español"}


def default_language() -> str:
    lang = os.environ.get("AGENT_LANG", "en").lower()[:2]
    return lang if lang in LANGUAGES else "en"


# Findings: rule id -> language -> (message, how to fix it). Placeholders use str.format.
RULES = {
    # --- structure ---
    "missing_section": {
        "en": ("The «{name}» section was not found.", "Add a section titled «{name}» following the proposal outline."),
        "es": ("No se encontró la sección «{name}».", "Agregue un apartado titulado «{name}» según el esquema del anteproyecto.")},
    "empty_section": {
        "en": ("The «{name}» section has a heading but no content.", "Write the content of the section."),
        "es": ("La sección «{name}» tiene título pero no contenido.", "Desarrolle el contenido de la sección.")},
    "long_title": {
        "en": ("The title has {n} words; at most {max} are recommended.", "Remove words that add no information (e.g. «A study on», «An analysis of»)."),
        "es": ("El título tiene {n} palabras; se recomienda un máximo de {max}.", "Elimine palabras que no aporten información (por ejemplo «Estudio sobre», «Análisis de la»).")},
    "missing_general_objective": {
        "en": ("No general objective was identified.", "Add a «General objective» subheading with a single statement."),
        "es": ("No se identificó el objetivo general.", "Incluya un subtítulo «Objetivo general» con un único enunciado.")},
    "objective_count": {
        "en": ("{n} specific objectives were identified; between {min} and {max} are expected.", "Each specific objective should match a stage or result of the study."),
        "es": ("Se identificaron {n} objetivos específicos; se esperan entre {min} y {max}.", "Cada objetivo específico debe corresponder a una etapa o resultado del estudio.")},
    "objective_not_infinitive": {
        "en": ("The objective does not start with an infinitive verb.", "Start with a measurable verb: «To analyze», «To determine», «To design», «To evaluate»…"),
        "es": ("El objetivo no empieza con un verbo en infinitivo.", "Redacte el objetivo con un verbo en infinitivo medible: analizar, determinar, diseñar, evaluar, comparar…")},
    "vague_verb": {
        "en": ("«{verb}» is hard to measure.", "Use an observable verb: identify, determine, estimate, classify, evaluate, design."),
        "es": ("«{verb}» es un verbo difícil de medir.", "Use un verbo observable: identificar, determinar, estimar, clasificar, evaluar, diseñar.")},
    "questions_without_marks": {
        "en": ("The research questions section contains no questions with a question mark.", "Write each research question ending in «?»."),
        "es": ("La sección de preguntas no contiene preguntas formuladas con signos de interrogación.", "Redacte cada pregunta entre «¿» y «?».")},
    # --- references ---
    "list_title": {
        "en": ("APA 7 titles the final list «{expected}», not «{found}».", "Rename it «{expected}» (centered and bold)."),
        "es": ("APA 7 titula la lista final «{expected}», no «{found}».", "Cambie el título a «{expected}» (centrado y en negrita).")},
    "reference_structure": {
        "en": ("The reference does not follow the APA 7 author-date order.", "Use: Author, A. A., & Author, B. B. (year). Title of the work. Source. https://doi.org/…"),
        "es": ("La referencia no sigue el orden autor-fecha de APA 7.", "Use: Apellido, A. A., y Apellido, B. B. (año). Título del trabajo. Fuente. https://doi.org/…")},
    "et_al_in_reference": {
        "en": ("«et al.» is not used in the reference list: APA 7 lists up to 20 authors.", "List every author (up to 20); with 21 or more, the first 19, an ellipsis and the last one."),
        "es": ("En la lista de referencias no se usa «et al.»: APA 7 incluye hasta 20 autores.", "Escriba todos los autores (hasta 20); con 21 o más, los 19 primeros, puntos suspensivos y el último.")},
    "full_first_name": {
        "en": ("The author's first name is spelled out; APA 7 uses initials only.", "Example: «Tinto, V.» instead of «Tinto, Vincent»."),
        "es": ("El nombre del autor aparece completo; APA 7 usa solo las iniciales.", "Ejemplo: «Tinto, V.» en lugar de «Tinto, Vincent».")},
    "connector_es": {
        "en": ("In Spanish-language papers, adapted APA uses «y» between the last two authors.", "Replace «&» with «y» and keep one criterion throughout."),
        "es": ("En trabajos en español, APA adaptada usa «y» entre los dos últimos autores.", "Sustituya «&» por «y» y aplique el mismo criterio en todo el documento.")},
    "connector_en": {
        "en": ("In English, APA 7 uses «&» before the last author in the reference list.", "Replace «and» with «&»: Chen, T., & Guestrin, C. (2016)."),
        "es": ("En inglés, APA 7 usa «&» antes del último autor en la lista de referencias.", "Sustituya «and» por «&»: Chen, T., & Guestrin, C. (2016).")},
    "doi_format": {
        "en": ("The DOI is not in APA 7 format.", "Write the DOI as a link: https://doi.org/10.xxxx/xxxxx"),
        "es": ("El DOI no está en el formato de APA 7.", "Escriba el DOI como enlace: https://doi.org/10.xxxx/xxxxx")},
    "retrieved_from": {
        "en": ("APA 7 dropped «Retrieved from» before URLs (except for content that changes and needs a retrieval date).", "Write only the URL at the end of the reference."),
        "es": ("APA 7 eliminó «Recuperado de» antes de la URL (salvo contenidos que cambian y requieren fecha de consulta).", "Escriba solo la URL al final de la referencia.")},
    "period_after_url": {
        "en": ("No period goes after a DOI or URL.", "Remove the final period."),
        "es": ("No se coloca punto después de un DOI o una URL.", "Elimine el punto final.")},
    "future_year": {
        "en": ("The publication year is later than the current year.", "Check the publication date."),
        "es": ("El año de publicación es posterior al actual.", "Verifique la fecha de publicación.")},
    "non_academic_source": {
        "en": ("The source is not academic (open encyclopedia, blog or homework site).", "Replace it with a peer-reviewed article, a book or an institutional document."),
        "es": ("La fuente no es académica (enciclopedia abierta, blog o repositorio de tareas).", "Sustitúyala por un artículo arbitrado, un libro o un documento institucional.")},
    "no_italics": {
        "en": ("No italic text: APA 7 italicizes the title of a book or report, or the journal name and volume.", "Example: Review of Educational Research, 45(1) → journal name and 45 in italics."),
        "es": ("No hay texto en cursiva: APA 7 pone en cursiva el título del libro o informe, o el nombre de la revista y el volumen.", "Ejemplo: Review of Educational Research, 45(1) → nombre de la revista y 45 en cursiva.")},
    "alphabetical_order": {
        "en": ("The reference list is not in alphabetical order by the first author's surname.", "Sort the entries alphabetically, letter by letter."),
        "es": ("La lista de referencias no está en orden alfabético por el apellido del primer autor.", "Ordene las entradas alfabéticamente (letra por letra).")},
    "duplicate_reference": {
        "en": ("The reference is repeated.", "Delete the duplicate entry."),
        "es": ("La referencia está repetida.", "Elimine la entrada duplicada.")},
    "few_references": {
        "en": ("There are {n} references; at least {min} are expected.", "Broaden the literature review with academic sources."),
        "es": ("Hay {n} referencias; se esperan al menos {min}.", "Amplíe la revisión de la literatura con fuentes académicas.")},
    "recency": {
        "en": ("Only {pct:.0f}% of the references are from {since} or later (at least {min}% expected).", "Add recent studies; keep classic works only when they are essential."),
        "es": ("Solo el {pct:.0f}% de las referencias es de {since} en adelante (se espera al menos {min}%).", "Incorpore estudios recientes; conserve los clásicos solo cuando sean fundamentales.")},
    # --- citations ---
    "citation_without_reference": {
        "en": ("The citation has no matching reference (surname and year) in the list.", "Add the reference or fix the surname or year so they match."),
        "es": ("La cita no tiene una referencia correspondiente (apellido y año) en la lista.", "Agregue la referencia o corrija el apellido o el año para que coincidan.")},
    "et_al_two_authors": {
        "en": ("With one or two authors «et al.» is not used: always cite both surnames.", "Example: (Romero & Ventura, 2020)."),
        "es": ("Con uno o dos autores no se usa «et al.»: se citan siempre ambos apellidos.", "Ejemplo: (Romero y Ventura, 2020).")},
    "missing_et_al": {
        "en": ("With three or more authors, APA 7 uses «et al.» from the first citation.", "Example: (Chawla et al., 2002)."),
        "es": ("Con tres o más autores, APA 7 usa «et al.» desde la primera cita.", "Ejemplo: (Chawla et al., 2002).")},
    "ampersand_narrative": {
        "en": ("«&» is not used in a narrative citation.", "Write «and»: Romero and Ventura (2020)."),
        "es": ("En una cita narrativa no se usa «&».", "Escriba «y»: Romero y Ventura (2020).")},
    "uncited_reference": {
        "en": ("The reference is never cited in the text; APA 7 lists only cited works.", "Cite it where it belongs or remove it from the list."),
        "es": ("La referencia no se cita en el texto; APA 7 solo incluye obras citadas.", "Cítela donde corresponda o elimínela de la lista.")},
    "quote_without_page": {
        "en": ("The direct quotation gives no page (or paragraph) number.", "Add the location: (Tinto, 1975, p. 92)."),
        "es": ("La cita textual no indica la página (o el párrafo).", "Agregue la ubicación: (Tinto, 1975, p. 92).")},
    "long_quote": {
        "en": ("The quotation has {n} words; from 40 words it goes in a block, without quotation marks.", "Set it as a separate paragraph indented 1.27 cm (0.5 in), without quotation marks."),
        "es": ("La cita textual tiene {n} palabras; desde 40 va en bloque, sin comillas.", "Preséntela en un párrafo aparte con sangría de 1.27 cm y sin comillas.")},
    # --- format (Word only) ---
    "font": {
        "en": ("The body font is not one recommended by APA 7 (found: {found}).", "Use Times New Roman 12, Calibri 11, Arial 11 or Georgia 11 throughout."),
        "es": ("La fuente del cuerpo no es una de las recomendadas por APA 7 (se detectó: {found}).", "Use Times New Roman 12, Calibri 11, Arial 11 o Georgia 11 en todo el documento.")},
    "line_spacing": {
        "en": ("The body text is not double-spaced.", "Apply double spacing to the whole document, references included."),
        "es": ("El cuerpo del texto no tiene interlineado doble.", "Aplique interlineado doble a todo el documento, incluidas las referencias.")},
    "paragraph_indent": {
        "en": ("Paragraphs do not have a 1.27 cm (0.5 in) first-line indent.", "Set a «First line» special indent of 1.27 cm (0.5 in) for body paragraphs."),
        "es": ("Los párrafos no tienen sangría de primera línea de 1.27 cm.", "Configure sangría especial «Primera línea» de 1.27 cm en los párrafos del cuerpo.")},
    "margins": {
        "en": ("Margins are not 2.54 cm (1 in) on every side: {detail}.", "Set 2.54 cm (1 in) margins on all four sides."),
        "es": ("Los márgenes no son de 2.54 cm (1 pulgada) por lado: {detail}.", "Configure márgenes de 2.54 cm en los cuatro lados.")},
    "page_number": {
        "en": ("No page number was found in the header.", "Insert the page number in the top right corner, starting on the title page."),
        "es": ("No se encontró el número de página en el encabezado.", "Inserte el número de página en la esquina superior derecha, desde la portada.")},
    "hanging_indent": {
        "en": ("References do not have a hanging indent.", "Apply a 1.27 cm (0.5 in) «Hanging» special indent to the reference list."),
        "es": ("Las referencias no tienen sangría francesa.", "Aplique sangría especial «Francesa» de 1.27 cm a la lista de referencias.")},
    "justified_text": {
        "en": ("The text is justified; APA 7 recommends left alignment (ragged right edge).", "Unless your institution requires justified text, align left."),
        "es": ("El texto está justificado; APA 7 recomienda alinear a la izquierda (borde derecho irregular).", "Si su institución no exige justificar, alinee a la izquierda.")},
}

# Interface and report texts.
TEXTS = {
    "severity.error": {"en": "Error", "es": "Error"},
    "severity.warning": {"en": "Warning", "es": "Advertencia"},
    "severity.suggestion": {"en": "Suggestion", "es": "Sugerencia"},
    "category.structure": {"en": "Structure", "es": "Estructura"},
    "category.references": {"en": "APA references", "es": "Referencias APA"},
    "category.citations": {"en": "APA citations", "es": "Citas APA"},
    "category.format": {"en": "APA format", "es": "Formato APA"},
    "loc.paragraph": {"en": "P{n}", "es": "P{n}"},
    "loc.reference": {"en": "References, entry {n} (P{p})", "es": "Referencias, entrada {n} (P{p})"},
    "loc.references": {"en": "References, entries {a} and {b}", "es": "Referencias, entradas {a} y {b}"},
    "loc.entry": {"en": "References, entry {n}", "es": "Referencias, entrada {n}"},
    "report.title": {"en": "Thesis proposal evaluation", "es": "Evaluación del anteproyecto"},
    "report.method_ai": {"en": "Rubric + APA 7 + AI ({model})", "es": "Rúbrica + APA 7 + IA ({model})"},
    "report.method_rules": {"en": "Rubric + APA 7 (no AI)", "es": "Rúbrica + APA 7 (sin IA)"},
    "report.score": {"en": "Estimated score out of 100", "es": "Nota estimada sobre 100"},
    "report.apa_score": {"en": "APA 7 score", "es": "Puntaje APA 7"},
    "report.apa_parts": {"en": "references {r:.0f} · citations {c:.0f}", "es": "referencias {r:.0f} · citas {c:.0f}"},
    "report.apa_format": {"en": " · format {f:.0f}", "es": " · formato {f:.0f}"},
    "report.errors": {"en": "errors", "es": "errores"},
    "report.warnings": {"en": "warnings · {n} suggestions", "es": "advertencias · {n} sugerencias"},
    "report.summary": {"en": "Overall assessment", "es": "Valoración general"},
    "report.strengths": {"en": "Strengths", "es": "Fortalezas"},
    "report.improvements": {"en": "Priority improvements", "es": "Mejoras prioritarias"},
    "report.coherence": {"en": "Internal coherence · {v}", "es": "Coherencia interna · {v}"},
    "coherence.high": {"en": "high", "es": "alta"},
    "coherence.medium": {"en": "medium", "es": "media"},
    "coherence.low": {"en": "low", "es": "baja"},
    "report.relation": {"en": "Relation", "es": "Relación"},
    "report.assessment": {"en": "Assessment", "es": "Valoración"},
    "report.problem_objectives": {"en": "Problem and objectives", "es": "Problema y objetivos"},
    "report.questions_objectives": {"en": "Questions and objectives", "es": "Preguntas y objetivos"},
    "report.objectives_method": {"en": "Objectives and methodology", "es": "Objetivos y metodología"},
    "report.research_line": {"en": "Research line", "es": "Línea de investigación"},
    "report.ai_apa": {"en": "APA observations from the AI", "es": "Observaciones APA de la IA"},
    "report.location": {"en": "Location", "es": "Ubicación"},
    "report.problem": {"en": "Problem", "es": "Problema"},
    "report.fix": {"en": "How to fix it", "es": "Cómo corregirlo"},
    "report.criteria": {"en": "Score by criterion", "es": "Calificación por criterio"},
    "report.criterion": {"en": "Criterion", "es": "Criterio"},
    "report.level": {"en": "Level", "es": "Nivel"},
    "report.points": {"en": "Points", "es": "Puntos"},
    "report.rationale": {"en": "Rationale", "es": "Justificación"},
    "report.improvement": {"en": "Improvement", "es": "Mejora"},
    "report.not_scored": {"en": "Not scored", "es": "Sin evaluar"},
    "report.structure": {"en": "Proposal structure", "es": "Estructura del anteproyecto"},
    "report.optional": {"en": "optional", "es": "opcional"},
    "report.cover": {"en": "cover page", "es": "portada"},
    "report.findings": {"en": "Structure and APA 7 findings", "es": "Hallazgos de estructura y APA 7"},
    "report.type": {"en": "Type", "es": "Tipo"},
    "report.area": {"en": "Area", "es": "Área"},
    "report.finding": {"en": "Finding", "es": "Hallazgo"},
    "report.no_findings": {"en": "No findings.", "es": "Sin hallazgos."},
    "report.references": {"en": "References and their use in the text", "es": "Referencias y su uso en el texto"},
    "report.reference": {"en": "Reference", "es": "Referencia"},
    "report.cited": {"en": "Cited?", "es": "¿Se cita?"},
    "report.yes": {"en": "Yes", "es": "Sí"},
    "report.no": {"en": "No", "es": "No"},
    "report.no_list": {"en": "The reference list was not found.", "es": "No se encontró la lista de referencias."},
    "report.how": {"en": "How the score is calculated", "es": "Cómo se calcula la nota"},
    "report.how_text": {
        "en": "Each criterion gets a level from 1 to 4 and contributes weight × level ÷ 4 points. The APA criterion is scored by automatic rules: 40% well-formed references, 40% citations matched to a reference (and references cited) and 20% document format (Word only). The AI scores the other criteria, quoting evidence from the document. «P#» is the paragraph number.",
        "es": "Cada criterio recibe un nivel de 1 a 4 y aporta peso × nivel ÷ 4 puntos. El criterio APA se calcula con reglas automáticas: 40% referencias bien formadas, 40% citas emparejadas con su referencia (y referencias citadas) y 20% formato del documento (solo en Word). Los demás criterios los califica la IA citando evidencia del documento. «P#» es el número de párrafo."},
    "report.footer": {
        "en": "Thesis proposal evaluator agent · Research Methodology and Techniques (FIL-8130-JA) · UASD. The score is a formative estimate to improve the document; it does not replace the instructor's assessment.",
        "es": "Agente evaluador de anteproyectos · Metodología y Técnicas de Investigación Tecnológica (FIL-8130-JA) · UASD. La nota es una estimación formativa para mejorar el documento; no sustituye la evaluación del docente."},
    "report.rules_only": {"en": "Only the automatic structure and APA checks are shown.", "es": "Se muestran solo las revisiones automáticas de estructura y APA."},
    "report.document": {"en": "Document", "es": "Documento"},
    "report.date": {"en": "Date", "es": "Fecha"},
    "report.section": {"en": "Section", "es": "Sección"},
    "report.status": {"en": "Status", "es": "Estado"},
    "report.found": {"en": "Found", "es": "Encontrada"},
    "report.missing": {"en": "Missing", "es": "Falta"},
    "report.not_included": {"en": "Not included (optional)", "es": "No incluida (opcional)"},
    "report.no_score": {"en": "Estimated score: not available without AI", "es": "Nota estimada: no disponible sin IA"},
    "report.counts": {"en": "{e} errors, {w} warnings, {s} suggestions", "es": "{e} errores, {w} advertencias, {s} sugerencias"},
    "criterion.apa_rationale": {"en": "Automatic APA score: {score:.1f}/100 ({parts}).", "es": "Puntaje APA automático: {score:.1f}/100 ({parts})."},
    "criterion.apa_source": {"en": "APA rules", "es": "Reglas APA"},
    "criterion.ai_source": {"en": "AI", "es": "IA"},
    "criterion.structure_source": {"en": "Structure rules", "es": "Reglas de estructura"},
    "criterion.missing": {"en": "The «{name}» section was not found in the document.", "es": "No se encontró la sección «{name}» en el documento."},
    "criterion.missing_fix": {"en": "Add the «{name}» section.", "es": "Agregue la sección «{name}»."},
    "part.references": {"en": "references", "es": "referencias"},
    "part.citations": {"en": "citations", "es": "citas"},
    "part.format": {"en": "format", "es": "formato"},
    "ai.no_key": {"en": "AI evaluation disabled: no API key is configured (ANTHROPIC_API_KEY).",
                  "es": "Evaluación con IA desactivada: no hay una clave de API configurada (ANTHROPIC_API_KEY)."},
    "ai.auth": {"en": "The Anthropic API key is invalid or missing.", "es": "La clave de la API de Anthropic no es válida o no está configurada."},
    "ai.permission": {"en": "The API key is not allowed to use this model.", "es": "La clave de la API no tiene permiso para usar este modelo."},
    "ai.rate": {"en": "The API usage limit was reached. Try again in a few minutes.", "es": "Se alcanzó el límite de uso de la API. Intente de nuevo en unos minutos."},
    "ai.bad_request": {"en": "The API rejected the request: {detail}", "es": "La API rechazó la solicitud: {detail}"},
    "ai.server": {"en": "AI service error ({code}). Try again later.", "es": "Error del servicio de IA ({code}). Intente más tarde."},
    "ai.connection": {"en": "Cannot reach the AI service. Check your internet connection.", "es": "No hay conexión con el servicio de IA. Revise su conexión a internet."},
    "ai.refusal": {"en": "The model could not evaluate this document.", "es": "El modelo no pudo evaluar este documento."},
    "ai.incomplete": {"en": "The AI response was incomplete. Try again.", "es": "La respuesta de la IA llegó incompleta. Intente de nuevo."},
    "error.empty": {"en": "The document has no readable text (is it a scanned PDF?).", "es": "El documento no tiene texto legible (¿es un PDF escaneado?)."},
    "error.not_word": {"en": "The file is not a valid Word document (.docx). Open it in Word and save it again.",
                       "es": "El archivo no es un documento de Word válido (.docx). Ábralo en Word y guárdelo de nuevo."},
    "error.format": {"en": "Unsupported format: {ext}. Use .docx, .pdf, .txt or .md.", "es": "Formato no admitido: {ext}. Use .docx, .pdf, .txt o .md."},
    "cli.done": {"en": "✓ {name}: score {score} · APA {apa:.0f}/100 · {counts}", "es": "✓ {name}: nota {score} · APA {apa:.0f}/100 · {counts}"},
    "cli.no_ai": {"en": "no AI", "es": "sin IA"},
    "cli.report": {"en": "  Report: {path}", "es": "  Informe: {path}"},
    # Web app
    "app.title": {"en": "HIPATIA · Thesis proposal evaluator", "es": "HIPATIA · Evaluador de anteproyectos"},
    "app.caption": {"en": "Research Methodology and Techniques · FIL-8130-JA · UASD — Checks the structure, APA 7 style and, with AI, the quality and coherence of a thesis proposal.",
                    "es": "Metodología y Técnicas de Investigación Tecnológica · FIL-8130-JA · UASD — Revisa la estructura, las normas APA 7 y, con IA, la calidad y coherencia del anteproyecto."},
    "app.university": {"en": "Universidad Autónoma de Santo Domingo · UASD", "es": "Universidad Autónoma de Santo Domingo · UASD"},
    "app.vrip": {"en": "Vice-Rectorate for Research and Graduate Studies", "es": "Vicerrectoría de Investigación y Posgrado"},
    "app.program": {"en": "Master's in Data Science · Research Methodology and Techniques (FIL-8130-JA)",
                    "es": "Maestría en Ciencia de Datos · Metodología y Técnicas de Investigación Tecnológica (FIL-8130-JA)"},
    "app.disclaimer": {"en": "Student project for the FIL-8130-JA course. It is not an official UASD service; the institutional logos only identify the course.",
                       "es": "Proyecto estudiantil de la asignatura FIL-8130-JA. No es un servicio oficial de la UASD; los logos institucionales solo identifican la asignatura."},
    "guide.title": {"en": "📘 About this tool · read before using it", "es": "📘 Guía de uso · léala antes de empezar"},
    "guide.body": {
        "en": """**HIPATIA** (Intelligent tool for the pre-evaluation of thesis proposals with AI and APA 7) is named after Hypatia of Alexandria, mathematician, astronomer and teacher.

**What it does.** It reviews a thesis proposal and returns a report with:
- **Structure:** whether the 15 required sections of Prof. José Ml. Amado's model are present (cover, abstract, topic, problem statement and formulation, objectives, context and importance, scope and limitations, operationalization of variables, theoretical framework, methodology, thematic outline, timeline, budget and preliminary bibliography) and whether the objectives start with a measurable infinitive verb.
- **APA 7th edition:** reference list, in-text citations and, in Word files, the format (font, spacing, margins, indents, italics, page number).
- **AI review (optional):** Claude scores each rubric criterion from 1 to 4, quoting evidence from the document, and assesses the coherence between problem, questions, objectives and methodology.

**How to use it**
1. Choose the **language** of the report in the sidebar (English or Español).
2. In the **🔍 Evaluate** tab, upload the proposal. A **.docx** file gives the full review; a PDF does not show the format, so those checks are skipped.
3. Read the results: score, APA 7 score, errors, warnings and suggestions. **P12** means paragraph 12 of your document.
4. Download the report in **Word**, **HTML** or **JSON** with the buttons.
5. **🧹 New evaluation** clears everything to start with another proposal; **🔄 Evaluate again** repeats the review of the same file (for example, after turning on the AI).

**What the colors mean.** An **error** breaks an APA or outline rule and should be fixed. A **warning** is a likely problem worth checking. A **suggestion** is a recommended improvement.

**AI evaluation and the API key.** The «AI evaluation (Claude)» switch needs an Anthropic API key. Without one, the yellow notice «No API key is configured» appears and the agent uses only the structure and APA rules; it still works. To turn on the AI review:
1. Create a key at console.anthropic.com (each evaluation has a small usage cost).
2. Close the app (Ctrl+C in the terminal), set the key **in the same terminal** and start it again:
   - macOS / Linux: `export ANTHROPIC_API_KEY="your-key"`
   - Windows PowerShell: `$env:ANTHROPIC_API_KEY="your-key"`
3. The key is read from the environment and is never saved in the project.

**APA 7 references, automatically (📚 tab).** After evaluating, press «Generate the references of this proposal». HIPATIA looks up each work by its DOI or in Crossref, the official DOI registry that Zotero also uses, and rewrites the list in APA 7 from the official data. It also suggests works for citations that have no reference. You download it as Word, ready to paste. If you use Zotero, upload its CSL JSON export instead. This needs internet but no AI and no API key.

**Privacy.** The document stays on your computer. It is sent to the Anthropic API only when the AI review is on. To build the references, only the text of each reference and, for citations without a reference, the author, the year and a short excerpt of the paragraph are sent to Crossref.

**Keep in mind.** The score is formative: it helps improve the proposal before handing it in and does not replace the instructor's assessment. The automatic rules recognize the usual APA 7 forms; check any finding that looks wrong.""",
        "es": """**HIPATIA** (Herramienta Inteligente de Preevaluación de Anteproyectos de Tesis con IA y APA 7) lleva el nombre de Hipatia de Alejandría, matemática, astrónoma y maestra.

**Qué hace.** Revisa un anteproyecto de tesis y devuelve un informe con:
- **Estructura:** si están las 15 secciones obligatorias del modelo del Mtro. José Ml. Amado (portada, resumen, tema, planteamiento y formulación del problema, objetivos, contexto e importancia, alcances y límites, operacionalización de las variables, marco teórico, metodología, esquema temático, cronograma, presupuesto y bibliografía preliminar) y si los objetivos empiezan con un verbo en infinitivo medible.
- **Normas APA 7.ª edición:** lista de referencias, citas en el texto y, en archivos Word, el formato (fuente, interlineado, márgenes, sangrías, cursiva y número de página).
- **Revisión con IA (opcional):** Claude califica cada criterio de la rúbrica de 1 a 4, citando evidencia del documento, y valora la coherencia entre problema, preguntas, objetivos y metodología.

**Cómo usarlo**
1. Elija el **idioma** del informe en la barra lateral (Español o English).
2. En la pestaña **🔍 Evaluar**, suba el anteproyecto. Un archivo **.docx** permite la revisión completa; un PDF no muestra el formato, así que esas comprobaciones se omiten.
3. Lea los resultados: nota, puntaje APA 7, errores, advertencias y sugerencias. **P12** significa el párrafo 12 de su documento.
4. Descargue el informe en **Word**, **HTML** o **JSON** con los botones.
5. **🧹 Nueva evaluación** borra todo para empezar con otro anteproyecto; **🔄 Volver a evaluar** repite la revisión del mismo archivo (por ejemplo, después de activar la IA).

**Qué significa cada tipo.** Un **error** incumple una regla de APA o del esquema y conviene corregirlo. Una **advertencia** es un problema probable que vale la pena revisar. Una **sugerencia** es una mejora recomendada.

**Evaluación con IA y la clave de API.** El interruptor «Evaluación con IA (Claude)» necesita una clave de la API de Anthropic. Sin ella aparece el aviso amarillo «No hay una clave de API configurada» y el agente usa solo las reglas de estructura y APA; funciona igual. Para activar la revisión con IA:
1. Cree una clave en console.anthropic.com (cada evaluación tiene un pequeño costo de uso).
2. Cierre la aplicación (Ctrl+C en la terminal), configure la clave **en la misma terminal** y vuelva a iniciarla:
   - macOS / Linux: `export ANTHROPIC_API_KEY="su-clave"`
   - Windows PowerShell: `$env:ANTHROPIC_API_KEY="su-clave"`
3. La clave se lee del entorno y nunca se guarda en el proyecto.

**Referencias APA 7 automáticas (pestaña 📚).** Después de evaluar, pulse «Generar las referencias de este anteproyecto». HIPATIA busca cada obra por su DOI o en Crossref, el registro oficial de los DOI que también usa Zotero, y reescribe la lista en APA 7 con los datos oficiales. También sugiere obras para las citas que no tienen referencia. Se descarga en Word, lista para pegar. Si usa Zotero, puede subir su exportación CSL JSON. Necesita internet, pero no usa IA ni clave de API.

**Privacidad.** El documento se queda en su computadora. Solo se envía a la API de Anthropic cuando la revisión con IA está activada. Para armar las referencias, a Crossref solo se envía el texto de cada referencia y, para las citas sin referencia, el autor, el año y un fragmento breve del párrafo.

**Tenga en cuenta.** La nota es formativa: sirve para mejorar el anteproyecto antes de entregarlo y no sustituye la evaluación del docente. Las reglas automáticas reconocen las formas habituales de APA 7; revise cualquier hallazgo que le parezca incorrecto."""},
    "app.settings": {"en": "Settings", "es": "Configuración"},
    "app.language": {"en": "Language", "es": "Idioma"},
    "app.use_ai": {"en": "AI evaluation (Claude)", "es": "Evaluación con IA (Claude)"},
    "app.use_ai_help": {"en": "Requires the ANTHROPIC_API_KEY environment variable. Without AI only the structure and APA rules run.",
                        "es": "Requiere la variable de entorno ANTHROPIC_API_KEY. Sin IA se aplican solo las reglas de estructura y APA."},
    "app.no_key": {"en": "No API key is configured: the evaluation will use rules only. See «About this tool» to turn on the AI review.",
                   "es": "No hay una clave de API configurada: se evaluará solo con reglas. Vea la «Guía de uso» para activar la IA."},
    "app.rubric": {"en": "Custom rubric (JSON, optional)", "es": "Rúbrica personalizada (JSON, opcional)"},
    "app.rubric_help": {"en": "Same format as evaluator/rubric.json. Weights must add up to 100.", "es": "Use el formato de evaluator/rubric.json. Los pesos deben sumar 100."},
    "app.checks": {"en": "**APA 7 checks**\n- Author-date order, DOI, «et al.», initials, italics, alphabetical order\n- Every citation has a reference and every reference is cited\n- Quotations with page numbers; block quotes from 40 words\n- In Word: font, spacing, margins, indents and page number",
                   "es": "**Qué revisa en APA 7**\n- Orden autor-fecha, DOI, «et al.», iniciales, cursiva, orden alfabético\n- Cada cita con su referencia y cada referencia citada\n- Citas textuales con página; bloques desde 40 palabras\n- En Word: fuente, interlineado, márgenes, sangrías y número de página"},
    "app.upload": {"en": "Thesis proposal (.docx recommended; .pdf, .txt or .md also work)", "es": "Anteproyecto (.docx recomendado, también .pdf, .txt o .md)"},
    "app.bad_rubric": {"en": "The rubric is not valid: {e}", "es": "La rúbrica no es válida: {e}"},
    "app.evaluating": {"en": "Evaluating the proposal…", "es": "Evaluando el anteproyecto…"},
    "app.ai_wait": {"en": " The AI may take a minute or two.", "es": " La IA puede tardar uno o dos minutos."},
    "app.unreadable": {"en": "The document could not be read. Open it in Word, use «Save as» .docx and upload it again.",
                       "es": "No se pudo leer el documento. Ábralo en Word, use «Guardar como» .docx y vuelva a subirlo."},
    "app.details": {"en": "Technical details", "es": "Detalle técnico"},
    "app.score": {"en": "Estimated score", "es": "Nota estimada"},
    "app.apa": {"en": "APA 7 score", "es": "Puntaje APA 7"},
    "app.errors": {"en": "Errors", "es": "Errores"},
    "app.warnings": {"en": "Warnings", "es": "Advertencias"},
    "app.no_ai": {"en": "No AI", "es": "Sin IA"},
    "app.download_docx": {"en": "Download report (Word)", "es": "Descargar informe (Word)"},
    "app.download_html": {"en": "Download report (HTML)", "es": "Descargar informe (HTML)"},
    "app.download_json": {"en": "Download data (JSON)", "es": "Descargar datos (JSON)"},
    "app.start": {"en": "Upload a thesis proposal to evaluate it. You can try the files in the «examples» folder.",
                  "es": "Suba un anteproyecto para evaluarlo. Puede probar con los archivos de la carpeta «examples»."},
    "app.name": {"en": "HIPATIA", "es": "HIPATIA"},
    "app.name_meaning": {"en": "Intelligent tool for the pre-evaluation of thesis proposals with AI and APA 7 · named after Hypatia of Alexandria, mathematician, astronomer and teacher (c. 370–415)",
                         "es": "Herramienta Inteligente de Preevaluación de Anteproyectos de Tesis con IA y APA 7 · en honor a Hipatia de Alejandría, matemática, astrónoma y maestra (c. 370–415)"},
    "app.new": {"en": "New evaluation", "es": "Nueva evaluación"},
    "app.new_help": {"en": "Clears the result and the uploaded file to start with another proposal.",
                     "es": "Borra el resultado y el archivo subido para empezar con otro anteproyecto."},
    "app.again": {"en": "Evaluate again", "es": "Volver a evaluar"},
    "app.again_help": {"en": "Evaluates the same file again, for example after turning on the AI or changing the rubric.",
                       "es": "Evalúa de nuevo el mismo archivo, por ejemplo después de activar la IA o cambiar la rúbrica."},
    "bib.clear": {"en": "Clear references", "es": "Limpiar referencias"},
    "app.tab_guide": {"en": "📘 Guide", "es": "📘 Guía"},
    "app.tab_evaluate": {"en": "🔍 Evaluate", "es": "🔍 Evaluar"},
    "app.tab_summary": {"en": "Summary", "es": "Resumen"},
    "app.tab_report": {"en": "Full report", "es": "Informe completo"},
    "app.tab_references": {"en": "📚 APA 7 references", "es": "📚 Referencias APA 7"},
    # Automatic reference list (bibliography.py)
    "bib.heading": {"en": "References", "es": "Referencias"},
    "bib.intro": {"en": "HIPATIA writes the reference list on its own. It looks up each work by its DOI or in **Crossref**, the official DOI registry that Zotero also uses, checks that the author and the year match, and writes the reference in APA 7 from the official data. It uses no AI and no API key, and it never invents a reference.",
                  "es": "HIPATIA arma sola la lista de referencias. Busca cada obra por su DOI o en **Crossref**, el registro oficial de los DOI que también usa Zotero, comprueba que coincidan el autor y el año, y redacta la referencia en APA 7 con los datos oficiales. No usa IA ni clave de API, y nunca inventa una referencia."},
    "bib.from_proposal": {"en": "Generate the references of this proposal", "es": "Generar las referencias de este anteproyecto"},
    "bib.need_proposal": {"en": "Upload a proposal in the «Evaluate» tab to generate its references.",
                          "es": "Suba un anteproyecto en la pestaña «Evaluar» para generar sus referencias."},
    "bib.zotero": {"en": "Do you use Zotero? Upload its export (File → Export library → CSL JSON)",
                   "es": "¿Usa Zotero? Suba su exportación (Archivo → Exportar biblioteca → CSL JSON)"},
    "bib.zotero_bad": {"en": "The file is not a valid CSL JSON export: {e}", "es": "El archivo no es una exportación CSL JSON válida: {e}"},
    "bib.searching": {"en": "Looking up the references in Crossref…", "es": "Buscando las referencias en Crossref…"},
    "bib.offline": {"en": "Crossref could not be reached. Check the internet connection and try again.",
                    "es": "No se pudo conectar con Crossref. Revise la conexión a internet e inténtelo de nuevo."},
    "bib.result": {"en": "{n} references: {verified} verified by DOI, {found} found in Crossref, {suggested} suggested for citations without a reference and {missing} not found.",
                   "es": "{n} referencias: {verified} verificadas por DOI, {found} encontradas en Crossref, {suggested} sugeridas para citas sin referencia y {missing} no encontradas."},
    "bib.check_caps": {"en": "Check before handing it in: in APA 7, article and book titles go in sentence case (only the first word and proper nouns capitalized); the official records sometimes capitalize every word.",
                       "es": "Revise antes de entregar: en APA 7 los títulos de artículos y libros van en minúscula salvo la primera palabra y los nombres propios; a veces los registros oficiales ponen mayúscula en todas las palabras."},
    "bib.download_docx": {"en": "Download references (Word)", "es": "Descargar referencias (Word)"},
    "bib.download_txt": {"en": "Download references (text)", "es": "Descargar referencias (texto)"},
    "bib.status.verified": {"en": "✅ verified by DOI", "es": "✅ verificada por DOI"},
    "bib.status.found": {"en": "🔎 found in Crossref", "es": "🔎 encontrada en Crossref"},
    "bib.status.suggested": {"en": "💡 suggested: check it", "es": "💡 sugerida: verifíquela"},
    "bib.status.zotero": {"en": "📥 from Zotero", "es": "📥 de Zotero"},
    "bib.status.not_found": {"en": "⚠️ not found", "es": "⚠️ no encontrada"},
    "bib.original": {"en": "In the proposal: {text}", "es": "En el anteproyecto: {text}"},
    "bib.not_found": {"en": "It has no DOI in Crossref (books, laws, web pages and reports often don't): it is kept as written; check it by hand.",
                      "es": "No tiene DOI en Crossref (suele pasar con libros, leyes, páginas web e informes): se deja como está escrita; revísela a mano."},
    "bib.suggested": {"en": "Cited in the text but missing from the list. Confirm that this is the work you cited before adding it.",
                      "es": "Está citada en el texto pero falta en la lista. Confirme que es la obra que citó antes de añadirla."},
    "bib.diff_year": {"en": "The proposal says {written}; the official record says {official}.", "es": "El anteproyecto dice {written}; el registro oficial dice {official}."},
    "bib.diff_pages": {"en": "Pages: the proposal says {written}; the official record says {official}.", "es": "Páginas: el anteproyecto dice {written}; el registro oficial dice {official}."},
    "bib.et_al": {"en": "The proposal used «et al.»; APA 7 lists up to 20 authors in the reference (this work has {n}).",
                  "es": "El anteproyecto usó «et al.»; en APA 7 la referencia lleva hasta 20 autores (esta obra tiene {n})."},
    "cli.bib": {"en": "  References (APA 7): {path}", "es": "  Referencias (APA 7): {path}"},
}


def t(key: str, lang: str, **kwargs) -> str:
    entry = TEXTS[key]
    return (entry.get(lang) or entry["en"]).format(**kwargs)


def finding(category: str, rule: str, severity: str, lang: str, location: str = "", excerpt: str = "", **kwargs) -> Finding:
    """Build a finding with its message and fix in the chosen language."""
    entry = RULES[rule]
    message, suggestion = entry.get(lang) or entry["en"]
    return Finding(category, rule, severity, message.format(**kwargs), suggestion.format(**kwargs), location, excerpt)
