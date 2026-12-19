"""utils.py : fonctions de saisie et de validation. Responsable : Daoud."""
from datetime import date

<<<<<<< Updated upstream

=======
>>>>>>> Stashed changes
def saisir_texte(message, obligatoire=True, max_len=None):
    """Demande un texte. Redemande tant qu'il est vide (si obligatoire) ou trop long."""
    while True:
        valeur = input(message).strip()
        if obligatoire and not valeur:
            print("Erreur : ce champ ne peut pas etre vide.")
            continue
        if max_len and len(valeur) > max_len:
            print(f"Erreur : {max_len} caracteres maximum.")
            continue
        return valeur


def saisir_entier(message, minimum=None, maximum=None):
    """Demande un entier, avec bornes optionnelles."""
    while True:
        texte = input(message).strip()
        try:
            nombre = int(texte)
        except ValueError:
            print("Erreur : veuillez saisir un nombre entier.")
            continue
        if minimum is not None and nombre < minimum:
            print(f"Erreur : la valeur doit etre >= {minimum}.")
            continue
        if maximum is not None and nombre > maximum:
            print(f"Erreur : la valeur doit etre <= {maximum}.")
            continue
        return nombre


def saisir_annee(message="Annee de sortie : "):
    return saisir_entier(message, 1888, date.today().year + 5)


def saisir_note(message="Attribuer une note (1 a 5) : "):
    return saisir_entier(message, 1, 5)


def saisir_liste(message):
    """Demande une liste separee par des virgules, sans doublons ni vides."""
    while True:
        elements = []
        for e in input(message).split(","):
            e = e.strip()
            if e and e.lower() not in [x.lower() for x in elements]:
                elements.append(e)
        if elements:
            return elements
        print("Erreur : saisissez au moins un element.")


def confirmer(message):
    """Retourne True si l'utilisateur repond o/oui."""
    return input(message + " (o/n) : ").strip().lower() in ("o", "oui")


def pause():
    input("\nAppuyez sur Entree pour continuer...")
