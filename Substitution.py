"""CryptoBox - brique 1 : chiffre par substitution.

Convention : lettres majuscules A-Z uniquement, sans espaces ni accents.
La clé est un alphabet de 26 lettres (chaque lettre exactement une fois).
A est remplacé par la 1re lettre de la clé, B par la 2e, etc.
"""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def rang(lettre):
    """Position de la lettre dans l'alphabet (A=0 ... Z=25), avec un message clair sinon."""
    if lettre not in ALPHABET:
        raise ValueError(
            f"Caractère invalide : {lettre!r}. Seules les lettres majuscules A-Z "
            "sont acceptées (pas d'espace, de chiffre, d'accent ni de ponctuation)."
        )
    return ALPHABET.index(lettre)


def verifier_cle(cle):
    """Vérifie que la clé contient les 26 lettres, chacune une seule fois."""
    if len(cle) != 26 or sorted(cle) != list(ALPHABET):
        raise ValueError("La clé doit contenir les 26 lettres A-Z, une seule fois chacune.")


def chiffrer(message, cle):
    """Remplace chaque lettre du message par la lettre de la clé de même position."""
    verifier_cle(cle)
    resultat = ""
    for lettre in message:
        resultat += cle[rang(lettre)]
    return resultat


def dechiffrer(message, cle):
    """Opération inverse : la lettre de la clé en position i redevient ALPHABET[i]."""
    verifier_cle(cle)
    resultat = ""
    for lettre in message:
        rang(lettre)  # vérifie que c'est bien une lettre A-Z
        resultat += ALPHABET[cle.index(lettre)]
    return resultat


