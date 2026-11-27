"""Estructuras y definiciones compartidas por todas las revisiones del agente.

Todo lo que más de un módulo necesita (severidades, categorías, rúbrica,
normalización de texto) se define aquí una sola vez.
"""
from __future__ import annotations

import json
import unicodedata
from dataclasses import asdict, dataclass, field
from pathlib import Path

RUBRICA_BASE = Path(__file__).with_name("rubrica.json")

# Orden de gravedad y nombre visible de cada severidad y categoría.
SEVERIDADES = {"error": "Error", "advertencia": "Advertencia", "sugerencia": "Sugerencia"}
ORDEN_SEVERIDAD = {s: i for i, s in enumerate(SEVERIDADES)}
CATEGORIAS = {"estructura": "Estructura", "referencias": "Referencias APA", "citas": "Citas APA", "formato": "Formato APA"}


@dataclass
class Hallazgo:
    categoria: str          # clave de CATEGORIAS
    regla: str              # identificador corto y estable de la regla
    severidad: str          # clave de SEVERIDADES
    mensaje: str
    sugerencia: str = ""
    ubicacion: str = ""     # p. ej. "P12" o "Referencias, entrada 3"
    fragmento: str = ""

    def a_dict(self) -> dict:
        return asdict(self)


@dataclass
class Seccion:
    id: str
    nombre: str
    obligatoria: bool
    encontrada: bool = False
    titulo_en_documento: str = ""
    parrafos: list = field(default_factory=list)   # índices de párrafo (1..n)
    inferida: bool = False


def normalizar(texto: str) -> str:
    """Minúsculas y sin tildes, para comparar nombres sin depender de la ortografía."""
    sin_tildes = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in sin_tildes if not unicodedata.combining(c)).lower().strip()


def validar_rubrica(datos: dict) -> dict:
    """Comprueba la rúbrica (venga de un archivo o de la aplicación) y la devuelve."""
    try:
        total = sum(c["peso"] for c in datos["criterios"])
        datos["escala"], datos["secciones"], datos["reglas"]
    except (KeyError, TypeError) as e:
        raise ValueError(f"A la rúbrica le falta el campo {e}.") from e
    if abs(total - 100) > 0.01:
        raise ValueError(f"Los pesos de la rúbrica deben sumar 100 (suman {total}).")
    return datos


def cargar_rubrica(ruta: str | Path | None = None) -> dict:
    return validar_rubrica(json.loads(Path(ruta or RUBRICA_BASE).read_text(encoding="utf-8")))


def etiqueta_nivel(rubrica: dict, nivel: int) -> str:
    """Nombre corto del nivel según la escala de la rúbrica: «4: Excelente: …» → «Excelente»."""
    return rubrica["escala"].get(str(nivel), str(nivel)).split(":")[0].strip()
