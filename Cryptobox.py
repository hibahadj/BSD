"""CryptoBox : menu principal.

Regroupe César, substitution, transposition, Vigenère, RSA jouet et SHA-256 dans un seul outil.
Lancement : python3 Cryptobox.py
"""

import Cesar
import Substitution
import Transposition
import Vigenère
import Casseur_vigenère
import RSA
import Hachage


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


def menu_vigenere():
    print("\n--- Vigenère ---")
    print("1. Chiffrer")
    print("2. Déchiffrer")
    choix = input("Votre choix : ").strip()
    if choix not in ("1", "2"):
        print("Choix invalide.")
        return

    message = input("Message : ").strip().upper()
    cle = input("Clé (lettres A-Z) : ").strip().upper()
    try:
        if choix == "1":
            print("Résultat :", Vigenère.chiffrer(message, cle))
        else:
            print("Résultat :", Vigenère.dechiffrer(message, cle))
    except ValueError as erreur:
        print("Erreur :", erreur)


def menu_casseur_vigenere():
    print("\n--- Casseur de Vigenère ---")
    print("Collez le texte chiffré sur UNE ligne (français, assez long).")
    texte = input("Texte chiffré : ")
    longueur = lire_entier("Longueur L de la clé : ")
    try:
        cle, clair = Casseur_vigenère.casser_et_dechiffrer(texte, longueur)
    except ValueError as erreur:
        print("Erreur :", erreur)
        return
    print("Clé trouvée :", cle)
    print("Texte déchiffré (début) :", clair[:200])
    

def lire_liste_nombres(question):
    """Lit des nombres séparés par des espaces, ex : 1 2 27."""
    while True:
        try:
            return [int(x) for x in input(question).split()]
        except ValueError:
            print("Veuillez entrer des nombres entiers séparés par des espaces.")


def menu_rsa():
    print("\n--- RSA jouet ---")
    print("1. Fabriquer les clés (p, q, e)")
    print("2. Chiffrer un mot (clé publique n, e)")
    print("3. Déchiffrer des nombres (clé privée n, d)")
    print("4. Casser une clé publique (n, e) en factorisant n")
    choix = input("Votre choix : ").strip()
    if choix not in ("1", "2", "3", "4"):
        print("Choix invalide.")
        return

    try:
        if choix == "1":
            p = lire_entier("p : ")
            q = lire_entier("q : ")
            e = lire_entier("e : ")
            n, phi, d = RSA.fabriquer_cles(p, q, e)
            print(f"n = {n}, phi = {phi}, d = {d}")
            print(f"Clé publique : (n = {n}, e = {e})")
            print(f"Clé privée   : (n = {n}, d = {d})")
        elif choix == "2":
            mot = lire_message()
            n = lire_entier("n : ")
            e = lire_entier("e : ")
            print("Résultat :", " ".join(str(c) for c in RSA.chiffrer_mot(mot, e, n)))
        elif choix == "3":
            nombres = lire_liste_nombres("Nombres chiffrés (séparés par des espaces) : ")
            n = lire_entier("n : ")
            d = lire_entier("d : ")
            print("Résultat :", RSA.dechiffrer_mot(nombres, d, n))
        else:
            n = lire_entier("n : ")
            e = lire_entier("e : ")
            nombres = lire_liste_nombres("Nombres chiffrés (séparés par des espaces) : ")
            p, q, phi, d, mot = RSA.casser(n, e, nombres)
            print(f"p = {p}, q = {q}")
            print(f"phi = {phi}, d = {d}")
            print("Message déchiffré :", mot)
    except ValueError as erreur:
        print("Erreur :", erreur)


def menu_hachage():
    print("\n--- Empreintes SHA-256 ---")
    print("1. Empreinte d'un texte")
    print("2. Empreinte d'un fichier")
    print("3. Comparer deux fichiers")
    print("4. Bonus : retrouver un mot de passe de 4 lettres")
    choix = input("Votre choix : ").strip()
    if choix not in ("1", "2", "3", "4"):
        print("Choix invalide.")
        return

    try:
        if choix == "1":
            texte = input("Texte : ")
            print("SHA-256 :", Hachage.empreinte_texte(texte))
        elif choix == "2":
            chemin = input("Chemin du fichier : ").strip()
            print("SHA-256 :", Hachage.empreinte_fichier(chemin))
        elif choix == "3":
            f1 = input("Premier fichier : ").strip()
            f2 = input("Deuxième fichier : ").strip()
            identiques, e1, e2 = Hachage.comparer_fichiers(f1, f2)
            print("Empreinte 1 :", e1)
            print("Empreinte 2 :", e2)
            print("Fichiers IDENTIQUES." if identiques else "Fichiers DIFFÉRENTS (modifiés).")
        else:
            empreinte = input("Empreinte SHA-256 à retrouver : ").strip()
            print("Recherche de AAAA à ZZZZ...")
            mot = Hachage.retrouver_mot_de_passe(empreinte)
            print("Mot de passe trouvé :", mot if mot else "aucun (pas 4 lettres majuscules ?)")
    except OSError as erreur:
        print("Erreur fichier :", erreur)


def main():
    while True:
        print("\n=== CryptoBox ===")
        print("1. César")
        print("2. Substitution")
        print("3. Transposition")
        print("4. Vigenère")
        print("5. Casseur de Vigenère")
        print("6. RSA jouet")
        print("7. Empreintes SHA-256")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            menu_cesar()
        elif choix == "2":
            menu_substitution()
        elif choix == "3":
            menu_transposition()
        elif choix == "4":
            menu_vigenere()
        elif choix == "5":
            menu_casseur_vigenere()
        elif choix == "6":
            menu_rsa()
        elif choix == "7":
            menu_hachage()
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
