"""ratings.py : evaluation des films et classement. Responsable : membre B."""
import oracledb

from db import get_connection
from utils import saisir_entier, saisir_nombre


def _afficher_liste(titre_section, lignes, formater):
    print(f"\n================================")
    print(f" {titre_section}")
    print("================================")
    if not lignes:
        print("Aucune donnee disponible.")
        return False
    for ligne in lignes:
        print(formater(ligne))
    return True


def evaluer_film():
    """Permet a un utilisateur d'evaluer un film (option 4)."""
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("SELECT id_utilisateur, nom_utilisateur FROM utilisateur ORDER BY id_utilisateur")
            utilisateurs = cur.fetchall()
            cur.execute("SELECT id_film, titre, annee_sortie FROM film ORDER BY id_film")
            films = cur.fetchall()

        if not _afficher_liste(
            "UTILISATEURS",
            utilisateurs,
            lambda u: f"  {u[0]}. {u[1]}",
        ):
            return
        ids_users = {u[0] for u in utilisateurs}
        while True:
            id_user = saisir_entier("Votre identifiant utilisateur : ", 1)
            if id_user in ids_users:
                break
            print("Identifiant utilisateur inconnu.")

        if not _afficher_liste(
            "FILMS",
            films,
            lambda f: f"  {f[0]}. {f[1]} ({f[2] if f[2] is not None else '-'})",
        ):
            return
        ids_films = {f[0] for f in films}
        while True:
            id_film = saisir_entier("Identifiant du film a evaluer : ", 1)
            if id_film in ids_films:
                break
            print("Identifiant film inconnu.")

        note = saisir_nombre("Note (1 a 5, ex: 2.3) : ", 1, 5)
        commentaire = input("Commentaire (facultatif) : ").strip() or None

        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO note (valeur_note, commentaire, id_film, id_utilisateur)
                VALUES (:note, :commentaire, :id_film, :id_utilisateur)
                """,
                {
                    "note": note,
                    "commentaire": commentaire,
                    "id_film": id_film,
                    "id_utilisateur": id_user,
                },
            )
        conn.commit()
        print("Evaluation enregistree avec succes.")
    except oracledb.Error as e:
        if conn is not None:
            conn.rollback()
        print(f"Erreur Oracle : {e}")
    finally:
        if conn is not None:
            conn.close()


def afficher_meilleurs_films():
    """Affiche le classement des films par moyenne des notes (option 5)."""
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT f.titre,
                       ROUND(AVG(n.valeur_note), 2) AS moyenne,
                       COUNT(n.id_note) AS nb_notes
                FROM film f
                JOIN note n ON f.id_film = n.id_film
                GROUP BY f.id_film, f.titre
                ORDER BY moyenne DESC, nb_notes DESC, f.titre
                """
            )
            lignes = cur.fetchall()

        print("\n================================")
        print(" FILMS LES MIEUX NOTES")
        print("================================")
        if not lignes:
            print("Aucune note enregistree.")
            return
        for rang, (titre, moyenne, nb_notes) in enumerate(lignes, start=1):
            print(f"{rang}. {titre} - moyenne {moyenne}/5 ({nb_notes} note(s))")
    except oracledb.Error as e:
        print(f"Erreur Oracle : {e}")
    finally:
        if conn is not None:
            conn.close()


# Test rapide : python src/ratings.py
if __name__ == "__main__":
    afficher_meilleurs_films()
