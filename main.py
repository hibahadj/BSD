"""CryptoBox - brique 1 : menu principal.

Regroupe César, substitution et transposition dans un seul outil.
Lancement : python3 main.py
"""

import Cesar
import Substitution
import Transposition


def lire_message():
    return input("Message (A-Z, sans espaces) : ").strip().upper()


def lire_entier(question):
    while True:
        try:
            return int(input(question).strip())
        except ValueError:
            print("Veuillez entrer un nombre entier.")


def menu_cesar():
    print("\n--- César ---")
    print("1. Chiffrer")
    print("2. Déchiffrer")
    print("3. Force brute (25 clés)")
    choix = input("Votre choix : ").strip()
    if choix not in ("1", "2", "3"):
        print("Choix invalide.")
        return

    message = lire_message()
    try:
        if choix == "1":
            k = lire_entier("Clé k : ")
            print("Résultat :", Cesar.chiffrer(message, k))
        elif choix == "2":
            k = lire_entier("Clé k : ")
            print("Résultat :", Cesar.dechiffrer(message, k))
        else:
            Cesar.force_brute(message)
    except ValueError:
        print("Erreur : le message doit contenir uniquement des lettres A-Z.")


def menu_substitution():
    print("\n--- Substitution ---")
    print("1. Chiffrer")
    print("2. Déchiffrer")
    choix = input("Votre choix : ").strip()
    if choix not in ("1", "2"):
        print("Choix invalide.")
        return

    message = lire_message()
    cle = input("Clé (26 lettres) : ").strip().upper()
    try:
        if choix == "1":
            print("Résultat :", Substitution.chiffrer(message, cle))
        else:
            print("Résultat :", Substitution.dechiffrer(message, cle))
    except ValueError as erreur:
        print("Erreur :", erreur)


def menu_transposition():
    print("\n--- Transposition par colonnes ---")
    print("1. Chiffrer")
    print("2. Déchiffrer")
    choix = input("Votre choix : ").strip()
    if choix not in ("1", "2"):
        print("Choix invalide.")
        return

    message = lire_message()
    motcle = input("Mot-clé : ").strip().upper()
    try:
        if choix == "1":
            print("Résultat :", Transposition.chiffrer(message, motcle))
        else:
            print("Résultat :", Transposition.dechiffrer(message, motcle))
    except ValueError as erreur:
        print("Erreur :", erreur)


def main():
    while True:
        print("\n=== CryptoBox ===")
        print("1. César")
        print("2. Substitution")
        print("3. Transposition")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            menu_cesar()
        elif choix == "2":
            menu_substitution()
        elif choix == "3":
            menu_transposition()
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()