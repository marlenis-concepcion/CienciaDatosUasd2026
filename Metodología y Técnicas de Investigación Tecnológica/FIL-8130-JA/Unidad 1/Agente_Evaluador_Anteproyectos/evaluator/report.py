"""Evaluation report as HTML (to read and share), Word (to hand in) and JSON."""
from __future__ import annotations

import json
from html import escape
from pathlib import Path

from .agent import Report
from .ai import MODEL
from .i18n import t
from .models import level_label


def to_json(r: Report) -> dict:
    ev = r.ai_evaluation
    return {
        "document": r.document.name, "kind": r.document.kind, "document_language": r.document.language,
        "report_language": r.lang, "date": r.date, "ai_model": MODEL if ev else None,
        "score": r.score, "apa_score": r.apa_score, "apa_parts": r.apa_result.parts, "finding_counts": r.counts(),
        "criteria": r.criteria(),
        "sections": [{"id": s.id, "name": s.name, "required": s.required, "found": s.found, "inferred": s.inferred, "heading": s.heading}
                     for s in r.sections.values()],
        "findings": [f.to_dict() for f in r.findings],
        "references": [{"number": x.number, "text": x.text, "valid": x.valid, "cited": x.cited, "authors": x.n_authors, "year": x.year}
                       for x in r.apa_result.references],
        "citations": [{"paragraph": c.paragraph, "text": c.text, "reference": c.reference} for c in r.apa_result.citations],
        "ai_evaluation": ev.model_dump() if ev else None, "ai_error": r.ai_error,
    }


def _level(r: Report, row: dict) -> str:
    return f"{row['level']} · {level_label(r.rubric, row['level'], r.lang)}" if row["level"] else t("report.not_scored", r.lang)


def _points(row: dict) -> str:
    return f"{row['points']:.1f} / {row['weight']}" if row["points"] is not None else f"— / {row['weight']}"


def _apa_caption(r: Report) -> str:
    p = r.apa_result.parts
    text = t("report.apa_parts", r.lang, r=p.get("references", 0), c=p.get("citations", 0))
    return text + (t("report.apa_format", r.lang, f=p["format"]) if "format" in p else "")


# --- HTML -------------------------------------------------------------------------

CSS = """
:root{--ink:#16243a;--soft:#5b6b7c;--line:#dfe7ea;--bg:#ffffff;--panel:#f3f7f8;--accent:#0e7c86;--error:#b3261e;--warn:#9a6400;--sug:#2d6a8f;--ok:#2e7d4f}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--ink:#e8eef2;--soft:#9fb0be;--line:#2c3a46;--bg:#0f1820;--panel:#16232d;--accent:#3fb6bf;--error:#ff8a80;--warn:#f0b860;--sug:#7cc0e8;--ok:#6fcf97}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 -apple-system,"Segoe UI",Calibri,Arial,sans-serif}
main{max-width:1040px;margin:0 auto;padding:32px 16px 64px}h1{font:600 28px/1.2 Cambria,Georgia,serif;margin:0 0 6px}
h2{font:600 20px/1.3 Cambria,Georgia,serif;margin:36px 0 12px}.meta{color:var(--soft);font-size:13px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin-top:20px}
.card{background:var(--panel);border-radius:10px;padding:14px 16px}.card b{display:block;font:600 30px/1.1 Cambria,Georgia,serif}
.card span{color:var(--soft);font-size:13px}.score b{color:var(--accent)}
table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid var(--line)}
th{color:var(--soft);font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.03em}
.scroll{overflow-x:auto}.bar{height:8px;background:var(--line);border-radius:4px;min-width:90px}.bar i{display:block;height:100%;border-radius:4px;background:var(--accent)}
.chip{display:inline-block;font-size:12px;font-weight:600;padding:2px 8px;border-radius:999px;white-space:nowrap}
.error{color:var(--error);background:color-mix(in srgb,var(--error) 12%,transparent)}.warning{color:var(--warn);background:color-mix(in srgb,var(--warn) 14%,transparent)}
.suggestion{color:var(--sug);background:color-mix(in srgb,var(--sug) 12%,transparent)}.yes{color:var(--ok)}.no{color:var(--error)}
.quote{color:var(--soft);font-style:italic;font-size:13px}.notice{background:var(--panel);border-radius:10px;padding:12px 16px;color:var(--soft)}
.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}.two ul,.two ol{margin:0;padding-left:20px}
.sections{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:6px 16px;padding:0;list-style:none}
details{margin-top:8px}summary{cursor:pointer;font-weight:600}footer{margin-top:40px;color:var(--soft);font-size:12px}
@media print{.scroll{overflow:visible}body{font-size:12px}}
"""


