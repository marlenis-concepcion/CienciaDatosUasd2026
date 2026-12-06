"""Read thesis proposals from Word (.docx), PDF or plain text.

From a .docx the reader keeps, besides the text, the formatting APA 7
requires (font, line spacing, indents, margins, italics and page number).
From a PDF or plain text only the content can be checked.
"""
from __future__ import annotations

import io
import re
import zipfile
from dataclasses import dataclass, field
from pathlib import Path

from .i18n import t
from .models import normalize

CM_PER_EMU = 1 / 360000
DECIMAL_MEASURE = re.compile(rb'(\sw:[A-Za-z]+=")(-?\d+\.\d+)(")')
STOPWORDS = {
    "es": {"de", "la", "que", "el", "en", "los", "del", "las", "por", "para", "con", "una", "se", "como", "su"},
    "en": {"the", "of", "and", "to", "in", "is", "for", "that", "with", "on", "are", "this", "by", "be", "as"},
}


@dataclass
class Paragraph:
    number: int
    text: str
    style: str = ""
    is_heading: bool = False
    font: str | None = None
    size: float | None = None
    line_spacing: float | None = None   # 2.0 = double
    first_indent_cm: float | None = None
    left_indent_cm: float | None = None
    alignment: str | None = None
    has_italics: bool | None = None     # None when formatting cannot be read (PDF, text)


@dataclass
class DocumentFormat:
    margins_cm: dict[str, float] = field(default_factory=dict)
    has_page_number: bool = False


@dataclass
class Document:
    name: str
    kind: str                      # docx | pdf | text
    paragraphs: list[Paragraph]
    format: DocumentFormat | None = None

    @property
    def text(self) -> str:
        return "\n".join(p.text for p in self.paragraphs)

    @property
    def language(self) -> str:
        """Language the proposal is written in («en» or «es»), by counting common words."""
        words = re.findall(r"[a-záéíóúñü]+", self.text.lower())
        counts = {lang: sum(w in stop for w in words) for lang, stop in STOPWORDS.items()}
        return max(counts, key=counts.get)

    def paragraphs_in(self, numbers) -> list[Paragraph]:
        wanted = set(numbers)
        return [p for p in self.paragraphs if p.number in wanted]

    def numbered_text(self) -> str:
        """Text with each paragraph number, so the AI can cite locations."""
        return "\n".join(f"[P{p.number}] {p.text}" for p in self.paragraphs)


def read(path: str | Path, name: str | None = None, lang: str = "en") -> Document:
    path = Path(path)
    name = name or path.name
    ext = path.suffix.lower()
    if ext == ".docx":
        return _read_docx(path, name, lang)
    if ext == ".pdf":
        return _read_pdf(path, name)
    if ext in {".txt", ".md"}:
        return _from_lines(path.read_text(encoding="utf-8").splitlines(), name, "text")
    raise ValueError(t("error.format", lang, ext=ext))


# --- Word -------------------------------------------------------------------

def _cm(value) -> float | None:
    return None if value is None else round(value * CM_PER_EMU, 2)


def _normalized_docx(path: Path) -> io.BytesIO:
    """Round decimal measures such as «883.0000000000001».

    Google Docs and other editors write them, but the Word format requires
    integers and python-docx rejects them. Word rounds them when opening the
    file; this does the same, in memory, without touching the original.
    """
    out = io.BytesIO()
    with zipfile.ZipFile(path) as zin, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename.startswith("word/") and item.filename.endswith(".xml"):
                data = DECIMAL_MEASURE.sub(lambda m: m[1] + str(round(float(m[2]))).encode() + m[3], data)
            zout.writestr(item, data)
    out.seek(0)
    return out


def _line_spacing(pf, base) -> float | None:
    from docx.enum.text import WD_LINE_SPACING

    rule = pf.line_spacing_rule if pf.line_spacing_rule is not None else base.line_spacing_rule
    value = pf.line_spacing if pf.line_spacing is not None else base.line_spacing
    named = {WD_LINE_SPACING.DOUBLE: 2.0, WD_LINE_SPACING.ONE_POINT_FIVE: 1.5, WD_LINE_SPACING.SINGLE: 1.0}
    if rule in named:
        return named[rule]
    return round(value, 2) if isinstance(value, float) else None


def _paragraph_font(p, base_name, base_size):
    names = {r.font.name for r in p.runs if r.text.strip() and r.font.name}
    sizes = {r.font.size.pt for r in p.runs if r.text.strip() and r.font.size}
    style = p.style.font if p.style is not None else None
    name = next(iter(names)) if len(names) == 1 else (style.name if style and style.name else base_name)
    size = next(iter(sizes)) if len(sizes) == 1 else (style.size.pt if style and style.size else base_size)
    return name, size


