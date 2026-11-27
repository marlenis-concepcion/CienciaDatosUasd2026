"""Informe de evaluación en HTML (para leer y compartir), Word (para entregar) y JSON."""
from __future__ import annotations

import json
from html import escape
from pathlib import Path

from .agente import Informe
from .ia import MODELO

ETIQUETA = {"error": "Error", "advertencia": "Advertencia", "sugerencia": "Sugerencia"}
CATEGORIA = {"estructura": "Estructura", "referencias": "Referencias APA", "citas": "Citas APA", "formato": "Formato APA"}
NIVEL = {4: "Excelente", 3: "Bueno", 2: "En desarrollo", 1: "Insuficiente"}


def a_json(inf: Informe) -> dict:
    ev = inf.evaluacion_ia
    return {
        "documento": inf.documento.nombre, "tipo": inf.documento.tipo, "fecha": inf.fecha,
        "modelo_ia": MODELO if ev else None, "nota": inf.nota, "puntaje_apa": inf.puntaje_apa,
        "puntajes_apa": inf.resultado_apa.puntajes, "conteo_hallazgos": inf.conteo(),
        "criterios": inf.criterios(),
        "secciones": [{"id": s.id, "nombre": s.nombre, "obligatoria": s.obligatoria, "encontrada": s.encontrada,
                       "inferida": s.inferida, "titulo": s.titulo_en_documento} for s in inf.secciones.values()],
        "hallazgos": [h.a_dict() for h in inf.hallazgos],
        "referencias": [{"numero": r.numero, "texto": r.texto, "valida": r.valida, "citada": r.citada,
                         "autores": r.n_autores, "anio": r.anio} for r in inf.resultado_apa.referencias],
        "citas": [{"parrafo": c.parrafo, "texto": c.texto, "referencia": c.referencia} for c in inf.resultado_apa.citas],
        "evaluacion_ia": ev.model_dump() if ev else None, "error_ia": inf.error_ia,
    }


# --- HTML ------------------------------------------------------------------

CSS = """
:root{--tinta:#16243a;--suave:#5b6b7c;--linea:#dfe7ea;--fondo:#ffffff;--panel:#f3f7f8;--acento:#0e7c86;--acento2:#e8a33d;
--error:#b3261e;--adv:#9a6400;--sug:#2d6a8f;--ok:#2e7d4f}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--tinta:#e8eef2;--suave:#9fb0be;--linea:#2c3a46;--fondo:#0f1820;--panel:#16232d;--acento:#3fb6bf;--error:#ff8a80;--adv:#f0b860;--sug:#7cc0e8;--ok:#6fcf97}}
*{box-sizing:border-box}body{margin:0;background:var(--fondo);color:var(--tinta);font:15px/1.55 -apple-system,"Segoe UI",Calibri,Arial,sans-serif}
main{max-width:1040px;margin:0 auto;padding:32px 16px 64px}h1{font:600 28px/1.2 Cambria,Georgia,serif;margin:0 0 6px}
h2{font:600 20px/1.3 Cambria,Georgia,serif;margin:36px 0 12px}.meta{color:var(--suave);font-size:13px}
.resumen{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin-top:20px}
.tarjeta{background:var(--panel);border-radius:10px;padding:14px 16px}.tarjeta b{display:block;font:600 30px/1.1 Cambria,Georgia,serif}
.tarjeta span{color:var(--suave);font-size:13px}.nota b{color:var(--acento)}
table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid var(--linea)}
th{color:var(--suave);font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.03em}
.tabla{overflow-x:auto}.barra{height:8px;background:var(--linea);border-radius:4px;min-width:90px}.barra i{display:block;height:100%;border-radius:4px;background:var(--acento)}
.chip{display:inline-block;font-size:12px;font-weight:600;padding:2px 8px;border-radius:999px;white-space:nowrap}
.error{color:var(--error);background:color-mix(in srgb,var(--error) 12%,transparent)}.advertencia{color:var(--adv);background:color-mix(in srgb,var(--adv) 14%,transparent)}
.sugerencia{color:var(--sug);background:color-mix(in srgb,var(--sug) 12%,transparent)}.si{color:var(--ok)}.no{color:var(--error)}
.frag{color:var(--suave);font-style:italic;font-size:13px}.aviso{background:var(--panel);border-radius:10px;padding:12px 16px;color:var(--suave)}
.dos{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}.dos ul{margin:0;padding-left:20px}
.sec{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:6px 16px;padding:0;list-style:none}
details{margin-top:8px}summary{cursor:pointer;font-weight:600}footer{margin-top:40px;color:var(--suave);font-size:12px}
@media print{.tabla{overflow:visible}body{font-size:12px}}
"""


