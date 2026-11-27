"""Lectura de anteproyectos en Word (.docx), PDF o texto plano.

De un .docx se conserva, además del texto, el formato que exige APA 7
(fuente, interlineado, sangrías, márgenes y número de página). De un PDF o
de un texto plano solo se puede revisar el contenido.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

CM_POR_EMU = 1 / 360000


@dataclass
class Parrafo:
    indice: int
    texto: str
    estilo: str = ""
    es_titulo: bool = False
    fuente: str | None = None
    tamano: float | None = None
    interlineado: float | None = None   # 2.0 = doble
    sangria_primera_cm: float | None = None
    sangria_izquierda_cm: float | None = None
    alineacion: str | None = None
    tiene_cursiva: bool | None = None   # None cuando el formato no se puede leer (PDF, texto)


@dataclass
class FormatoDocumento:
    margenes_cm: dict[str, float] = field(default_factory=dict)
    tiene_numero_pagina: bool = False
    fuente_base: str | None = None
    tamano_base: float | None = None


@dataclass
class Documento:
    nombre: str
    tipo: str                      # docx | pdf | texto
    parrafos: list[Parrafo]
    formato: FormatoDocumento | None = None

    @property
    def texto(self) -> str:
        return "\n".join(p.texto for p in self.parrafos)

    def parrafos_de(self, indices) -> list[Parrafo]:
        """Párrafos con esos números, en el orden del documento."""
        buscados = set(indices)
        return [p for p in self.parrafos if p.indice in buscados]

    def texto_numerado(self) -> str:
        """Texto con el número de cada párrafo, para que la IA cite ubicaciones."""
        return "\n".join(f"[P{p.indice}] {p.texto}" for p in self.parrafos)


def leer(ruta: str | Path, nombre: str | None = None) -> Documento:
    ruta = Path(ruta)
    nombre = nombre or ruta.name
    ext = ruta.suffix.lower()
    if ext == ".docx":
        return _leer_docx(ruta, nombre)
    if ext == ".pdf":
        return _leer_pdf(ruta, nombre)
    if ext in {".txt", ".md"}:
        return _desde_texto(ruta.read_text(encoding="utf-8"), nombre)
    raise ValueError(f"Formato no admitido: {ext}. Use .docx, .pdf, .txt o .md.")


# --- Word -----------------------------------------------------------------

def _cm(valor) -> float | None:
    return None if valor is None else round(valor * CM_POR_EMU, 2)


def _interlineado(pf, base) -> float | None:
    from docx.enum.text import WD_LINE_SPACING

    regla = pf.line_spacing_rule if pf.line_spacing_rule is not None else (base.line_spacing_rule if base else None)
    valor = pf.line_spacing if pf.line_spacing is not None else (base.line_spacing if base else None)
    if regla == WD_LINE_SPACING.DOUBLE:
        return 2.0
    if regla == WD_LINE_SPACING.ONE_POINT_FIVE:
        return 1.5
    if regla == WD_LINE_SPACING.SINGLE:
        return 1.0
    if isinstance(valor, float):
        return round(valor, 2)
    return None


def _fuente_parrafo(p, base_nombre, base_tamano):
    nombres = {r.font.name for r in p.runs if r.text.strip() and r.font.name}
    tamanos = {r.font.size.pt for r in p.runs if r.text.strip() and r.font.size}
    estilo = p.style.font if p.style is not None else None
    nombre = next(iter(nombres)) if len(nombres) == 1 else (estilo.name if estilo and estilo.name else base_nombre)
    tamano = next(iter(tamanos)) if len(tamanos) == 1 else (estilo.size.pt if estilo and estilo.size else base_tamano)
    return nombre, tamano


MEDIDA_DECIMAL = re.compile(rb'(\sw:[A-Za-z]+=")(-?\d+\.\d+)(")')


def _normalizar_docx(ruta: Path):
    """Redondea medidas con decimales («883.0000000000001»).

    Google Docs y otros editores las escriben así, pero el formato de Word
    exige enteros y python-docx no las acepta. Word las redondea al abrir el
    archivo; aquí se hace lo mismo, en memoria, sin tocar el original.
    """
    import io
    import zipfile

    salida = io.BytesIO()
    with zipfile.ZipFile(ruta) as zin, zipfile.ZipFile(salida, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            datos = zin.read(item.filename)
            if item.filename.startswith("word/") and item.filename.endswith(".xml"):
                datos = MEDIDA_DECIMAL.sub(lambda m: m[1] + str(round(float(m[2]))).encode() + m[3], datos)
            zout.writestr(item, datos)
    salida.seek(0)
    return salida


def _leer_docx(ruta: Path, nombre: str) -> Documento:
    import zipfile

    import docx

    try:
        d = docx.Document(_normalizar_docx(ruta))
    except (zipfile.BadZipFile, KeyError) as e:
        raise ValueError("El archivo no es un documento de Word válido (.docx). Ábralo en Word y guárdelo de nuevo.") from e
    normal = d.styles["Normal"]
    base_nombre = normal.font.name
    base_tamano = normal.font.size.pt if normal.font.size else None
    base_pf = normal.paragraph_format

    parrafos: list[Parrafo] = []
    for p in d.paragraphs:
        texto = p.text.strip()
        if not texto:
            continue
        pf = p.paragraph_format
        estilo = p.style.name if p.style is not None else ""
        fuente, tamano = _fuente_parrafo(p, base_nombre, base_tamano)
        sangria_1 = pf.first_line_indent if pf.first_line_indent is not None else base_pf.first_line_indent
        sangria_i = pf.left_indent if pf.left_indent is not None else base_pf.left_indent
        alin = pf.alignment if pf.alignment is not None else base_pf.alignment
        parrafos.append(Parrafo(
            indice=len(parrafos) + 1, texto=texto, estilo=estilo,
            es_titulo=_parece_titulo(texto, estilo),
            fuente=fuente, tamano=tamano, interlineado=_interlineado(pf, base_pf),
            sangria_primera_cm=_cm(sangria_1), sangria_izquierda_cm=_cm(sangria_i),
            alineacion=str(alin).split(".")[-1].split(" ")[0].lower() if alin is not None else None,
            tiene_cursiva=any(r.italic or (r.style is not None and r.style.font.italic) for r in p.runs if r.text.strip()),
        ))

    s = d.sections[0]
    formato = FormatoDocumento(
        margenes_cm={"superior": _cm(s.top_margin), "inferior": _cm(s.bottom_margin),
                     "izquierdo": _cm(s.left_margin), "derecho": _cm(s.right_margin)},
        tiene_numero_pagina=_tiene_numero_pagina(d),
        fuente_base=base_nombre, tamano_base=base_tamano,
    )
    return Documento(nombre=nombre, tipo="docx", parrafos=parrafos, formato=formato)


def _tiene_numero_pagina(d) -> bool:
    for s in d.sections:
        for parte in (s.header, s.first_page_header, s.even_page_header):
            try:
                xml = parte._element.xml
            except Exception:
                continue
            if re.search(r"instrText[^>]*>\s*PAGE\b|w:instr=\"\s*PAGE\b", xml):
                return True
    return False


# --- PDF y texto ----------------------------------------------------------

def _leer_pdf(ruta: Path, nombre: str) -> Documento:
    from pypdf import PdfReader

    lineas: list[str] = []
    for pagina in PdfReader(str(ruta)).pages:
        lineas.extend((pagina.extract_text() or "").splitlines())
        lineas.append("")
    return _desde_lineas(lineas, nombre, "pdf")


def _desde_texto(texto: str, nombre: str) -> Documento:
    return _desde_lineas(texto.splitlines(), nombre, "texto")


def _desde_lineas(lineas: list[str], nombre: str, tipo: str) -> Documento:
    """Une líneas cortadas del PDF en párrafos; un título queda como párrafo propio."""
    parrafos: list[Parrafo] = []
    actual: list[str] = []

    def cerrar():
        if actual:
            texto = re.sub(r"\s+", " ", " ".join(actual)).strip()
            if texto:
                parrafos.append(Parrafo(indice=len(parrafos) + 1, texto=texto, es_titulo=_parece_titulo(texto, "")))
            actual.clear()

    for linea in lineas:
        limpia = linea.strip().lstrip("#").strip()
        if not limpia or re.fullmatch(r"\d{1,3}", limpia):   # línea vacía o número de página suelto
            cerrar()
            continue
        if _parece_titulo(limpia, ""):
            cerrar()
            actual.append(limpia)
            cerrar()
            continue
        actual.append(limpia)
    cerrar()
    return Documento(nombre=nombre, tipo=tipo, parrafos=parrafos)


def _parece_titulo(texto: str, estilo: str) -> bool:
    estilo = (estilo or "").lower()
    if estilo.startswith(("heading", "título", "titulo", "title")):
        return True
    palabras = texto.split()
    return (0 < len(palabras) <= 8 and not texto.endswith((".", ",", ";", ":")) and texto[:1].isupper()
            and not re.search(r"\(\d{4}", texto))
