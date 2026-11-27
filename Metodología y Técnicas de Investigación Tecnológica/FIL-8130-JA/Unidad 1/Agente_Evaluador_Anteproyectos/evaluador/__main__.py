"""Uso: python -m evaluador ANTEPROYECTO.docx [--salida informes] [--rubrica mi_rubrica.json] [--sin-ia]"""
import argparse
import sys

from . import agente, reporte


def main() -> int:
    ap = argparse.ArgumentParser(prog="python -m evaluador", description="Evalúa un anteproyecto de tesis con la rúbrica y las normas APA 7.")
    ap.add_argument("archivos", nargs="+", help="Anteproyectos en .docx, .pdf, .txt o .md")
    ap.add_argument("--salida", default="informes", help="Carpeta para los informes (HTML, Word y JSON)")
    ap.add_argument("--rubrica", help="Rúbrica en JSON (por defecto, la incluida)")
    ap.add_argument("--sin-ia", action="store_true", help="Solo reglas de estructura y APA, sin llamar a la API")
    a = ap.parse_args()
    codigo = 0
    for archivo in a.archivos:
        try:
            inf = agente.evaluar(archivo, a.rubrica, usar_ia=not a.sin_ia)
        except (ValueError, OSError) as e:
            print(f"✗ {archivo}: {e}", file=sys.stderr)
            codigo = 1
            continue
        rutas = reporte.guardar(inf, a.salida)
        c = inf.conteo()
        nota = f"{inf.nota:.1f}/100" if inf.nota is not None else "sin IA"
        print(f"✓ {inf.documento.nombre}: nota {nota} · APA {inf.puntaje_apa:.0f}/100 · "
              f"{c['error']} errores, {c['advertencia']} advertencias, {c['sugerencia']} sugerencias")
        if inf.error_ia:
            print(f"  ! {inf.error_ia}")
        print(f"  Informe: {rutas['html']}")
    return codigo


if __name__ == "__main__":
    sys.exit(main())
