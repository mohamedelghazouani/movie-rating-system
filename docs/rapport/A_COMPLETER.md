# À compléter

## Informations à confirmer ou à fournir

- **Environnement** : confirmer la version exacte d'Oracle, de Python et le système d'exploitation utilisés pour les tests.
- **Git/GitHub** : URL/nom du dépôt, historique de commits et preuves de synchronisation (si demandés par l'enseignant).
- **Répartition des tâches** : le tableau du chapitre 7 et `contributions.txt` sont indicatifs ; à confirmer par les trois membres.
- **Cas d'utilisation** (schéma 1) : non fourni. À insérer si l'enseignant le demande explicitement.
- **MLD vectoriel avec cardinalités** (schéma 5) : la figure `MLD.png` est une image raster ; si un schéma vectoriel annoté est exigé, le remplacer.

## Points déjà complétés (passe actuelle)

- Chapitres 3-5 complétés avec le schéma réel (`01_schema.sql`), les contraintes, le jeu de données (`02_seed.sql`) et les requêtes réelles (`03_queries.sql`).
- Chapitre 8 / annexe D complétés avec les captures fournies (`test_afficher.png`, `test_recherche.png`, `test_ajoute.png`, `test_evalue.png`, `afficher_meilleure.png`).
- La note est un **entier compris entre 1 et 5**, côté application (`utils.saisir_entier`) et côté schéma (`NUMBER(1)` avec `CHECK (valeur_note BETWEEN 1 AND 5)`).

## Écarts constatés

- Le dépôt contient des scripts SQL/projet en double (`sql/` vs `movie-rating-system/sql/` dans l'historique) ; le livrable/rapport s'appuie sur `sql/` et `src/` du dépôt.
- Si la base Oracle a été créée avec l'ancien type `NUMBER(2,1)` pour `valeur_note`, exécuter : `ALTER TABLE note MODIFY (valeur_note NUMBER(1));`. Cette migration est désormais documentée dans le chapitre 4 et commentée en fin de `creation_insertion.sql`.
