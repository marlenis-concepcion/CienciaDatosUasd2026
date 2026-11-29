"""HIPATIA · web app for the thesis proposal evaluator (Streamlit), in English or Spanish.

    streamlit run app.py
"""
import base64
import hashlib
import json
import re
import tempfile
from html import escape
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from evaluator import agent, ai, bibliography, report
from evaluator.i18n import LANGUAGES, default_language, t
from evaluator.models import load_rubric, validate_rubric

ASSETS = Path(__file__).resolve().parent / "assets"
UASD_LOGO = ASSETS / "uasd_logo.png"
VRIP_LOGO = ASSETS / "vrip_logo.png"        # optional: add the file to show it next to the crest
DOCX = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"

st.set_page_config(page_title="HIPATIA · APA 7", page_icon=str(UASD_LOGO) if UASD_LOGO.exists() else "📑",
                   layout="wide")


def _img(path: Path, height: int) -> str:
    data = base64.b64encode(path.read_bytes()).decode()
    return f'<img src="data:image/png;base64,{data}" style="height:{height}px;width:auto" alt="">'


def institutional_header(lang: str) -> None:
    """Blue band with the UASD crest (and the VRIP logo, if present). It stays fixed at the top while you scroll."""
    logos = "".join(_img(p, 64) for p in (UASD_LOGO, VRIP_LOGO) if p.exists())
    with st.container(key="uasd_header", gap=None):
        st.markdown(f"""<style>
[data-testid=stMainBlockContainer]{{padding-top:2.5rem}}
div:has(> .st-key-uasd_header){{position:sticky;top:0;z-index:999991;background:#fff;padding:6px 0}}
.st-key-uasd_header .stElementContainer:first-child{{display:none}}
.uasd-band{{display:flex;align-items:center;gap:18px;background:linear-gradient(90deg,#14214F 0%,#203090 70%,#2C44B8 100%);
  color:#fff;border-radius:12px;padding:12px 20px}}
.uasd-band .logos{{display:flex;gap:12px;background:#fff;border-radius:10px;padding:5px 9px}}
.uasd-band .u{{font-size:12px;letter-spacing:.08em;text-transform:uppercase;opacity:.9;margin:0}}
.uasd-band .v{{font-size:20px;font-weight:700;margin:1px 0}}
.uasd-band .p{{font-size:13px;opacity:.9;margin:0}}
.uasd-band .name{{margin-left:auto;text-align:right}}
.uasd-band .name b{{font-size:30px;letter-spacing:.12em}}
.uasd-band .name span{{display:block;font-size:11px;opacity:.85;max-width:300px}}
@media (max-width:900px){{.uasd-band{{flex-direction:column;text-align:center}}.uasd-band .name{{margin:0;text-align:center}}}}
</style>""", unsafe_allow_html=True)
        st.markdown(f"""<div class="uasd-band"><div class="logos">{logos}</div><div>
<p class="u">{escape(t("app.university", lang))}</p>
<p class="v">{escape(t("app.vrip", lang))}</p>
<p class="p">{escape(t("app.program", lang))}</p></div>
<div class="name" title="{escape(t("app.name_meaning", lang))}"><b>{escape(t("app.name", lang))}</b>
<span>{escape(t("app.name_meaning", lang).split(" · ")[0])}</span></div></div>""", unsafe_allow_html=True)


def evaluation(uploaded, rubric_file, use_ai: bool, lang: str):
    """Evaluate once per file and settings; clicking other buttons reuses it (no new AI call)."""
    key = hashlib.sha256(uploaded.getvalue() + (rubric_file.getvalue() if rubric_file else b"")
                         + f"{use_ai}{lang}".encode()).hexdigest()
    if st.session_state.get("eval_key") == key:
        return st.session_state["eval"]
    try:
        rubric = validate_rubric(json.loads(rubric_file.getvalue())) if rubric_file else load_rubric()
    except (json.JSONDecodeError, ValueError) as e:
        st.error(t("app.bad_rubric", lang, e=e))
        return None
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / uploaded.name
        path.write_bytes(uploaded.getvalue())
        with st.spinner(t("app.evaluating", lang) + (t("app.ai_wait", lang) if use_ai and ai.available() else "")):
            try:
                r = agent.evaluate(path, rubric, use_ai=use_ai, name=uploaded.name, lang=lang)
            except ValueError as e:
                st.error(str(e))
                return None
            except Exception as e:  # a document with an unexpected internal structure
                st.error(t("app.unreadable", lang))
                with st.expander(t("app.details", lang)):
                    st.code(f"{type(e).__name__}: {e}")
                return None
        files = {kind: p.read_bytes() for kind, p in report.save(r, Path(tmp) / "report").items()}
    st.session_state.update(eval_key=key, eval=(r, files), bib=None)
    return r, files


def show_evaluation(r, files, name: str, lang: str) -> None:
    c = r.counts()
    a, b, d, e = st.columns(4)
    a.metric(t("app.score", lang), f"{r.score:.1f}" if r.score is not None else t("app.no_ai", lang))
    b.metric(t("app.apa", lang), f"{r.apa_score:.0f}/100")
    d.metric(t("app.errors", lang), c["error"])
    e.metric(t("app.warnings", lang), c["warning"])
    if r.ai_error:
        st.info(r.ai_error)
    base = Path(name).stem
    x, y, z = st.columns(3)
    x.download_button(t("app.download_docx", lang), files["docx"], f"{base}_evaluation.docx", DOCX)
    y.download_button(t("app.download_html", lang), files["html"], f"{base}_evaluation.html", "text/html")
    z.download_button(t("app.download_json", lang), files["json"], f"{base}_evaluation.json", "application/json")
    components.html(files["html"].decode("utf-8"), height=620, scrolling=True)   # scrolls inside; the header stays


