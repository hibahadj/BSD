import unicodedata

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def enlever_accents(texte):
    """Remplace les lettres accentuees par la lettre simple, puis passe en majuscules."""
    decompose = unicodedata.normalize("NFD", texte)
    sans_accents = "".join(c for c in decompose if not unicodedata.combining(c))
    return sans_accents.upper()


def verifier_cle(cle):
    """La cle doit etre un mot non vide fait uniquement de lettres A-Z."""
    if not cle:
        raise ValueError("La cle est vide : entrez au moins une lettre.")
    for position, caractere in enumerate(cle, 1):
        if caractere not in ALPHABET:
            raise ValueError(
                f"Caractere invalide {caractere!r} (position {position}) dans la cle : "
                "seules les lettres A-Z sont acceptees."
            )


def _appliquer(message, cle, sens):
    """sens = +1 pour chiffrer, -1 pour dechiffrer."""
    cle = enlever_accents(cle)
    verifier_cle(cle)
    message = enlever_accents(message)
    resultat = ""
    i = 0  # position dans la cle : n'avance que sur les lettres
    for caractere in message:
        if caractere in ALPHABET:
            m = ALPHABET.index(caractere)
            k = ALPHABET.index(cle[i % len(cle)])
            resultat += ALPHABET[(m + sens * k) % 26]
            i += 1
        else:
            resultat += caractere  # espace, chiffre, ponctuation : recopie
    return resultat


def chiffrer(message, cle):
    return _appliquer(message, cle, +1)


def dechiffrer(message, cle):
    return _appliquer(message, cle, -1)
