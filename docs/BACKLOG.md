# Répartition et backlog

Quatre parts, neuf Issues.

| Membre | Part | Fichiers | Relu par |
|---|---|---|---|
| **A** : Clement Romano | Données | `src/data/` | B |
| **B** : Paul Gouret | Analytics | `src/analytics/` | C |
| **C** : Charles Boullay | Dashboard | `src/app/main.py`, `src/app/components.py` | D |
| **D** : Johann Cali | Fondations et intégration | `src/app/pipeline.py`, `.github/`, `scripts/`, README | A |

Chacun est relu par un autre membre et relit lui-même une part. Chacun écrit les tests de son code.

## Format commun des cours

Ce format permet de travailler en parallèle. Le modifier demande l'accord des quatre membres.

- DataFrame pandas, une ligne par date, dates croissantes et sans doublon
- Une colonne par ticker : `^FCHI`, `RNO.PA`, `STLAP.PA`
- Valeurs : cours de clôture en nombres décimaux (points pour l'indice, euros pour les actions)
- Performances exprimées en fraction : `0.05` signifie +5 %

## Ordre de réalisation

| Étape | Issues | Condition de départ |
|---|---|---|
| 0 | Cadrage relu par les quatre membres | Validation des instruments par l'intervenant |
| 1 | D1 | Étape 0 |
| 2 | A1, B1, C1 en parallèle | D1 fusionnée |
| 3 | A2, B2 | A1 pour A2, B1 pour B2 |
| 4 | D2, puis C2 | A2, B2 et C1 fusionnées |
| 5 | D3 | Tout le reste fusionné |

## Issues

Les codes A1, B1, etc. servent uniquement à ce document. Le numéro GitHub de chaque Issue est en lien dans son titre et remplace `<n>` dans le nom de la branche.

### D1. Mettre en place les fondations ([#1](https://github.com/JohannCFi/esilv-marketpulse-if6-t01/issues/1))

- **Développeur / reviewer :** D / A
- **Branche :** `feature/issue-<n>-fondations`
- **Objectif :** disposer d'un projet installable, testé et contrôlé par la CI.
- **Critères d'acceptation :**
  - [ ] `setup.sh`, `run.sh` et `check.sh` fonctionnent sous Linux ou Codespaces
  - [ ] Les deux jobs de la CI sont verts sur la PR
  - [ ] `main` est protégée : PR, une approbation et CI verte obligatoires

### A1. Aligner les trois séries ([#3](https://github.com/JohannCFi/esilv-marketpulse-if6-t01/issues/3))

- **Développeur / reviewer :** A / B
- **Branche :** `feature/issue-<n>-alignement`
- **Fichiers :** `src/data/cleaning.py`, `tests/test_cleaning.py`
- **Objectif :** ne garder que les dates communes aux trois séries.
- **Critères d'acceptation :**
  - [ ] Dates triées, sans doublon ni valeur manquante
  - [ ] Tests sur des dates non alignées et des dates manquantes
  - [ ] Erreur claire s'il ne reste aucune date commune

### A2. Charger les cours Yahoo Finance ([#4](https://github.com/JohannCFi/esilv-marketpulse-if6-t01/issues/4))

- **Développeur / reviewer :** A / B
- **Branche :** `feature/issue-<n>-acquisition`
- **Fichiers :** `src/data/loader.py`, `tests/test_loader.py`
- **Objectif :** récupérer un an de cours quotidiens au format commun.
- **Critères d'acceptation :**
  - [ ] Les trois tickers sont chargés avec le champ de prix fixé dans le cadrage
  - [ ] Erreur claire si la source ne répond pas ou si un ticker est vide
  - [ ] Tests avec une réponse Yahoo simulée, sans accès réseau

### B1. Calculer rendements, base 100 et performance cumulée ([#9](https://github.com/JohannCFi/esilv-marketpulse-if6-t01/issues/9))

- **Développeur / reviewer :** B / C
- **Branche :** `feature/issue-<n>-rendements-base-100`
- **Fichiers :** `src/analytics/performance.py`, `tests/test_performance.py`
- **Objectif :** rendre les trois séries comparables.
- **Critères d'acceptation :**
  - [ ] Chaque série en base 100 démarre à 100
  - [ ] Résultats vérifiés sur un petit exemple calculé à la main
  - [ ] La performance cumulée est cohérente avec la base 100

### B2. Comparer les instruments à l'indice ([#11](https://github.com/JohannCFi/esilv-marketpulse-if6-t01/issues/11))

- **Développeur / reviewer :** B / C
- **Branche :** `feature/issue-<n>-comparaison-indice`
- **Fichiers :** `src/analytics/performance.py`, `tests/test_performance.py`
- **Objectif :** mesurer l'écart de Renault et de Stellantis face au CAC 40.
- **Critères d'acceptation :**
  - [ ] Écarts A/indice et B/indice testés, positifs comme négatifs
  - [ ] Erreur claire si l'indice est absent des données
  - [ ] Formule et limites expliquées dans la PR

### C1. Créer le graphique et les KPI ([#7](https://github.com/JohannCFi/esilv-marketpulse-if6-t01/issues/7))

- **Développeur / reviewer :** C / D
- **Branche :** `feature/issue-<n>-graphique-kpi`
- **Fichiers :** `src/app/components.py`, `tests/test_components.py`
- **Objectif :** construire les composants visuels à partir de données d'exemple.
- **Critères d'acceptation :**
  - [ ] Trois courbes en base 100, légendées
  - [ ] Performance de chaque série et écarts à l'indice affichés en KPI
  - [ ] Période, fréquence et unités visibles
  - [ ] Les données d'exemple restent dans les tests

### D2. Relier les données, les calculs et les erreurs ([#12](https://github.com/JohannCFi/esilv-marketpulse-if6-t01/issues/12))

- **Développeur / reviewer :** D / A
- **Branche :** `feature/issue-<n>-pipeline`
- **Fichiers :** `src/app/pipeline.py`, `tests/test_pipeline.py`
- **Objectif :** enchaîner chargement, alignement et calculs pour le dashboard.
- **Critères d'acceptation :**
  - [ ] Une seule fonction fournit au dashboard tout ce qu'il affiche
  - [ ] Une panne de la source donne un message lisible, sans faire planter l'application
  - [ ] Les deux cas sont testés sans accès réseau

### C2. Assembler le dashboard et le sélecteur de période ([#16](https://github.com/JohannCFi/esilv-marketpulse-if6-t01/issues/16))

- **Développeur / reviewer :** C / D
- **Branche :** `feature/issue-<n>-selecteur-periode`
- **Fichiers :** `src/app/main.py`, `tests/test_app.py`
- **Objectif :** afficher les vraies données et permettre de changer de période.
- **Critères d'acceptation :**
  - [ ] Le graphique et les KPI se mettent à jour ensemble
  - [ ] La base 100 est recalculée au début de la période choisie
  - [ ] Le message d'erreur de D2 s'affiche dans la page

### D3. Vérifier la remise ([#14](https://github.com/JohannCFi/esilv-marketpulse-if6-t01/issues/14))

- **Développeur / reviewer :** D / A
- **Branche :** `feature/issue-<n>-remise`
- **Objectif :** garantir qu'un tiers peut lancer le projet.
- **Critères d'acceptation :**
  - [ ] Installation et lancement réussis depuis un clone propre, en suivant seulement le README
  - [ ] README à jour : captures, source des données, limites connues
  - [ ] Après fusion, tag annoté `v1.0.0` sur `main`

## Cycle à suivre pour chaque Issue

1. Créer l'Issue avec son objectif, ses critères, son développeur (assignee) et son reviewer.
2. Créer la branche depuis `main` à jour :

   ```bash
   git switch main
   git pull
   git switch -c feature/issue-<n>-<sujet>
   ```

3. Coder par petits commits, puis lancer `bash scripts/check.sh`.
4. Pousser la branche et ouvrir une PR contenant `Closes #<n>`, les instructions de test et les limites.
5. Le reviewer lance le code et publie un commentaire technique précis. Le développeur corrige si besoin.
6. Fusionner quand la PR est approuvée et la CI verte, puis mettre à jour `main` et vérifier le lancement.

## Préparer la défense

Chaque membre garde le lien d'une de ses PR et d'une de ses revues. Il doit savoir expliquer son code, celui qu'il a relu, le parcours complet des données, la CI et le rôle du tag.
