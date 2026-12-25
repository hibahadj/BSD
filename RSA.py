"""CryptoBox - brique 3, partie A : RSA jouet.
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


def verifier_e(e, phi):
    """Vérifie que e est premier avec phi : aucun nombre de 2 à e ne divise
    à la fois e et phi."""
    for i in range(2, e + 1):
        if e % i == 0 and phi % i == 0:
            return False
    return True


def trouver_d(e, phi):
    """Cherche d tel que (e * d) mod phi = 1, en essayant d = 1, 2, 3..."""
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    raise ValueError("Pas d'inverse de e modulo phi : e n'est pas premier avec phi.")


def fabriquer_cles(p, q, e):
    """À partir de p, q et e, renvoie (n, phi, d).
    Clé publique = (n, e), clé privée = (n, d)."""
    n = p * q
    phi = (p - 1) * (q - 1)
    if n <= 25:
        raise ValueError("Il faut n > 25 pour pouvoir chiffrer toutes les lettres.")
    if not verifier_e(e, phi):
        raise ValueError(f"e = {e} n'est pas premier avec phi = {phi}.")
    d = trouver_d(e, phi)
    return n, phi, d


def puissance_mod(m, e, n):
    """Calcule m^e mod n : r = 1, puis e fois r = (r * m) mod n.
    On réduit modulo n à chaque étape, donc r reste toujours < n."""
    r = 1
    for _ in range(e):
        r = (r * m) % n
    return r


def chiffrer_nombre(m, e, n):
    """c = m^e mod n"""
    return puissance_mod(m, e, n)


def dechiffrer_nombre(c, d, n):
    """m = c^d mod n"""
    return puissance_mod(c, d, n)


def chiffrer_mot(mot, e, n):
    """Chiffre un mot lettre par lettre. Renvoie une liste de nombres."""
    if n <= 25:
        raise ValueError("Il faut n > 25.")
    resultat = []
    for lettre in mot:
        m = rang(lettre)                       # A = 0 ... Z = 25
        resultat.append(chiffrer_nombre(m, e, n))
    return resultat


def dechiffrer_mot(nombres, d, n):
    """Déchiffre une liste de nombres en mot (un nombre = une lettre)."""
    mot = ""
    for c in nombres:
        m = dechiffrer_nombre(c, d, n)
        if m > 25:
            raise ValueError(f"Résultat {m} hors de 0-25 : clé ou message incorrect.")
        mot += ALPHABET[m]
    return mot


def factoriser(n):
    """Casse RSA : essaie les diviseurs 2, 3, 4... jusqu'à en trouver un.
    Renvoie (p, q) avec p * q = n."""
    for p in range(2, n):
        if n % p == 0:
            return p, n // p
    raise ValueError("n est premier : impossible de le factoriser.")


def casser(n, e, nombres):
    """Casse une clé publique (n, e) : factorise n, calcule phi puis d,
    et déchiffre. Renvoie (p, q, phi, d, mot)."""
    p, q = factoriser(n)
    phi = (p - 1) * (q - 1)
    d = trouver_d(e, phi)
    return p, q, phi, d, dechiffrer_mot(nombres, d, n)


def _tests():
    """Les exemples du sujet."""
    n, phi, d = fabriquer_cles(5, 11, 3)
    assert (n, phi, d) == (55, 40, 27)
    assert chiffrer_nombre(9, 3, 55) == 14
    assert dechiffrer_nombre(14, 27, 55) == 9
    assert chiffrer_mot("BSD", 3, 55) == [1, 2, 27]
    n, phi, d = fabriquer_cles(61, 53, 17)
    assert (n, d) == (3233, 2753)
    assert chiffrer_nombre(65, 17, 3233) == 2790
    print("Tous les tests RSA passent.")


if __name__ == "__main__":
    _tests()
