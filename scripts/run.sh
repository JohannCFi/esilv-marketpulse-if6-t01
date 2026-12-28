#!/usr/bin/env bash
# Lance le dashboard sur http://127.0.0.1:8050
set -euo pipefail
cd "$(dirname "$0")/.."
.venv/bin/python -m src.app.main
