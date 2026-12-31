"""main.py : menu principal en console. Responsable : Daoud.

Lancer : python src/main.py
Chaque option du menu appelle une fonction d'un autre fichier.
Si ce fichier n'existe pas encore, l'option affiche "pas encore disponible".
"""
import importlib

from utils import saisir_entier, pause


def importer(module, noms):
    """Importe des fonctions d'un module. Si ca echoue, affiche la raison.
    (Cette fonction doit etre definie AVANT les lignes qui l'utilisent.)"""
    try:
        mod = importlib.import_module(module)
        return [getattr(mod, nom) for nom in noms]
    except (ImportError, AttributeError) as e:
        print(f"[Info] Module '{module}' indisponible : {e}")
        return [None] * len(noms)


# Le nom entre guillemets = le nom du fichier .py, sans l'extension
afficher_films, rechercher_film = importer(
    "films", ["afficher_films", "rechercher_film"]
)
(ajouter_film,) = importer("ajout_film", ["ajouter_film"])
evaluer_film, afficher_meilleurs_films = importer(
    "ratings", ["evaluer_film", "afficher_meilleurs_films"]
)


def afficher_menu():
    print("\n================================")
    print(" MOVIE RATING SYSTEM")
    print("================================")
    print("1. Afficher tous les films")
    print("2. Rechercher un film")
    print("3. Ajouter un nouveau film")
    print("4. Evaluer un film")
    print("5. Afficher les films les mieux notes")
    print("0. Quitter")
    print("================================")


def lancer(fonction, nom):
    """Execute une fonctionnalite si elle est disponible."""
    if fonction is None:
        print(f"La fonctionnalite '{nom}' n'est pas encore disponible.")
    else:
        fonction()
    pause()


def main():
    actions = {
        1: (afficher_films, "Afficher tous les films"),
        2: (rechercher_film, "Rechercher un film"),
        3: (ajouter_film, "Ajouter un film"),
        4: (evaluer_film, "Evaluer un film"),
        5: (afficher_meilleurs_films, "Meilleurs films"),
    }
    while True:
        afficher_menu()
        choix = saisir_entier("Votre choix : ", 0, 5)
        if choix == 0:
            print("Au revoir !")
            break
        fonction, nom = actions[choix]
        try:
            lancer(fonction, nom)
        except KeyboardInterrupt:
            print("\nOperation annulee.")


if __name__ == "__main__":
    main()
#go
