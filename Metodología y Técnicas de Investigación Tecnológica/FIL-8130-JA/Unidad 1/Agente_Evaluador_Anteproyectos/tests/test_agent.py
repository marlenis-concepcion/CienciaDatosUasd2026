"""Agent tests: APA 7 rules, structure, reports and AI evaluation (fake client), in English and Spanish."""
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluator import agent, ai, apa, i18n, reader, report  # noqa: E402
from evaluator.models import load_rubric  # noqa: E402

EXAMPLES = ROOT / "examples"
LANGS = ["en", "es"]


@pytest.fixture(scope="session", autouse=True)
def examples():
    subprocess.run([sys.executable, str(EXAMPLES / "create_examples.py")], check=True, capture_output=True)


def rules(r):
    return {f.rule for f in r.findings}


def evaluate_text(tmp_path, text, lang="en"):
    path = tmp_path / "proposal.md"
    path.write_text(text, encoding="utf-8")
    return agent.evaluate(path, use_ai=False, lang=lang)


# --- Full examples, both document languages ------------------------------------------

@pytest.mark.parametrize("doc_lang", LANGS)
def test_correct_proposal_has_no_apa_errors(doc_lang):
    r = agent.evaluate(EXAMPLES / f"proposal_{doc_lang}_correct.docx", use_ai=False)
    assert r.document.language == doc_lang
    assert r.counts()["error"] == 0
    assert r.apa_score == 100
    assert all(s.found for s in r.sections.values() if s.required)
    assert all(x.cited for x in r.apa_result.references)


@pytest.mark.parametrize("doc_lang", LANGS)
def test_proposal_with_errors_detects_seeded_errors(doc_lang):
    r = agent.evaluate(EXAMPLES / f"proposal_{doc_lang}_with_errors.docx", use_ai=False)
    expected = {"missing_section", "objective_not_infinitive", "vague_verb", "et_al_two_authors", "citation_without_reference",
                "quote_without_page", "doi_format", "et_al_in_reference", "alphabetical_order", "full_first_name", "list_title",
                "retrieved_from", "non_academic_source", "uncited_reference", "font", "line_spacing", "margins", "page_number",
                "hanging_indent", "no_italics"}
    assert expected <= rules(r)
    assert r.apa_score < 75


@pytest.mark.parametrize("report_lang,word", [("en", "The «Timeline» section was not found."), ("es", "No se encontró la sección «Cronograma».")])
def test_report_language_is_independent_of_document_language(report_lang, word):
    r = agent.evaluate(EXAMPLES / "proposal_en_with_errors.docx", use_ai=False, lang=report_lang)
    assert word in [f.message for f in r.findings]


# --- Specific APA rules ------------------------------------------------------------------

DOC = """Title
A model to predict student dropout with academic data

Problem statement
{body}

References
{refs}
"""


def test_multiple_parenthetical_and_narrative_citations(tmp_path):
    body = "Trees work well (Breiman, 2001; Chen & Guestrin, 2016). According to Romero and Ventura (2020), it is useful."
    refs = ("Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5–32. https://doi.org/10.1023/A:1010933404324\n\n"
            "Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. ACM. https://doi.org/10.1145/2939672.2939785\n\n"
            "Romero, C., & Ventura, S. (2020). Educational data mining. WIREs, 10(3), Article e1355. https://doi.org/10.1002/widm.1355")
    r = evaluate_text(tmp_path, DOC.format(body=body, refs=refs))
    assert {c.surname for c in r.apa_result.citations} == {"breiman", "chen", "romero"}
    assert all(c.reference for c in r.apa_result.citations)
    assert not {"citation_without_reference", "uncited_reference"} & rules(r)


def test_closest_author_in_consecutive_narrative_citations(tmp_path):
    body = "As Breiman (2001) and Chen and Guestrin (2016) show, ensembles are robust."
    refs = "Breiman, L. (2001). Random forests. Machine Learning.\n\nChen, T., & Guestrin, C. (2016). XGBoost. ACM."
    r = evaluate_text(tmp_path, DOC.format(body=body, refs=refs))
    assert [(c.surname, c.year) for c in r.apa_result.citations] == [("breiman", "2001"), ("chen", "2016")]


