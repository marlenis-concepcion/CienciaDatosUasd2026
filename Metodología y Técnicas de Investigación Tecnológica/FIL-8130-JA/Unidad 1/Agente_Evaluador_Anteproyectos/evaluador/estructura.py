"""Detección de las secciones del anteproyecto y revisión de su estructura."""
from __future__ import annotations

import re

from .lector import Documento
from .modelos import Hallazgo, Seccion, normalizar

NUMERACION = re.compile(r"^(?:cap[ií]tulo\s+[ivxlc\d]+[.:\-–]?\s*|[ivxlc]+[.)]\s+|\d+(?:\.\d+)*[.)]?\s+|[a-z][.)]\s+)", re.I)
VIÑETA = re.compile(r"^\s*(?:[-•*·▪●–]|\d+[.)]|[a-z][.)])\s*")
VERBOS_VAGOS = {"conocer", "saber", "entender", "comprender", "ver", "creer", "pensar", "aprender", "estudiar", "investigar"}
INSTITUCION = ("universidad", "facultad", "escuela", "maestria", "maestría", "uasd", "asignatura", "presentado", "sustentante", "asesor", "santo domingo", "republica", "matricula")


def _limpiar_titulo(texto: str) -> str:
    texto = NUMERACION.sub("", texto.strip())
    return normalizar(texto.rstrip(":.").strip())


def detectar_secciones(doc: Documento, rubrica: dict) -> dict[str, Seccion]:
    secciones = {s["id"]: Seccion(id=s["id"], nombre=s["nombre"], obligatoria=s["obligatoria"]) for s in rubrica["secciones"]}
    alias = [(normalizar(a), s["id"]) for s in rubrica["secciones"] for a in s["alias"]]
    alias.sort(key=lambda x: -len(x[0]))   # primero el alias más largo

    def seccion_de(p) -> str | None:
        if not p.es_titulo and len(p.texto.split()) > 8:
            return None
        t = _limpiar_titulo(p.texto)
        for a, sid in alias:
            if t == a or (t.startswith(a + " ") and len(t.split()) <= len(a.split()) + 4) or t.startswith(a + ":"):
                return sid
        return None

    actual: str | None = None
    for p in doc.parrafos:
        sid = seccion_de(p)
        if sid:
            s = secciones[sid]
            if not s.encontrada:
                s.encontrada, s.titulo_en_documento = True, p.texto
            actual = sid
            # Los subtítulos de objetivos se conservan para separar el general de los específicos;
            # «Objetivo general: Analizar…» en una sola línea también es contenido.
            if sid == "objetivos" or (":" in p.texto and len(p.texto.split(":", 1)[1].split()) > 3):
                s.parrafos.append(p.indice)
            continue
        if p.es_titulo and actual is not None and actual != "objetivos" and _es_otro_capitulo(p.texto):
            actual = None
        if actual:
            secciones[actual].parrafos.append(p.indice)

    _inferir_titulo(doc, secciones["titulo"]) if "titulo" in secciones else None
    return secciones


def _es_otro_capitulo(texto: str) -> bool:
    return bool(re.match(r"^(cap[ií]tulo|anexo|ap[eé]ndice)\b", texto.strip(), re.I))


def _inferir_titulo(doc: Documento, s: Seccion) -> None:
    """Sin un encabezado «Título», toma el título de la portada."""
    if s.encontrada and s.parrafos:
        return
    candidatos = []
    for p in doc.parrafos[:12]:
        if p.es_titulo and len(p.texto.split()) <= 4:
            break                       # empieza el cuerpo: el título está en la portada, antes de la primera sección
        n = normalizar(p.texto)
        institucional = any(n.startswith(k) for k in INSTITUCION) or (len(p.texto.split()) <= 6 and any(k in n for k in INSTITUCION))
        if institucional or len(p.texto.split()) < 4:
            continue
        if re.search(r"\b(19|20)\d{2}\b", p.texto) and len(p.texto.split()) < 6:
            continue
        candidatos.append(p)
    if candidatos:
        elegido = candidatos[0]
        s.encontrada, s.inferida = True, True
        s.titulo_en_documento = s.titulo_en_documento or "Portada"
        s.parrafos = [elegido.indice]


def texto_seccion(doc: Documento, s: Seccion) -> list:
    por_indice = {p.indice: p for p in doc.parrafos}
    return [por_indice[i] for i in s.parrafos if i in por_indice]


