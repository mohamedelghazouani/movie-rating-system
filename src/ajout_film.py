"""films_ajout.py : ajout d'un film dans Oracle. Responsable : Daoud.

Ce fichier est AUTONOME : il ne depend que de db.py (connexion Oracle).
Il n'a besoin ni de films.py, ni de ratings.py, ni de utils.py.
"""
import oracledb

from db import get_connection


# ---------- Requetes SQL ----------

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


# ---------- Saisies ----------

def _lire_titre():
    while True:
        titre = input("Titre du film : ").strip()
        if titre:
            return titre
        print("Le titre ne peut pas etre vide.")


def _lire_annee():
    while True:
        saisie = input("Annee de sortie (1888-2100) : ").strip()
        if saisie.isdigit() and 1888 <= int(saisie) <= 2100:
            return int(saisie)
        print("Annee invalide. Entrez un nombre entre 1888 et 2100.")


def _lire_genres(ids_valides):
    while True:
        saisie = input("Choisir les genres (ex : 1,2) : ").strip()
        morceaux = [m.strip() for m in saisie.split(",") if m.strip()]
        if morceaux and all(m.isdigit() and int(m) in ids_valides for m in morceaux):
            return sorted({int(m) for m in morceaux})
        print("Identifiants invalides. Tapez les numeros de la liste, separes par des virgules.")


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

        titre = _lire_titre()
        annee = _lire_annee()

        print("Genres disponibles :")
        for id_g, libelle in genres:
            print(f"  {id_g}. {libelle}")
        choix = _lire_genres({id_g for id_g, _ in genres})

        film_id = add_film(conn, titre, annee, choix)
        print(f"Film ajoute avec succes (id {film_id}).")
    except oracledb.Error as e:
        conn.rollback()
        print("Erreur base de donnees :", e)
    finally:
        conn.close()