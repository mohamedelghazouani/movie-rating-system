"""films.py : afficher tous les films et rechercher un film."""
import oracledb

from db import get_connection

REQUETE_FILMS = """
    SELECT f.id_film,
           f.titre,
           f.annee_sortie,
           NVL(LISTAGG(g.libelle_genre, ', ')
               WITHIN GROUP (ORDER BY g.libelle_genre), '-') AS genres
    FROM film f
    LEFT JOIN film_genre fg ON fg.id_film = f.id_film
    LEFT JOIN genre g ON g.id_genre = fg.id_genre
    {filtre}
    GROUP BY f.id_film, f.titre, f.annee_sortie
    ORDER BY f.id_film
"""


def afficher_tableau(lignes):
    """Affiche une liste de films : id, titre, annee, genres."""
    print(f"{'ID':<5}{'TITRE':<40}{'ANNEE':<8}GENRES")
    print("-" * 75)
    for id_film, titre, annee, genres in lignes:
        annee = annee if annee is not None else "-"
        print(f"{id_film:<5}{titre:<40}{annee!s:<8}{genres}")


def afficher_films():
    """Affiche tous les films enregistres dans la base."""
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute(REQUETE_FILMS.format(filtre=""))
            lignes = cur.fetchall()
        print("\n================================")
        print(" LISTE DES FILMS")
        print("================================")
        if not lignes:
            print("Aucun film enregistre.")
        else:
            afficher_tableau(lignes)
    except oracledb.Error as e:
        print(f"Erreur Oracle : {e}")
    finally:
        if conn is not None:
            conn.close()


def rechercher_film():
    """Recherche un film par titre ou mot-cle (requete parametree)."""
    mot = input("Titre ou mot-cle a rechercher : ").strip()
    if not mot:
        print("Veuillez saisir un mot-cle.")
        return

    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute(
                REQUETE_FILMS.format(filtre="WHERE UPPER(f.titre) LIKE UPPER(:mot)"),
                mot=f"%{mot}%",
            )
            lignes = cur.fetchall()
        print("\n================================")
        print(f" RESULTATS POUR : {mot}")
        print("================================")
        if not lignes:
            print("Aucun film trouve.")
        else:
            afficher_tableau(lignes)
    except oracledb.Error as e:
        print(f"Erreur Oracle : {e}")
    finally:
        if conn is not None:
            conn.close()


# Test rapide : python src/films.py
if __name__ == "__main__":
    afficher_films()
    rechercher_film()