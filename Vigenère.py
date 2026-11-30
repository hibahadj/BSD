

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def verifier_cle(cle):
    if not cle or not cle.isalpha() or not cle.isupper() or not cle.isascii():
        raise ValueError("La clé doit contenir uniquement des lettres majuscules A-Z.")


def _appliquer(message, cle, sens):
    """sens = +1 pour chiffrer, -1 pour déchiffrer."""
    verifier_cle(cle)
    resultat = ""
    i = 0  # position dans la clé : n'avance que sur les lettres
    for caractere in message:
        if caractere in ALPHABET:
            m = ALPHABET.index(caractere)
            k = ALPHABET.index(cle[i % len(cle)])
            resultat += ALPHABET[(m + sens * k) % 26]
            i += 1
        else:
            resultat += caractere  # espace, chiffre, ponctuation : recopié
    return resultat


def chiffrer(message, cle):
    return _appliquer(message, cle, +1)


def dechiffrer(message, cle):
    return _appliquer(message, cle, -1)