def _read_docx(path: Path, name: str, lang: str) -> Document:
    import docx

    try:
        d = docx.Document(_normalized_docx(path))
    except (zipfile.BadZipFile, KeyError) as e:
        raise ValueError(t("error.not_word", lang)) from e
    normal = d.styles["Normal"]
    base_pf = normal.paragraph_format
    base_name, base_size = normal.font.name, normal.font.size.pt if normal.font.size else None

    paragraphs: list[Paragraph] = []
    for p in d.paragraphs:
        text = p.text.strip()
        if not text:
            continue
        pf = p.paragraph_format
        style = p.style.name if p.style is not None else ""
        font, size = _paragraph_font(p, base_name, base_size)
        first = pf.first_line_indent if pf.first_line_indent is not None else base_pf.first_line_indent
        left = pf.left_indent if pf.left_indent is not None else base_pf.left_indent
        align = pf.alignment if pf.alignment is not None else base_pf.alignment
        paragraphs.append(Paragraph(
            number=len(paragraphs) + 1, text=text, style=style, is_heading=looks_like_heading(text, style),
            font=font, size=size, line_spacing=_line_spacing(pf, base_pf),
            first_indent_cm=_cm(first), left_indent_cm=_cm(left),
            alignment=str(align).split(".")[-1].split(" ")[0].lower() if align is not None else None,
            has_italics=any(r.italic or (r.style is not None and r.style.font.italic) for r in p.runs if r.text.strip()),
        ))

    s = d.sections[0]
    fmt = DocumentFormat(
        margins_cm={"top": _cm(s.top_margin), "bottom": _cm(s.bottom_margin), "left": _cm(s.left_margin), "right": _cm(s.right_margin)},
        has_page_number=_has_page_number(d),
    )
    return Document(name=name, kind="docx", paragraphs=paragraphs, format=fmt)


def _has_page_number(d) -> bool:
    for s in d.sections:
        for part in (s.header, s.first_page_header, s.even_page_header):
            try:
                xml = part._element.xml
            except Exception:
                continue
            if re.search(r"instrText[^>]*>\s*PAGE\b|w:instr=\"\s*PAGE\b", xml):
                return True
    return False


# --- PDF and plain text --------------------------------------------------------

def _read_pdf(path: Path, name: str) -> Document:
    from pypdf import PdfReader

    pages = _without_running_lines([(page.extract_text() or "").splitlines() for page in PdfReader(str(path)).pages])
    lines: list[str] = []
    for page in pages:
        lines.extend(page)
        last = next((x.strip() for x in reversed(page) if x.strip()), "")
        if not last or re.search(r"[.:?!»”)]$", last) or looks_like_heading(last, ""):
            lines.append("")            # the paragraph ends with the page; otherwise it continues on the next one
    return _from_lines(lines, name, "pdf")


def _without_running_lines(pages: list[list[str]]) -> list[list[str]]:
    """Drop running headers and footers: a first or last line repeated on three or more pages (digits ignored)."""
    def key(line: str) -> str:
        return re.sub(r"\d+", "#", line.strip())
    edges = [key(x) for page in pages for x in {page[0], page[-1]} if page and x.strip()] if pages else []
    running = {k for k in edges if edges.count(k) >= 3 and len(k) > 3}
    return [[x for i, x in enumerate(page) if not (i in (0, len(page) - 1) and key(x) in running)] for page in pages]


def _from_lines(lines: list[str], name: str, kind: str) -> Document:
    """Join PDF line breaks into paragraphs; a heading stays a paragraph of its own."""
    paragraphs: list[Paragraph] = []
    current: list[str] = []

    def close():
        if current:
            text = re.sub(r"(?<=\w)- (?=\w)", "-", re.sub(r"\s+", " ", " ".join(current))).strip()   # «Cortés-» + «Cediel»
            if text:
                paragraphs.append(Paragraph(number=len(paragraphs) + 1, text=text, is_heading=looks_like_heading(text, "")))
            current.clear()

    for line in lines:
        clean = line.strip().lstrip("#").strip()
        if not clean or re.fullmatch(r"\d{1,3}", clean):   # blank line or lone page number
            close()
            continue
        if looks_like_heading(clean, ""):
            close()
            current.append(clean)
            close()
            continue
        current.append(clean)
    close()
    return Document(name=name, kind=kind, paragraphs=paragraphs)


def looks_like_heading(text: str, style: str) -> bool:
    style = normalize(style or "")
    if style.startswith(("heading", "titulo", "title")):
        return True
    words = text.split()
    bare = re.sub(r"^(?:\d+(?:\.\d+)*\.?|[IVXLC]+\.)\s+", "", text)   # «1.», «3.1.» or «IV.» before the heading text
    return (0 < len(words) <= 8 and not text.endswith((".", ",", ";", ":")) and bare[:1].isupper()
            and not re.search(r"\(\d{4}", text))
