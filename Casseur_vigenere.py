"""CryptoBox - brique 2 : casseur de Vigenère.

Entrée : un texte chiffré (français, assez long) et la longueur L de la clé.
Sortie : la clé, retrouvée toute seule par analyse de fréquences.

Idée : la clé se répète tous les L caractères. Les lettres 1, 1+L, 1+2L...
ont donc toutes été chiffrées avec le MÊME décalage : chaque colonne est
un simple César. Et en français, la lettre la plus fréquente est le E.
"""

import unicodedata

import Vigenere

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def garder_lettres(texte):
    """Étape 1 : ne garder que les lettres (majuscules, sans accents).

    Espaces, retours à la ligne, chiffres et ponctuation sont ignorés.
    """
    # "é" devient "e" + accent séparé, puis on jette tout ce qui n'est pas A-Z
    texte = unicodedata.normalize("NFD", texte.upper())
    return "".join(c for c in texte if c in ALPHABET)


def decouper_en_colonnes(lettres, longueur):
    """Étape 2 : colonne j = lettres j, j+L, j+2L, ... (j commence à 0)."""
    return [lettres[j::longueur] for j in range(longueur)]


def lettre_la_plus_frequente(colonne):
    """Étape 3 : la lettre qui apparaît le plus souvent dans la colonne."""
    meilleure, meilleur_nb = "A", -1
    for lettre in ALPHABET:  # en cas d'égalité, la première dans l'alphabet gagne
        nb = colonne.count(lettre)
        if nb > meilleur_nb:
            meilleure, meilleur_nb = lettre, nb
    return meilleure


def lettre_de_cle(colonne):
    """Étape 4 : décalage = (lettre la plus fréquente) - E, modulo 26."""
    plus_frequente = lettre_la_plus_frequente(colonne)
    decalage = (ALPHABET.index(plus_frequente) - ALPHABET.index("E")) % 26
    return ALPHABET[decalage]


def casser(texte_chiffre, longueur):
    """Étape 5 : assemble les L lettres de clé et renvoie la clé."""
    if longueur < 1:
        raise ValueError("La longueur de la clé doit être au moins 1.")
    lettres = garder_lettres(texte_chiffre)
    if len(lettres) < longueur:
        raise ValueError("Le texte est trop court pour cette longueur de clé.")
    colonnes = decouper_en_colonnes(lettres, longueur)
    return "".join(lettre_de_cle(colonne) for colonne in colonnes)


def casser_et_dechiffrer(texte_chiffre, longueur):
    """Renvoie (clé, texte déchiffré) pour vérifier que le résultat est lisible."""
    cle = casser(texte_chiffre, longueur)
    return cle, Vigenere.dechiffrer(texte_chiffre, cle)
