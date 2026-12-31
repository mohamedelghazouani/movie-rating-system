"""ajout_film.py : ajout d'un film dans Oracle. Responsable : Daoud.

Depend de : db.py (connexion Oracle) et utils.py (saisies).
Ne depend PAS de films.py ni de ratings.py.
"""
import oracledb

from db import get_connection
from utils import saisir_entier, saisir_texte, saisir_liste_ids


# ---------- Requetes SQL (retournent des donnees, aucun print) ----------

def get_all_genres(conn):
    """Retourne [(id_genre, libelle_genre), ...]"""
    with conn.cursor() as cur:
        cur.execute("SELECT id_genre, libelle_genre FROM genre ORDER BY id_genre")
        return cur.fetchall()


def add_film(conn, titre, annee, genre_ids):
    """Insere le film et ses genres. Retourne l'id du nouveau film."""
    with conn.cursor() as cur:
        new_id = cur.var(int)
        cur.execute(
            """INSERT INTO film (titre, annee_sortie)
               VALUES (:titre, :annee)
               RETURNING id_film INTO :new_id""",
            {"titre": titre, "annee": annee, "new_id": new_id},
        )
        film_id = new_id.getvalue()[0]

        for id_genre in genre_ids:
            cur.execute(
                "INSERT INTO film_genre (id_film, id_genre) VALUES (:f, :g)",
                {"f": film_id, "g": id_genre},
            )
    conn.commit()   # un seul commit : tout est enregistre, ou rien
    return film_id


# ---------- Option 3 du menu ----------

def ajouter_film():
    """Appelee par main.py : saisie, puis enregistrement dans Oracle."""
    try:
        conn = get_connection()
    except oracledb.Error as e:
        print("Impossible de se connecter a Oracle :", e)
        return

    try:
        genres = get_all_genres(conn)
        if not genres:
            print("Aucun genre en base : executez d'abord 02_seed.sql.")
            return

        titre = saisir_texte("Titre du film : ")
        annee = saisir_entier("Annee de sortie (1888-2100) : ", 1888, 2100)

        print("Genres disponibles :")
        for id_g, libelle in genres:
            print(f"  {id_g}. {libelle}")
        choix = saisir_liste_ids("Choisir les genres (ex : 1,2) : ",
                                 {id_g for id_g, _ in genres})

        film_id = add_film(conn, titre, annee, choix)
        print(f"Film ajoute avec succes (id {film_id}).")
    except oracledb.Error as e:
        conn.rollback()
        print("Erreur base de donnees :", e)
    finally:
        conn.close()
        #go