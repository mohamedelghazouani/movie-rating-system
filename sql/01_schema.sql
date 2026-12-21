-- 01_schema.sql : creation des tables (FILM, GENRE, FILM_GENRE, UTILISATEUR, NOTE)
-- Responsable : membre A
-- ============================================================
-- 01_schema.sql : creation des tables (MCD -> MLD -> Oracle)
-- A executer dans SQL Developer (bouton "Run Script" / F5)
-- ============================================================

-- Table GENRE
CREATE TABLE genre (
    id_genre       NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    libelle_genre  VARCHAR2(50) NOT NULL UNIQUE
);

-- Table FILM
CREATE TABLE film (
    id_film        NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    titre          VARCHAR2(200) NOT NULL,
    annee_sortie   NUMBER(4) CONSTRAINT ck_annee_sortie CHECK (annee_sortie BETWEEN 1888 AND 2100)
);

-- Table d'association FILM_GENRE (vient de l'association APPARTIENT (0,N)-(0,N))
CREATE TABLE film_genre (
    id_film   NUMBER NOT NULL,
    id_genre  NUMBER NOT NULL,
    CONSTRAINT pk_film_genre PRIMARY KEY (id_film, id_genre),
    CONSTRAINT fk_fg_film  FOREIGN KEY (id_film)  REFERENCES film(id_film) ON DELETE CASCADE,
    CONSTRAINT fk_fg_genre FOREIGN KEY (id_genre) REFERENCES genre(id_genre)
);

-- Table UTILISATEUR
CREATE TABLE utilisateur (
    id_utilisateur   NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nom_utilisateur  VARCHAR2(100) NOT NULL,
    email            VARCHAR2(150) NOT NULL UNIQUE
);

-- Table NOTE (cardinalites (1,1) : la cle etrangere est dans NOTE)
CREATE TABLE note (
    id_note           NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    valeur_note       NUMBER(1) NOT NULL CONSTRAINT ck_note_valeur CHECK (valeur_note BETWEEN 1 AND 5),
    commentaire       VARCHAR2(500),
    date_publication  DATE DEFAULT SYSDATE NOT NULL,
    id_film           NUMBER NOT NULL,
    id_utilisateur    NUMBER NOT NULL,
    CONSTRAINT fk_note_film FOREIGN KEY (id_film)
        REFERENCES film(id_film) ON DELETE CASCADE,
    CONSTRAINT fk_note_user FOREIGN KEY (id_utilisateur)
        REFERENCES utilisateur(id_utilisateur)
);

-- ============================================================
-- Migration (uniquement si la base existante utilise encore NUMBER(2,1)) :
-- ALTER TABLE note MODIFY (valeur_note NUMBER(1));
-- La note est desormais un entier compris entre 1 et 5.
-- ============================================================
