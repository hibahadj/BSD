"""CryptoBox - brique 1 : transposition par colonnes.

Convention : lettres majuscules A-Z uniquement, sans espaces ni accents.
- On écrit le message en lignes sous le mot-clé (dernière ligne complétée par des X).
- On numérote les colonnes dans l'ordre alphabétique des lettres du mot-clé.
- On lit chaque colonne de haut en bas, dans cet ordre.
"""


def verifier_cle(motcle):
    if not motcle or not motcle.isalpha() or not motcle.isupper():
        raise ValueError("Le mot-clé doit contenir uniquement des lettres majuscules A-Z.")


def ordre_colonnes(motcle):
    """Renvoie les numéros de colonnes (0, 1, ...) dans l'ordre où on les lit.

    Exemple : PORTE -> lettres triées E, O, P, R, T -> colonnes [4, 1, 0, 2, 3].
    Si une lettre est répétée, la plus à gauche passe en premier (tri stable).
    """
    return sorted(range(len(motcle)), key=lambda i: motcle[i])


def chiffrer(message, motcle):
    """Écrit le message en lignes, puis lit les colonnes dans l'ordre du mot-clé."""
    verifier_cle(motcle)
    n = len(motcle)

    # Complète la dernière ligne avec des X
    while len(message) % n != 0:
        message += "X"

    # Découpe en lignes de n lettres
    lignes = [message[i:i + n] for i in range(0, len(message), n)]

    # Lit chaque colonne de haut en bas, dans l'ordre alphabétique du mot-clé
    resultat = ""
    for col in ordre_colonnes(motcle):
        for ligne in lignes:
            resultat += ligne[col]
    return resultat


def dechiffrer(message, motcle):
    """Opération inverse : on remplit la grille colonne par colonne, puis on lit par lignes."""
    verifier_cle(motcle)
    n = len(motcle)
    if len(message) % n != 0:
        raise ValueError("La longueur du message doit être un multiple de la longueur du mot-clé.")

    nb_lignes = len(message) // n

    # Grille vide : nb_lignes lignes, n colonnes
    grille = [[""] * n for _ in range(nb_lignes)]

    # Les nb_lignes premières lettres forment la 1re colonne lue, etc.
    position = 0
    for col in ordre_colonnes(motcle):
        for ligne in range(nb_lignes):
            grille[ligne][col] = message[position]
            position += 1

    # Lecture ligne par ligne
    return "".join("".join(ligne) for ligne in grille)


