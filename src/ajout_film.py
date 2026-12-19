"""films_ajout.py : ajout d'un film dans Oracle. Responsable : Daoud."""


def get_all_genres(conn):
    """Retourne [(id_genre, libelle_genre), ...]"""
    with conn.cursor() as cur:
        cur.execute("SELECT id_genre, libelle_genre FROM genre ORDER BY id_genre")
        return cur.fetchall()


def add_film(conn, titre, annee, genre_ids):
    """Insère le film et ses genres. Retourne l'id du nouveau film."""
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
    conn.commit()
    return film_id