def lire_entier(message):
    while True:
        valeur = input(message).strip()
        if valeur.isdigit():
            return int(valeur)
        print("Veuillez entrer un nombre valide.")

def lire_note():
    while True:
        n = lire_entier("Attribuer une note (1 à 5) : ")
        if 1 <= n <= 5:
            return n
        print("La note doit être comprise entre 1 et 5.")