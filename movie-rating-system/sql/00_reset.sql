-- 00_reset.sql : remise a zero de la base de test
-- A executer AVANT 01_schema.sql et 02_seed.sql.
-- Les tables sont supprimees en ordre inverse des dependances.
-- ATTENTION : cette commande efface toutes les donnees des tables du projet.

DROP TABLE note CASCADE CONSTRAINTS;
DROP TABLE film_genre CASCADE CONSTRAINTS;
DROP TABLE utilisateur CASCADE CONSTRAINTS;
DROP TABLE genre CASCADE CONSTRAINTS;
DROP TABLE film CASCADE CONSTRAINTS;

COMMIT;
