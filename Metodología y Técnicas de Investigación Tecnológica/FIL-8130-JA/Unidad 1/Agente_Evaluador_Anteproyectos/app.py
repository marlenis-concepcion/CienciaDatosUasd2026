"""Web app for the thesis proposal evaluator (Streamlit), in English or Spanish.

    streamlit run app.py
"""
import json
import tempfile
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from evaluator import agent, ai, report
from evaluator.i18n import LANGUAGES, default_language, t
from evaluator.models import load_rubric, validate_rubric

st.set_page_config(page_title="Proposal evaluator · APA 7", page_icon="📑", layout="wide")

with st.sidebar:
    codes = list(LANGUAGES)
    L = st.selectbox("Language / Idioma", codes, index=codes.index(default_language()), format_func=LANGUAGES.get)
    st.header(t("app.settings", L))
    use_ai = st.toggle(t("app.use_ai", L), value=ai.available(), help=t("app.use_ai_help", L))
    if use_ai and not ai.available():
        st.warning(t("app.no_key", L))
    rubric_file = st.file_uploader(t("app.rubric", L), type=["json"], help=t("app.rubric_help", L))
    st.markdown(t("app.checks", L))

st.title(t("app.title", L))
st.caption(t("app.caption", L))
uploaded = st.file_uploader(t("app.upload", L), type=["docx", "pdf", "txt", "md"])

if not uploaded:
    st.info(t("app.start", L))
    st.stop()

try:
    rubric = validate_rubric(json.loads(rubric_file.getvalue())) if rubric_file else load_rubric()
except (json.JSONDecodeError, ValueError) as e:
    st.error(t("app.bad_rubric", L, e=e))
    st.stop()

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / uploaded.name
    path.write_bytes(uploaded.getvalue())
    wait = t("app.evaluating", L) + (t("app.ai_wait", L) if use_ai and ai.available() else "")
    with st.spinner(wait):
        try:
            r = agent.evaluate(path, rubric, use_ai=use_ai, name=uploaded.name, lang=L)
        except ValueError as e:
            st.error(str(e))
            st.stop()
        except Exception as e:  # a document with an unexpected internal structure
            st.error(t("app.unreadable", L))
            with st.expander(t("app.details", L)):
                st.code(f"{type(e).__name__}: {e}")
            st.stop()
    files = {kind: p.read_bytes() for kind, p in report.save(r, Path(tmp) / "report").items()}

c = r.counts()
a, b, d, e = st.columns(4)
a.metric(t("app.score", L), f"{r.score:.1f}" if r.score is not None else t("app.no_ai", L))
b.metric(t("app.apa", L), f"{r.apa_score:.0f}/100")
d.metric(t("app.errors", L), c["error"])
e.metric(t("app.warnings", L), c["warning"])
if r.ai_error:
    st.info(r.ai_error)

base = Path(uploaded.name).stem
x, y, z = st.columns(3)
x.download_button(t("app.download_docx", L), files["docx"], f"{base}_evaluation.docx",
                  "application/vnd.openxmlformats-officedocument.wordprocessingml.document")
y.download_button(t("app.download_html", L), files["html"], f"{base}_evaluation.html", "text/html")
z.download_button(t("app.download_json", L), files["json"], f"{base}_evaluation.json", "application/json")
components.html(files["html"].decode("utf-8"), height=1800, scrolling=True)
