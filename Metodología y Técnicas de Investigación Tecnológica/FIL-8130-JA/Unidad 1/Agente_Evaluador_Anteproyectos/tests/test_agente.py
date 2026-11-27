"""Pruebas del agente: reglas APA 7, estructura, informes y evaluación con IA (cliente simulado)."""
import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from evaluador import agente, apa, ia, lector, reporte  # noqa: E402
from evaluador.modelos import cargar_rubrica  # noqa: E402

EJEMPLOS = RAIZ / "ejemplos"


@pytest.fixture(scope="session", autouse=True)
def ejemplos():
    subprocess.run([sys.executable, str(EJEMPLOS / "crear_ejemplos.py")], check=True, capture_output=True)


def reglas(inf):
    return {h.regla for h in inf.hallazgos}


def evaluar_texto(tmp_path, texto, nombre="prueba.md"):
    ruta = tmp_path / nombre
    ruta.write_text(texto, encoding="utf-8")
    return agente.evaluar(ruta, usar_ia=False)


# --- Ejemplos completos ----------------------------------------------------

def test_anteproyecto_correcto_sin_errores_apa():
    inf = agente.evaluar(EJEMPLOS / "anteproyecto_correcto.docx", usar_ia=False)
    assert inf.conteo()["error"] == 0
    assert inf.puntaje_apa == 100
    assert all(s.encontrada for s in inf.secciones.values() if s.obligatoria)
    assert all(r.citada for r in inf.resultado_apa.referencias)


def test_anteproyecto_con_errores_detecta_los_errores_sembrados():
    inf = agente.evaluar(EJEMPLOS / "anteproyecto_con_errores.docx", usar_ia=False)
    esperadas = {"seccion_ausente", "objetivo_sin_infinitivo", "objetivo_verbo_vago", "et_al_dos_autores",
                 "cita_sin_referencia", "cita_textual_sin_pagina", "formato_doi", "et_al_en_referencia",
                 "orden_alfabetico", "nombre_completo", "titulo_lista", "recuperado_de", "fuente_no_academica",
                 "referencia_no_citada", "fuente", "interlineado", "margenes", "numero_pagina", "sangria_francesa",
                 "sin_cursiva"}
    assert esperadas <= reglas(inf)
    assert inf.puntaje_apa < 75


# --- Reglas APA concretas ----------------------------------------------------

DOC = """Título
Un modelo para predecir la deserción estudiantil con datos académicos

Planteamiento del problema
{cuerpo}

Referencias
{refs}
"""


def test_cita_parentetica_multiple_y_narrativa(tmp_path):
    cuerpo = "Los árboles funcionan bien (Breiman, 2001; Chen y Guestrin, 2016). Según Romero y Ventura (2020), es útil."
    refs = ("Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5–32. https://doi.org/10.1023/A:1010933404324\n\n"
            "Chen, T., y Guestrin, C. (2016). XGBoost: A scalable tree boosting system. ACM. https://doi.org/10.1145/2939672.2939785\n\n"
            "Romero, C., y Ventura, S. (2020). Educational data mining. WIREs, 10(3), Artículo e1355. https://doi.org/10.1002/widm.1355")
    inf = evaluar_texto(tmp_path, DOC.format(cuerpo=cuerpo, refs=refs))
    citas = inf.resultado_apa.citas
    assert {c.apellido for c in citas} == {"breiman", "chen", "romero"}
    assert all(c.referencia for c in citas)
    assert "cita_sin_referencia" not in reglas(inf) and "referencia_no_citada" not in reglas(inf)


def test_autor_mas_cercano_en_citas_narrativas_seguidas(tmp_path):
    cuerpo = "Como indican Breiman (2001) y Chen y Guestrin (2016), los ensambles son robustos."
    refs = ("Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5–32.\n\n"
            "Chen, T., y Guestrin, C. (2016). XGBoost: A scalable tree boosting system. ACM.")
    inf = evaluar_texto(tmp_path, DOC.format(cuerpo=cuerpo, refs=refs))
    assert [(c.apellido, c.anio) for c in inf.resultado_apa.citas] == [("breiman", "2001"), ("chen", "2016")]


