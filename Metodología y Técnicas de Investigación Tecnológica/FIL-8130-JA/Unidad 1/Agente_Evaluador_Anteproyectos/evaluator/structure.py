"""Detect the proposal's sections and check its structure."""
from __future__ import annotations

import re
from dataclasses import replace

from .i18n import finding, t
from .models import Finding, Section, localized, normalize
from .reader import Document

NUMBERING = re.compile(r"^(?:(?:cap[ií]tulo|chapter)\s+[ivxlc\d]+[.:\-–]?\s*|[ivxlc]+[.)]\s+|\d+(?:\.\d+)*[.)]?\s+|[a-z][.)]\s+)", re.I)
TABLE_OF_CONTENTS = re.compile(r"(?:\.\s?){4,}\s*\d*\s*$|…{2,}\s*\d*\s*$|\t\s*\d+\s*$")   # «Introducción ..... 12» or «Introducción⇥12» (Word tab leader)
BULLET = re.compile(r"^\s*(?:[-•*·▪●–]|\d+[.)]|[a-z][.)])\s*")
VAGUE_VERBS = {
    "es": {"conocer", "saber", "entender", "comprender", "ver", "creer", "pensar", "aprender", "estudiar", "investigar"},
    "en": {"know", "understand", "learn", "see", "believe", "think", "study", "investigate", "explore"},
}
NOT_A_VERB_EN = {"a", "an", "the", "this", "these", "that", "our", "my", "its", "their"}
INSTITUTION = ("universidad", "facultad", "escuela", "maestria", "uasd", "asignatura", "presentado", "sustentante", "asesor",
               "santo domingo", "republica", "matricula", "university", "faculty", "school", "master", "submitted", "advisor",
               "program", "department", "primada de america", "anteproyecto", "trabajo final", "docente", "presented by",
               "thesis proposal", "course")
GENERAL_OBJECTIVE = ("objetivo general", "general objective")
SPECIFIC_OBJECTIVES = ("objetivos especificos", "objetivo especifico", "specific objectives", "specific objective")


def _clean_heading(text: str) -> str:
    return normalize(NUMBERING.sub("", text.strip()).rstrip(":.").strip())


def detect_sections(doc: Document, rubric: dict, lang: str) -> dict[str, Section]:
    sections = {s["id"]: Section(id=s["id"], name=localized(s["name"], lang), required=s["required"]) for s in rubric["sections"]}
    aliases = sorted(((normalize(a), s["id"]) for s in rubric["sections"] for a in s["aliases"]), key=lambda x: -len(x[0]))

    def section_of(p) -> str | None:
        if not p.is_heading and len(p.text.split()) > 8:
            return None
        h = _clean_heading(p.text)
        for alias, sid in aliases:
            if h == alias or h.startswith(alias + ":") or (h.startswith(alias + " ") and len(h.split()) <= len(alias.split()) + 4):
                return sid
        return None

    current: str | None = None
    first_section = None          # number of the first outline heading: the cover page ends there
    for p in doc.paragraphs:
        if TABLE_OF_CONTENTS.search(p.text):
            continue                    # a line of the table of contents is not the section itself
        sid = section_of(p)
        if sid and sid != "title" and first_section is None:
            first_section = p.number
        if sid:
            s = sections[sid]
            if not s.found:
                s.found, s.heading = True, p.text
            current = sid
            # Objective subheadings are kept to tell the general objective from the specific ones;
            # «General objective: To analyze…» on one line is also content.
            if sid == "objectives" or (":" in p.text and len(p.text.split(":", 1)[1].split()) > 3):
                s.paragraphs.append(p.number)
            continue
        if p.is_heading and current and current != "objectives" and re.match(r"^(cap[ií]tulo|chapter|anexo|annex|ap[eé]ndice|appendix)\b", p.text, re.I):
            current = None
        if current:
            sections[current].paragraphs.append(p.number)

    if "title" in sections:
        _infer_title(doc, sections["title"], first_section)
    if "cover" in sections:
        _infer_cover(doc, sections["cover"], first_section)
    return sections


def _infer_cover(doc: Document, s: Section, cover_end: int | None) -> None:
    """A cover page rarely has a «Cover» heading: it counts if the institution is named before the first section."""
    if s.found:
        return
    before = [p for p in doc.paragraphs[:25] if cover_end is None or p.number < cover_end]
    institutional = [p for p in before if any(normalize(p.text).startswith(k) for k in INSTITUTION)]
    if institutional:
        s.found, s.heading, s.paragraphs = True, institutional[0].text, [p.number for p in before]


