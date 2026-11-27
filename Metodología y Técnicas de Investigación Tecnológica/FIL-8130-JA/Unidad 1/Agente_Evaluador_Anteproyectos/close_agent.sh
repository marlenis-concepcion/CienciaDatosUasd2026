#!/bin/sh
# Stop the agent in Docker (macOS and Linux).
cd "$(dirname "$0")" || exit 1
docker compose down
