# CryptoBox

Petit outil en Python pour chiffrer, déchiffrer et casser quelques chiffrements classiques.
Tout est codé à la main, sans bibliothèque de cryptographie.

> ⚠️ Projet d'apprentissage. Ces chiffrements sont tous cassables : ils ne servent
> pas à protéger de vraies données. En vrai, on n'invente pas son propre algorithme
> (« pas de crypto maison ») : on utilise des standards publics, testés par des experts.

## Ce que fait l'outil

| Fichier | Contenu |
|---|---|
| `cesar.py` | César : chiffrer, déchiffrer, force brute des 25 clés |
| `substitution.py` | Substitution avec une clé de 26 lettres |
| `transposition.py` | Transposition par colonnes avec un mot-clé |
| `vigenere.py` | Vigenère : chiffrer et déchiffrer avec un mot-clé |
| `casseur_vigenere.py` | Casseur de Vigenère (longueur de clé connue ou inconnue) |
| `main.py` | Menu qui regroupe le tout |

## Comment lancer

Il faut Python 3 (aucune installation supplémentaire). Mets tous les fichiers dans le même dossier, puis :

```
python3 main.py
```

Sous Windows, si `python3` ne marche pas, essaie `python main.py`.

Le menu propose :

```
1. César
2. Substitution
3. Transposition
4. Vigenère
5. Casseur de Vigenère (longueur connue)
6. Casseur de Vigenère (longueur inconnue, L = 2 à 10)
0. Quitter
```

Les fichiers peuvent aussi s'utiliser dans un autre script :

```python
import cesar
print(cesar.chiffrer("BONJOUR", 3))   # ERQMRXU
```

## Conventions

- Messages en **majuscules A-Z**, sans espaces ni accents (pour César, la substitution et la transposition).
- Pour Vigenère, les espaces, chiffres et ponctuation sont recopiés tels quels, et la clé n'avance que sur les lettres.
- Les clés doivent être en majuscules : le menu convertit ce que tu tapes.

## Exemples pour vérifier que tout marche

| Chiffrement | Entrée | Sortie |
|---|---|---|
| César, k = 3 | `BONJOUR` | `ERQMRXU` |
| Substitution, clé `QWERTYUIOPASDFGHJKLZXCVBNM` | `ATTAQUE` | `QZZQJXT` |
| Transposition, mot-clé `PORTE` | `RENDEZVOUSAMIDI` | `ESIEVMRZANOIDUD` |
| Vigenère, clé `LEMON` | `ATTACKATDAWN` | `LXFOPVEFRNHR` |

## Comment notre casseur de Vigenère retrouve la clé

Dans Vigenère, la clé se répète : avec une clé de L lettres, la 1re lettre du message est
décalée avec la 1re lettre de clé, la 2e avec la 2e, ..., la (L+1)e avec la 1re de nouveau, etc.

Notre casseur utilise ce défaut. Il part d'un texte chiffré en français (assez long) et de la
longueur L de la clé :

1. **On garde seulement les lettres** : on enlève espaces, retours à la ligne, ponctuation et accents.
2. **On découpe en L colonnes** : les lettres 1, 1+L, 1+2L... vont dans la colonne 1, les
   lettres 2, 2+L... dans la colonne 2, etc. Toutes les lettres d'une même colonne ont été
   décalées de la **même** valeur : chaque colonne est donc un simple César.
3. **On cherche la lettre la plus fréquente de chaque colonne.** En français, la lettre la
   plus courante est le E, donc cette lettre est très probablement un E chiffré.
4. **On calcule le décalage** : décalage = (cette lettre − E) mod 26, avec A = 0, B = 1... La
   lettre de rang « décalage » est la lettre de clé de cette colonne.
   Exemple : si la lettre la plus fréquente est `W` (22), 22 − 4 = 18, soit la lettre `S`.
5. **On assemble les L lettres** : c'est la clé. On la vérifie en déchiffrant avec
   `vigenere.py` : le texte doit être lisible.

### Si la longueur de la clé est inconnue (menu 6)

On essaie L = 2, 3, ..., 10. Pour chaque L, on casse la clé, on déchiffre, puis on donne un
score au texte : la part des paires de lettres très courantes en français (`ES`, `LE`, `EN`,
`DE`...). Un vrai texte français a un score élevé, du charabia un score bas.

On garde la **plus petite** longueur dont le score est bon. Pourquoi la plus petite ? Si la
vraie clé est `SOLEIL` (L = 6), essayer L = 12 donne `SOLEILSOLEIL` : le texte est lisible
aussi, mais ce n'est pas la bonne clé.

### Limites

La méthode est statistique. Avec un texte court ou une clé longue, une colonne peut avoir
trop peu de lettres et un autre caractère (par exemple A) peut apparaître plus souvent que E.
La lettre de clé est alors fausse, mais le texte reste en grande partie lisible : on repère la
lettre fausse à la main. Plus le texte est long, plus le résultat est fiable.
