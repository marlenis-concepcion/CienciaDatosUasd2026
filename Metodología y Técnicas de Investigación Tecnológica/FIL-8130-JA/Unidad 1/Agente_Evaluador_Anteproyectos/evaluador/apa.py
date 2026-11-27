"""Revisión de normas APA 7.ª edición: referencias, citas en el texto y formato.

Cada regla genera hallazgos con una corrección concreta. El puntaje APA
combina tres partes: referencias bien formadas, citas que encuentran su
referencia (y referencias que se citan) y, en documentos Word, el formato.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Callable
from datetime import date

from .lector import Documento
from .modelos import Hallazgo, Seccion, normalizar

AÑO = r"(?:\d{4}[a-z]?|s\.\s?f\.|en prensa)"
REF = re.compile(rf"^(?P<autores>.+?)\s?\((?P<anio>{AÑO})(?:,\s*[^)]+)?\)\.\s*(?P<resto>.+)$", re.I)
AUTOR_INDIVIDUAL = re.compile(r"[A-ZÁÉÍÓÚÑÜ][\wÁÉÍÓÚÑÜáéíóúñü'’\-]+(?:\s[A-ZÁÉÍÓÚÑÜ][\wÁÉÍÓÚÑÜáéíóúñü'’\-]+)*,\s(?:[A-ZÁÉÍÓÚÑÜ]\.(?:\s?-?[A-ZÁÉÍÓÚÑÜ]\.)*)")
NOMBRE_COMPLETO = re.compile(r"^[A-ZÁÉÍÓÚÑÜ][\wáéíóúñü'\-]+,\s[A-ZÁÉÍÓÚÑÜ][a-záéíóúñü]{2,}")
PARENTESIS = re.compile(r"\(([^()]{3,250}?)\)")
CITA_PARTE = re.compile(rf"^(?P<autores>[^\d]+?),\s*(?P<anio>{AÑO})(?P<resto>.*)$", re.I)
NARRATIVA = re.compile(rf"\((?P<anio>{AÑO})(?:,\s*(?:p|pp)\.\s?[\d–\-]+)?\)")
COMILLAS = re.compile(r"[«“\"]([^«»“”\"]{15,}?)[»”\"]")
FUENTES_APA = {"times new roman": 12, "calibri": 11, "arial": 11, "georgia": 11, "lucida sans unicode": 10, "computer modern": 10}
FUENTES_DEBILES = re.compile(r"wikipedia|monografias\.com|rincondelvago|buenastareas|slideshare|brainly|blogspot", re.I)


@dataclass
class Referencia:
    numero: int
    parrafo: int
    texto: str
    valida: bool
    autores: str = ""
    primer_apellido: str = ""
    n_autores: int = 0
    anio: str = ""
    citada: bool = False
    cursiva: bool | None = None   # None: el formato no se puede leer


@dataclass
class Cita:
    parrafo: int
    texto: str
    apellido: str
    anio: str
    tipo: str               # parentetica | narrativa
    et_al: bool = False
    n_autores: int = 1
    con_pagina: bool = False
    referencia: int | None = None


@dataclass
class ResultadoAPA:
    hallazgos: list[Hallazgo] = field(default_factory=list)
    referencias: list[Referencia] = field(default_factory=list)
    citas: list[Cita] = field(default_factory=list)
    puntajes: dict = field(default_factory=dict)
    puntaje: float = 0.0


# --- Referencias ---------------------------------------------------------

def _primer_apellido(autores: str) -> str:
    autores = autores.strip().rstrip(".")
    primero = re.split(r",\s|\s(?:y|&)\s", autores, maxsplit=1)[0]
    return normalizar(primero)


def _contar_autores(autores: str) -> int:
    individuales = AUTOR_INDIVIDUAL.findall(autores)
    return len(individuales) if individuales else 1   # autor corporativo


def extraer_referencias(doc: Documento, secciones: dict[str, Seccion]) -> list[Referencia]:
    s = secciones.get("referencias")
    if not s or not s.encontrada:
        return []
    refs = []
    for p in doc.parrafos_de(s.parrafos):
        texto = p.texto.strip()
        if len(texto) < 15:
            continue
        m = REF.match(texto)
        r = Referencia(numero=len(refs) + 1, parrafo=p.indice, texto=texto, valida=bool(m), cursiva=p.tiene_cursiva)
        if m:
            r.autores, r.anio = m["autores"].strip(), m["anio"].lower().replace(" ", "")
            r.primer_apellido = _primer_apellido(r.autores)
            r.n_autores = _contar_autores(r.autores)
        refs.append(r)
    return refs


@dataclass(frozen=True)
class ReglaReferencia:
    """Una regla APA 7 que se comprueba en cada referencia bien formada.

    Para añadir una regla basta con agregar una entrada a REGLAS_REFERENCIA:
    la función que las aplica no cambia (principio abierto/cerrado).
    """
    regla: str
    severidad: str
    incumple: Callable[[Referencia], bool]
    mensaje: str
    sugerencia: str


REGLAS_REFERENCIA = (
    ReglaReferencia("et_al_en_referencia", "error", lambda r: bool(re.search(r"\bet al\.", r.autores)),
                    "En la lista de referencias no se usa «et al.»: APA 7 incluye hasta 20 autores.",
                    "Escriba todos los autores (hasta 20); con 21 o más, los 19 primeros, puntos suspensivos y el último."),
    ReglaReferencia("nombre_completo", "advertencia", lambda r: bool(NOMBRE_COMPLETO.match(r.autores)),
                    "El nombre del autor aparece completo; APA 7 usa solo las iniciales.",
                    "Ejemplo: «Tinto, V.» en lugar de «Tinto, Vincent»."),
    ReglaReferencia("ampersand", "sugerencia", lambda r: "&" in r.autores,
                    "En trabajos en español, APA adaptada usa «y» entre los dos últimos autores.",
                    "Sustituya «&» por «y» y aplique el mismo criterio en todo el documento."),
    ReglaReferencia("formato_doi", "error",
                    lambda r: bool(re.search(r"\bdoi:\s?10\.|dx\.doi\.org", r.texto, re.I)) and "https://doi.org/" not in r.texto,
                    "El DOI no está en el formato de APA 7.", "Escriba el DOI como enlace: https://doi.org/10.xxxx/xxxxx"),
    ReglaReferencia("recuperado_de", "advertencia", lambda r: bool(re.search(r"\b(recuperado|retrieved|disponible)\s+(de|from|en)\b", r.texto, re.I)),
                    "APA 7 eliminó «Recuperado de» antes de la URL (salvo contenidos que cambian y requieren fecha de consulta).",
                    "Escriba solo la URL al final de la referencia."),
    ReglaReferencia("punto_tras_url", "advertencia", lambda r: bool(re.search(r"(https?://\S+|doi\.org/\S+)\.$", r.texto)),
                    "No se coloca punto después de un DOI o una URL.", "Elimine el punto final."),
    ReglaReferencia("anio_invalido", "advertencia", lambda r: r.anio[:4].isdigit() and int(r.anio[:4]) > date.today().year + 1,
                    "El año de publicación es posterior al actual.", "Verifique la fecha de publicación."),
    ReglaReferencia("fuente_no_academica", "advertencia", lambda r: bool(FUENTES_DEBILES.search(r.texto)),
                    "La fuente no es académica (enciclopedia abierta, blog o repositorio de tareas).",
                    "Sustitúyala por un artículo arbitrado, un libro o un documento institucional."),
    ReglaReferencia("sin_cursiva", "advertencia", lambda r: r.cursiva is False,
                    "No hay texto en cursiva: APA 7 pone en cursiva el título del libro o informe, o el nombre de la revista y el volumen.",
                    "Ejemplo: Review of Educational Research, 45(1) → nombre de la revista y 45 en cursiva."),
)


def _ubicacion(r: Referencia) -> str:
    return f"Referencias, entrada {r.numero} (P{r.parrafo})"


def revisar_referencias(refs: list[Referencia], seccion: Seccion | None, reglas: dict) -> list[Hallazgo]:
    h: list[Hallazgo] = []
    if seccion and seccion.encontrada and normalizar(seccion.titulo_en_documento).startswith("bibliografia"):
        h.append(Hallazgo("referencias", "titulo_lista", "advertencia",
                          "APA 7 titula la lista final «Referencias», no «Bibliografía».",
                          "Cambie el título a «Referencias» (centrado y en negrita).", seccion.titulo_en_documento))
    if not refs:
        return h

    for r in refs:
        if not r.valida:
            h.append(Hallazgo("referencias", "estructura_referencia", "error",
                              "La referencia no sigue el orden autor-fecha de APA 7.",
                              "Use: Apellido, A. A., y Apellido, B. B. (año). Título del trabajo. Fuente. https://doi.org/…",
                              _ubicacion(r), r.texto[:180]))
            continue
        h += [Hallazgo("referencias", x.regla, x.severidad, x.mensaje, x.sugerencia, _ubicacion(r), r.texto[:180])
              for x in REGLAS_REFERENCIA if x.incumple(r)]

    # Orden alfabético por primer autor
    validas = [r for r in refs if r.valida]
    claves = [(r.primer_apellido, r.anio) for r in validas]
    for a, b, rb in zip(claves, claves[1:], validas[1:]):
        if b < a and b[0] != a[0]:
            h.append(Hallazgo("referencias", "orden_alfabetico", "error",
                              "La lista de referencias no está en orden alfabético por el apellido del primer autor.",
                              "Ordene las entradas alfabéticamente (letra por letra).", f"Referencias, entrada {rb.numero}", rb.texto[:120]))
            break

    # Duplicados
    vistos = {}
    for r in refs:
        k = normalizar(re.sub(r"\W+", "", r.texto))[:120]
        if k in vistos:
            h.append(Hallazgo("referencias", "referencia_duplicada", "advertencia", "La referencia está repetida.",
                              "Elimine la entrada duplicada.", f"Referencias, entradas {vistos[k]} y {r.numero}", r.texto[:120]))
        vistos[k] = r.numero

    # Cantidad y actualidad
    if len(refs) < reglas["min_referencias"]:
        h.append(Hallazgo("referencias", "pocas_referencias", "advertencia",
                          f"Hay {len(refs)} referencias; se esperan al menos {reglas['min_referencias']}.",
                          "Amplíe la revisión de la literatura con fuentes académicas."))
    con_anio = [int(r.anio[:4]) for r in validas if r.anio[:4].isdigit()]
    if con_anio:
        limite = date.today().year - reglas["anios_actualidad"]
        recientes = sum(a >= limite for a in con_anio) / len(con_anio) * 100
        if recientes < reglas["porcentaje_minimo_recientes"]:
            h.append(Hallazgo("referencias", "actualidad", "advertencia",
                              f"Solo el {recientes:.0f}% de las referencias es de {limite} en adelante (se espera al menos {reglas['porcentaje_minimo_recientes']}%).",
                              "Incorpore estudios recientes; conserve los clásicos solo cuando sean fundamentales."))
    return h


# --- Citas en el texto ---------------------------------------------------

def _apellido_cita(autores: str) -> tuple[str, bool, int]:
    autores = re.sub(r"^(?:véase|vease|ver|cf\.|p\.\s?ej\.,?|e\.\s?g\.,?|como señala[n]?)\s+", "", autores.strip(), flags=re.I)
    et_al = bool(re.search(r"\bet al\.?", autores))
    limpio = re.sub(r"\s*\bet al\.?", "", autores).strip().rstrip(",")
    partes = [x for x in re.split(r",\s|\s(?:y|&)\s", limpio) if x.strip()]
    return normalizar(partes[0]) if partes else "", et_al, max(1, len(partes))


def extraer_citas(doc: Documento, secciones: dict[str, Seccion], refs: list[Referencia]) -> list[Cita]:
    excluir = set(secciones["referencias"].parrafos) if secciones.get("referencias") else set()
    apellidos = {r.primer_apellido for r in refs if r.primer_apellido}
    citas: list[Cita] = []
    for p in doc.parrafos:
        if p.indice in excluir:
            continue
        texto = p.texto
        # Parentéticas: (Autor, 2020; Autor y Autor, 2019, p. 12)
        for m in PARENTESIS.finditer(texto):
            for parte in m.group(1).split(";"):
                c = CITA_PARTE.match(parte.strip())
                if not c or not re.search(r"[A-ZÁÉÍÓÚÑ]", c["autores"]):
                    continue
                apellido, et_al, n = _apellido_cita(c["autores"])
                citas.append(Cita(p.indice, parte.strip(), apellido, c["anio"].lower().replace(" ", ""), "parentetica",
                                  et_al, n, bool(re.search(r"\b(p|pp|párr)\.", c["resto"]))))
        # Narrativas: Autor (2020), Autor y Autor (2019), Autor et al. (2018)
        for m in NARRATIVA.finditer(texto):
            previo = texto[max(0, m.start() - 90):m.start()]
            previo_n = normalizar(previo)
            # El autor citado es el apellido conocido más cercano al año: «Breiman (2001) y Chen y Guestrin (2016)».
            posiciones = {a: max((x.start() for x in re.finditer(rf"\b{re.escape(a)}\b", previo_n)), default=-1) for a in apellidos}
            apellido = max(posiciones, key=posiciones.get, default="") if any(v >= 0 for v in posiciones.values()) else ""
            if apellido and posiciones[apellido] < len(previo_n) - 70:
                apellido = ""   # demasiado lejos: probablemente es otra oración
            if not apellido:
                cand = re.search(r"([A-ZÁÉÍÓÚÑ][\wáéíóúñü'\-]+)(?:\s(?:y|&)\s[A-ZÁÉÍÓÚÑ][\wáéíóúñü'\-]+|\set al\.)?\s*$", previo)
                if not cand:
                    continue
                apellido = normalizar(cand.group(1))
            tramo = previo[-60:]
            et_al = bool(re.search(r"et al\.\s*$", tramo))
            n = 2 if re.search(r"\s(?:y|&)\s[A-ZÁÉÍÓÚÑ][\wáéíóúñü'\-]+\s*$", tramo) else 1
            visible = tramo.strip()[-50:]
            visible = visible.split(" ", 1)[1] if " " in visible and not tramo.strip().startswith(visible) else visible
            citas.append(Cita(p.indice, ("…" + visible + " " + m.group(0)).strip(), apellido,
                              m["anio"].lower().replace(" ", ""), "narrativa", et_al, n, "p." in m.group(0)))
    return citas


def revisar_citas(doc: Documento, citas: list[Cita], refs: list[Referencia]) -> list[Hallazgo]:
    h: list[Hallazgo] = []
    indice = {}
    for r in refs:
        if r.valida:
            indice.setdefault((r.primer_apellido, r.anio), r)
            indice.setdefault((r.primer_apellido, r.anio[:4]), r)

    for c in citas:
        r = indice.get((c.apellido, c.anio)) or indice.get((c.apellido, c.anio[:4]))
        if r is None:
            h.append(Hallazgo("citas", "cita_sin_referencia", "error",
                              "La cita no tiene una referencia correspondiente (apellido y año) en la lista.",
                              "Agregue la referencia o corrija el apellido o el año para que coincidan.", f"P{c.parrafo}", c.texto))
            continue
        r.citada, c.referencia = True, r.numero
        if c.et_al and r.n_autores <= 2:
            h.append(Hallazgo("citas", "et_al_dos_autores", "error",
                              "Con uno o dos autores no se usa «et al.»: se citan siempre ambos apellidos.",
                              "Ejemplo: (Romero y Ventura, 2020).", f"P{c.parrafo}", c.texto))
        if not c.et_al and r.n_autores >= 3 and c.n_autores >= 3:
            h.append(Hallazgo("citas", "falta_et_al", "advertencia",
                              "Con tres o más autores, APA 7 usa «et al.» desde la primera cita.",
                              "Ejemplo: (Chawla et al., 2002).", f"P{c.parrafo}", c.texto))
        if c.tipo == "narrativa" and "&" in c.texto:
            h.append(Hallazgo("citas", "ampersand_narrativa", "error",
                              "En una cita narrativa no se usa «&».", "Escriba «y»: Romero y Ventura (2020).", f"P{c.parrafo}", c.texto))

    for r in refs:
        if r.valida and not r.citada:
            h.append(Hallazgo("citas", "referencia_no_citada", "advertencia",
                              "La referencia no se cita en el texto; APA 7 solo incluye obras citadas.",
                              "Cítela donde corresponda o elimínela de la lista.", f"Referencias, entrada {r.numero}", r.texto[:120]))

    # Citas textuales: requieren página; más de 40 palabras van en bloque
    for p in doc.parrafos:
        for m in COMILLAS.finditer(p.texto):
            despues = p.texto[m.end():m.end() + 80]
            n_palabras = len(m.group(1).split())
            if re.match(r"\s*\(", despues) and not re.search(r"\b(p|pp|párr)\.\s?\d", despues.split(")")[0]):
                h.append(Hallazgo("citas", "cita_textual_sin_pagina", "error",
                                  "La cita textual no indica la página (o el párrafo).",
                                  "Agregue la ubicación: (Tinto, 1975, p. 92).", f"P{p.indice}", m.group(0)[:120]))
            if n_palabras >= 40:
                h.append(Hallazgo("citas", "cita_larga_sin_bloque", "advertencia",
                                  f"La cita textual tiene {n_palabras} palabras; desde 40 va en bloque, sin comillas.",
                                  "Preséntela en un párrafo aparte con sangría de 1.27 cm y sin comillas.", f"P{p.indice}", m.group(0)[:120]))
    return h


# --- Formato (solo Word) -------------------------------------------------

def revisar_formato(doc: Documento, secciones: dict[str, Seccion]) -> tuple[list[Hallazgo], int, int]:
    """Devuelve hallazgos, comprobaciones aprobadas y comprobaciones realizadas."""
    if doc.tipo != "docx" or doc.formato is None:
        return [], 0, 0
    h: list[Hallazgo] = []
    aprobadas = total = 0
    refs = set(secciones["referencias"].parrafos) if secciones.get("referencias") else set()
    cuerpo = [p for p in doc.parrafos if not p.es_titulo and p.indice not in refs and len(p.texto.split()) > 12]
    if not cuerpo:
        return h, 0, 0

    def mayoria(cond) -> float:
        return sum(1 for p in cuerpo if cond(p)) / len(cuerpo)

    def comprobar(ok: bool, hallazgo: Hallazgo):
        nonlocal aprobadas, total
        total += 1
        if ok:
            aprobadas += 1
        else:
            h.append(hallazgo)

    fuentes = [((p.fuente or "").lower(), p.tamano) for p in cuerpo]
    ok_fuente = sum(1 for f, t in fuentes if f in FUENTES_APA and (t is None or abs(t - FUENTES_APA[f]) < 0.6)) / len(fuentes)
    usadas = sorted({f"{f or 'sin definir'} {t or ''}".strip() for f, t in fuentes})[:3]
    comprobar(ok_fuente >= 0.8, Hallazgo("formato", "fuente", "advertencia",
              f"La fuente del cuerpo no es una de las recomendadas por APA 7 (se detectó: {', '.join(usadas)}).",
              "Use Times New Roman 12, Calibri 11, Arial 11 o Georgia 11 en todo el documento."))
    comprobar(mayoria(lambda p: p.interlineado is not None and p.interlineado >= 1.95) >= 0.8,
              Hallazgo("formato", "interlineado", "advertencia", "El cuerpo del texto no tiene interlineado doble.",
                       "Aplique interlineado doble a todo el documento, incluidas las referencias."))
    comprobar(mayoria(lambda p: p.sangria_primera_cm is not None and 1.1 <= p.sangria_primera_cm <= 1.4) >= 0.6,
              Hallazgo("formato", "sangria_parrafo", "sugerencia", "Los párrafos no tienen sangría de primera línea de 1.27 cm.",
                       "Configure sangría especial «Primera línea» de 1.27 cm en los párrafos del cuerpo."))
    m = doc.formato.margenes_cm
    comprobar(all(v is not None and abs(v - 2.54) <= 0.15 for v in m.values()),
              Hallazgo("formato", "margenes", "advertencia",
                       "Los márgenes no son de 2.54 cm (1 pulgada) por lado: " + ", ".join(f"{k} {v} cm" for k, v in m.items()) + ".",
                       "Configure márgenes de 2.54 cm en los cuatro lados."))
    comprobar(doc.formato.tiene_numero_pagina,
              Hallazgo("formato", "numero_pagina", "advertencia", "No se encontró el número de página en el encabezado.",
                       "Inserte el número de página en la esquina superior derecha, desde la portada."))
    lista = [p for p in doc.parrafos if p.indice in refs and len(p.texto) > 15]
    if lista:
        francesa = sum(1 for p in lista if (p.sangria_primera_cm or 0) <= -1.1) / len(lista)
        comprobar(francesa >= 0.8, Hallazgo("formato", "sangria_francesa", "advertencia",
                  "Las referencias no tienen sangría francesa.",
                  "Aplique sangría especial «Francesa» de 1.27 cm a la lista de referencias."))
    justificado = mayoria(lambda p: (p.alineacion or "").startswith("justify"))
    if justificado > 0.6:
        h.append(Hallazgo("formato", "alineacion", "sugerencia",
                          "El texto está justificado; APA 7 recomienda alinear a la izquierda (borde derecho irregular).",
                          "Si su institución no exige justificar, alinee a la izquierda."))
    return h, aprobadas, total


# --- Puntaje -------------------------------------------------------------

def revisar_apa(doc: Documento, secciones: dict[str, Seccion], rubrica: dict) -> ResultadoAPA:
    refs = extraer_referencias(doc, secciones)
    citas = extraer_citas(doc, secciones, refs)
    res = ResultadoAPA(referencias=refs, citas=citas)
    res.hallazgos += revisar_referencias(refs, secciones.get("referencias"), rubrica["reglas"])
    res.hallazgos += revisar_citas(doc, citas, refs)
    formato, aprobadas, total = revisar_formato(doc, secciones)
    res.hallazgos += formato

    bien_formadas = [r for r in refs if r.valida and not any(x.severidad == "error" and x.incumple(r) for x in REGLAS_REFERENCIA)]
    p_ref = 100 * len(bien_formadas) / len(refs) if refs else 0.0
    if any(x.regla == "orden_alfabetico" for x in res.hallazgos):
        p_ref *= 0.9
    validas = [r for r in refs if r.valida]
    emparejadas = sum(1 for c in citas if c.referencia is not None)
    citadas = sum(1 for r in validas if r.citada)
    if citas and validas:
        p_cit = 100 * (0.5 * emparejadas / len(citas) + 0.5 * citadas / len(validas))
    else:
        p_cit = 0.0
    graves = sum(1 for x in res.hallazgos if x.categoria == "citas" and x.severidad == "error" and x.regla != "cita_sin_referencia")
    p_cit = max(0.0, p_cit - 3 * graves)
    partes = {"referencias": (p_ref, 0.4), "citas": (p_cit, 0.4)}
    if total:
        partes["formato"] = (100 * aprobadas / total, 0.2)
    peso = sum(w for _, w in partes.values())
    res.puntajes = {k: round(v, 1) for k, (v, _) in partes.items()}
    res.puntaje = round(sum(v * w for v, w in partes.values()) / peso, 1)
    return res
