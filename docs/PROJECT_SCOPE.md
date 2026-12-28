# Cahier des charges MarketPulse

Statut : **brouillon, à valider par l'intervenant avant le développement**

## Équipe

| Membre | Rôle | GitHub |
|---|---|---|
| À compléter | Référent | |
| À compléter | | |
| À compléter | | |
| À compléter | | |

- Dépôt : à compléter
- Intervenant : à compléter
- Date de validation : à compléter

## Question financière

Proposition : sur un an, lequel de Renault et de Stellantis a le mieux résisté face au CAC 40 ?

Public visé : à compléter

## Univers

| Rôle | Nom | Ticker Yahoo | Place |
|---|---|---|---|
| Indice | CAC 40 | `^FCHI` | Euronext Paris |
| Instrument A | Renault | `RNO.PA` | Euronext Paris |
| Instrument B | Stellantis | `STLAP.PA` | Euronext Paris |

Justification : deux constructeurs généralistes concurrents, cotés en euros à Paris.

À vérifier : appartenance actuelle des deux titres au CAC 40, disponibilité d'un an d'historique.

## Données

- Période : un an ; fréquence : quotidienne
- Source : Yahoo Finance
- Champ de prix : à décider. Point d'attention : des cours ajustés des dividendes ne sont pas directement comparables au CAC 40, qui est un indice de prix hors dividendes.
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