def test_missing_et_al_with_three_authors(tmp_path):
    refs = "Chawla, N. V., Bowyer, K. W., & Hall, L. O. (2002). SMOTE. Journal of Artificial Intelligence Research, 16, 321–357."
    r = evaluate_text(tmp_path, DOC.format(body="Oversampling helps (Chawla, Bowyer, & Hall, 2002).", refs=refs))
    assert "missing_et_al" in rules(r)


def test_compound_surname_and_group_author(tmp_path):
    body = "We follow Hernández-Sampieri and Mendoza Torres (2018) and the American Psychological Association (2020)."
    refs = ("American Psychological Association. (2020). Publication manual of the American Psychological Association (7th ed.).\n\n"
            "Hernández-Sampieri, R., & Mendoza Torres, C. P. (2018). Metodología de la investigación. McGraw-Hill.")
    r = evaluate_text(tmp_path, DOC.format(body=body, refs=refs))
    assert len(r.apa_result.citations) == 2 and all(c.reference for c in r.apa_result.citations)


@pytest.mark.parametrize("doc_lang,connector,rule", [("en", "and", "connector_en"), ("es", "&", "connector_es")])
def test_author_connector_depends_on_document_language(tmp_path, doc_lang, connector, rule):
    body = {"en": "The data of the students and the results of the model are in the table.",
            "es": "Los datos de los estudiantes y los resultados del modelo están en la tabla."}[doc_lang]
    refs = f"Chen, T., {connector} Guestrin, C. (2016). XGBoost. ACM."
    r = evaluate_text(tmp_path, DOC.format(body=body + " (Chen, 2016).", refs=refs))
    assert r.document.language == doc_lang and rule in rules(r)


def test_reference_without_author_date_order(tmp_path):
    r = evaluate_text(tmp_path, DOC.format(body="Text without citations.", refs="Random forests, Breiman, Machine Learning 2001."))
    assert "reference_structure" in rules(r)


def test_plain_text_skips_format_and_italics(tmp_path):
    r = evaluate_text(tmp_path, DOC.format(body="Text (Breiman, 2001).", refs="Breiman, L. (2001). Random forests. Machine Learning."))
    assert "format" not in r.apa_result.parts and "no_italics" not in rules(r)


def test_reference_rules_are_extensible(tmp_path, monkeypatch):
    """Adding a rule means adding a table entry, without touching the function that applies them."""
    monkeypatch.setitem(i18n.RULES, "no_doi", {"en": ("The reference has no DOI.", "Add the DOI if there is one.")})
    monkeypatch.setattr(apa, "REFERENCE_RULES", apa.REFERENCE_RULES + (apa.ReferenceRule("no_doi", "suggestion", lambda r, _: "doi.org" not in r.text),))
    r = evaluate_text(tmp_path, DOC.format(body="Text (Breiman, 2001).", refs="Breiman, L. (2001). Random forests. Machine Learning."))
    assert "no_doi" in rules(r)


def test_every_rule_has_both_languages():
    assert all(set(v) >= {"en", "es"} for v in i18n.RULES.values())
    assert all(set(v) >= {"en", "es"} for v in i18n.TEXTS.values())


# --- Structure -------------------------------------------------------------------------

@pytest.mark.parametrize("doc_lang,start", [("en", "Predicting student dropout"), ("es", "Predicción de la deserción")])
def test_title_inferred_from_cover_page(doc_lang, start):
    r = agent.evaluate(EXAMPLES / f"proposal_{doc_lang}_correct.docx", use_ai=False)
    s = r.sections["title"]
    assert s.found and s.inferred
    assert r.document.paragraphs_in(s.paragraphs)[0].text.startswith(start)


def test_rubric_weights_must_add_up_to_100(tmp_path):
    data = load_rubric()
    data["criteria"][0]["weight"] = 50
    path = tmp_path / "rubric.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError):
        load_rubric(path)


# --- Robust reading ----------------------------------------------------------------------

def test_docx_with_decimal_measures(tmp_path):
    """Google Docs exports measures such as «883.0000000000001»; they used to break reading."""
    source, target = EXAMPLES / "proposal_en_correct.docx", tmp_path / "decimals.docx"
    with zipfile.ZipFile(source) as zin, zipfile.ZipFile(target, "w") as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/document.xml":
                text = data.decode()
                text = re.sub(r'w:top="\d+"', 'w:top="883.0000000000001"', text)
                text = re.sub(r'w:firstLine="(\d+)"', r'w:firstLine="\1.0000000000001"', text)
                text = re.sub(r'w:hanging="(\d+)"', r'w:hanging="\1.5"', text)
                data = text.encode()
            zout.writestr(item, data)
    r = agent.evaluate(target, use_ai=False)
    assert r.document.format.margins_cm["top"] == pytest.approx(1.56, abs=0.01)
    assert r.counts()["error"] == 0


