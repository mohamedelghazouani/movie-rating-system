# À compléter (passe 2)

## Informations à confirmer ou à fournir

- **Captures d’écran réelles** : aucune capture d’exécution n’est présente dans `docs/rapport/figures/` (seuls `logo_ecole.png`, `MCD.png`, `MLD.png`, `tableau_kanban.png` existent). Les cadres de substitution du chapitre 8 et de l’annexe D sont à remplacer.
- **Résultats d’exécution** : aucune sortie console/SQL Developer n’a été fournie ; les statuts de test restent volontairement « À valider ».
- **Environnement** : version exacte d’Oracle, version exacte de Python et système d’exploitation utilisés pour les tests.
- **Git/GitHub** : URL/nom du dépôt, historique de commits et preuves de synchronisation (si demandés par l’enseignant).
- **Répartition des tâches** : le tableau du chapitre 7 et `contributions.txt` sont indicatifs ; à confirmer par les trois membres.
- **MLD vectoriel avec cardinalités** (schéma 5) : la figure `MLD.png` est une image raster ; si un schéma vectoriel annoté est exigé, le remplacer par une version TikZ avec cardinalités (1,1 / 0,N).
- **Cas d’utilisation** (schéma 1) : non fourni dans le dépôt. À insérer si l’enseignant le demande explicitement dans les chapitres 1–2.

## Écarts constatés dans le dépôt

- Deux variantes de code coexistent :
  - `codes_projet/` : version complète et cohérente (menu options 1–5, `films.py` et `ratings.py` implémentés).
  - `movie-rating-system/src/` : squelette incomplet (`films.py` vide, `ratings.py` quasiment vide, `ajout_film.py` séparé).
- Le rapport et le livrable documentent la **version complète** (`codes_projet/`), sans modifier le code source.
- `config.py` contient des identifiants locaux et ne doit pas être joint au rendu ; seul `config.example.py` est fourni.
- `03_queries.sql` comporte des commentaires mal encodés (mojibake), mais les requêtes SQL sont exploitables.

## Points laissés en l’état pour la passe 2

- Chapitres 1 à 5 : non réécrits dans cette passe (périmètre = chapitres 6–9), sauf correction de l’accident d’encodage du chapitre 3 (`Modèle conceptuel de données`).
- Schémas non traités dans cette passe : (1) cas d’utilisation et (5) MLD vectoriel avec cardinalités.
- Statuts des tests : tous à « À valider » conformément à la consigne.