def revisar_estructura(doc: Documento, secciones: dict[str, Seccion], rubrica: dict) -> list[Hallazgo]:
    reglas = rubrica["reglas"]
    h: list[Hallazgo] = []

    for s in secciones.values():
        if s.obligatoria and not s.encontrada:
            h.append(Hallazgo("estructura", "seccion_ausente", "error", f"No se encontró la sección «{s.nombre}».",
                              f"Agregue un apartado titulado «{s.nombre}» según el esquema del anteproyecto."))
        elif s.encontrada and not s.parrafos and s.id not in ("titulo",):
            h.append(Hallazgo("estructura", "seccion_vacia", "advertencia", f"La sección «{s.nombre}» tiene título pero no contenido.",
                              "Desarrolle el contenido de la sección.", s.titulo_en_documento))

    # Título
    t = secciones.get("titulo")
    if t and t.parrafos:
        titulo = texto_seccion(doc, t)[0].texto
        n = len(titulo.split())
        if n > reglas["max_palabras_titulo"]:
            h.append(Hallazgo("estructura", "titulo_extenso", "advertencia",
                              f"El título tiene {n} palabras; se recomienda un máximo de {reglas['max_palabras_titulo']}.",
                              "Elimine palabras que no aporten información (por ejemplo «Estudio sobre», «Análisis de la»).",
                              f"P{t.parrafos[0]}", titulo[:160]))

    # Objetivos
    o = secciones.get("objetivos")
    if o and o.encontrada:
        general, especificos = _separar_objetivos(texto_seccion(doc, o))
        if not general:
            h.append(Hallazgo("estructura", "objetivo_general_ausente", "error", "No se identificó el objetivo general.",
                              "Incluya un subtítulo «Objetivo general» con un único enunciado."))
        n = len(especificos)
        if n < reglas["min_objetivos_especificos"] or n > reglas["max_objetivos_especificos"]:
            h.append(Hallazgo("estructura", "numero_objetivos", "advertencia",
                              f"Se identificaron {n} objetivos específicos; se esperan entre {reglas['min_objetivos_especificos']} y {reglas['max_objetivos_especificos']}.",
                              "Cada objetivo específico debe corresponder a una etapa o resultado del estudio."))
        for p in ([general] if general else []) + especificos:
            verbo = _primer_verbo(p.texto)
            if not re.search(r"(ar|er|ir)$", verbo):
                h.append(Hallazgo("estructura", "objetivo_sin_infinitivo", "error",
                                  "El objetivo no empieza con un verbo en infinitivo.",
                                  "Redacte el objetivo con un verbo en infinitivo medible: analizar, determinar, diseñar, evaluar, comparar…",
                                  f"P{p.indice}", p.texto[:160]))
            elif verbo in VERBOS_VAGOS:
                h.append(Hallazgo("estructura", "objetivo_verbo_vago", "advertencia",
                                  f"«{verbo.capitalize()}» es un verbo difícil de medir.",
                                  "Use un verbo observable: identificar, determinar, estimar, clasificar, evaluar, diseñar.",
                                  f"P{p.indice}", p.texto[:160]))

    # Preguntas
    q = secciones.get("preguntas")
    if q and q.parrafos and not any("?" in p.texto for p in texto_seccion(doc, q)):
        h.append(Hallazgo("estructura", "preguntas_sin_interrogacion", "advertencia",
                          "La sección de preguntas no contiene preguntas formuladas con signos de interrogación.",
                          "Redacte cada pregunta entre «¿» y «?»."))
    return h


def _primer_verbo(texto: str) -> str:
    texto = VIÑETA.sub("", texto)
    texto = re.sub(r"^objetivo\s+(general|espec[ií]fico\s*\d*)\s*:\s*", "", texto, flags=re.I)
    palabra = re.match(r"[A-Za-zÁÉÍÓÚÑáéíóúñü]+", texto.strip())
    return normalizar(palabra.group(0)) if palabra else ""


def _separar_objetivos(parrafos: list) -> tuple:
    general, especificos, modo = None, [], None
    for p in parrafos:
        n = normalizar(p.texto)
        if n.startswith("objetivo general"):
            modo = "general"
            if ":" in p.texto and len(p.texto.split(":", 1)[1].split()) > 3:
                general = p
            continue
        if n.startswith("objetivos especificos") or n.startswith("objetivo especifico"):
            modo = "especificos"
            continue
        if modo == "general" and general is None:
            general = p
        elif modo == "especificos":
            especificos.append(p)
        elif modo is None and general is None and len(p.texto.split()) > 6:
            general = p
    return general, especificos
