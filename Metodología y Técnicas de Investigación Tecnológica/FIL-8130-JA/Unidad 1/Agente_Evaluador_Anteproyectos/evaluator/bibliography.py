"""Automatic APA 7 reference list from official metadata (Crossref / doi.org) or a Zotero export.

Nobody types a reference and no AI invents one: HIPATIA finds each work by its DOI or by searching Crossref
(the official DOI registry, the same source Zotero uses), checks that the first author and the year match,
and writes the reference in APA 7 from the official metadata. It needs no AI and no API key.

Metadata travels as CSL JSON, the format of doi.org and of Zotero's «Export → CSL JSON».
"""
from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from html import unescape

from .i18n import t
from .models import normalize

USER_AGENT = "HIPATIA-proposal-evaluator/1.0 (student project; academic use)"
DOI = re.compile(r"\b(10\.\d{4,9}/[^\s\"<>]+[^\s\"<>.,;)])", re.I)
WORDS = {
    "es": {"and": "y", "in": "En", "article": "Artículo", "ed": "Ed.", "eds": "Eds.", "nd": "s.f.", "pp": "pp."},
    "en": {"and": "&", "in": "In", "article": "Article", "ed": "Ed.", "eds": "Eds.", "nd": "n.d.", "pp": "pp."},
}
ARTICLE = {"article-journal", "journal-article", "article-magazine", "article-newspaper"}
PART = {"chapter", "book-chapter", "paper-conference", "proceedings-article", "entry-encyclopedia", "entry-dictionary"}
WHOLE = {"book", "monograph", "edited-book", "thesis", "dissertation", "report", "dataset", "software"}
STATUSES = ("verified", "found", "suggested", "zotero", "not_found")


@dataclass
class ResolvedReference:
    runs: list                      # [(text, italic)], ready for Word or HTML
    status: str                     # one of STATUSES
    doi: str = ""
    original: str = ""              # the reference or citation as the proposal has it
    notes: list = field(default_factory=list)

    @property
    def text(self) -> str:
        return "".join(r for r, _ in self.runs)


# --- HTTP (injectable, so the tests run without the internet) -------------------------------

def http_get(url: str, accept: str = "application/json", timeout: float = 15) -> str | None:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": accept})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.read().decode("utf-8")
    except (OSError, ValueError):
        return None


def _json(body: str | None):
    try:
        return json.loads(body) if body else None
    except json.JSONDecodeError:
        return None


def csl_by_doi(doi: str, get=http_get) -> dict | None:
    return _json(get("https://doi.org/" + urllib.parse.quote(doi, safe="/:()"), "application/vnd.citationstyles.csl+json"))


def search_crossref(query: str, surname: str, year: str = "", get=http_get) -> str | None:
    """DOI of the best Crossref match whose first author (and year, if known) agree with the proposal."""
    data = _json(get("https://api.crossref.org/works?rows=5&select=DOI,author,issued&query.bibliographic="
                     + urllib.parse.quote(query[:300])))
    for item in ((data or {}).get("message") or {}).get("items", []):
        authors = item.get("author") or []
        first = normalize(authors[0].get("family") or authors[0].get("name") or "") if authors else ""
        if not first or not surname or first.split()[0] != normalize(surname).split()[0]:
            continue
        issued = _year(item)
        if year and issued and abs(int(issued) - int(year)) > 1:   # online-first vs. print year
            continue
        return item.get("DOI")
    return None


# --- APA 7 from CSL JSON -----------------------------------------------------------------

def _year(csl: dict) -> str:
    for key in ("issued", "published-print", "published-online", "published"):
        parts = (csl.get(key) or {}).get("date-parts") or []
        if parts and parts[0] and parts[0][0]:
            return str(parts[0][0])
    return ""


def _clean(value) -> str:
    if isinstance(value, list):
        value = value[0] if value else ""
    text = re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", "", str(value or "")))).strip()
    return text[:-1] if text.endswith(".") and not text.endswith("..") else text


def _initials(given: str) -> str:
    return " ".join("-".join(p[0].upper() + "." for p in word.split("-") if p) for word in given.replace(".", " ").split())


def _family(a: dict) -> str:
    family = a.get("family", "")
    family = family.title() if family.isupper() and len(family) > 3 else family   # «SMITH» → «Smith»
    return " ".join(x for x in (a.get("non-dropping-particle"), family) if x)


