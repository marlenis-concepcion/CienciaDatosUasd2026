#!/bin/sh
# Inicia el dashboard web en Docker y lo abre en el navegador.
cd "$(dirname "$0")" || exit 1
: "${DASHBOARD_PORT:?Defina el puerto primero, por ejemplo: DASHBOARD_PORT=#### ./abrir_dashboard.sh}"
URL="http://localhost:$DASHBOARD_PORT"
docker info >/dev/null 2>&1 || { open -a Docker; echo "Iniciando Docker..."; until docker info >/dev/null 2>&1; do sleep 2; done; }
docker compose up --build -d || exit 1
echo "Esperando a que el dashboard responda..."
until curl -fs "$URL/_stcore/health" >/dev/null; do sleep 1; done
open "$URL"
echo "Dashboard abierto en $URL  (para cerrarlo: ./cerrar_dashboard.sh)"
