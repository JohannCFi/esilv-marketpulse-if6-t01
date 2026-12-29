# MarketPulse

Application Python qui compare **Renault** et **Stellantis** au **CAC 40** sur un an, avec un dashboard Dash.

Question posée : sur un an, lequel des deux constructeurs a le mieux résisté face à l'indice ?

Projet final du cours Python, Git et Linux, ESILV A4 Ingénierie financière, groupe IF6, équipe 01.
Cahier des charges : [docs/PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md). Répartition des tâches : [docs/BACKLOG.md](docs/BACKLOG.md).

![Dashboard MarketPulse sur un an](docs/dashboard.png)

Du 29 décembre 2025 au 28 décembre 2026, Renault a mieux résisté que Stellantis, mais les deux ont fait moins bien que l'indice :

| Série | Performance | Écart au CAC 40 |
|---|---|---|
| CAC 40 | +3,56 % | |
| Renault | -18,19 % | -21,75 pts |
| Stellantis | -69,13 % | -72,69 pts |

Ces chiffres évoluent chaque jour : l'application recharge les cours à chaque affichage.

## Utilisation

- Choisir la période : 1 mois, 3 mois, 6 mois ou 1 an. Les indicateurs et le graphique sont recalculés ensemble.
- Survoler les courbes pour lire les valeurs. Un double-clic annule le zoom.
- Si Yahoo Finance ne répond pas, un message remplace les résultats.

## Installation et lancement (Linux, Codespaces)

Prérequis : Git et Python 3.12 ou plus récent. La CI utilise Python 3.12.

Sur Ubuntu ou Debian, le module `venv` s'installe à part :

```bash
sudo apt install python3-venv
```

Puis :

```bash
git clone https://github.com/JohannCFi/esilv-marketpulse-if6-t01.git
cd esilv-marketpulse-if6-t01
bash scripts/setup.sh   # environnement virtuel et dépendances
bash scripts/run.sh     # dashboard sur http://127.0.0.1:8050
```

Dans Codespaces, ouvrir le port 8050 depuis l'onglet **Ports**.

Sous Windows (PowerShell), après le clone :

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m src.app.main
```

## Tests

```bash
bash scripts/check.sh   # Ruff et pytest
```

Les tests n'ont pas besoin de connexion. La CI GitHub Actions lance les mêmes contrôles à chaque Pull Request.

## Données

- **Source :** Yahoo Finance, via `yfinance`. Aucune clé d'accès n'est nécessaire.
- **Séries :** CAC 40 (`^FCHI`), Renault (`RNO.PA`) et Stellantis (`STLAP.PA`), cotées à Paris.
- **Période :** un an, en cours quotidiens. La séance du jour est exclue.
- **Prix :** clôtures hors dividendes, comme le CAC 40.
- **Dates :** seules les séances communes aux trois séries sont gardées. Aucun cours manquant n'est inventé.

## Calculs

| Indicateur | Formule |
|---|---|
| Rendement quotidien | `P_t / P_(t-1) - 1` |
| Base 100 | `100 * P_t / P_0` |
| Performance cumulée | `P_T / P_0 - 1` |
| Écart à l'indice | performance de l'action - performance du CAC 40, en points de pourcentage |

`P_0` et `P_T` sont le premier et le dernier cours de la période.

## Structure

| Chemin | Rôle |
|---|---|
| `src/config.py` | Indice, instruments, période et fréquence |
| `src/data/` | Chargement et alignement des cours |
| `src/analytics/` | Rendements, base 100, comparaison à l'indice |
| `src/app/` | Dashboard Dash |
| `tests/` | Tests pytest |
| `scripts/` | Installation, lancement, contrôles |
| `.github/workflows/` | CI GitHub Actions |

## Limites connues

- Yahoo Finance peut être indisponible ou changer de format.
- Les dividendes ne sont pas pris en compte : la performance affichée n'est pas le gain total d'un actionnaire.
- Les résultats dépendent des dates de début et de fin, et ne mesurent pas le risque.
- L'application décrit le passé et ne constitue pas un conseil en investissement.

## Équipe

| Membre | Part | GitHub |
|---|---|---|
| Clement Romano | Données | [ClemRo998](https://github.com/ClemRo998) |
| Paul Gouret | Calculs financiers | [PGTheDream](https://github.com/PGTheDream) |
| Charles Boullay | Dashboard | [Tinmoiroine](https://github.com/Tinmoiroine) |
| Johann Cali | Fondations et intégration | [JohannCFi](https://github.com/JohannCFi) |

Les premiers commits de Johann Cali apparaissent sous un autre de ses comptes, [JohannCali](https://github.com/JohannCali).

## Contribuer

Issue → branche `feature/issue-<n>-<sujet>` → Pull Request → revue par un autre membre → merge.
