"""One-command quick start on Windows, macOS or Linux.

    python start.py                # installs what is needed and opens the web app
    python start.py --lang es      # same, in Spanish
    python start.py --test         # installs, runs the tests and evaluates the examples

On Windows, if «python» is not recognized, use «py start.py».
Uses only the standard library: nothing has to be installed first.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import subprocess
import sys
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VENV = ROOT / ".venv"
REQUIREMENTS = ROOT / "requirements.txt"
MESSAGES = {
    "en": {"python": "Python 3.10 or later is required (you have {v}). Download it from https://www.python.org/downloads/",
           "venv": "→ Creating the virtual environment .venv …",
           "install": "→ Installing dependencies (first time only, takes a minute or two) …",
           "install_failed": "Dependencies could not be installed. Check your internet connection and try again.",
           "tests": "→ Running the tests …", "examples": "→ Evaluating the example proposals (no AI) …",
           "no_key": "ℹ No ANTHROPIC_API_KEY: the agent will evaluate with the structure and APA 7 rules (no AI).",
           "stopped": "\nAgent stopped."},
    "es": {"python": "Se necesita Python 3.10 o posterior (tiene {v}). Descárguelo en https://www.python.org/downloads/",
           "venv": "→ Creando el entorno virtual .venv …",
           "install": "→ Instalando dependencias (solo la primera vez, tarda uno o dos minutos) …",
           "install_failed": "No se pudieron instalar las dependencias. Revise su conexión a internet y vuelva a intentarlo.",
           "tests": "→ Ejecutando las pruebas …", "examples": "→ Evaluando los anteproyectos de ejemplo (sin IA) …",
           "no_key": "ℹ Sin ANTHROPIC_API_KEY: el agente evaluará con las reglas de estructura y APA 7 (sin IA).",
           "stopped": "\nAgente detenido."},
}


def venv_python() -> Path:
    return VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def run(*args, **kwargs) -> int:
    return subprocess.call([str(a) for a in args], cwd=ROOT, **kwargs)


def prepare(msg: dict) -> Path:
    if sys.version_info < (3, 10):
        sys.exit(msg["python"].format(v=sys.version.split()[0]))
    py = venv_python()
    if not py.exists():
        print(msg["venv"])
        venv.create(VENV, with_pip=True)
    if run(py, "-m", "pip", "--version", stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) != 0:
        run(py, "-m", "ensurepip", "--upgrade", stdout=subprocess.DEVNULL)
    # Install only the first time or when requirements.txt changes.
    fingerprint = hashlib.sha256(REQUIREMENTS.read_bytes()).hexdigest()
    marker = VENV / ".requirements-installed"
    if not marker.exists() or marker.read_text() != fingerprint:
        print(msg["install"])
        # Generous timeout and retries: school and home networks are often slow.
        if run(py, "-m", "pip", "install", "--disable-pip-version-check", "-q", "--timeout", "60", "--retries", "5",
               "-r", REQUIREMENTS) != 0:
            sys.exit(msg["install_failed"])
        marker.write_text(fingerprint)
    if not list((ROOT / "examples").glob("*.docx")):
        run(py, ROOT / "examples" / "create_examples.py")
    return py




def main() -> int:
    ap = argparse.ArgumentParser(description="Quick start for the thesis proposal evaluator agent.")
    env_lang = os.environ.get("AGENT_LANG", "en").lower()[:2]
    ap.add_argument("--lang", choices=list(MESSAGES), default=env_lang if env_lang in MESSAGES else "en",
                    help="Interface and report language (default: AGENT_LANG or en)")
    ap.add_argument("--test", action="store_true", help="Run the tests and evaluate the examples, without opening the app")
    ap.add_argument("--port", type=int, help="Use another port if Streamlit's usual one is busy")
    ap.add_argument("--no-browser", action="store_true", help="Do not open the browser automatically")
    a = ap.parse_args()
    msg = MESSAGES[a.lang]
    env = {**os.environ, "AGENT_LANG": a.lang}

    py = prepare(msg)
    if a.test:
        print(msg["tests"])
        code = run(py, "-m", "pytest", "-q", "tests", env=env)
        print(msg["examples"])
        examples = sorted((ROOT / "examples").glob("*.docx"))
        return code or run(py, "-m", "evaluator", *examples, "--no-ai", "--lang", a.lang, "--out", ROOT / "reports", env=env)
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print(msg["no_key"])
    port = ["--server.port", a.port] if a.port else []          # by default Streamlit picks its usual port
    try:                                                         # and opens the browser itself
        return run(py, "-m", "streamlit", "run", "app.py", *port,
                   "--server.headless", "true" if a.no_browser else "false", "--browser.gatherUsageStats", "false", env=env)
    except KeyboardInterrupt:
        print(msg["stopped"])
        return 0


if __name__ == "__main__":
    sys.exit(main())