def test_falta_et_al_con_tres_autores(tmp_path):
    cuerpo = "El sobremuestreo ayuda (Chawla, Bowyer y Hall, 2002)."
    refs = "Chawla, N. V., Bowyer, K. W., y Hall, L. O. (2002). SMOTE. Journal of Artificial Intelligence Research, 16, 321–357."
    inf = evaluar_texto(tmp_path, DOC.format(cuerpo=cuerpo, refs=refs))
    assert "falta_et_al" in reglas(inf)


def test_apellido_compuesto_y_autor_corporativo(tmp_path):
    cuerpo = ("Se sigue a Hernández-Sampieri y Mendoza Torres (2018) y las normas de la American Psychological Association (2020).")
    refs = ("American Psychological Association. (2020). Publication manual of the American Psychological Association (7.ª ed.).\n\n"
            "Hernández-Sampieri, R., y Mendoza Torres, C. P. (2018). Metodología de la investigación. McGraw-Hill.")
    inf = evaluar_texto(tmp_path, DOC.format(cuerpo=cuerpo, refs=refs))
    assert all(c.referencia for c in inf.resultado_apa.citas)
    assert len(inf.resultado_apa.citas) == 2


def test_referencia_sin_formato_autor_fecha(tmp_path):
    inf = evaluar_texto(tmp_path, DOC.format(cuerpo="Texto sin citas.", refs="Random forests, Breiman, Machine Learning 2001."))
    assert "estructura_referencia" in reglas(inf)


def test_pdf_y_texto_no_revisan_formato(tmp_path):
    inf = evaluar_texto(tmp_path, DOC.format(cuerpo="Texto.", refs="Breiman, L. (2001). Random forests. Machine Learning."))
    assert "formato" not in inf.resultado_apa.puntajes


# --- Estructura ----------------------------------------------------------------

def test_titulo_de_portada_se_infiere():
    inf = agente.evaluar(EJEMPLOS / "anteproyecto_correcto.docx", usar_ia=False)
    t = inf.secciones["titulo"]
    assert t.encontrada and t.inferida
    titulo = next(p.texto for p in inf.documento.parrafos if p.indice == t.parrafos[0])
    assert titulo.startswith("Predicción de la deserción")


def test_rubrica_debe_sumar_100(tmp_path):
    datos = cargar_rubrica()
    datos["criterios"][0]["peso"] = 50
    ruta = tmp_path / "rubrica.json"
    ruta.write_text(json.dumps(datos), encoding="utf-8")
    with pytest.raises(ValueError):
        cargar_rubrica(ruta)


# --- Evaluación con IA (cliente simulado, sin costo) --------------------------

class ClienteSimulado:
    def __init__(self, rubrica, stop_reason="end_turn"):
        criterios = [ia.CriterioEvaluado(id=c["id"], nivel=3, justificacion="Cumple en general.", evidencia="[P5] «…»", mejora="Precisar.")
                     for c in rubrica["criterios"] if not c.get("automatico")]
        salida = ia.EvaluacionIA(
            resumen="Anteproyecto sólido.", criterios=criterios,
            coherencia=ia.Coherencia(valoracion="alta", problema_y_objetivos="Coherentes.", objetivos_y_metodologia="Cada objetivo tiene método.",
                                     preguntas_y_objetivos="Alineadas."),
            fortalezas=["Problema bien delimitado."], mejoras_prioritarias=["Agregar fuentes recientes."],
            observaciones_apa=[], linea_investigacion="Analítica del aprendizaje.")
        self.llamadas = []

        def parse(**kwargs):
            self.llamadas.append(kwargs)
            return SimpleNamespace(stop_reason=stop_reason, parsed_output=None if stop_reason == "refusal" else salida)

        self.beta = SimpleNamespace(messages=SimpleNamespace(parse=parse))


def test_nota_con_ia_simulada_y_parametros_de_la_llamada():
    rub = cargar_rubrica()
    cliente = ClienteSimulado(rub)
    inf = agente.evaluar(EJEMPLOS / "anteproyecto_correcto.docx", rub, cliente=cliente)
    # 90 puntos de criterios de IA con nivel 3 de 4, más 10 de APA al 100%
    assert inf.nota == pytest.approx(90 * 3 / 4 + 10)
    args = cliente.llamadas[0]
    assert args["model"] == ia.MODELO and args["output_format"] is ia.EvaluacionIA
    assert args["fallbacks"] == "default" and "[P1]" in args["messages"][0]["content"]