def _person(a: dict) -> str:
    if not a.get("family"):
        return a.get("literal") or a.get("name") or ""          # group author
    given = _initials(a.get("given", ""))
    return f"{_family(a)}, {given}" if given else _family(a)


def _join(names: list[str], lang: str, comma_before_and: bool = True) -> str:
    conj = WORDS[lang]["and"]
    if len(names) == 1:
        return names[0]
    sep = ", " if comma_before_and else " "
    return ", ".join(names[:-1]) + f"{sep}{conj} " + names[-1]


def format_authors(authors: list, lang: str) -> str:
    """Up to 20 authors with all names; from 21, the first 19, an ellipsis and the last (APA 7, 9.8)."""
    names = [n for n in (_person(a) for a in authors) if n]
    if not names:
        return ""
    text = ", ".join(names[:19]) + ", . . . " + names[-1] if len(names) > 20 else _join(names, lang)
    return text if text.endswith(".") else text + "."


def _editors(editors: list, lang: str) -> str:
    names = [f"{_initials(e.get('given', ''))} {_family(e)}".strip() if e.get("family") else e.get("literal", "")
             for e in editors]
    label = WORDS[lang]["eds"] if len(names) > 1 else WORDS[lang]["ed"]
    return f"{_join(names, lang, comma_before_and=len(names) > 2)} ({label}), "


def _edition(value: str, lang: str) -> str:
    """«2» → «(2.ª ed.)» or «(2nd ed.)»; the first edition is not shown."""
    n = re.match(r"\d+", value or "")
    if not n or n.group(0) == "1":
        return ""
    k = int(n.group(0))
    if lang == "es":
        return f" ({k}.ª ed.)"
    suffix = "th" if 10 <= k % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(k % 10, "th")
    return f" ({k}{suffix} ed.)"


def format_apa(csl: dict, lang: str = "es") -> list:
    """APA 7 reference as [(text, italic)] runs."""
    w = WORDS[lang]
    kind = (csl.get("type") or "").replace("_", "-")
    authors = format_authors(csl.get("author") or [], lang)
    if not authors and csl.get("editor") and kind not in PART:   # edited book: editors take the author position
        authors = format_authors(csl["editor"], lang)[:-1] + f" ({w['eds'] if len(csl['editor']) > 1 else w['ed']})."
    year = _year(csl) or w["nd"]
    title, container = _clean(csl.get("title")), _clean(csl.get("container-title"))
    pages = _clean(csl.get("page")).replace("-", "–")
    publisher, doi = _clean(csl.get("publisher")), _clean(csl.get("DOI"))
    if not authors and publisher and kind in {"book", "monograph", "report"}:
        authors = publisher + "."          # group author who is also the publisher; the publisher is then omitted (9.24)
    link = f"https://doi.org/{doi}" if doi else _clean(csl.get("URL"))

    if kind in ARTICLE:
        volume, issue = _clean(csl.get("volume")), _clean(csl.get("issue"))
        number = _clean(csl.get("article-number") or csl.get("number"))
        italic_title, after_title = False, ""
        rest = [(container + (f", {volume}" if volume else ""), True),
                ((f"({issue})" if issue else "") + (f", {pages}" if pages else f", {w['article']} {number}" if number else "") + ". ", False)]
    elif kind in PART:
        editors = _editors(csl["editor"], lang) if csl.get("editor") else ""
        italic_title, after_title = False, ""
        rest = [(f"{w['in']} {editors}", False), (container, True),
                ((f" ({w['pp']} {pages})" if pages else "") + ". " + (f"{publisher}. " if publisher else ""), False)]
    else:                                   # books, reports, theses, web pages and other whole works
        italic_title, after_title = True, _edition(_clean(csl.get("edition")), lang) if kind in WHOLE else ""
        source = publisher if kind in WHOLE else (container or publisher)
        rest = [(f"{source}. " if source and source not in authors else "", False)]

    end = "" if title.endswith(("?", "!")) else "."
    if authors:
        runs = [(f"{authors} ({year}). ", False), (title, italic_title), (f"{after_title}{end} ", False)]
    else:                                   # no author: the title takes the author position (APA 7, 9.12)
        runs = [(title, italic_title), (f"{after_title}{end} ({year}). ", False)]
    runs += rest + [(link, False)]
    runs = [(re.sub(r"\s{2,}", " ", r), i) for r, i in runs if r]
    runs[-1] = (runs[-1][0].rstrip(), runs[-1][1])       # no period after the DOI or URL
    return runs


