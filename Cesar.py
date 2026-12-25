"""CryptoBox - brique 1 : chiffre de César.

Convention : lettres majuscules A-Z uniquement, sans espaces ni accents.
Formule : C = (M + k) mod 26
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


def chiffrer(message, k):
    """Chiffre `message` avec la clé César `k` (décalage de k lettres)."""
    resultat = ""
    for lettre in message:
        m = rang(lettre)                # position de la lettre (A=0, ..., Z=25)
        c = (m + k) % 26                # on décale, et on revient au début si besoin
        resultat += ALPHABET[c]
    return resultat


def dechiffrer(message, k):
    """Déchiffre `message` : on décale dans l'autre sens."""
    return chiffrer(message, -k)


def force_brute(message):
    """Teste les 25 clés possibles et affiche chaque résultat."""
    for k in range(1, 26):
        print(f"k = {k:2d} : {dechiffrer(message, k)}")



