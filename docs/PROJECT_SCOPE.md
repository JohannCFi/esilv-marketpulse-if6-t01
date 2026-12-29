# Cahier des charges MarketPulse

Statut : **en attente de validation par l'intervenant**

## Équipe

| Membre | Rôle | GitHub |
|---|---|---|
| Johann Cali | Référent, fondations et intégration (D) | [JohannCFi](https://github.com/JohannCFi) |
| Clement Romano | Données (A) | [ClemRo998](https://github.com/ClemRo998) |
| Paul Gouret | Calculs financiers (B) | [PGTheDream](https://github.com/PGTheDream) |
| Charles Boullay | Dashboard (C) | [Tinmoiroine](https://github.com/Tinmoiroine) |

- Dépôt : https://github.com/JohannCFi/esilv-marketpulse-if6-t01
- Intervenant : à compléter
- Date de validation : à compléter

## Question financière

Sur un an, lequel de Renault et de Stellantis a le mieux résisté face au CAC 40 ?

Public visé : un investisseur particulier qui suit le secteur automobile.

## Univers

| Rôle | Nom | Ticker Yahoo | Place |
|---|---|---|---|
| Indice | CAC 40 | `^FCHI` | Euronext Paris |
| Instrument A | Renault | `RNO.PA` | Euronext Paris |
| Instrument B | Stellantis | `STLAP.PA` | Euronext Paris |

Justification : deux constructeurs généralistes concurrents, cotés en euros à Paris.

Lien avec l'indice : les deux titres font partie du CAC 40. Euronext n'a pas modifié sa composition lors de la [revue du 10 décembre 2026](https://www.euronext.com/en/about/media/euronext-press-releases/euronext-announces-2026-quarterly-review-results-cacr-family).

Historique : 256 séances communes aux trois séries, du 29 décembre 2025 au 28 décembre 2026 (relevé du 29 décembre 2026).

## Données

- Période : un an ; fréquence : quotidienne
- Source : Yahoo Finance
- Champ de prix retenu — clôture `Close` avec `auto_adjust=False` pour les trois séries, afin de comparer les variations de prix hors dividendes à celles du CAC 40.
- Dates manquantes : comparaison sur les seules dates communes aux trois séries

## KPI et dashboard

- KPI : performance cumulée de chaque série, écart de A et de B face à l'indice
- Graphique : trois courbes en base 100
- Interaction : sélection de la période
- Message explicite si les données sont incomplètes ou indisponibles

## Backlog

Répartition, critères d'acceptation, développeurs et reviewers : [BACKLOG.md](BACKLOG.md).

## Lancement et tests

Voir le [README](../README.md).

## Risques et exclusions

- Yahoo Finance peut être indisponible ou changer de format ; les tests utilisent des données locales.
- Exclus : déploiement, conteneurisation, Bloomberg.