def _e(x) -> str:
    return escape(str(x or ""))


def to_html(r: Report) -> str:
    L, ev, c = r.lang, r.ai_evaluation, r.counts()
    score = f"{r.score:.1f}" if r.score is not None else "—"
    criteria = ""
    for row in r.criteria():
        detail = "".join(x for x in (
            f"<div>{_e(row['rationale'])}</div>" if row["rationale"] else "",
            f"<div class=quote>{_e(row['evidence'])}</div>" if row["evidence"] else "",
            f"<div><b>{t('report.improvement', L)}:</b> {_e(row['improvement'])}</div>" if row["improvement"] else ""))
        criteria += (f"<tr><td><b>{_e(row['name'])}</b><div class=meta>{_e(row['source'])}</div></td><td>{_e(_level(r, row))}"
                     f"<div class=bar><i style='width:{(row['level'] or 0) * 25}%'></i></div></td><td>{_points(row)}</td><td>{detail}</td></tr>")

    findings = "".join(
        f"<tr><td><span class='chip {f.severity}'>{t('severity.' + f.severity, L)}</span></td><td>{t('category.' + f.category, L)}</td>"
        f"<td>{_e(f.message)}<div class=quote>{_e(f.excerpt)}</div></td><td>{_e(f.suggestion)}</td><td>{_e(f.location)}</td></tr>"
        for f in r.findings) or f"<tr><td colspan=5>{t('report.no_findings', L)}</td></tr>"

    optional, cover = t("report.optional", L), t("report.cover", L)
    sections = "".join(
        f"<li><span class={'yes' if s.found else 'no'}>{'✓' if s.found else '✗'}</span> {_e(s.name)}"
        + (f" <span class=meta>({optional})</span>" if not s.required else "")
        + (f" <span class=meta>({cover})</span>" if s.inferred else "") + "</li>"
        for s in r.sections.values())

    refs = "".join(
        f"<tr><td>{x.number}</td><td>{_e(x.text)}</td><td class={'yes' if x.cited else 'no'}>{t('report.yes' if x.cited else 'report.no', L)}</td></tr>"
        for x in r.apa_result.references) or f"<tr><td colspan=3>{t('report.no_list', L)}</td></tr>"

    ai_block = ""
    if ev:
        obs = "".join(f"<tr><td>{_e(o.location)}</td><td>{_e(o.problem)}<div class=quote>{_e(o.excerpt)}</div></td><td>{_e(o.fix)}</td></tr>"
                      for o in ev.apa_observations)
        ai_block = (
            f"<h2>{t('report.summary', L)}</h2><p>{_e(ev.summary)}</p>"
            f"<div class=two><div class=card><h3>{t('report.strengths', L)}</h3><ul>{''.join(f'<li>{_e(x)}</li>' for x in ev.strengths)}</ul></div>"
            f"<div class=card><h3>{t('report.improvements', L)}</h3><ol>{''.join(f'<li>{_e(x)}</li>' for x in ev.priority_improvements)}</ol></div></div>"
            f"<h2>{t('report.coherence', L, v=_e(t('coherence.' + ev.coherence.rating, L)))}</h2><div class=scroll><table>"
            f"<tr><th>{t('report.relation', L)}</th><th>{t('report.assessment', L)}</th></tr>"
            f"<tr><td>{t('report.problem_objectives', L)}</td><td>{_e(ev.coherence.problem_and_objectives)}</td></tr>"
            f"<tr><td>{t('report.questions_objectives', L)}</td><td>{_e(ev.coherence.questions_and_objectives)}</td></tr>"
            f"<tr><td>{t('report.objectives_method', L)}</td><td>{_e(ev.coherence.objectives_and_methodology)}</td></tr></table></div>"
            f"<p><b>{t('report.research_line', L)}:</b> {_e(ev.research_line)}</p>"
            + (f"<h2>{t('report.ai_apa', L)}</h2><div class=scroll><table><tr><th>{t('report.location', L)}</th><th>{t('report.problem', L)}</th>"
               f"<th>{t('report.fix', L)}</th></tr>{obs}</table></div>" if obs else ""))
    elif r.ai_error:
        ai_block = f"<p class=notice>{_e(r.ai_error)} {t('report.rules_only', L)}</p>"

    method = t("report.method_ai", L, model=_e(MODEL)) if ev else t("report.method_rules", L)
    return f"""<!doctype html><html lang={L}><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>{t('report.title', L)}</title><style>{CSS}</style></head><body><main>
<h1>{t('report.title', L)}</h1>
<div class=meta>{_e(r.document.name)} · {r.date} · {method}</div>
<div class=cards>
<div class="card score"><b>{score}</b><span>{t('report.score', L)}</span></div>
<div class=card><b>{r.apa_score:.0f}</b><span>{t('report.apa_score', L)} · {_apa_caption(r)}</span></div>
<div class=card><b>{c['error']}</b><span>{t('report.errors', L)}</span></div>
<div class=card><b>{c['warning']}</b><span>{t('report.warnings', L, n=c['suggestion'])}</span></div>
</div>
{ai_block}
<h2>{t('report.criteria', L)}</h2><div class=scroll><table><tr><th>{t('report.criterion', L)}</th><th>{t('report.level', L)}</th><th>{t('report.points', L)}</th><th>{t('report.rationale', L)}</th></tr>{criteria}</table></div>
<h2>{t('report.structure', L)}</h2><ul class=sections>{sections}</ul>
<h2>{t('report.findings', L)}</h2><div class=scroll><table><tr><th>{t('report.type', L)}</th><th>{t('report.area', L)}</th><th>{t('report.finding', L)}</th><th>{t('report.fix', L)}</th><th>{t('report.location', L)}</th></tr>{findings}</table></div>
<h2>{t('report.references', L)}</h2><div class=scroll><table><tr><th>#</th><th>{t('report.reference', L)}</th><th>{t('report.cited', L)}</th></tr>{refs}</table></div>
<details><summary>{t('report.how', L)}</summary><p>{t('report.how_text', L)}</p></details>
<footer>{t('report.footer', L)}</footer>
</main></body></html>"""