@pytest.mark.parametrize("lang,text", [("en", "is not a valid Word document"), ("es", "no es un documento de Word")])
def test_file_that_is_not_word(tmp_path, lang, text):
    fake = tmp_path / "fake.docx"
    fake.write_text("not a docx", encoding="utf-8")
    with pytest.raises(ValueError, match=text):
        agent.evaluate(fake, use_ai=False, lang=lang)


# --- AI evaluation (fake client, no cost) -------------------------------------------

class FakeClient:
    def __init__(self, rubric, stop_reason="end_turn"):
        criteria = [ai.CriterionScore(id=c["id"], level=3, rationale="Mostly meets it.", evidence="[P5] «…»", improvement="Be more specific.")
                    for c in rubric["criteria"] if not c.get("automatic")]
        output = ai.AIEvaluation(
            summary="Solid proposal.", criteria=criteria,
            coherence=ai.Coherence(rating="high", problem_and_objectives="Consistent.", objectives_and_methodology="Each objective has a method.",
                                   questions_and_objectives="Aligned."),
            strengths=["Well-delimited problem."], priority_improvements=["Add recent sources."],
            apa_observations=[], research_line="Learning analytics.")
        self.calls = []

        def parse(**kwargs):
            self.calls.append(kwargs)
            return SimpleNamespace(stop_reason=stop_reason, parsed_output=None if stop_reason == "refusal" else output)

        self.beta = SimpleNamespace(messages=SimpleNamespace(parse=parse))


@pytest.mark.parametrize("lang,language", [("en", "English"), ("es", "Español")])
def test_score_with_fake_ai_and_call_parameters(lang, language):
    rub = load_rubric()
    client = FakeClient(rub)
    r = agent.evaluate(EXAMPLES / "proposal_es_correct.docx", rub, client=client, lang=lang)
    assert r.score == pytest.approx(90 * 3 / 4 + 10)      # 90 AI points at level 3 of 4, plus 10 APA points at 100%
    call = client.calls[0]
    assert call["model"] == ai.MODEL and call["output_format"] is ai.AIEvaluation
    assert call["fallbacks"] == "default" and "[P1]" in call["messages"][0]["content"]
    assert f"write every other text field in {language}" in call["system"]


def test_ai_refusal_does_not_break_the_report():
    rub = load_rubric()
    r = agent.evaluate(EXAMPLES / "proposal_en_correct.docx", rub, client=FakeClient(rub, "refusal"))
    assert r.ai_evaluation is None and r.ai_error and r.score is None


def test_missing_section_caps_criterion_at_level_1():
    rub = load_rubric()
    r = agent.evaluate(EXAMPLES / "proposal_en_with_errors.docx", rub, client=FakeClient(rub))
    timeline = next(c for c in r.criteria() if c["id"] == "timeline")
    assert timeline["level"] == 1 and timeline["source"] == "Structure rules"


@pytest.mark.parametrize("lang,heading", [("en", "Internal coherence"), ("es", "Coherencia interna")])
def test_html_docx_json_reports(tmp_path, lang, heading):
    rub = load_rubric()
    r = agent.evaluate(EXAMPLES / "proposal_es_with_errors.docx", rub, client=FakeClient(rub), lang=lang)
    paths = report.save(r, tmp_path)
    html = paths["html"].read_text(encoding="utf-8")
    assert heading in html and f"<html lang={lang}>" in html and "<script" not in html
    data = json.loads(paths["json"].read_text(encoding="utf-8"))
    assert data["score"] == r.score and data["finding_counts"]["error"] > 0 and data["report_language"] == lang
    assert reader.read(paths["docx"]).paragraphs


def test_html_escapes_document_content(tmp_path):
    r = evaluate_text(tmp_path, DOC.format(body="<script>alert(1)</script> (Pérez, 2020).", refs="Pérez, J. (2019). Something. Publisher."))
    assert "<script>alert" not in report.to_html(r)