def _e(x) -> str:
    return escape(str(x or ""))


def a_html(inf: Informe) -> str:
    ev, c = inf.evaluacion_ia, inf.conteo()
    nota = f"{inf.nota:.1f}" if inf.nota is not None else "—"
    filas_crit = ""
    for f in inf.criterios():
        nivel = f"{f['nivel']} · {NIVEL[f['nivel']]}" if f["nivel"] else "Sin evaluar"
        ancho = (f["nivel"] or 0) * 25
        detalle = "".join(x for x in (
            f"<div>{_e(f['justificacion'])}</div>" if f["justificacion"] else "",
            f"<div class=frag>{_e(f['evidencia'])}</div>" if f["evidencia"] else "",
            f"<div><b>Mejora:</b> {_e(f['mejora'])}</div>" if f["mejora"] else ""))
        puntos = f"{f['puntos']:.1f} / {f['peso']}" if f["puntos"] is not None else f"— / {f['peso']}"
        filas_crit += (f"<tr><td><b>{_e(f['nombre'])}</b><div class=meta>{_e(f['fuente'])}</div></td><td>{nivel}"
                       f"<div class=barra><i style='width:{ancho}%'></i></div></td><td>{puntos}</td><td>{detalle}</td></tr>")

    filas_h = "".join(
        f"<tr><td><span class='chip {h.severidad}'>{ETIQUETA[h.severidad]}</span></td><td>{CATEGORIA[h.categoria]}</td>"
        f"<td>{_e(h.mensaje)}<div class=frag>{_e(h.fragmento)}</div></td><td>{_e(h.sugerencia)}</td><td>{_e(h.ubicacion)}</td></tr>"
        for h in inf.hallazgos) or "<tr><td colspan=5>Sin hallazgos.</td></tr>"

    secciones = "".join(
        f"<li><span class={'si' if s.encontrada else 'no'}>{'✓' if s.encontrada else '✗'}</span> {_e(s.nombre)}"
        f"{' <span class=meta>(opcional)</span>' if not s.obligatoria else ''}{' <span class=meta>(portada)</span>' if s.inferida else ''}</li>"
        for s in inf.secciones.values())

    refs = "".join(
        f"<tr><td>{r.numero}</td><td>{_e(r.texto)}</td><td class={'si' if r.citada else 'no'}>{'Sí' if r.citada else 'No'}</td></tr>"
        for r in inf.resultado_apa.referencias) or "<tr><td colspan=3>No se encontró la lista de referencias.</td></tr>"

    bloque_ia = ""
    if ev:
        obs = "".join(f"<tr><td>{_e(o.ubicacion)}</td><td>{_e(o.problema)}<div class=frag>{_e(o.fragmento)}</div></td><td>{_e(o.correccion)}</td></tr>"
                      for o in ev.observaciones_apa)
        bloque_ia = (
            f"<h2>Valoración general</h2><p>{_e(ev.resumen)}</p>"
            f"<div class=dos><div class=tarjeta><h3>Fortalezas</h3><ul>{''.join(f'<li>{_e(x)}</li>' for x in ev.fortalezas)}</ul></div>"
            f"<div class=tarjeta><h3>Mejoras prioritarias</h3><ol>{''.join(f'<li>{_e(x)}</li>' for x in ev.mejoras_prioritarias)}</ol></div></div>"
            f"<h2>Coherencia interna · {_e(ev.coherencia.valoracion)}</h2><div class=tabla><table>"
            f"<tr><th>Relación</th><th>Valoración</th></tr>"
            f"<tr><td>Problema y objetivos</td><td>{_e(ev.coherencia.problema_y_objetivos)}</td></tr>"
            f"<tr><td>Preguntas y objetivos</td><td>{_e(ev.coherencia.preguntas_y_objetivos)}</td></tr>"
            f"<tr><td>Objetivos y metodología</td><td>{_e(ev.coherencia.objetivos_y_metodologia)}</td></tr></table></div>"
            f"<p><b>Línea de investigación:</b> {_e(ev.linea_investigacion)}</p>"
            + (f"<h2>Observaciones APA de la IA</h2><div class=tabla><table><tr><th>Ubicación</th><th>Problema</th><th>Corrección</th></tr>{obs}</table></div>" if obs else ""))
    elif inf.error_ia:
        bloque_ia = f"<p class=aviso>{_e(inf.error_ia)} Se muestran solo las revisiones automáticas de estructura y APA.</p>"

    pa = inf.resultado_apa.puntajes
    return f"""<!doctype html><html lang=es><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>Evaluación de anteproyecto</title><style>{CSS}</style></head><body><main>
<h1>Evaluación del anteproyecto</h1>
<div class=meta>{_e(inf.documento.nombre)} · {inf.fecha} · {'Rúbrica + APA 7 + IA (' + _e(MODELO) + ')' if ev else 'Rúbrica + APA 7 (sin IA)'}</div>
<div class=resumen>
<div class="tarjeta nota"><b>{nota}</b><span>Nota estimada sobre 100</span></div>
<div class=tarjeta><b>{inf.puntaje_apa:.0f}</b><span>Puntaje APA 7 · referencias {pa.get('referencias', 0):.0f} · citas {pa.get('citas', 0):.0f}{' · formato ' + format(pa['formato'], '.0f') if 'formato' in pa else ''}</span></div>
<div class=tarjeta><b>{c['error']}</b><span>errores</span></div>
<div class=tarjeta><b>{c['advertencia']}</b><span>advertencias · {c['sugerencia']} sugerencias</span></div>
</div>
{bloque_ia}
<h2>Calificación por criterio</h2><div class=tabla><table><tr><th>Criterio</th><th>Nivel</th><th>Puntos</th><th>Justificación</th></tr>{filas_crit}</table></div>
<h2>Estructura del anteproyecto</h2><ul class=sec>{secciones}</ul>
<h2>Hallazgos de estructura y APA 7</h2><div class=tabla><table><tr><th>Tipo</th><th>Área</th><th>Hallazgo</th><th>Cómo corregirlo</th><th>Ubicación</th></tr>{filas_h}</table></div>
<h2>Referencias y su uso en el texto</h2><div class=tabla><table><tr><th>#</th><th>Referencia</th><th>¿Se cita?</th></tr>{refs}</table></div>
<details><summary>Cómo se calcula la nota</summary><p>Cada criterio recibe un nivel de 1 a 4 y aporta <i>peso × nivel ÷ 4</i> puntos.
El criterio APA se calcula con reglas automáticas: 40% referencias bien formadas, 40% citas emparejadas con su referencia (y referencias citadas)
y 20% formato del documento (solo en Word). Los demás criterios los califica la IA citando evidencia del documento. «P#» es el número de párrafo.</p></details>
<footer>Agente evaluador de anteproyectos · Metodología y Técnicas de Investigación Tecnológica (FIL-8130-JA) · UASD.
La nota es una estimación formativa para mejorar el documento; no sustituye la evaluación del docente.</footer>
</main></body></html>"""


