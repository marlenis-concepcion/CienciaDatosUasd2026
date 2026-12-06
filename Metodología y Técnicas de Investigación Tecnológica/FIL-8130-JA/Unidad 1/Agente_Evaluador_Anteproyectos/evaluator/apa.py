"""APA 7th edition checks: reference list, in-text citations and document format.

Every rule yields findings with a concrete fix. The APA score combines three
parts: well-formed references, citations matched to references (and
references actually cited) and, for Word documents, the format.

Some rules depend on the language the proposal is written in: English uses
«&» between the last two authors and titles the list «References»; Spanish
uses «y» and «Referencias».
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import date
from typing import Callable

from .i18n import finding, t
from .models import Finding, Section, normalize
from .reader import Document

YEAR = r"(?:\d{4}[a-z]?(?:/\d{4}[a-z]?)?|(?:s\.\s?f\.|n\.\s?d\.)(?:-[a-z])?|en prensa|in press)"   # 1623/1995 = original/republished
AND = r"(?:y|&|and)"
REFERENCE = re.compile(rf"^(?P<authors>.+?)\s?\((?P<year>{YEAR})(?:,\s*[^)]+)?\)\.\s*(?P<rest>.+)$", re.I)
SINGLE_AUTHOR = re.compile(r"[A-ZÁÉÍÓÚÑÜ][\wÁÉÍÓÚÑÜáéíóúñü'’\-]+(?:\s[A-ZÁÉÍÓÚÑÜ][\wÁÉÍÓÚÑÜáéíóúñü'’\-]+)*,\s(?:[A-ZÁÉÍÓÚÑÜ]\.(?:\s?-?[A-ZÁÉÍÓÚÑÜ]\.)*)")
FULL_FIRST_NAME = re.compile(r"^[A-ZÁÉÍÓÚÑÜ][\wáéíóúñü'\-]+,\s[A-ZÁÉÍÓÚÑÜ][a-záéíóúñü]{2,}")
PARENTHESES = re.compile(r"\(([^()]{3,250}?)\)")
CITATION_PART = re.compile(rf"^(?P<authors>[^\d]+?),\s*(?P<year>{YEAR})(?P<rest>.*)$", re.I)
NARRATIVE = re.compile(rf"\((?P<year>{YEAR})(?P<more>(?:,\s*{YEAR})*)(?:,\s*(?:p|pp)\.\s?[\d–\-]+)?\)", re.I)   # «MINERD (2022, 2024)»
QUOTE = re.compile(r"[«“\"]([^«»“”\"]{15,}?)[»”\"]")
SURNAME = r"[A-ZÁÉÍÓÚÑ][\wáéíóúñü'\-]+"
APA_FONTS = {"times new roman": 12, "calibri": 11, "arial": 11, "georgia": 11, "lucida sans unicode": 10, "computer modern": 10}
WEAK_SOURCES = re.compile(r"wikipedia|monografias\.com|rincondelvago|buenastareas|slideshare|brainly|blogspot|coursehero", re.I)
LIST_TITLE = {"es": ("Referencias", ("bibliografia",)), "en": ("References", ("bibliography", "works cited"))}


@dataclass
class Reference:
    number: int
    paragraph: int
    text: str
    valid: bool
    authors: str = ""
    first_surname: str = ""
    n_authors: int = 0
    year: str = ""
    cited: bool = False
    italics: bool | None = None   # None: formatting cannot be read


@dataclass
class Citation:
    paragraph: int
    text: str
    surname: str
    year: str
    kind: str               # parenthetical | narrative
    et_al: bool = False
    n_authors: int = 1
    has_page: bool = False
    reference: int | None = None


@dataclass
class APAResult:
    findings: list[Finding] = field(default_factory=list)
    references: list[Reference] = field(default_factory=list)
    citations: list[Citation] = field(default_factory=list)
    parts: dict = field(default_factory=dict)
    score: float = 0.0


# --- Reference list ---------------------------------------------------------------

def _author_segments(authors: str) -> list[str]:
    """Names in an author list: «Capgemini, Sogeti, y OpenText» → 3 group authors."""
    return [x for x in re.split(rf",\s(?:{AND}\s)?|\s{AND}\s", authors.strip().rstrip(".")) if x.strip()]


def _count_authors(authors: str) -> int:
    individuals = len(SINGLE_AUTHOR.findall(authors))
    return individuals or len(_author_segments(authors))   # without initials: group authors


def _full_first_name(authors: str) -> bool:
    """«Tinto, Vincent»: surname and first name in pairs, with no initials (group authors are not pairs)."""
    return (not SINGLE_AUTHOR.search(authors) and len(_author_segments(authors)) % 2 == 0
            and bool(FULL_FIRST_NAME.match(authors)))


def _first_surname(authors: str) -> str:
    return normalize(re.split(rf",\s|\s{AND}\s", authors.strip().rstrip("."), maxsplit=1)[0])


AUTHOR_DATE_START = re.compile(   # «Surname, I.» or a group author followed by «. (year)»
    rf"[A-ZÁÉÍÓÚÑ][\w'’\-]+(?:\s[A-ZÁÉÍÓÚÑ][\w'’\-]+)*,\s[A-ZÁÉÍÓÚÑ]\.|[A-ZÁÉÍÓÚÑ][\w/&'’\-, ]{{1,80}}\.\s\((?:{YEAR})\)", re.I)


def split_merged_references(text: str) -> list[str]:
    """A PDF can join several references in one paragraph; split it where a new «Author. (year).» starts."""
    if len(re.findall(rf"\((?:{YEAR})(?:,\s*[^)]+)?\)\.", text, re.I)) < 2:
        return [text]
    cuts = [0]
    for m in re.finditer(r"(?<=[.\d\w/])\s+(?=[A-ZÁÉÍÓÚÑ])", text):
        start = m.end()
        block = AUTHOR_DATE_START.match(text, start)
        after_connector = re.search(r"(?:,|\by|\band|&)$", text[:m.start()])   # «Sogeti, y OpenText» is one list
        has_year = re.search(rf"\((?:{YEAR})(?:,\s*[^)]+)?\)\.", text[cuts[-1]:start], re.I)   # «Rodríguez Bolívar, M.» is not a new entry
        if block and start > cuts[-1] + 20 and not after_connector and has_year:
            cuts.append(start)
    return [text[a:b].strip() for a, b in zip(cuts, cuts[1:] + [len(text)]) if text[a:b].strip()]


def extract_references(doc: Document, sections: dict[str, Section]) -> list[Reference]:
    s = sections.get("references")
    if not s or not s.found:
        return []
    refs = []
    for p in doc.paragraphs_in(s.paragraphs):
      for text in split_merged_references(p.text.strip()):
        if len(text) < 15 or (len(text.split()) <= 6 and not re.search(r"\d{4}|s\.\s?f\.|n\.d\.", text)):
            continue                    # subheadings such as «Libros» or «Sitios web» inside the list
        m = REFERENCE.match(text)
        if not m and refs and not re.search(rf"\((?:{YEAR})", text, re.I):
            refs[-1].text += " " + text  # the rest of the previous entry, cut by a page break
            continue
        r = Reference(number=len(refs) + 1, paragraph=p.number, text=text, valid=bool(m), italics=p.has_italics)
        if m:
            r.authors, r.year = m["authors"].strip(), m["year"].lower().replace(" ", "")
            r.first_surname = _first_surname(r.authors)
            r.n_authors = _count_authors(r.authors)
        refs.append(r)
    return refs


@dataclass(frozen=True)
class ReferenceRule:
    """An APA 7 rule checked on every well-formed reference.

    To add a rule, add an entry to REFERENCE_RULES: the function that applies
    them does not change (open/closed principle). Its texts go in i18n.RULES.
    """
    rule: str
    severity: str
    fails: Callable[[Reference, str], bool]   # (reference, document language)


REFERENCE_RULES = (
    ReferenceRule("et_al_in_reference", "error", lambda r, _: bool(re.search(r"\bet al\.", r.authors))),
    ReferenceRule("full_first_name", "warning", lambda r, _: _full_first_name(r.authors)),
    ReferenceRule("connector_es", "suggestion", lambda r, lang: lang == "es" and "&" in r.authors),
    ReferenceRule("connector_en", "warning", lambda r, lang: lang == "en" and bool(re.search(r",?\sand\s[A-Z]", r.authors))),
    ReferenceRule("doi_format", "error", lambda r, _: bool(re.search(r"\bdoi:\s?10\.|dx\.doi\.org", r.text, re.I)) and "https://doi.org/" not in r.text),
    ReferenceRule("retrieved_from", "warning", lambda r, _: bool(re.search(r"\b(recuperado|retrieved|disponible)\s+(de|from|en)\b", r.text, re.I))),
    ReferenceRule("period_after_url", "warning", lambda r, _: bool(re.search(r"(https?://\S+|doi\.org/\S+)\.$", r.text))),
    ReferenceRule("future_year", "warning", lambda r, _: r.year[:4].isdigit() and int(r.year[:4]) > date.today().year + 1),
    ReferenceRule("non_academic_source", "warning", lambda r, _: bool(WEAK_SOURCES.search(r.text))),
    ReferenceRule("no_italics", "warning", lambda r, _: r.italics is False),
)


def _ref_location(r: Reference, lang: str) -> str:
    return t("loc.reference", lang, n=r.number, p=r.paragraph)


def check_references(refs: list[Reference], section: Section | None, rules: dict, doc_lang: str, lang: str) -> list[Finding]:
    out: list[Finding] = []
    expected, wrong = LIST_TITLE[doc_lang]
    if section and section.found and normalize(section.heading).startswith(wrong):
        out.append(finding("references", "list_title", "warning", lang, section.heading, expected=expected, found=section.heading))
    if not refs:
        return out

    for r in refs:
        if not r.valid:
            out.append(finding("references", "reference_structure", "error", lang, _ref_location(r, lang), r.text[:180]))
            continue
        out += [finding("references", x.rule, x.severity, lang, _ref_location(r, lang), r.text[:180])
                for x in REFERENCE_RULES if x.fails(r, doc_lang)]

    valid = [r for r in refs if r.valid]
    keys = [(r.first_surname, r.year) for r in valid]
    for a, b, rb in zip(keys, keys[1:], valid[1:]):
        if b < a and b[0] != a[0]:
            out.append(finding("references", "alphabetical_order", "error", lang, t("loc.entry", lang, n=rb.number), rb.text[:120]))
            break

    seen = {}
    for r in refs:
        key = normalize(re.sub(r"\W+", "", r.text))[:120]
        if key in seen:
            out.append(finding("references", "duplicate_reference", "warning", lang, t("loc.references", lang, a=seen[key], b=r.number), r.text[:120]))
        seen[key] = r.number

    if len(refs) < rules["min_references"]:
        out.append(finding("references", "few_references", "warning", lang, n=len(refs), min=rules["min_references"]))
    years = [int(r.year[:4]) for r in valid if r.year[:4].isdigit()]
    if years:
        since = date.today().year - rules["recency_years"]
        pct = sum(y >= since for y in years) / len(years) * 100
        if pct < rules["min_recent_percent"]:
            out.append(finding("references", "recency", "warning", lang, pct=pct, since=since, min=rules["min_recent_percent"]))
    return out


# --- In-text citations ------------------------------------------------------------

def _citation_surname(authors: str) -> tuple[str, bool, int]:
    authors = re.sub(r"^(?:(?:véase|vease|ver|see|cf\.|p\.\s?ej\.|e\.\s?g\.|i\.\s?e\.|es decir|como señalan?|también|also|as cited in|citado en|en)(?=[\s,]),?\s*)+",
                     "", authors.strip(), flags=re.I)
    authors = re.sub(r"^(?:fuente:\s*)?(?:elaboraci[oó]n propia|adaptado|basado|tomado)\b.*?\b(?:de|del|en)\s+(?=[A-ZÁÉÍÓÚÑ])", "",
                     authors, flags=re.I)                   # «elaboración propia con datos de DGCP, 2026» → DGCP
    authors = re.sub(r"\s*\[[^\]]+\]", "", authors)          # «American Psychological Association [APA]»
    et_al = bool(re.search(r"\bet al\.?", authors))
    clean = re.sub(r"\s*\bet al\.?", "", authors).strip().rstrip(",")
    parts = [x for x in re.split(rf",\s|\s{AND}\s", clean) if x.strip()]
    return (normalize(parts[0]) if parts else ""), et_al, max(1, len(parts))


def extract_citations(doc: Document, sections: dict[str, Section], refs: list[Reference]) -> list[Citation]:
    skip = set(sections["references"].paragraphs) if sections.get("references") else set()
    surnames = {r.first_surname for r in refs if r.first_surname}
    found: list[Citation] = []
    for p in doc.paragraphs:
        if p.number in skip:
            continue
        text = p.text
        # Parenthetical: (Author, 2020; Author & Author, 2019, p. 12)
        for m in PARENTHESES.finditer(text):
            for part in m.group(1).split(";"):
                c = CITATION_PART.match(part.strip())
                if not c or not re.search(r"[A-ZÁÉÍÓÚÑ]", c["authors"]):
                    continue
                surname, et_al, n = _citation_surname(c["authors"])
                has_page = bool(re.search(r"\b(p|pp|párr|para)\.", c["rest"]))
                # Same author, several works: «(World Economic Forum, 2023, 2025)».
                extra = re.findall(rf",\s*({YEAR})", re.match(rf"^(?:,\s*{YEAR})*", c["rest"], re.I).group(0), re.I)
                for year in [c["year"]] + extra:
                    found.append(Citation(p.number, part.strip(), surname, year.lower().replace(" ", ""), "parenthetical",
                                          et_al, n, has_page))
        # Narrative: Author (2020), Author and Author (2019), Author et al. (2018)
        for m in NARRATIVE.finditer(text):
            before = text[max(0, m.start() - 90):m.start()]
            before_n = normalize(before)
            # The cited author is the known surname closest to the year: «Breiman (2001) and Chen and Guestrin (2016)».
            positions = {s: max((x.start() for x in re.finditer(rf"\b{re.escape(s)}\b", before_n)), default=-1) for s in surnames}
            surname = max(positions, key=positions.get, default="") if any(v >= 0 for v in positions.values()) else ""
            if surname and positions[surname] < len(before_n) - 70:
                surname = ""   # too far away: probably another sentence
            cand = re.search(rf"({SURNAME})(?:\s{AND}\s{SURNAME}|\set al\.)?\s*$", before)
            if cand and surname and ")" in before_n[positions[surname]:]:
                surname = ""   # a closer author that is not in the list: «Santana-Soriano (2024); IDEICE (2026)»
            if not surname:
                if not cand:
                    continue
                surname = normalize(cand.group(1))
            tail = before[-60:]
            shown = tail.strip()[-50:]
            shown = shown.split(" ", 1)[1] if " " in shown and not tail.strip().startswith(shown) else shown
            for year in [m["year"]] + re.findall(YEAR, m["more"], re.I):
                found.append(Citation(p.number, ("…" + shown + " " + m.group(0)).strip(), surname, year.lower().replace(" ", ""),
                                      "narrative", bool(re.search(r"et al\.\s*$", tail)),
                                      2 if re.search(rf"\s{AND}\s{SURNAME}\s*$", tail) else 1, "p." in m.group(0)))
    return found


def check_citations(doc: Document, citations: list[Citation], refs: list[Reference], lang: str) -> list[Finding]:
    out: list[Finding] = []
    index = {}
    for r in refs:
        if r.valid:
            index.setdefault((r.first_surname, r.year), r)
            index.setdefault((r.first_surname, r.year[:4]), r)

    # Group author abbreviated after the first citation: «(American Psychological Association [APA], 2020)» → «(APA, 2020)»
    abbreviations = {normalize(m.group(2)): normalize(re.sub(r"^.*[(;]\s*", "", m.group(1)).strip())
                     for m in re.finditer(r"([A-ZÁÉÍÓÚÑ][^\[\]]{2,80}?)\s*\[([A-ZÁÉÍÓÚÑ][\w.&]{1,15})\]", doc.text)}
    for c in citations:
        loc = t("loc.paragraph", lang, n=c.paragraph)
        surname, year = abbreviations.get(c.surname, c.surname), c.year.split("/")[-1]   # 1623/1995 → reference of 1995
        r = index.get((surname, year)) or index.get((surname, year[:4]))
        if r is None:
            out.append(finding("citations", "citation_without_reference", "error", lang, loc, c.text))
            continue
        r.cited, c.reference = True, r.number
        if c.et_al and r.n_authors <= 2:
            out.append(finding("citations", "et_al_two_authors", "error", lang, loc, c.text))
        if not c.et_al and r.n_authors >= 3 and c.n_authors >= 3:
            out.append(finding("citations", "missing_et_al", "warning", lang, loc, c.text))
        if c.kind == "narrative" and "&" in c.text:
            out.append(finding("citations", "ampersand_narrative", "error", lang, loc, c.text))

    out += [finding("citations", "uncited_reference", "warning", lang, t("loc.entry", lang, n=r.number), r.text[:120])
            for r in refs if r.valid and not r.cited]

    # Direct quotations need a page; 40 words or more go in a block
    for p in doc.paragraphs:
        for m in QUOTE.finditer(p.text):
            after, loc = p.text[m.end():m.end() + 80], t("loc.paragraph", lang, n=p.number)
            if re.match(r"\s*\(", after) and not re.search(r"\b(p|pp|párr|para)\.\s?\d", after.split(")")[0]):
                out.append(finding("citations", "quote_without_page", "error", lang, loc, m.group(0)[:120]))
            words = len(m.group(1).split())
            if words >= 40:
                out.append(finding("citations", "long_quote", "warning", lang, loc, m.group(0)[:120], n=words))
    return out


# --- Format (Word only) -------------------------------------------------------------

def check_format(doc: Document, sections: dict[str, Section], lang: str) -> tuple[list[Finding], int, int]:
    """Return findings, checks passed and checks run."""
    if doc.kind != "docx" or doc.format is None:
        return [], 0, 0
    refs = set(sections["references"].paragraphs) if sections.get("references") else set()
    body = [p for p in doc.paragraphs if not p.is_heading and p.number not in refs and len(p.text.split()) > 12]
    if not body:
        return [], 0, 0
    out: list[Finding] = []
    passed = total = 0

    def share(cond) -> float:
        return sum(1 for p in body if cond(p)) / len(body)

    def check(ok: bool, rule: str, severity: str, **kwargs):
        nonlocal passed, total
        total += 1
        if ok:
            passed += 1
        else:
            out.append(finding("format", rule, severity, lang, **kwargs))

    fonts = [((p.font or "").lower(), p.size) for p in body]
    ok_font = sum(1 for f, s in fonts if f in APA_FONTS and (s is None or abs(s - APA_FONTS[f]) < 0.6)) / len(fonts)
    used = ", ".join(sorted({f"{f or '?'} {s or ''}".strip() for f, s in fonts})[:3])
    check(ok_font >= 0.8, "font", "warning", found=used)
    check(share(lambda p: p.line_spacing is not None and p.line_spacing >= 1.95) >= 0.8, "line_spacing", "warning")
    # APA 7 indents body paragraphs only: lists, centered lines (cover, titles) and the abstract go without an indent.
    abstract = set(sections["summary"].paragraphs) if sections.get("summary") else set()
    indented = [p for p in body if "list" not in p.style.lower() and p.alignment != "center" and p.number not in abstract]
    check(not indented or sum(1 for p in indented if p.first_indent_cm is not None and 1.1 <= p.first_indent_cm <= 1.4)
          / len(indented) >= 0.6, "paragraph_indent", "suggestion")
    m = doc.format.margins_cm
    check(all(v is not None and abs(v - 2.54) <= 0.15 for v in m.values()), "margins", "warning",
          detail=", ".join(f"{k} {v} cm" for k, v in m.items()))
    check(doc.format.has_page_number, "page_number", "warning")
    ref_paragraphs = [p for p in doc.paragraphs if p.number in refs and len(p.text) > 15]
    if ref_paragraphs:
        hanging = sum(1 for p in ref_paragraphs if (p.first_indent_cm or 0) <= -1.1) / len(ref_paragraphs)
        check(hanging >= 0.8, "hanging_indent", "warning")
    if share(lambda p: (p.alignment or "").startswith("justify")) > 0.6:
        out.append(finding("format", "justified_text", "suggestion", lang))
    return out, passed, total


# --- Score ----------------------------------------------------------------------

def check_apa(doc: Document, sections: dict[str, Section], rubric: dict, lang: str) -> APAResult:
    doc_lang = doc.language
    refs = extract_references(doc, sections)
    citations = extract_citations(doc, sections, refs)
    res = APAResult(references=refs, citations=citations)
    res.findings += check_references(refs, sections.get("references"), rubric["rules"], doc_lang, lang)
    res.findings += check_citations(doc, citations, refs, lang)
    fmt, passed, total = check_format(doc, sections, lang)
    res.findings += fmt

    well_formed = [r for r in refs if r.valid and not any(x.severity == "error" and x.fails(r, doc_lang) for x in REFERENCE_RULES)]
    p_refs = 100 * len(well_formed) / len(refs) if refs else 0.0
    if any(f.rule == "alphabetical_order" for f in res.findings):
        p_refs *= 0.9
    valid = [r for r in refs if r.valid]
    matched = sum(1 for c in citations if c.reference is not None)
    cited = sum(1 for r in valid if r.cited)
    p_cit = 100 * (0.5 * matched / len(citations) + 0.5 * cited / len(valid)) if citations and valid else 0.0
    serious = sum(1 for f in res.findings if f.category == "citations" and f.severity == "error" and f.rule != "citation_without_reference")
    p_cit = max(0.0, p_cit - 3 * serious)

    weighted = {"references": (p_refs, 0.4), "citations": (p_cit, 0.4)}
    if total:
        weighted["format"] = (100 * passed / total, 0.2)
    weight = sum(w for _, w in weighted.values())
    res.parts = {k: round(v, 1) for k, (v, _) in weighted.items()}
    res.score = round(sum(v * w for v, w in weighted.values()) / weight, 1)
    return res
