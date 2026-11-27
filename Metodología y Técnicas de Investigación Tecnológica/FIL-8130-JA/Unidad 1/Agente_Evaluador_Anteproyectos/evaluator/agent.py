"""Orchestrates the evaluation: read → structure → APA 7 → AI → score."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from . import ai, apa, reader, structure
from .i18n import default_language, t
from .models import SEVERITIES, SEVERITY_ORDER, Finding, Section, load_rubric, localized, validate_rubric


@dataclass
class Report:
    document: reader.Document
    rubric: dict
    lang: str
    sections: dict[str, Section]
    findings: list[Finding]
    apa_result: apa.APAResult
    ai_evaluation: ai.AIEvaluation | None = None
    ai_error: str | None = None
    date: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M"))

    @property
    def apa_score(self) -> float:
        return self.apa_result.score

    def criteria(self) -> list[dict]:
        """Every criterion with its level (1-4), points and where the score comes from."""
        by_id = {c.id: c for c in (self.ai_evaluation.criteria if self.ai_evaluation else [])}
        rows = []
        for c in self.rubric["criteria"]:
            row = {"id": c["id"], "name": localized(c["name"], self.lang), "weight": c["weight"], "level": None, "points": None,
                   "rationale": "", "evidence": "", "improvement": "", "source": t("criterion.ai_source", self.lang)}
            section = self.sections.get(c["id"])
            if c.get("automatic"):
                parts = ", ".join(f"{t('part.' + k, self.lang)} {v:.0f}" for k, v in self.apa_result.parts.items())
                row.update(source=t("criterion.apa_source", self.lang), points=round(c["weight"] * self.apa_score / 100, 2),
                           level=_level_from_percent(self.apa_score),
                           rationale=t("criterion.apa_rationale", self.lang, score=self.apa_score, parts=parts))
            elif section and section.required and not section.found:
                # A missing required section cannot score above «Insufficient», whatever the AI says.
                row.update(source=t("criterion.structure_source", self.lang), level=1, points=round(c["weight"] / 4, 2),
                           rationale=t("criterion.missing", self.lang, name=section.name),
                           improvement=t("criterion.missing_fix", self.lang, name=section.name))
            elif c["id"] in by_id:
                e = by_id[c["id"]]
                row.update(level=e.level, points=round(c["weight"] * e.level / 4, 2), rationale=e.rationale,
                           evidence=e.evidence, improvement=e.improvement)
            rows.append(row)
        return rows

    @property
    def score(self) -> float | None:
        rows = self.criteria()
        return None if any(r["points"] is None for r in rows) else round(sum(r["points"] for r in rows), 1)

    def counts(self) -> dict[str, int]:
        return {s: sum(1 for f in self.findings if f.severity == s) for s in SEVERITIES}


def _level_from_percent(p: float) -> int:
    return 4 if p >= 90 else 3 if p >= 75 else 2 if p >= 50 else 1


def summary_for_ai(findings: list[Finding], sections: dict[str, Section]) -> str:
    found = ", ".join(s.name for s in sections.values() if s.found) or "none"
    missing = ", ".join(s.name for s in sections.values() if s.required and not s.found) or "none"
    lines = [f"Sections found: {found}.", f"Required sections missing: {missing}."]
    lines += [f"- [{f.severity}] {f.rule} {f.location}: {f.message}" for f in findings[:60]]
    return "\n".join(lines)


def evaluate(path: str | Path, rubric: str | Path | dict | None = None, use_ai: bool = True,
             name: str | None = None, client=None, lang: str | None = None) -> Report:
    """Evaluate a proposal. `lang` («en» or «es») is the language of the report and the AI feedback."""
    lang = lang or default_language()
    rub = validate_rubric(rubric) if isinstance(rubric, dict) else load_rubric(rubric)
    doc = reader.read(path, name, lang)
    if not doc.paragraphs:
        raise ValueError(t("error.empty", lang))
    sections = structure.detect_sections(doc, rub, lang)
    findings = structure.check_structure(doc, sections, rub, lang)
    apa_result = apa.check_apa(doc, sections, rub, lang)
    findings += apa_result.findings
    findings.sort(key=lambda f: (SEVERITY_ORDER[f.severity], f.category))
    report = Report(doc, rub, lang, sections, findings, apa_result)

    if use_ai:
        if client is None and not ai.available():
            report.ai_error = t("ai.no_key", lang)
        else:
            try:
                report.ai_evaluation = ai.evaluate(doc.numbered_text(), rub, summary_for_ai(findings, sections), lang, client)
            except ai.AIError as e:
                report.ai_error = str(e)
    return report