# --- Word ------------------------------------------------------------------

def a_docx(inf: Informe, ruta: str | Path) -> None:
    import docx
    from docx.enum.text import WD_LINE_SPACING
    from docx.shared import Cm, Pt, RGBColor

    d = docx.Document()
    for s in d.sections:
        s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Cm(2.54)
    st = d.styles["Normal"]
    st.font.name, st.font.size = "Calibri", Pt(11)
    st.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    st.paragraph_format.space_after = Pt(6)
    azul = RGBColor(0x0E, 0x5E, 0x6F)

    def h(texto, nivel=1):
        p = d.add_heading(texto, level=nivel)
        for r in p.runs:
            r.font.color.rgb = azul
            r.font.name = "Cambria"

    def tabla(encabezados, filas, anchos=None):
        t = d.add_table(rows=1, cols=len(encabezados))
        t.style = "Light Grid Accent 1"
        for i, e in enumerate(encabezados):
            t.rows[0].cells[i].text = e
        for fila in filas:
            celdas = t.add_row().cells
            for i, v in enumerate(fila):
                celdas[i].text = str(v)
        for fila in t.rows:
            for i, celda in enumerate(fila.cells):
                if anchos:
                    celda.width = Cm(anchos[i])
                for p in celda.paragraphs:
                    for r in p.runs:
                        r.font.size = Pt(9.5)

    ev, c = inf.evaluacion_ia, inf.conteo()
    h("Evaluación del anteproyecto", 0)
    d.add_paragraph(f"Documento: {inf.documento.nombre} · Fecha: {inf.fecha} · "
                    + (f"Evaluado con rúbrica, reglas APA 7 e IA ({MODELO})." if ev else "Evaluado con rúbrica y reglas APA 7 (sin IA)."))
    p = d.add_paragraph()
    p.add_run(f"Nota estimada: {inf.nota:.1f}/100" if inf.nota is not None else "Nota estimada: no disponible sin IA").bold = True
    p.add_run(f"   ·   Puntaje APA 7: {inf.puntaje_apa:.0f}/100   ·   {c['error']} errores, {c['advertencia']} advertencias, {c['sugerencia']} sugerencias")
    if inf.error_ia:
        d.add_paragraph(inf.error_ia)

    if ev:
        h("Valoración general")
        d.add_paragraph(ev.resumen)
        h("Fortalezas", 2)
        for x in ev.fortalezas:
            d.add_paragraph(x, style="List Bullet")
        h("Mejoras prioritarias", 2)
        for x in ev.mejoras_prioritarias:
            d.add_paragraph(x, style="List Number")
        h(f"Coherencia interna: {ev.coherencia.valoracion}", 2)
        tabla(["Relación", "Valoración"], [["Problema y objetivos", ev.coherencia.problema_y_objetivos],
                                            ["Preguntas y objetivos", ev.coherencia.preguntas_y_objetivos],
                                            ["Objetivos y metodología", ev.coherencia.objetivos_y_metodologia]], [4, 12.5])

    h("Calificación por criterio")
    tabla(["Criterio", "Nivel", "Puntos", "Justificación y mejora"],
          [[f["nombre"], f"{f['nivel']} · {NIVEL[f['nivel']]}" if f["nivel"] else "—",
            f"{f['puntos']:.1f}/{f['peso']}" if f["puntos"] is not None else f"—/{f['peso']}",
            " ".join(x for x in (f["justificacion"], f["evidencia"], ("Mejora: " + f["mejora"]) if f["mejora"] else "") if x)]
           for f in inf.criterios()], [3.2, 2.4, 1.8, 9.1])

    h("Estructura")
    tabla(["Sección", "Estado"], [[s.nombre, ("Encontrada" + (" (portada)" if s.inferida else "")) if s.encontrada
                                   else ("Falta" if s.obligatoria else "No incluida (opcional)")] for s in inf.secciones.values()], [8, 8.5])

    h("Hallazgos de estructura y APA 7")
    tabla(["Tipo", "Hallazgo", "Cómo corregirlo", "Ubicación"],
          [[ETIQUETA[x.severidad], x.mensaje + (f" «{x.fragmento}»" if x.fragmento else ""), x.sugerencia, x.ubicacion] for x in inf.hallazgos]
          or [["—", "Sin hallazgos", "", ""]], [2.2, 7.3, 4.8, 2.2])

    if ev and ev.observaciones_apa:
        h("Observaciones APA de la IA", 2)
        tabla(["Ubicación", "Problema", "Corrección"], [[o.ubicacion, o.problema, o.correccion] for o in ev.observaciones_apa], [2.5, 7, 7])

    d.add_paragraph("La nota es una estimación formativa para mejorar el documento; no sustituye la evaluación del docente.").runs[0].italic = True
    d.core_properties.title = "Evaluación del anteproyecto"
    d.core_properties.author = "Agente evaluador de anteproyectos"
    d.save(str(ruta))


def guardar(inf: Informe, carpeta: str | Path) -> dict[str, Path]:
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    base = Path(inf.documento.nombre).stem
    rutas = {"html": carpeta / f"{base}_evaluacion.html", "docx": carpeta / f"{base}_evaluacion.docx", "json": carpeta / f"{base}_evaluacion.json"}
    rutas["html"].write_text(a_html(inf), encoding="utf-8")
    a_docx(inf, rutas["docx"])
    rutas["json"].write_text(json.dumps(a_json(inf), ensure_ascii=False, indent=2), encoding="utf-8")
    return rutas
