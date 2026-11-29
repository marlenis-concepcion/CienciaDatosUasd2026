"""Automatic APA 7 references (bibliography.py) with fake Crossref / doi.org answers: no internet needed."""
import json
import sys
from pathlib import Path

import docx
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluator import agent, bibliography as bib  # noqa: E402

TINTO = {"type": "journal-article", "DOI": "10.3102/00346543045001089",
         "author": [{"family": "Tinto", "given": "Vincent"}], "issued": {"date-parts": [[1975]]},
         "title": "Dropout from higher education: A theoretical synthesis of recent research",
         "container-title": "Review of Educational Research", "volume": "45", "issue": "1", "page": "89-125"}
BOOK = {"type": "book", "title": "Data science for business", "edition": "2", "publisher": "O'Reilly",
        "author": [{"family": "Provost", "given": "Foster"}, {"family": "Fawcett", "given": "Tom"}],
        "issued": {"date-parts": [[2013]]}}
CHAPTER = {"type": "chapter", "title": "Learning analytics", "container-title": "Handbook of educational data",
           "editor": [{"family": "Romero", "given": "Cristóbal"}, {"family": "Ventura", "given": "Sebastián"}],
           "page": "10-25", "publisher": "CRC Press", "issued": {"date-parts": [[2010]]},
           "author": [{"family": "Siemens", "given": "George"}]}


def text(csl, lang):
    return "".join(r for r, _ in bib.format_apa(csl, lang))


def italics(csl, lang="es"):
    return [r for r, i in bib.format_apa(csl, lang) if i]


def test_journal_article_in_both_languages():
    expected = ("Tinto, V. (1975). Dropout from higher education: A theoretical synthesis of recent research. "
                "Review of Educational Research, 45(1), 89–125. https://doi.org/10.3102/00346543045001089")
    assert text(TINTO, "en") == expected
    assert italics(TINTO) == ["Review of Educational Research, 45"]       # journal and volume in italics


def test_book_edition_and_and_word():
    assert text(BOOK, "es") == "Provost, F., y Fawcett, T. (2013). Data science for business (2.ª ed.). O'Reilly."
    assert text(BOOK, "en") == "Provost, F., & Fawcett, T. (2013). Data science for business (2nd ed.). O'Reilly."
    assert italics(BOOK) == ["Data science for business"]


def test_chapter_with_editors():
    assert text(CHAPTER, "es") == ("Siemens, G. (2010). Learning analytics. En C. Romero y S. Ventura (Eds.), "
                                   "Handbook of educational data (pp. 10–25). CRC Press.")


def test_twenty_one_authors_use_ellipsis():
    many = dict(TINTO, author=[{"family": f"Autor{i}", "given": "Ana"} for i in range(1, 22)])
    authors = text(many, "es").split(" (1975)")[0]
    assert "Autor19, A., . . . Autor21, A." in authors and "Autor20" not in authors


def test_group_author_and_no_period_after_doi():
    manual = {"type": "book", "title": "Publication manual of the American Psychological Association", "edition": "7",
              "publisher": "American Psychological Association", "DOI": "10.1037/0000165-000", "issued": {"date-parts": [[2020]]}}
    assert text(manual, "en") == ("American Psychological Association. (2020). Publication manual of the American "
                                  "Psychological Association (7th ed.). https://doi.org/10.1037/0000165-000")


def fake_http(calls):
    def get(url, accept="application/json", timeout=15):
        calls.append(url)
        if "doi.org/10.3102" in url:
            return json.dumps(TINTO)
        if "api.crossref.org" in url and "tinto" in url.lower():
            return json.dumps({"message": {"items": [{"DOI": "10.9999/wrong", "author": [{"family": "Other"}],
                                                      "issued": {"date-parts": [[1975]]}},
                                                     {"DOI": TINTO["DOI"], "author": [{"family": "Tinto"}],
                                                      "issued": {"date-parts": [[1975]]}}]}})
        return json.dumps({"message": {"items": []}})
    return get


@pytest.mark.parametrize("lang", ["en", "es"])
def test_from_proposal_finds_fixes_and_suggests(tmp_path, lang):
    path = tmp_path / "p.md"
    path.write_text("# Planteamiento del problema\n\nLa deserción es un problema (Tinto, 1975). Otro dato (Nadie, 2020).\n\n"
                    "# Referencias\n\nTinto, V. (1976). Dropout from higher education. Review of Educational Research, 45(1), 89-120.\n",
                    encoding="utf-8")
    report = agent.evaluate(path, use_ai=False, lang=lang)
    calls = []
    refs = bib.from_proposal(report, lang, get=fake_http(calls))
    assert len(refs) == 1 and refs[0].status == "found"                    # the wrong author was skipped
    assert refs[0].text.endswith("89–125. https://doi.org/10.3102/00346543045001089")
    assert any("1976" in n for n in refs[0].notes) and any("89–120" in n for n in refs[0].notes)
    assert any("nadie" in c.lower() for c in calls)                       # the missing citation was searched


def test_offline_keeps_the_reference(tmp_path):
    path = tmp_path / "p.md"
    path.write_text("# Referencias\n\nTinto, V. (1975). Dropout. Review of Educational Research, 45(1), 89-125.\n", encoding="utf-8")
    refs = bib.from_proposal(agent.evaluate(path, use_ai=False, lang="es"), "es", get=lambda *a, **k: None)
    assert refs[0].status == "not_found" and refs[0].text.startswith("Tinto, V. (1975)")


def test_zotero_export_and_word_file(tmp_path):
    refs = bib.from_zotero(json.dumps([BOOK, TINTO]), "es")
    assert [r.text.split(",")[0] for r in refs] == ["Provost", "Tinto"]   # alphabetical
    out = tmp_path / "refs.docx"
    bib.to_docx(refs, out, "es")
    d = docx.Document(str(out))
    assert d.paragraphs[0].text == "Referencias" and d.paragraphs[0].runs[0].bold
    assert d.paragraphs[1].paragraph_format.first_line_indent < 0         # hanging indent
    assert any(r.italic and r.text == "Data science for business" for r in d.paragraphs[1].runs)
