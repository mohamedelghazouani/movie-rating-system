"""utils.py : verification des saisies de l'utilisateur. Responsable : Daoud.

Chaque fonction REDEMANDE tant que la saisie n'est pas valide :
le programme ne plante jamais sur une erreur de saisie.
"""


def saisir_entier(message, minimum=None, maximum=None):
    """Demande un nombre entier (optionnellement entre minimum et maximum)."""
    while True:
        valeur = input(message).strip()
        if not valeur.isdigit():
            print("Veuillez entrer un nombre valide.")
            continue
        n = int(valeur)
        if minimum is not None and n < minimum:
            print(f"La valeur doit etre superieure ou egale a {minimum}.")
        elif maximum is not None and n > maximum:
            print(f"La valeur doit etre inferieure ou egale a {maximum}.")
        else:
            return n


def saisir_nombre(message, minimum=None, maximum=None):
    """Demande un nombre (entier ou decimal, ex: 2.3)."""
    while True:
        valeur = input(message).strip().replace(",", ".")
        try:
            n = float(valeur)
        except ValueError:
            print("Veuillez entrer un nombre valide (ex: 2.3).")
            continue
        if minimum is not None and n < minimum:
            print(f"La valeur doit etre superieure ou egale a {minimum}.")
        elif maximum is not None and n > maximum:
            print(f"La valeur doit etre inferieure ou egale a {maximum}.")
        else:
            return n


def saisir_texte(message):
    """Demande un texte non vide."""
    while True:
        texte = input(message).strip()
        if texte:
            return texte
        print("Ce champ ne peut pas etre vide.")


def saisir_liste_ids(message, ids_valides):
    """Demande plusieurs identifiants separes par des virgules (ex : 1,3).
    Chaque identifiant doit appartenir a ids_valides. Retourne une liste triee."""
    while True:
        saisie = input(message).strip()
        morceaux = [m.strip() for m in saisie.split(",") if m.strip()]
        if morceaux and all(m.isdigit() and int(m) in ids_valides for m in morceaux):
            return sorted({int(m) for m in morceaux})
        print("Identifiants invalides. Tapez des numeros de la liste, separes par des virgules (ex : 1,2).")


def pause():
    """Attend que l'utilisateur appuie sur Entree."""
    input("\nAppuyez sur Entree pour continuer...")
