"""Shared structures and definitions used by every check.

Everything that more than one module needs (severities, categories, rubric
loading, text normalization, localized values) is defined here once.
"""
from __future__ import annotations

import json
import unicodedata
from dataclasses import asdict, dataclass, field
from pathlib import Path

DEFAULT_RUBRIC = Path(__file__).with_name("rubric.json")

SEVERITIES = ("error", "warning", "suggestion")
SEVERITY_ORDER = {s: i for i, s in enumerate(SEVERITIES)}
CATEGORIES = ("structure", "references", "citations", "format")


@dataclass
class Finding:
    category: str          # one of CATEGORIES
    rule: str              # short, stable rule id
    severity: str          # one of SEVERITIES
    message: str
    suggestion: str = ""
    location: str = ""     # e.g. "P12" or "References, entry 3 (P30)"
    excerpt: str = ""

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Section:
    id: str
    name: str
    required: bool
    found: bool = False
    heading: str = ""                                 # heading text as written in the document
    paragraphs: list = field(default_factory=list)    # paragraph numbers (1..n)
    inferred: bool = False                            # title taken from the cover page


def normalize(text: str) -> str:
    """Lowercase without accents, to compare words regardless of spelling."""
    decomposed = unicodedata.normalize("NFKD", text)
    return "".join(c for c in decomposed if not unicodedata.combining(c)).lower().strip()


def localized(value, lang: str) -> str:
    """Rubric texts may be plain strings or {"en": ..., "es": ...}."""
    if isinstance(value, dict):
        return value.get(lang) or value.get("en") or next(iter(value.values()), "")
    return str(value)


def validate_rubric(data: dict) -> dict:
    """Check a rubric (from a file or uploaded in the app) and return it."""
    try:
        total = sum(c["weight"] for c in data["criteria"])
        data["scale"], data["sections"], data["rules"]
    except (KeyError, TypeError) as e:
        raise ValueError(f"The rubric is missing the field {e}.") from e
    if abs(total - 100) > 0.01:
        raise ValueError(f"Rubric weights must add up to 100 (they add up to {total}).")
    return data


def load_rubric(path: str | Path | None = None) -> dict:
    return validate_rubric(json.loads(Path(path or DEFAULT_RUBRIC).read_text(encoding="utf-8")))


def level_label(rubric: dict, level: int, lang: str) -> str:
    """Short level name from the rubric scale: «Excellent: …» → «Excellent»."""
    return localized(rubric["scale"].get(str(level), str(level)), lang).split(":")[0].strip()
