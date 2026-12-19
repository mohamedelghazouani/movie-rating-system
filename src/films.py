"""ajout_film.py : ajout d'un nouveau film. Responsable : Daoud."""
import oracledb
from db import get_connection
from utils import saisir_texte, saisir_annee, saisir_liste


def _obtenir_id_genre(cur, libelle):
    """Retourne l'id du genre, le cree s'il n'existe pas."""
    cur.execute(
        "SELECT id_genre FROM genre WHERE LOWER(libelle_genre) = LOWER(:1)",
        [libelle],
    )
    ligne = cur.fetchone()
    if ligne:
        return ligne[0]
    nouvel_id = cur.var(int)
    cur.execute(
        "INSERT INTO genre (libelle_genre) VALUES (:1) RETURNING id_genre INTO :2",
        [libelle, nouvel_id],
    )
    return nouvel_id.getvalue()[0]


def ajouter_film():
    print("\n================================")
    print(" AJOUTER UN NOUVEAU FILM")
    print("================================")
    titre = saisir_texte("Titre : ", max_len=200)
    annee = saisir_annee()
    genres = saisir_liste("Genres (separes par des virgules) : ")

    conn = None
    cur = None
    try:
        conn = get_connection()
        cur = conn.cursor()

        # Eviter les doublons
        cur.execute(
            "SELECT COUNT(*) FROM film WHERE LOWER(titre) = LOWER(:1) AND annee_sortie = :2",
            [titre, annee],
        )
        if cur.fetchone()[0] > 0:
            print("Ce film existe deja dans la base.")
            return

        id_film = cur.var(int)
        cur.execute(
            "INSERT INTO film (titre, annee_sortie) VALUES (:1, :2) "
            "RETURNING id_film INTO :3",
            [titre, annee, id_film],
        )
        id_film = id_film.getvalue()[0]

        for libelle in genres:
            id_genre = _obtenir_id_genre(cur, libelle)
            cur.execute(
                "INSERT INTO film_genre (id_film, id_genre) VALUES (:1, :2)",
                [id_film, id_genre],
            )

        conn.commit()
        print(f"Film '{titre}' ({annee}) ajoute avec succes.")
    except oracledb.Error as e:
        if conn:
            conn.rollback()
        print(f"Erreur Oracle, aucune modification enregistree : {e}")
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()
