<<<<<<< Updated upstream
"""db.py : connexion a Oracle. Responsable : membre B."""
"""
db.py : la CONNEXION à Oracle.
Seul rôle : ouvrir la liaison entre Python et Oracle.
"""
import oracledb

try:
    import config   # votre fichier config.py (USER, PASSWORD, DSN)
except ImportError:
    raise SystemExit(
        "config.py introuvable : copiez config.example.py en config.py "
        "et remplissez vos identifiants Oracle."
    )


def get_connection():
    """Ouvre et retourne la connexion Oracle (à fermer avec conn.close())."""
    return oracledb.connect(
        user=config.USER,
        password=config.PASSWORD,
        dsn=config.DSN,
    )


# Test rapide : python src/db.py
if __name__ == "__main__":
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("SELECT 'Bonjour depuis Oracle' FROM dual")
        print(cur.fetchone())
    conn.close()
=======
"""db.py : connexion a Oracle. Responsable : membre B."""
>>>>>>> Stashed changes
