"""CryptoBox - brique 3, partie B : empreintes SHA-256.

Ici on utilise la bibliothèque standard : hashlib.
"""

import hashlib
import string
from itertools import product


def empreinte_texte(texte):
    """Empreinte SHA-256 d'un texte (64 caractères hexadécimaux)."""
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def empreinte_fichier(chemin):
    """Empreinte SHA-256 d'un fichier, lu par blocs (marche aussi sur un gros fichier)."""
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        while True:
            bloc = f.read(65536)
            if not bloc:
                break
            h.update(bloc)
    return h.hexdigest()


def comparer_fichiers(chemin1, chemin2):
    """Renvoie (identiques, empreinte1, empreinte2)."""
    e1 = empreinte_fichier(chemin1)
    e2 = empreinte_fichier(chemin2)
    return e1 == e2, e1, e2


def retrouver_mot_de_passe(empreinte, longueur=4):
    """Bonus : force brute AAAA, AAAB... ZZZZ. Renvoie le mot de passe ou None."""
    cible = empreinte.strip().lower()
    for lettres in product(string.ascii_uppercase, repeat=longueur):
        essai = "".join(lettres)
        if empreinte_texte(essai) == cible:
            return essai
    return None


def _tests():
    """Les exemples du sujet."""
    assert empreinte_texte("abc") == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    assert empreinte_texte("") == "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
    assert empreinte_texte("BSD") == "49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93"
    print("Tous les tests SHA-256 passent.")


if __name__ == "__main__":
    _tests()
