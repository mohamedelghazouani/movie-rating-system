"""main.py : menu principal en console. Responsable : Daoud."""
from utils import saisir_entier, pause

# Fonctions des autres membres : le menu reste utilisable tant qu'elles ne sont pas mergees
try:
    from films import afficher_films, rechercher_film
except ImportError:
    afficher_films = rechercher_film = None
try:
    from ajout_film import ajouter_film
except ImportError:
    ajouter_film = None
try:
    from ratings import evaluer_film, afficher_meilleurs_films
except ImportError:
    evaluer_film = afficher_meilleurs_films = None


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


jhhhhhhhh