def _reference_html(ref) -> str:
    body = "".join(f"<i>{escape(x)}</i>" if italic else escape(x) for x, italic in ref.runs)
    notes = "".join(f"<li>{escape(n)}</li>" for n in ref.notes)
    return (f'<div style="padding-left:1.27cm;text-indent:-1.27cm;margin:0 0 10px;font-family:Times New Roman,serif;'
            f'font-size:17px">{body}</div>' + (f'<ul style="margin:-6px 0 12px 1.27cm;font-size:13px;color:#4a5578">{notes}</ul>' if notes else ""))


def show_references(references, lang: str, base: str) -> None:
    if not references:
        return
    counts = {s: sum(r.status == s for r in references) for s in bibliography.STATUSES}
    st.success(t("bib.result", lang, n=len(references), verified=counts["verified"], found=counts["found"] + counts["zotero"],
                 suggested=counts["suggested"], missing=counts["not_found"]))
    st.caption(t("bib.check_caps", lang))
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "references.docx"
        bibliography.to_docx(references, path, lang)
        docx_bytes = path.read_bytes()
    x, y = st.columns(2)
    x.download_button(t("bib.download_docx", lang), docx_bytes, f"{base}_{t('bib.heading', lang).lower()}.docx", DOCX)
    y.download_button(t("bib.download_txt", lang), bibliography.to_text(references, lang).encode(), f"{base}_{t('bib.heading', lang).lower()}.txt", "text/plain")
    with st.container(height=520, border=True):          # the list scrolls inside its box
        st.markdown(f"<h4 style='text-align:center'>{t('bib.heading', lang)}</h4>", unsafe_allow_html=True)
        for ref in references:
            st.caption(t(f"bib.status.{ref.status}", lang) + (f" · {t('bib.original', lang, text=ref.original[:160])}" if ref.original and ref.status != "verified" else ""))
            st.markdown(_reference_html(ref), unsafe_allow_html=True)


if UASD_LOGO.exists():
    st.logo(str(UASD_LOGO), size="large")

with st.sidebar:
    codes = list(LANGUAGES)
    L = st.selectbox("Language / Idioma", codes, index=codes.index(default_language()), format_func=LANGUAGES.get)
    st.header(t("app.settings", L))
    use_ai = st.toggle(t("app.use_ai", L), value=ai.available(), help=t("app.use_ai_help", L))
    if use_ai and not ai.available():
        st.warning(t("app.no_key", L))
    rubric_file = st.file_uploader(t("app.rubric", L), type=["json"], help=t("app.rubric_help", L))
    st.markdown(t("app.checks", L))
    st.divider()
    st.caption(t("app.name_meaning", L))
    st.caption(t("app.disclaimer", L))

institutional_header(L)
st.title(t("app.title", L))
st.caption(t("app.caption", L))
tab_guide, tab_eval, tab_refs = st.tabs([t("app.tab_guide", L), t("app.tab_evaluate", L), t("app.tab_references", L)])

with tab_guide:          # one short page per topic, like a carousel: no long scrolling
    pages = re.split(r"\n\n(?=\*\*(?!HIPATIA))", t("guide.body", L))
    labels = [re.sub(r"\s*\(.*", "", re.match(r"\*\*(.+?)\.?\*\*", p).group(1)) for p in pages]
    labels[0] = t("app.name", L)
    for page, box in zip(pages, st.tabs(labels)):
        box.markdown(page)

def start_over() -> None:
    """Forget the evaluation and the references, and empty the file boxes (a new key gives a new, empty uploader)."""
    for key in ("eval", "eval_key", "bib"):
        st.session_state.pop(key, None)
    st.session_state["round"] = st.session_state.get("round", 0) + 1


def clear_references() -> None:
    st.session_state.pop("bib", None)
    st.session_state["zotero_round"] = st.session_state.get("zotero_round", 0) + 1


with tab_eval:
    uploaded = st.file_uploader(t("app.upload", L), type=["docx", "pdf", "txt", "md"], key=f"proposal_{st.session_state.get('round', 0)}")
    result = evaluation(uploaded, rubric_file, use_ai, L) if uploaded else None
    if result:
        new, again, _ = st.columns([1, 1, 2])
        new.button(t("app.new", L), icon="🧹", on_click=start_over, help=t("app.new_help", L), width="stretch")
        again.button(t("app.again", L), icon="🔄", on_click=lambda: st.session_state.pop("eval_key", None),
                     help=t("app.again_help", L), width="stretch")
        show_evaluation(*result, uploaded.name, L)
    elif not uploaded:
        st.info(t("app.start", L))

with tab_refs:
    st.markdown(t("bib.intro", L))
    left, right = st.columns(2)
    with left:
        if result and st.button(t("bib.from_proposal", L), type="primary"):
            with st.spinner(t("bib.searching", L)):
                refs = bibliography.from_proposal(result[0], L)
            if refs and all(r.status == "not_found" for r in refs) and bibliography.http_get("https://api.crossref.org/") is None:
                st.error(t("bib.offline", L))
            st.session_state["bib"] = refs
        elif not result:
            st.info(t("bib.need_proposal", L))
    with right:
        zotero = st.file_uploader(t("bib.zotero", L), type=["json"], key=f"zotero_{st.session_state.get('zotero_round', 0)}")
        if zotero:
            try:
                st.session_state["bib"] = bibliography.from_zotero(zotero.getvalue(), L)
            except (json.JSONDecodeError, TypeError, AttributeError) as e:
                st.error(t("bib.zotero_bad", L, e=e))
    if st.session_state.get("bib"):
        st.button(t("bib.clear", L), icon="🧹", on_click=clear_references)
    show_references(st.session_state.get("bib"), L, Path(uploaded.name).stem if uploaded else "zotero")
