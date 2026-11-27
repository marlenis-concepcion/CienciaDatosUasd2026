"""Aplicación web del agente evaluador de anteproyectos (Streamlit).

    streamlit run app.py
"""
import json
import tempfile
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from evaluador import agente, ia, reporte
from evaluador.modelos import cargar_rubrica

st.set_page_config(page_title="Evaluador de anteproyectos · APA 7", page_icon="📑", layout="wide")

st.title("Agente evaluador de anteproyectos")
st.caption("Metodología y Técnicas de Investigación Tecnológica · FIL-8130-JA · UASD — "
           "Revisa la estructura, las normas APA 7 y, con IA, la calidad y coherencia del anteproyecto.")

with st.sidebar:
    st.header("Configuración")
    usar_ia = st.toggle("Evaluación con IA (Claude)", value=ia.disponible(),
                        help="Requiere la variable de entorno ANTHROPIC_API_KEY. Sin IA se aplican solo las reglas de estructura y APA.")
    if usar_ia and not ia.disponible():
        st.warning("No hay una clave de API configurada: se evaluará solo con reglas.")
    archivo_rubrica = st.file_uploader("Rúbrica personalizada (JSON, opcional)", type=["json"],
                                       help="Use el formato de evaluador/rubrica.json. Los pesos deben sumar 100.")
    st.markdown("**Qué revisa en APA 7**\n- Orden autor-fecha, DOI, «et al.», iniciales, orden alfabético\n"
                "- Cada cita con su referencia y cada referencia citada\n- Citas textuales con página; bloques desde 40 palabras\n"
                "- En Word: fuente, interlineado, márgenes, sangrías y número de página")

subido = st.file_uploader("Anteproyecto (.docx recomendado, también .pdf, .txt o .md)", type=["docx", "pdf", "txt", "md"])

if subido:
    try:
        rubrica = json.loads(archivo_rubrica.getvalue()) if archivo_rubrica else cargar_rubrica()
        if abs(sum(c["peso"] for c in rubrica["criterios"]) - 100) > 0.01:
            st.error("Los pesos de la rúbrica deben sumar 100.")
            st.stop()
    except (json.JSONDecodeError, KeyError) as e:
        st.error(f"La rúbrica no es válida: {e}")
        st.stop()

    with tempfile.TemporaryDirectory() as tmp:
        ruta = Path(tmp) / subido.name
        ruta.write_bytes(subido.getvalue())
        with st.spinner("Evaluando el anteproyecto…" + (" La IA puede tardar uno o dos minutos." if usar_ia and ia.disponible() else "")):
            try:
                inf = agente.evaluar(ruta, rubrica, usar_ia=usar_ia, nombre=subido.name)
            except ValueError as e:
                st.error(str(e))
                st.stop()
            except Exception as e:  # documento con una estructura interna inesperada
                st.error("No se pudo leer el documento. Ábralo en Word, use «Guardar como» .docx y vuelva a subirlo.")
                with st.expander("Detalle técnico"):
                    st.code(f"{type(e).__name__}: {e}")
                st.stop()
        rutas = reporte.guardar(inf, Path(tmp) / "informe")
        datos = {k: v.read_bytes() for k, v in rutas.items()}

    c = inf.conteo()
    a, b, d, e = st.columns(4)
    a.metric("Nota estimada", f"{inf.nota:.1f}" if inf.nota is not None else "Sin IA")
    b.metric("Puntaje APA 7", f"{inf.puntaje_apa:.0f}/100")
    d.metric("Errores", c["error"])
    e.metric("Advertencias", c["advertencia"])
    if inf.error_ia:
        st.info(inf.error_ia)

    base = Path(subido.name).stem
    x, y, z = st.columns(3)
    x.download_button("Descargar informe (Word)", datos["docx"], f"{base}_evaluacion.docx",
                      "application/vnd.openxmlformats-officedocument.wordprocessingml.document")
    y.download_button("Descargar informe (HTML)", datos["html"], f"{base}_evaluacion.html", "text/html")
    z.download_button("Descargar datos (JSON)", datos["json"], f"{base}_evaluacion.json", "application/json")
    components.html(datos["html"].decode("utf-8"), height=1800, scrolling=True)
else:
    st.info("Suba un anteproyecto para evaluarlo. Puede probar con los archivos de la carpeta «ejemplos».")
