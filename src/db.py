"""db.py : connexion a Oracle. Responsable : membre B."""
import oracledb
import config


def get_connection():
    return oracledb.connect(user=config.USER, password=config.PASSWORD, dsn=config.DSN)