# --- Word ---------------------------------------------------------------------------

def to_docx(r: Report, path: str | Path) -> None:
    import docx
    from docx.enum.text import WD_LINE_SPACING
    from docx.shared import Cm, Pt, RGBColor

    L, ev, c = r.lang, r.ai_evaluation, r.counts()
    d = docx.Document()
    for s in d.sections:
        s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Cm(2.54)
    st = d.styles["Normal"]
    st.font.name, st.font.size = "Calibri", Pt(11)
    st.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    st.paragraph_format.space_after = Pt(6)
    teal = RGBColor(0x0E, 0x5E, 0x6F)

    def heading(text, level=1):
        p = d.add_heading(text, level=level)
        for run in p.runs:
            run.font.color.rgb, run.font.name = teal, "Cambria"

    def table(headers, rows, widths):
        tb = d.add_table(rows=1, cols=len(headers))
        tb.style = "Light Grid Accent 1"
        for i, h in enumerate(headers):
            tb.rows[0].cells[i].text = h
        for row in rows:
            cells = tb.add_row().cells
            for i, v in enumerate(row):
                cells[i].text = str(v)
        for row in tb.rows:
            for i, cell in enumerate(row.cells):
                cell.width = Cm(widths[i])
                for p in cell.paragraphs:
                    for run in p.runs:
                        run.font.size = Pt(9.5)

    heading(t("report.title", L), 0)
    method = t("report.method_ai", L, model=MODEL) if ev else t("report.method_rules", L)
    d.add_paragraph(f"{t('report.document', L)}: {r.document.name} · {t('report.date', L)}: {r.date} · {method}")
    p = d.add_paragraph()
    p.add_run(f"{t('app.score', L)}: {r.score:.1f}/100" if r.score is not None else t("report.no_score", L)).bold = True
    p.add_run(f"   ·   {t('report.apa_score', L)}: {r.apa_score:.0f}/100   ·   "
              + t("report.counts", L, e=c["error"], w=c["warning"], s=c["suggestion"]))
    if r.ai_error:
        d.add_paragraph(f"{r.ai_error} {t('report.rules_only', L)}")

    if ev:
        heading(t("report.summary", L))
        d.add_paragraph(ev.summary)
        heading(t("report.strengths", L), 2)
        for x in ev.strengths:
            d.add_paragraph(x, style="List Bullet")
        heading(t("report.improvements", L), 2)
        for x in ev.priority_improvements:
            d.add_paragraph(x, style="List Number")
        heading(t("report.coherence", L, v=t("coherence." + ev.coherence.rating, L)), 2)
        table([t("report.relation", L), t("report.assessment", L)],
              [[t("report.problem_objectives", L), ev.coherence.problem_and_objectives],
               [t("report.questions_objectives", L), ev.coherence.questions_and_objectives],
               [t("report.objectives_method", L), ev.coherence.objectives_and_methodology]], [4, 12.5])

    heading(t("report.criteria", L))
    table([t("report.criterion", L), t("report.level", L), t("report.points", L), t("report.rationale", L)],
          [[row["name"], _level(r, row), _points(row),
            " ".join(x for x in (row["rationale"], row["evidence"],
                                 f"{t('report.improvement', L)}: {row['improvement']}" if row["improvement"] else "") if x)]
           for row in r.criteria()], [3.2, 2.6, 1.8, 8.9])

    heading(t("report.structure", L))
    table([t("report.section", L), t("report.status", L)],
          [[s.name, (t("report.found", L) + (f" ({t('report.cover', L)})" if s.inferred else "")) if s.found
            else (t("report.missing", L) if s.required else t("report.not_included", L))] for s in r.sections.values()], [8, 8.5])

    heading(t("report.findings", L))
    table([t("report.type", L), t("report.finding", L), t("report.fix", L), t("report.location", L)],
          [[t("severity." + f.severity, L), f.message + (f" «{f.excerpt}»" if f.excerpt else ""), f.suggestion, f.location] for f in r.findings]
          or [["—", t("report.no_findings", L), "", ""]], [2.2, 7.3, 4.8, 2.2])

    if ev and ev.apa_observations:
        heading(t("report.ai_apa", L), 2)
        table([t("report.location", L), t("report.problem", L), t("report.fix", L)],
              [[o.location, o.problem, o.fix] for o in ev.apa_observations], [2.5, 7, 7])

    d.add_paragraph(t("report.footer", L)).runs[0].italic = True
    d.core_properties.title = t("report.title", L)
    d.core_properties.author = "Thesis proposal evaluator agent"
    d.save(str(path))


def save(r: Report, folder: str | Path) -> dict[str, Path]:
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    base = Path(r.document.name).stem
    paths = {kind: folder / f"{base}_evaluation.{kind}" for kind in ("html", "docx", "json")}
    paths["html"].write_text(to_html(r), encoding="utf-8")
    to_docx(r, paths["docx"])
    paths["json"].write_text(json.dumps(to_json(r), ensure_ascii=False, indent=2), encoding="utf-8")
    return paths
