"""Orquesta la evaluación: lectura → estructura → APA 7 → IA → calificación."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from . import apa, estructura, ia, lector
from .modelos import Hallazgo, Seccion, cargar_rubrica

ORDEN_SEVERIDAD = {"error": 0, "advertencia": 1, "sugerencia": 2}


@dataclass
class Informe:
    documento: lector.Documento
    rubrica: dict
    secciones: dict[str, Seccion]
    hallazgos: list[Hallazgo]
    resultado_apa: apa.ResultadoAPA
    evaluacion_ia: ia.EvaluacionIA | None = None
    error_ia: str | None = None
    fecha: str = field(default_factory=lambda: datetime.now().strftime("%d/%m/%Y %H:%M"))

    @property
    def puntaje_apa(self) -> float:
        return self.resultado_apa.puntaje

    def criterios(self) -> list[dict]:
        """Cada criterio con su nivel (1-4), su aporte a la nota y de dónde sale."""
        por_id = {c.id: c for c in (self.evaluacion_ia.criterios if self.evaluacion_ia else [])}
        filas = []
        for c in self.rubrica["criterios"]:
            fila = {"id": c["id"], "nombre": c["nombre"], "peso": c["peso"], "nivel": None, "puntos": None,
                    "justificacion": "", "evidencia": "", "mejora": "", "fuente": "IA"}
            if c.get("automatico"):
                fila.update(fuente="Reglas APA", puntos=round(c["peso"] * self.puntaje_apa / 100, 2),
                            nivel=_nivel_desde_porcentaje(self.puntaje_apa),
                            justificacion=f"Puntaje APA automático: {self.puntaje_apa:.1f}/100 "
                                          + ", ".join(f"{k} {v:.0f}" for k, v in self.resultado_apa.puntajes.items()) + ".")
            elif c["id"] in self.secciones and self.secciones[c["id"]].obligatoria and not self.secciones[c["id"]].encontrada:
                # Una sección obligatoria ausente no puede puntuar más que «Insuficiente», diga lo que diga la IA.
                fila.update(fuente="Reglas de estructura", nivel=1, puntos=round(c["peso"] / 4, 2),
                            justificacion=f"No se encontró la sección «{self.secciones[c['id']].nombre}» en el documento.",
                            mejora=f"Agregue la sección «{self.secciones[c['id']].nombre}».")
            elif c["id"] in por_id:
                e = por_id[c["id"]]
                fila.update(nivel=e.nivel, puntos=round(c["peso"] * e.nivel / 4, 2), justificacion=e.justificacion,
                            evidencia=e.evidencia, mejora=e.mejora)
            filas.append(fila)
        return filas

    @property
    def nota(self) -> float | None:
        filas = self.criterios()
        if any(f["puntos"] is None for f in filas):
            return None
        return round(sum(f["puntos"] for f in filas), 1)

    def conteo(self) -> dict[str, int]:
        return {s: sum(1 for h in self.hallazgos if h.severidad == s) for s in ORDEN_SEVERIDAD}


def _nivel_desde_porcentaje(p: float) -> int:
    return 4 if p >= 90 else 3 if p >= 75 else 2 if p >= 50 else 1


def resumen_para_ia(hallazgos: list[Hallazgo], secciones: dict[str, Seccion]) -> str:
    encontradas = ", ".join(s.nombre for s in secciones.values() if s.encontrada) or "ninguna"
    faltan = ", ".join(s.nombre for s in secciones.values() if s.obligatoria and not s.encontrada) or "ninguna"
    lineas = [f"Secciones encontradas: {encontradas}.", f"Secciones obligatorias ausentes: {faltan}."]
    lineas += [f"- [{h.severidad}] {h.regla} {h.ubicacion}: {h.mensaje}" for h in hallazgos[:60]]
    return "\n".join(lineas)


def evaluar(ruta: str | Path, rubrica: str | Path | dict | None = None, usar_ia: bool = True,
            nombre: str | None = None, cliente=None) -> Informe:
    rub = rubrica if isinstance(rubrica, dict) else cargar_rubrica(rubrica)
    doc = lector.leer(ruta, nombre)
    if not doc.parrafos:
        raise ValueError("El documento no tiene texto legible (¿es un PDF escaneado?).")
    secciones = estructura.detectar_secciones(doc, rub)
    hallazgos = estructura.revisar_estructura(doc, secciones, rub)
    res_apa = apa.revisar_apa(doc, secciones, rub)
    hallazgos += res_apa.hallazgos
    hallazgos.sort(key=lambda h: (ORDEN_SEVERIDAD[h.severidad], h.categoria))
    informe = Informe(doc, rub, secciones, hallazgos, res_apa)

    if usar_ia:
        if cliente is None and not ia.disponible():
            informe.error_ia = "Evaluación con IA desactivada: no hay una clave de API configurada (ANTHROPIC_API_KEY)."
        else:
            try:
                informe.evaluacion_ia = ia.evaluar(doc.texto_numerado(), rub, resumen_para_ia(hallazgos, secciones), cliente)
            except ia.ErrorIA as e:
                informe.error_ia = str(e)
    return informe
