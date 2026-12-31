-- 02_seed.sql : jeu de donnees de test
-- Responsable : membre A
-- ============================================================
-- 02_seed.sql : jeu de donnees de test
-- ============================================================

INSERT INTO genre (libelle_genre) VALUES ('Action');
INSERT INTO genre (libelle_genre) VALUES ('Science-fiction');
INSERT INTO genre (libelle_genre) VALUES ('Drame');
INSERT INTO genre (libelle_genre) VALUES ('Romance');
INSERT INTO genre (libelle_genre) VALUES ('Animation');

INSERT INTO film (titre, annee_sortie) VALUES ('Inception', 2010);
INSERT INTO film (titre, annee_sortie) VALUES ('Titanic', 1997);
INSERT INTO film (titre, annee_sortie) VALUES ('Interstellar', 2014);
INSERT INTO film (titre, annee_sortie) VALUES ('Princess Mononoke', 1997);

-- Liaison film <-> genre (on retrouve les ids a partir des noms)
INSERT INTO film_genre (id_film, id_genre)
    SELECT f.id_film, g.id_genre FROM film f, genre g
    WHERE f.titre = 'Inception' AND g.libelle_genre IN ('Action', 'Science-fiction');
INSERT INTO film_genre (id_film, id_genre)
    SELECT f.id_film, g.id_genre FROM film f, genre g
    WHERE f.titre = 'Titanic' AND g.libelle_genre IN ('Drame', 'Romance');
INSERT INTO film_genre (id_film, id_genre)
    SELECT f.id_film, g.id_genre FROM film f, genre g
    WHERE f.titre = 'Interstellar' AND g.libelle_genre IN ('Science-fiction', 'Drame');
INSERT INTO film_genre (id_film, id_genre)
    SELECT f.id_film, g.id_genre FROM film f, genre g
    WHERE f.titre = 'Princess Mononoke' AND g.libelle_genre = 'Animation';

INSERT INTO utilisateur (nom_utilisateur, email) VALUES ('Alice', 'alice@mail.com');
INSERT INTO utilisateur (nom_utilisateur, email) VALUES ('Bob', 'bob@mail.com');
INSERT INTO utilisateur (nom_utilisateur, email) VALUES ('Mohamed', 'mohamed@mail.com');

INSERT INTO note (valeur_note, commentaire, id_film, id_utilisateur)
    SELECT 5, 'Excellent film !', f.id_film, u.id_utilisateur
    FROM film f, utilisateur u WHERE f.titre = 'Inception' AND u.nom_utilisateur = 'Alice';
INSERT INTO note (valeur_note, commentaire, id_film, id_utilisateur)
    SELECT 4, 'Tres bien', f.id_film, u.id_utilisateur
    FROM film f, utilisateur u WHERE f.titre = 'Inception' AND u.nom_utilisateur = 'Bob';
INSERT INTO note (valeur_note, commentaire, id_film, id_utilisateur)
    SELECT 3, 'Un classique', f.id_film, u.id_utilisateur
    FROM film f, utilisateur u WHERE f.titre = 'Titanic' AND u.nom_utilisateur = 'Alice';
INSERT INTO note (valeur_note, commentaire, id_film, id_utilisateur)
    SELECT 5, 'Magnifique', f.id_film, u.id_utilisateur
    FROM film f, utilisateur u WHERE f.titre = 'Interstellar' AND u.nom_utilisateur = 'Mohamed';

COMMIT;
