#!/usr/bin/env bash
# Lance les mêmes contrôles que la CI.
set -euo pipefail
cd "$(dirname "$0")/.."
.venv/bin/ruff check .
.venv/bin/ruff format --check .
.venv/bin/pytest -q