@pytest.mark.parametrize("doc_lang", LANGS)
def test_title_on_uasd_style_cover(tmp_path, doc_lang):
    """A UASD cover has uppercase labels («ANTEPROYECTO DE TESIS») and course lines before the title."""
    import docx
    title = {"en": "Artificial intelligence and the convergence of manual and automation QA roles in software testing",
             "es": "Inteligencia artificial y fusión de los roles de QA manual y de automatización en las pruebas de software"}[doc_lang]
    d = docx.Document(EXAMPLES / f"proposal_{doc_lang}_correct.docx")
    cover = ["UNIVERSIDAD AUTÓNOMA DE SANTO DOMINGO", "UASD", "Primada de América", "Maestría en Ciencia de Datos",
             "ANTEPROYECTO DE TESIS", title, "Tres temas propuestos y avance 1", "Asignatura",
             "FIL-8130-JA · Metodología y Técnicas de Investigación Tecnológica", "Presentado por"]
    first = d.paragraphs[0]
    for line in cover:
        first.insert_paragraph_before(line)
    for p in list(d.paragraphs)[len(cover):len(cover) + 4]:   # remove the example's own cover lines
        p._element.getparent().remove(p._element)
    path = tmp_path / "uasd_cover.docx"
    d.save(str(path))
    r = agent.evaluate(path, use_ai=False)
    s = r.sections["title"]
    assert s.found and r.document.paragraphs_in(s.paragraphs)[0].text == title


def test_several_group_authors_use_et_al(tmp_path):
    """Three group authors: «(Capgemini et al., 2023)» is correct and they are not «surname, first name»."""
    body = "Industry reports show growing AI adoption in testing (Capgemini et al., 2023)."
    refs = "Capgemini, Sogeti, & OpenText. (2023). World Quality Report 2023-24 (15th ed.). https://www.capgemini.com/"
    r = evaluate_text(tmp_path, DOC.format(body=body, refs=refs))
    assert r.apa_result.references[0].n_authors == 3
    assert not {"et_al_two_authors", "full_first_name", "citation_without_reference"} & rules(r)


def test_full_first_name_still_detected(tmp_path):
    r = evaluate_text(tmp_path, DOC.format(body="Dropout theory (Tinto, 1975).", refs="Tinto, Vincent (1975). Dropout from higher education. Review."))
    assert "full_first_name" in rules(r)


def test_references_merged_in_one_paragraph_are_split():
    """PDFs often join the whole reference list in one paragraph."""
    merged = ("Bertolino, A. (2007). Software testing research: Achievements, challenges, dreams. Future of Software Engineering (FOSE '07), IEEE. "
              "Capgemini, Sogeti, y OpenText. (2023). World Quality Report 2023-24 (15.ª ed.). https://www.capgemini.com/ "
              "ISO/IEC/IEEE. (2022). ISO/IEC/IEEE 29119 Software testing. "
              "Lee, R. (s.f.). Layoffs.fyi: Tech layoff tracker. Recuperado el 28 de noviembre de 2026, de https://layoffs.fyi/ "
              "Myers, G. J., Sandler, C., & Badgett, T. (2011). The art of software testing (3rd ed.). Wiley.")
    parts = apa.split_merged_references(merged)
    assert [p.split(" (")[0] for p in parts] == ["Bertolino, A.", "Capgemini, Sogeti, y OpenText.", "ISO/IEC/IEEE.", "Lee, R.", "Myers, G. J., Sandler, C., & Badgett, T."]
    assert apa.split_merged_references("Tinto, V. (1975). Dropout from higher education. Review of Educational Research, 45(1), 89–125.") == \
        ["Tinto, V. (1975). Dropout from higher education. Review of Educational Research, 45(1), 89–125."]


def test_same_author_several_years(tmp_path):
    body = "Skills are changing (World Economic Forum, 2023, 2025)."
    refs = ("World Economic Forum. (2023). The future of jobs report 2023. https://www.weforum.org/\n\n"
            "World Economic Forum. (2025). The future of jobs report 2025. https://www.weforum.org/")
    r = evaluate_text(tmp_path, DOC.format(body=body, refs=refs))
    assert [c.year for c in r.apa_result.citations] == ["2023", "2025"]
    assert "uncited_reference" not in rules(r)


