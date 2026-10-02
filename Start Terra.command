#!/bin/bash
# Double-click to start Terra. Opens http://127.0.0.1:8765 in your browser. Close this window to stop.
cd "$(dirname "$0")"
PY="$HOME/Desktop/Cave Mapping/.venv/bin/python"
[ -x "$PY" ] || PY=python3
( sleep 2; open "http://127.0.0.1:8765/#/home" ) &
exec "$PY" apps/lead_review/server.py
