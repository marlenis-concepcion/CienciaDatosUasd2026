#!/bin/sh
# Inicia el agente en Docker y lo abre en el navegador (http://localhost:####).
cd "$(dirname "$0")" || exit 1
docker info >/dev/null 2>&1 || { open -a Docker; echo "Iniciando Docker..."; until docker info >/dev/null 2>&1; do sleep 2; done; }
docker compose up --build -d || exit 1
until curl -fs http://localhost:####/_stcore/health >/dev/null; do sleep 1; done
open http://localhost:####
echo "Agente abierto en http://localhost:####  (para cerrarlo: ./cerrar_agente.sh)"
