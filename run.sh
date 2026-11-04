#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="$PROJECT_DIR/.venv"

cd "$PROJECT_DIR"

if [[ ! -x "$VENV_DIR/bin/python" ]]; then
  PYTHON="${PYTHON:-python3}"
  if ! command -v "$PYTHON" >/dev/null 2>&1; then
    printf 'Error: Python 3 is required to run this project.\n' >&2
    exit 1
  fi
  "$PYTHON" -m venv "$VENV_DIR"
fi

PYTHON="$VENV_DIR/bin/python"
if ! "$PYTHON" -c 'import fastapi, pydantic, sqlalchemy, uvicorn' >/dev/null 2>&1; then
  "$PYTHON" -m pip install -r requirements.txt
fi

REQUESTED_PORT="${PORT:-8000}"
if ! PORT="$("$PYTHON" -c '
import socket
import sys

port = int(sys.argv[1])
while port <= 65535:
    with socket.socket() as sock:
        try:
            sock.bind(("127.0.0.1", port))
        except OSError:
            port += 1
        else:
            print(port)
            break
else:
    raise SystemExit("Error: no available port found.")
' "$REQUESTED_PORT")"; then
  printf 'Error: could not find an available port starting at %s.\n' "$REQUESTED_PORT" >&2
  exit 1
fi

if [[ "$PORT" != "$REQUESTED_PORT" ]]; then
  printf 'Port %s is already in use; using port %s instead.\n' "$REQUESTED_PORT" "$PORT"
fi

printf 'API docs: http://127.0.0.1:%s/docs\n' "$PORT"
exec "$PYTHON" -m uvicorn app.main:app --reload --host 127.0.0.1 --port "$PORT" "$@"
