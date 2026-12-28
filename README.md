# MarketPulse

Application Python qui compare **Renault** et **Stellantis** au **CAC 40** sur un an, avec un dashboard Dash.

> État : fondations du projet. L'acquisition des données, les calculs et les graphiques restent à développer.

Cahier des charges : [docs/PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md)

## Installation et lancement (Linux, Codespaces)

Prérequis : Python 3.12.

```bash
bash scripts/setup.sh   # environnement virtuel et dépendances
bash scripts/run.sh     # dashboard sur http://127.0.0.1:8050
bash scripts/check.sh   # ruff et pytest, comme dans la CI
```

Sous Windows (PowerShell) :

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m src.app.main
```

## Structure

| Chemin | Rôle |
|---|---|
| `src/config.py` | Indice, instruments, période et fréquence |
| `src/data/` | Acquisition et alignement des cours |
| `src/analytics/` | Rendements, base 100, comparaison à l'indice |
| `src/app/` | Dashboard Dash |
| `tests/` | Tests pytest, sans accès réseau |
| `scripts/` | Installation, lancement, contrôles |
| `.github/workflows/` | CI GitHub Actions |

## Données

Source prévue : Yahoo Finance, via `yfinance`. Aucune clé d'accès n'est nécessaire.

## Contribuer

Issue → branche `feature/issue-<n>-<sujet>` → Pull Request (`Closes #<n>`) → revue par un autre membre → merge.
