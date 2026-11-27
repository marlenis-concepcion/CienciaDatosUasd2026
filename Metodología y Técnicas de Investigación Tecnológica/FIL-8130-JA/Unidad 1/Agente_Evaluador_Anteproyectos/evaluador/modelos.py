"""Estructuras compartidas por las revisiones del agente."""
from __future__ import annotations

import json
import unicodedata
from dataclasses import asdict, dataclass, field
from pathlib import Path

RUBRICA_BASE = Path(__file__).with_name("rubrica.json")

SEVERIDADES = ("error", "advertencia", "sugerencia")


@dataclass
class Hallazgo:
    categoria: str          # estructura | referencias | citas | formato
    regla: str              # identificador corto y estable de la regla
    severidad: str          # error | advertencia | sugerencia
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


def cargar_rubrica(ruta: str | Path | None = None) -> dict:
    datos = json.loads(Path(ruta or RUBRICA_BASE).read_text(encoding="utf-8"))
    total = sum(c["peso"] for c in datos["criterios"])
    if abs(total - 100) > 0.01:
        raise ValueError(f"Los pesos de la rúbrica deben sumar 100 (suman {total}).")
    return datos
