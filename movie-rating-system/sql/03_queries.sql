-- 03_queries.sql : requetes principales (affichage, recherche, moyenne, classement)
-- Responsable : membre A
-- ============================================================
-- 03_queries.sql : requêtes principales du projet
-- À exécuter UNE PAR UNE dans SQL Developer
-- (sélectionner la requête, puis Ctrl+Entrée)
-- ============================================================

-- Q1. Afficher tous les films avec leurs genres (jointures + LISTAGG)
SELECT f.id_film, f.titre, f.annee_sortie,
       NVL(LISTAGG(g.libelle_genre, ', ')
           WITHIN GROUP (ORDER BY g.libelle_genre), '-') AS genres
FROM film f
LEFT JOIN film_genre fg ON f.id_film = fg.id_film
LEFT JOIN genre g ON fg.id_genre = g.id_genre
GROUP BY f.id_film, f.titre, f.annee_sortie
ORDER BY f.id_film;

-- Q2. Rechercher un film par mot-clé (insensible à la casse)
-- Même requête que Q1 avec un filtre ; :mot est fourni par Python ou saisi
-- dans SQL Developer (ex. Inception). Voir films.py, REQUETE_FILMS.
SELECT f.id_film, f.titre, f.annee_sortie,
       NVL(LISTAGG(g.libelle_genre, ', ')
           WITHIN GROUP (ORDER BY g.libelle_genre), '-') AS genres
FROM film f
LEFT JOIN film_genre fg ON f.id_film = fg.id_film
LEFT JOIN genre g ON g.id_genre = fg.id_genre
WHERE UPPER(f.titre) LIKE UPPER('%' || :mot || '%')
GROUP BY f.id_film, f.titre, f.annee_sortie
ORDER BY f.id_film;

-- Q3. Liste des utilisateurs (pour l'option « Évaluer un film »)
SELECT id_utilisateur, nom_utilisateur
FROM utilisateur
ORDER BY id_utilisateur;

-- Q4. Liste des genres (pour l'option « Ajouter un film »)
SELECT id_genre, libelle_genre
FROM genre
ORDER BY id_genre;

-- Q5. Toutes les évaluations d'un film (jointure de 3 tables)
SELECT f.titre, u.nom_utilisateur, n.valeur_note, n.commentaire, n.date_publication
FROM note n
JOIN film f ON n.id_film = f.id_film
JOIN utilisateur u ON n.id_utilisateur = u.id_utilisateur
WHERE f.titre = 'Inception'
ORDER BY n.date_publication;

-- Q6. Classement des films par note moyenne (AVG + GROUP BY)
SELECT f.titre,
       ROUND(AVG(n.valeur_note), 2) AS moyenne,
       COUNT(n.id_note) AS nb_notes
FROM film f
JOIN note n ON f.id_film = n.id_film
GROUP BY f.id_film, f.titre
ORDER BY moyenne DESC, nb_notes DESC;

-- Q7. Classement incluant les films sans note (LEFT JOIN)
SELECT f.titre,
       ROUND(AVG(n.valeur_note), 2) AS moyenne,
       COUNT(n.id_note) AS nb_notes
FROM film f
LEFT JOIN note n ON f.id_film = n.id_film
GROUP BY f.id_film, f.titre
ORDER BY moyenne DESC NULLS LAST, f.titre;

-- Q8. Films dont la moyenne est d'au moins 4 (HAVING)
SELECT f.titre, ROUND(AVG(n.valeur_note), 2) AS moyenne
FROM film f
JOIN note n ON f.id_film = n.id_film
GROUP BY f.id_film, f.titre
HAVING AVG(n.valeur_note) >= 4
ORDER BY moyenne DESC;

-- Q9. Nombre de films par genre
SELECT g.libelle_genre, COUNT(fg.id_film) AS nb_films
FROM genre g
LEFT JOIN film_genre fg ON g.id_genre = fg.id_genre
GROUP BY g.id_genre, g.libelle_genre
ORDER BY nb_films DESC, g.libelle_genre;

-- Q10. Nombre d'évaluations et note moyenne donnée par chaque utilisateur
SELECT u.nom_utilisateur,
       COUNT(n.id_note) AS nb_evaluations,
       ROUND(AVG(n.valeur_note), 2) AS moyenne_donnee
FROM utilisateur u
LEFT JOIN note n ON u.id_utilisateur = n.id_utilisateur
GROUP BY u.id_utilisateur, u.nom_utilisateur
ORDER BY nb_evaluations DESC, u.nom_utilisateur;