def test_amado_model_headings_are_all_recognized(tmp_path):
    """The outline of «Modelo para la formulación de anteproyecto de tesis para maestrías en tecnología» (FIL-8130-JA)."""
    headings = ["Resumen", "Tema", "I. PLANTEAMIENTO DEL PROBLEMA", "II. FORMULACIÓN DEL PROBLEMA", "INTERROGANTES A RESPONDER",
                "III. OBJETIVOS DE LA INVESTIGACIÓN", "OBJETIVO GENERAL", "OBJETIVOS ESPECÍFICOS",
                "IV. CONTEXTO E IMPORTANCIA DE LA INVESTIGACIÓN", "V. ALCANCES Y LIMITES", "VI. OPERACIONALIZACION DE LAS VARIABLES",
                "VII. MARCO TEÓRICO DE REFERENCIA", "ANTECEDENTES", "MARCO CONCEPTUAL", "VIII. HIPÓTESIS (Si requeire)",
                "IX. METODOLOGÍA Y TECNICA DE INVESTIGACION", "X. ESQUEMA TEMÁTICO (INDICE TENTATIVO)", "XI. CRONOGRAMA",
                "XII. PRESUPUESTO", "XIII. BIBLIOGRAFÍA PRELIMINAR", "XIV. ANEXOS"]
    text = "Universidad Autónoma de Santo Domingo\n\n" + "\n\n".join(f"# {h}\n\nContenido de la sección con varias palabras para el ejemplo." for h in headings)
    r = evaluate_text(tmp_path, text, "es")
    assert [s.id for s in r.sections.values() if not s.found] == ["introduction"]
    assert "missing_section" not in rules(r)


def test_table_of_contents_and_reference_subheadings_are_ignored(tmp_path):
    text = ("Universidad Autónoma de Santo Domingo\n\nÍndice\n\nReferencias ........................ 45\n\n"
            "# Planteamiento del problema\n\nTexto del problema con una cita (Tinto, 1975).\n\n"
            "# Referencias\n\nLibros\n\nTinto, V. (1975). Dropout from higher education. Review of Educational Research, 45(1), 89–125.\n\nSitios web\n")
    r = evaluate_text(tmp_path, text, "es")
    assert [x.text[:6] for x in r.apa_result.references] == ["Tinto,"]


def test_table_of_contents_with_tab_leaders_is_not_a_section(tmp_path):
    """Word draws the dots of a tab leader itself: the paragraph text is only «Title⇥page»."""
    import docx

    d = docx.Document()
    for text in ("Universidad Autónoma de Santo Domingo", "Índice", "I. Planteamiento del problema\t5", "Referencias\t9"):
        d.add_paragraph(text)
    d.add_heading("I. Planteamiento del problema", 1)
    d.add_paragraph("Texto del problema con una cita (Tinto, 1975).")
    d.add_heading("Referencias", 1)
    d.add_paragraph("Tinto, V. (1975). Dropout from higher education. Review of Educational Research, 45(1), 89–125.")
    d.save(tmp_path / "toc.docx")
    r = agent.evaluate(tmp_path / "toc.docx", load_rubric(), use_ai=False, lang="es")
    assert r.sections["problem"].heading == "I. Planteamiento del problema"


def test_citation_prefixes_abbreviations_and_republished_works(tmp_path):
    text = ("# Planteamiento del problema\n\nEl manual lo explica (American Psychological Association [APA], 2020). "
            "Luego se abrevia (APA, 2020, p. 32). Otra obra lo confirma (i.e., Owen, 2012; see also Tinto, 1975). "
            "Un clásico (Shakespeare, 1623/1995). Dos obras sin fecha (Carlisle, n.d.-a).\n\n# Referencias\n\n"
            "American Psychological Association. (2020). Publication manual of the American Psychological Association (7th ed.). https://doi.org/10.1037/0000165-000\n\n"
            "Carlisle, M. A. (n.d.-a). Perfect pitch. Journal of Music, 24(8), 3–6.\n\n"
            "Owen, R. (2012). Responsible innovation. Science and Public Policy, 39(6), 751–760.\n\n"
            "Shakespeare, W. (1995). Twelfth night (Original work published 1623). Washington Square Press.\n\n"
            "Tinto, V. (1975). Dropout from higher education. Review of Educational Research, 45(1), 89–125.\n")
    r = evaluate_text(tmp_path, text, "es")
    assert [c.text for c in r.apa_result.citations if c.reference is None] == []


