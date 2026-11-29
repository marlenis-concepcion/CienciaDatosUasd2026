"""HIPATIA. Usage: python -m evaluator PROPOSAL.docx [--lang en|es] [--out reports] [--rubric my_rubric.json] [--no-ai] [--references]"""
import argparse
import sys

from pathlib import Path

from . import agent, bibliography, report
from .i18n import LANGUAGES, default_language, t


def main() -> int:
    ap = argparse.ArgumentParser(prog="python -m evaluator", description="HIPATIA: evaluate a thesis proposal with the rubric and APA 7 style.")
    ap.add_argument("files", nargs="+", help="Proposals in .docx, .pdf, .txt or .md")
    ap.add_argument("--lang", choices=list(LANGUAGES), default=default_language(),
                    help="Language of the report and the AI feedback (default: AGENT_LANG or en)")
    ap.add_argument("--out", default="reports", help="Folder for the reports (HTML, Word and JSON)")
    ap.add_argument("--rubric", help="Rubric in JSON (default: the included one)")
    ap.add_argument("--no-ai", action="store_true", help="Rules only (structure and APA), no API call")
    ap.add_argument("--references", action="store_true",
                    help="Also write the APA 7 reference list from Crossref / doi.org (needs internet, no AI)")
    a = ap.parse_args()
    code = 0
    for path in a.files:
        try:
            r = agent.evaluate(path, a.rubric, use_ai=not a.no_ai, lang=a.lang)
        except (ValueError, OSError) as e:
            print(f"✗ {path}: {e}", file=sys.stderr)
            code = 1
            continue
        paths = report.save(r, a.out)
        c = r.counts()
        score = f"{r.score:.1f}/100" if r.score is not None else t("cli.no_ai", a.lang)
        print(t("cli.done", a.lang, name=r.document.name, score=score, apa=r.apa_score,
                counts=t("report.counts", a.lang, e=c["error"], w=c["warning"], s=c["suggestion"])))
        if r.ai_error:
            print(f"  ! {r.ai_error}")
        print(t("cli.report", a.lang, path=paths["html"]))
        if a.references:
            out = Path(a.out) / f"{Path(path).stem}_{t('bib.heading', a.lang).lower()}.docx"
            bibliography.to_docx(bibliography.from_proposal(r, a.lang), out, a.lang)
            print(t("cli.bib", a.lang, path=out))
    return code


if __name__ == "__main__":
    sys.exit(main())
