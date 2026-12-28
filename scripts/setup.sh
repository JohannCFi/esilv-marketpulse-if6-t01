#!/usr/bin/env bash
# Crée l'environnement virtuel et installe les dépendances.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