def test_lists_and_centered_lines_do_not_need_first_line_indent(tmp_path):
    """APA 7 indents body paragraphs; bullet lists, centered cover lines and the abstract have no indent."""
    import docx
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Cm

    d = docx.Document()
    long = "Este párrafo del cuerpo tiene bastantes palabras para contar como texto normal del documento evaluado aquí."
    d.add_paragraph("Universidad Autónoma de Santo Domingo, Facultad de Ciencias, Escuela de Informática, Maestría en Ciencia de Datos"
                    ).alignment = WD_ALIGN_PARAGRAPH.CENTER
    d.add_heading("I. Planteamiento del problema", 1)
    for _ in range(2):
        d.add_paragraph(long).paragraph_format.first_line_indent = Cm(1.27)
    for _ in range(4):
        d.add_paragraph("Un objetivo específico redactado como viñeta, sin sangría de primera línea, como pide la norma APA.",
                        style="List Bullet")
    d.save(tmp_path / "lists.docx")
    r = agent.evaluate(tmp_path / "lists.docx", load_rubric(), use_ai=False, lang="es")
    assert "paragraph_indent" not in [f.rule for f in r.findings]


def test_numbered_headings_in_pdf_text_start_a_section(tmp_path):
    """A PDF gives «1. Planteamiento del problema» as a line followed by the text: the number must not hide the heading."""
    text = ("Universidad Autónoma de Santo Domingo\n\n1. Planteamiento del problema\nLos estudiantes acumulan rezago "
            "académico en primaria (Tinto, 1975).\n3.1. Objetivo general\nDeterminar los factores del rezago académico en "
            "los estudiantes de primaria.\n\nReferencias\n\nTinto, V. (1975). Dropout from higher education. Review of "
            "Educational Research, 45(1), 89–125.\n")
    r = evaluate_text(tmp_path, text, "es")
    assert r.sections["problem"].heading == "1. Planteamiento del problema"
    assert r.sections["objectives"].found



def test_pdf_reference_list_cut_by_lines_and_pages():
    """A PDF wraps «Rodríguez Bolívar, M. P.» and moves «Quarterly, 40(4)…» to the next page: still one entry each."""
    text = ("Alishani, A., & Velsberg, O. (2026). Public encounters. Public Administration Review, 86(1), 35–45. "
            "Cortés-Cediel, M. E., Cantador, I., & Rodríguez Bolívar, M. P. (2023). Trends of e-government chatbots. Government "
            "Information Quarterly, 40(4), 101877.")
    assert len(apa.split_merged_references(text)) == 2
    pages = [["UASD | Maestría — Página 1", "Texto de la página uno sin cerrar"], ["UASD | Maestría — Página 2", "y su final."],
             ["UASD | Maestría — Página 3", "Otro párrafo."]]
    assert [p[0] for p in reader._without_running_lines(pages)] == ["Texto de la página uno sin cerrar", "y su final.", "Otro párrafo."]


def test_several_years_and_source_notes_are_citations(tmp_path):
    body = ("El Ministerio de Educación [MINERD] (2022, 2024) informó el rezago. Tabla con datos (elaboración propia con datos de "
            "Bosio, 2022).")
    refs = ("Bosio, E. (2022). Public procurement. American Economic Review, 112(4), 1091–1117.\n\n"
            "Ministerio de Educación. (2022). Informe 2022. MINERD.\n\nMinisterio de Educación. (2024). Informe 2024. MINERD.")
    r = evaluate_text(tmp_path, DOC.format(body=body, refs=refs), "es")
    assert "citation_without_reference" not in rules(r) and all(x.cited for x in r.apa_result.references)


def test_specific_objectives_in_one_pdf_paragraph(tmp_path):
    text = ("Universidad Autónoma de Santo Domingo\n\n3. Objetivos de la investigación\n3.1. Objetivo general\nDeterminar los "
            "factores del rezago académico en primaria.\n3.2. Objetivos específicos\n1. Caracterizar el perfil de los estudiantes "
            "del centro. 2. Cuantificar la asociación entre asistencia y desempeño. 3. Jerarquizar los factores según su peso.\n")
    assert "objective_count" not in rules(evaluate_text(tmp_path, text, "es"))
