#!/bin/sh
# Start the agent in Docker and open it in the browser (macOS and Linux).
cd "$(dirname "$0")" || exit 1
: "${AGENT_PORT:?Set the port first, for example: AGENT_PORT=#### ./open_agent.sh}"
URL="http://localhost:$AGENT_PORT"

open_url() {
    if command -v open >/dev/null 2>&1; then open "$1"            # macOS
    elif command -v xdg-open >/dev/null 2>&1; then xdg-open "$1"   # Linux
    else echo "Open $1 in your browser."; fi
}

if ! docker info >/dev/null 2>&1; then
    if [ "$(uname)" = "Darwin" ]; then
        echo "Starting Docker Desktop…"; open -a Docker
        until docker info >/dev/null 2>&1; do sleep 2; done
    else
        echo "Docker is not running. Start it (e.g. sudo systemctl start docker) and try again."; exit 1
    fi
fi
docker compose up --build -d || exit 1
echo "Waiting for the agent…"
i=0
until curl -fs "$URL/_stcore/health" >/dev/null 2>&1; do
    i=$((i + 1)); [ "$i" -gt 120 ] && { echo "The agent did not respond. Check: docker compose logs"; exit 1; }
    sleep 1
done
open_url "$URL"
echo "Agent open at $URL  (to stop it: ./close_agent.sh)"