# --- Building the list ---------------------------------------------------------------------

def _differences(original: str, csl: dict, lang: str) -> list[str]:
    """What the proposal says that the official record does not."""
    notes = []
    year, written_year = _year(csl), re.search(r"\((\d{4})", original)
    if year and written_year and written_year.group(1) != year:
        notes.append(t("bib.diff_year", lang, written=written_year.group(1), official=year))
    pages, written_pages = _clean(csl.get("page")), re.findall(r"\b(\d+)\s*[–-]\s*(\d+)\b", original)
    if pages and written_pages and "-".join(written_pages[-1]) != pages.replace("–", "-").replace(" ", ""):
        notes.append(t("bib.diff_pages", lang, written="–".join(written_pages[-1]), official=pages.replace("-", "–")))
    if "et al." in original.split("(")[0]:
        notes.append(t("bib.et_al", lang, n=len(csl.get("author") or [])))
    return notes


def _resolve(doi: str | None, get) -> dict | None:
    return csl_by_doi(doi, get) if doi else None


def from_proposal(report, lang: str = "es", get=http_get) -> list[ResolvedReference]:
    """Rewrite every reference of an evaluated proposal from official metadata, and find the ones its citations lack."""
    out: list[ResolvedReference] = []
    for ref in report.apa_result.references:
        year = ref.year[:4] if ref.year[:4].isdigit() else ""
        written_doi = DOI.search(ref.text)
        csl, status = _resolve(written_doi and written_doi.group(1), get), "verified"
        if not csl:
            csl, status = _resolve(search_crossref(ref.text, ref.first_surname, year, get), get), "found"
        if csl:
            out.append(ResolvedReference(format_apa(csl, lang), status, _clean(csl.get("DOI")), ref.text,
                                         _differences(ref.text, csl, lang)))
        else:
            out.append(ResolvedReference([(ref.text, False)], "not_found", "", ref.text, [t("bib.not_found", lang)]))

    context = {p.number: p.text for p in report.document.paragraphs}
    asked = set()
    for c in report.apa_result.citations:
        key = (c.surname, c.year[:4])
        if c.reference is not None or key in asked or not c.year[:4].isdigit():
            continue
        asked.add(key)
        topic = re.sub(r"\([^)]*\)", " ", context.get(c.paragraph, ""))[:200]
        csl = _resolve(search_crossref(f"{c.surname} {c.year[:4]} {topic}", c.surname, c.year[:4], get), get)
        if csl and _clean(csl.get("DOI")).lower() not in {r.doi.lower() for r in out if r.doi}:
            out.append(ResolvedReference(format_apa(csl, lang), "suggested", _clean(csl.get("DOI")), c.text,
                                         [t("bib.suggested", lang)]))
    return sorted(out, key=lambda r: normalize(r.text))


def from_zotero(csl_json: str | bytes, lang: str = "es") -> list[ResolvedReference]:
    """Zotero «File → Export → CSL JSON» (or Better BibTeX's CSL JSON): every item becomes an APA 7 reference."""
    items = json.loads(csl_json)
    if isinstance(items, dict):
        items = items.get("items", [items])
    refs = [ResolvedReference(format_apa(i, lang), "zotero", _clean(i.get("DOI"))) for i in items if isinstance(i, dict)]
    return sorted(refs, key=lambda r: normalize(r.text))


# --- Output -------------------------------------------------------------------------------

def to_text(references: list[ResolvedReference], lang: str = "es") -> str:
    return "\n\n".join([t("bib.heading", lang)] + [r.text for r in references])


def to_docx(references: list[ResolvedReference], path, lang: str = "es") -> None:
    """Word file with the list in APA 7: centered bold title, double spacing, 1.27 cm hanging indent, italics."""
    import docx
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
    from docx.shared import Cm, Pt

    d = docx.Document()
    for s in d.sections:
        s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Cm(2.54)
    normal = d.styles["Normal"]
    normal.font.name, normal.font.size = "Times New Roman", Pt(12)
    normal.paragraph_format.line_spacing_rule = WD_LINE_SPACING.DOUBLE
    normal.paragraph_format.space_after = Pt(0)
    title = d.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.add_run(t("bib.heading", lang)).bold = True
    for ref in references:
        p = d.add_paragraph()
        p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(1.27), Cm(-1.27)
        for text, italic in ref.runs:
            p.add_run(text).italic = italic
    d.save(str(path))