def _infer_title(doc: Document, s: Section, cover_end: int | None) -> None:
    """Without a «Title» heading, take the title from the cover page (everything before the first section)."""
    if s.found and s.paragraphs:
        return
    for p in doc.paragraphs[:25]:
        if cover_end is not None and p.number >= cover_end:
            break
        if p.text.isupper():
            continue                    # cover labels such as «UNIVERSIDAD…» or «ANTEPROYECTO DE TESIS»
        n = normalize(p.text)
        institutional = any(n.startswith(k) for k in INSTITUTION) or (len(p.text.split()) <= 6 and any(k in n for k in INSTITUTION))
        if institutional or len(p.text.split()) < 4 or (re.search(r"\b(19|20)\d{2}\b", p.text) and len(p.text.split()) < 6):
            continue
        s.found, s.inferred, s.paragraphs = True, True, [p.number]
        s.heading = s.heading or "cover"
        return


def check_structure(doc: Document, sections: dict[str, Section], rubric: dict, lang: str) -> list[Finding]:
    rules, doc_lang = rubric["rules"], doc.language
    out: list[Finding] = []

    for s in sections.values():
        if s.required and not s.found:
            out.append(finding("structure", "missing_section", "error", lang, name=s.name))
        elif s.found and not s.paragraphs and s.id != "title":
            out.append(finding("structure", "empty_section", "warning", lang, s.heading, name=s.name))

    title = sections.get("title")
    if title and title.paragraphs:
        text = doc.paragraphs_in(title.paragraphs)[0].text
        n = len(text.split())
        if n > rules["max_title_words"]:
            out.append(finding("structure", "long_title", "warning", lang, t("loc.paragraph", lang, n=title.paragraphs[0]),
                               text[:160], n=n, max=rules["max_title_words"]))

    objectives = sections.get("objectives")
    if objectives and objectives.found:
        general, specific = _split_objectives(doc.paragraphs_in(objectives.paragraphs))
        if not general:
            out.append(finding("structure", "missing_general_objective", "error", lang))
        lo, hi = rules["min_specific_objectives"], rules["max_specific_objectives"]
        if not lo <= len(specific) <= hi:
            out.append(finding("structure", "objective_count", "warning", lang, n=len(specific), min=lo, max=hi))
        for p in ([general] if general else []) + specific:
            loc = t("loc.paragraph", lang, n=p.number)
            verb, is_infinitive = _first_verb(p.text, doc_lang)
            if not is_infinitive:
                out.append(finding("structure", "objective_not_infinitive", "error", lang, loc, p.text[:160]))
            elif verb in VAGUE_VERBS[doc_lang]:
                out.append(finding("structure", "vague_verb", "warning", lang, loc, p.text[:160], verb=verb.capitalize()))

    questions = sections.get("questions")
    if questions and questions.paragraphs and not any("?" in p.text for p in doc.paragraphs_in(questions.paragraphs)):
        out.append(finding("structure", "questions_without_marks", "warning", lang))
    return out


def _first_verb(text: str, doc_lang: str) -> tuple[str, bool]:
    """First verb of an objective and whether it is an infinitive in the document's language."""
    text = BULLET.sub("", text)
    text = re.sub(r"^(objetivo\s+(general|espec[ií]fico\s*\d*)|(general|specific)\s+objective\s*\d*)\s*:\s*", "", text, flags=re.I)
    words = [normalize(w) for w in re.findall(r"[A-Za-zÁÉÍÓÚÑáéíóúñü]+", text)[:2]]
    if not words:
        return "", False
    if doc_lang == "en":
        if words[0] == "to" and len(words) > 1:
            return words[1], True
        return words[0], words[0] not in NOT_A_VERB_EN and not words[0].endswith(("ing", "tion", "ment", "ness"))
    return words[0], bool(re.search(r"(ar|er|ir)$", words[0]))


def _split_objectives(paragraphs: list) -> tuple:
    general, specific, mode = None, [], None
    for p in paragraphs:
        n = re.sub(r"^(?:\d+(?:\.\d+)*\.?|[ivxlc]+\.)\s+", "", normalize(p.text))   # «3.2. Objetivos específicos»
        if n.startswith(GENERAL_OBJECTIVE):
            mode = "general"
            if ":" in p.text and len(p.text.split(":", 1)[1].split()) > 3:
                general = p
            continue
        if n.startswith(SPECIFIC_OBJECTIVES):
            mode = "specific"
            continue
        if mode == "general" and general is None:
            general = p
        elif mode == "specific":   # a PDF can put the whole list in one paragraph: «1. Caracterizar… 2. Cuantificar…»
            items = [x for x in re.split(r"(?:^|\s)(?:•|\d{1,2}\.)\s+(?=[A-ZÁÉÍÓÚÑ])", p.text) if len(x.split()) > 3]
            specific += [replace(p, text=x.strip()) for x in items] if len(items) > 1 else [p]
        elif mode is None and general is None and len(p.text.split()) > 6:
            general = p
    return general, specific