def test_rechazo_de_la_ia_no_rompe_el_informe():
    rub = cargar_rubrica()
    inf = agente.evaluar(EJEMPLOS / "anteproyecto_correcto.docx", rub, cliente=ClienteSimulado(rub, "refusal"))
    assert inf.evaluacion_ia is None and inf.error_ia and inf.nota is None


def test_informes_html_docx_json(tmp_path):
    rub = cargar_rubrica()
    inf = agente.evaluar(EJEMPLOS / "anteproyecto_con_errores.docx", rub, cliente=ClienteSimulado(rub))
    rutas = reporte.guardar(inf, tmp_path)
    html = rutas["html"].read_text(encoding="utf-8")
    assert "Nota estimada" in html and "Coherencia interna" in html and "<script" not in html
    datos = json.loads(rutas["json"].read_text(encoding="utf-8"))
    assert datos["nota"] == inf.nota and datos["conteo_hallazgos"]["error"] > 0
    assert lector.leer(rutas["docx"]).parrafos


def test_html_escapa_contenido_del_documento(tmp_path):
    inf = evaluar_texto(tmp_path, DOC.format(cuerpo="<script>alert(1)</script> (Pérez, 2020).", refs="Pérez, J. (2019). Algo. Editorial."))
    assert "<script>alert" not in reporte.a_html(inf)


def test_seccion_ausente_limita_el_criterio_a_nivel_1():
    rub = cargar_rubrica()
    inf = agente.evaluar(EJEMPLOS / "anteproyecto_con_errores.docx", rub, cliente=ClienteSimulado(rub))
    crono = next(f for f in inf.criterios() if f["id"] == "cronograma")
    assert crono["nivel"] == 1 and crono["fuente"] == "Reglas de estructura"


def test_docx_con_medidas_decimales(tmp_path):
    """Google Docs exporta medidas como «883.0000000000001»; antes rompían la lectura."""
    import re
    import zipfile

    origen, destino = EJEMPLOS / "anteproyecto_correcto.docx", tmp_path / "decimales.docx"
    with zipfile.ZipFile(origen) as zin, zipfile.ZipFile(destino, "w") as zout:
        for item in zin.infolist():
            datos = zin.read(item.filename)
            if item.filename == "word/document.xml":
                texto = datos.decode()
                texto = re.sub(r'w:top="\d+"', 'w:top="883.0000000000001"', texto)
                texto = re.sub(r'w:firstLine="(\d+)"', r'w:firstLine="\1.0000000000001"', texto)
                texto = re.sub(r'w:hanging="(\d+)"', r'w:hanging="\1.5"', texto)
                datos = texto.encode()
            zout.writestr(item, datos)
    inf = agente.evaluar(destino, usar_ia=False)
    assert inf.documento.formato.margenes_cm["superior"] == pytest.approx(1.56, abs=0.01)
    assert inf.conteo()["error"] == 0


def test_archivo_que_no_es_word(tmp_path):
    falso = tmp_path / "falso.docx"
    falso.write_text("no soy un docx", encoding="utf-8")
    with pytest.raises(ValueError, match="no es un documento de Word"):
        agente.evaluar(falso, usar_ia=False)


def test_reglas_de_referencia_son_extensibles(tmp_path, monkeypatch):
    """Agregar una regla es agregar una entrada a la tabla, sin tocar la función que las aplica."""
    nueva = apa.ReglaReferencia("sin_doi", "sugerencia", lambda r: "doi.org" not in r.texto,
                                "La referencia no tiene DOI.", "Agregue el DOI si existe.")
    monkeypatch.setattr(apa, "REGLAS_REFERENCIA", apa.REGLAS_REFERENCIA + (nueva,))
    inf = evaluar_texto(tmp_path, DOC.format(cuerpo="Texto (Breiman, 2001).", refs="Breiman, L. (2001). Random forests. Machine Learning."))
    assert "sin_doi" in reglas(inf)


def test_cursiva_no_se_exige_en_texto_plano(tmp_path):
    inf = evaluar_texto(tmp_path, DOC.format(cuerpo="Texto (Breiman, 2001).", refs="Breiman, L. (2001). Random forests. Machine Learning."))
    assert "sin_cursiva" not in reglas(inf)
