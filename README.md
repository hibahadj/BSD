# 🔐 CryptoBox

Un petit outil en **Python 3** pour chiffrer, déchiffrer et **casser** des chiffrements, des plus anciens (César) aux plus modernes (RSA, SHA-256).

> Tout est codé **à la main**, sans bibliothèque de cryptographie. Seule exception, voulue par le sujet : `hashlib` pour SHA-256 (brique 3, partie B).

**Sommaire**

1. [Contenu du dépôt](#1-contenu-du-dépôt)
2. [Comment lancer l'outil](#2-comment-lancer-loutil)
3. [Briques 1 et 2 : chiffrements classiques](#3-briques-1-et-2--chiffrements-classiques)
4. [Brique 3, partie A : RSA jouet](#4-brique-3-partie-a--rsa-jouet)
5. [Brique 3, partie B : empreintes SHA-256](#5-brique-3-partie-b--empreintes-sha-256)
6. [Résolution du challenge (groupe 20)](#6-résolution-du-challenge-groupe-20)
7. [Tests](#7-tests)
8. [Limites et remarques](#8-limites-et-remarques)

---

## 1. Contenu du dépôt

| Fichier | Brique | Rôle |
|---|---|---|
| `Cryptobox.py` | — | **Menu principal** : c'est le fichier à lancer |
| `Cesar.py` | 1 | César : chiffrer, déchiffrer, force brute des 25 clés |
| `Substitution.py` | 1 | Substitution avec une clé de 26 lettres |
| `Transposition.py` | 1 | Transposition par colonnes avec un mot-clé |
| `Vigenère.py` | 1 | Vigenère : chiffrer et déchiffrer avec un mot-clé |
| `Casseur_vigenère.py` | 2 | Casseur de Vigenère par analyse de fréquences |
| `RSA.py` | 3 · A | **RSA jouet** codé à la main : clés, chiffrer, déchiffrer, casser |
| `Hachage.py` | 3 · B | **SHA-256** : texte, fichier, comparaison, force brute d'un mot de passe |

Organisation du code : chaque fichier est un **module indépendant** qui contient la logique du chiffrement. Seul `Cryptobox.py` gère l'interface (menus, saisie, affichage). On peut donc réutiliser un module dans un autre script :

```python
import RSA
print(RSA.chiffrer_mot("BSD", 3, 55))   # [1, 2, 27]
```

```
                 ┌──────────────┐
   utilisateur → │ Cryptobox.py │  (menus, saisie, affichage)
                 └──────┬───────┘
      ┌────────┬────────┼─────────┬──────────┬──────────┐
      ▼        ▼        ▼         ▼          ▼          ▼
  Cesar.py  Substi-  Transpo-  Vigenère.py  RSA.py   Hachage.py
            tution.py sition.py     │
                                    ▼
                          Casseur_vigenère.py
```

---

## 2. Comment lancer l'outil

**Prérequis :** Python 3 (testé avec 3.11). Aucune installation, aucun `pip install`.

1. Mettre tous les fichiers `.py` **dans le même dossier** (les modules s'importent entre eux).
2. Ouvrir un terminal dans ce dossier.
3. Lancer :

```
python3 Cryptobox.py
```

> Sous Windows, si `python3` ne marche pas : `python Cryptobox.py`.

Le menu principal s'affiche :

```
=== CryptoBox ===
1. César
2. Substitution
3. Transposition
4. Vigenère
5. Casseur de Vigenère
6. RSA jouet
7. Empreintes SHA-256
0. Quitter
Votre choix :
```

On tape le numéro voulu puis Entrée. Chaque sous-menu pose ensuite ses questions une par une. **`0`** quitte l'outil.

### Lancer les tests d'un module seul

Les deux modules de la brique 3 contiennent les exemples du sujet et les vérifient automatiquement :

```
python3 RSA.py        →  Tous les tests RSA passent.
python3 Hachage.py    →  Tous les tests SHA-256 passent.
```

### Conventions de saisie

- Messages en **majuscules A-Z**, sans espaces ni accents (le menu convertit automatiquement les minuscules en majuscules).
- Pour **RSA**, les nombres chiffrés se tapent **séparés par des espaces** : `1 2 27`.
- Une saisie invalide ne fait pas planter l'outil : un message d'erreur s'affiche et on revient au menu.

---

## 3. Briques 1 et 2 : chiffrements classiques

Rappel rapide (détails dans les docstrings de chaque fichier). On note A = 0, B = 1 … Z = 25.

| Chiffrement | Principe | Exemple |
|---|---|---|
| César | Décalage de `k` lettres : `C = (M + k) mod 26` | `BONJOUR`, k = 3 → `ERQMRXU` |
| Substitution | Chaque lettre est remplacée par la lettre de même rang dans une clé de 26 lettres | clé `QWERTYUIOPASDFGHJKLZXCVBNM`, `ATTAQUE` → `QZZQJXT` |
| Transposition | On écrit le message en lignes sous le mot-clé, puis on lit les colonnes dans l'ordre alphabétique des lettres du mot-clé | mot-clé `PORTE`, `RENDEZVOUSAMIDI` → `ESIEVMRZANOIDUD` |
| Vigenère | César dont le décalage change à chaque lettre selon un mot-clé | clé `LEMON`, `ATTACKATDAWN` → `LXFOPVEFRNHR` |

### Casseur de Vigenère (brique 2)

La clé de Vigenère se **répète** tous les `L` caractères. Donc les lettres 1, 1+L, 1+2L… ont toutes été décalées de la **même** valeur : chaque colonne est un simple César. Et en français, la lettre la plus fréquente est le **E**.

1. **Ne garder que les lettres** (on enlève espaces, ponctuation, accents).
2. **Découper en `L` colonnes** : lettres 1, 1+L, 1+2L… dans la colonne 1, etc.
3. **Trouver la lettre la plus fréquente** de chaque colonne : c'est très probablement un E chiffré.
4. **Calculer le décalage** : `(lettre − E) mod 26`. Exemple : si la lettre la plus fréquente est `W` (22), alors 22 − 4 = 18, soit la lettre de clé `S`.
5. **Assembler** les `L` lettres : c'est la clé. Il reste à déchiffrer pour vérifier que le texte est lisible.

*Limite :* la méthode est statistique. Avec un texte court ou une clé longue, une colonne a trop peu de lettres et le E n'est plus forcément le plus fréquent : une lettre de clé peut être fausse. Le texte reste alors presque lisible et on repère l'erreur à la main.

---

## 4. Brique 3, partie A : RSA jouet

📄 Fichier : **`RSA.py`** · Menu : **6**

### 4.1 Le principe en quelques lignes

RSA est un chiffrement **asymétrique** : il y a **deux clés**.

| Clé | Contenu | Qui la connaît | Usage |
|---|---|---|---|
| Publique | `(n, e)` | tout le monde | chiffrer |
| Privée | `(n, d)` | le propriétaire seulement | déchiffrer |

La sécurité repose sur une **fonction à sens unique** : multiplier deux nombres premiers `p × q` est facile, mais retrouver `p` et `q` à partir du produit `n` est très difficile quand `n` est grand.

### 4.2 Conventions du sujet

- A = 0, B = 1 … Z = 25.
- **Chaque lettre est chiffrée seule** : un mot de 8 lettres donne 8 nombres.
- Il faut **n > 25**, sinon deux lettres différentes auraient le même reste et le déchiffrement serait ambigu. La fonction `fabriquer_cles` refuse donc ce cas.
- Aucune bibliothèque RSA et **pas de `pow(m, e, n)`** : tout est écrit avec des boucles.

### 4.3 Les fonctions et leur fonctionnement

| Fonction | Entrée → Sortie | Rôle |
|---|---|---|
| `verifier_e(e, phi)` | `e, φ` → `True/False` | e est-il premier avec φ ? |
| `trouver_d(e, phi)` | `e, φ` → `d` | cherche l'inverse de e modulo φ |
| `fabriquer_cles(p, q, e)` | `p, q, e` → `(n, φ, d)` | enchaîne tout : n, φ, vérification de e, d |
| `puissance_mod(m, e, n)` | `m, e, n` → `mᵉ mod n` | **le cœur du programme** |
| `chiffrer_nombre` / `dechiffrer_nombre` | nombre → nombre | `c = mᵉ mod n` et `m = cᵈ mod n` |
| `chiffrer_mot(mot, e, n)` | texte → liste de nombres | chiffre lettre par lettre |
| `dechiffrer_mot(nombres, d, n)` | liste de nombres → texte | déchiffre lettre par lettre |
| `factoriser(n)` | `n` → `(p, q)` | essaie les diviseurs 2, 3, 4… |
| `casser(n, e, nombres)` | clé publique + message → tout | factorise, calcule φ et d, déchiffre |

#### a) Fabriquer les clés — `fabriquer_cles`

```python
n   = p * q
phi = (p - 1) * (q - 1)
```

Puis deux sous-étapes :

**Vérifier e** (`verifier_e`). Pour qu'un `d` existe, `e` doit être **premier avec φ**, c'est-à-dire qu'aucun nombre de 2 à e ne divise à la fois e et φ :

```python
for i in range(2, e + 1):
    if e % i == 0 and phi % i == 0:
        return False
return True
```

Exemple avec φ = 40 : `e = 3` est accepté (3 ne divise pas 40) ; `e = 4` est refusé (2 divise à la fois 4 et 40).

**Trouver d** (`trouver_d`). On cherche `d` tel que `(e × d) mod φ = 1`, en essayant `d = 1, 2, 3…` jusqu'à ce que ça tombe juste :

```python
for d in range(1, phi):
    if (e * d) % phi == 1:
        return d
```

Exemple (e = 3, φ = 40) : on essaie d = 1 → 3, d = 2 → 6 … d = 27 → 81 mod 40 = **1** ✔. Donc `d = 27`.

#### b) La puissance modulo — `puissance_mod`

C'est la fonction demandée par le sujet à la place de `pow(m, e, n)` :

```python
def puissance_mod(m, e, n):
    r = 1
    for _ in range(e):
        r = (r * m) % n
    return r
```

**Pourquoi réduire à chaque étape ?** Calculer `18²⁷` en entier donnerait un nombre de 34 chiffres, et avec de vraies clés on atteindrait des milliers de chiffres. Or on a la propriété :

> (a × b) mod n = ((a mod n) × (b mod n)) mod n

On peut donc réduire modulo `n` **après chaque multiplication** : `r` reste toujours inférieur à `n`, et le résultat final est exactement le même.

**Exemple pas à pas : 9³ mod 55**

| Étape | Calcul | r |
|---|---|---|
| départ | | 1 |
| 1 | 1 × 9 = 9 | 9 |
| 2 | 9 × 9 = 81 → 81 mod 55 | 26 |
| 3 | 26 × 9 = 234 → 234 mod 55 | **14** |

Donc `9³ mod 55 = 14` ✔ (valeur donnée dans le sujet).

#### c) Chiffrer et déchiffrer

```
chiffrer :    c = puissance_mod(m, e, n)       (clé publique)
déchiffrer :  m = puissance_mod(c, d, n)       (clé privée)
```

Pour un mot, `chiffrer_mot` convertit chaque lettre en nombre avec `ALPHABET.index(lettre)`, la chiffre, et range les résultats dans une liste. `dechiffrer_mot` fait l'inverse avec `ALPHABET[m]`, et lève une erreur si un résultat dépasse 25 (signe d'une mauvaise clé ou d'un message corrompu).

**Pourquoi ça marche ?** `d` est construit pour que `e × d = 1 + k × φ`. D'après le théorème d'Euler, `m^φ ≡ 1 (mod n)` (quand m est premier avec n), donc :

```
(mᵉ)ᵈ = m^(e×d) = m^(1 + k·φ) = m × (m^φ)ᵏ ≡ m × 1 = m   (mod n)
```

Déchiffrer annule donc exactement l'effet de chiffrer.

#### d) Casser RSA — `factoriser` puis `casser`

On ne connaît que la clé publique `(n, e)`. Si `n` est petit, on retrouve `p` et `q` en testant les diviseurs :

```python
for p in range(2, n):
    if n % p == 0:
        return p, n // p
```

Une fois `p` et `q` connus, on **refait exactement ce que fait le propriétaire** de la clé : `φ = (p−1)(q−1)`, puis `d` avec `trouver_d`, puis déchiffrement.

```
clé publique (n, e)  ──factoriser──►  p, q  ──►  φ  ──►  d  ──►  message en clair
```

### 4.4 Exemples de session (sortie réelle de l'outil)

**Fabriquer des clés** (menu 6 → 1) avec p = 61, q = 53, e = 17 :

```
n = 3233, phi = 3120, d = 2753
Clé publique : (n = 3233, e = 17)
Clé privée   : (n = 3233, d = 2753)
```

**Chiffrer un mot** (menu 6 → 2), `BSD` avec n = 55, e = 3 :

```
Résultat : 1 2 27
```

Vérification à la main : B = 1 → 1³ mod 55 = 1 ; S = 18 → 18³ = 5832, 5832 mod 55 = 2 ; D = 3 → 3³ = 27.

**Déchiffrer** (menu 6 → 3), `1 2 27` avec n = 55, d = 27 :

```
Résultat : BSD
```

**Casser une clé publique** (menu 6 → 4), n = 4031, e = 11 :

```
p = 29, q = 139
phi = 3864, d = 2459
Message déchiffré : KRJJYFCM
```

### 4.5 Jeu de tests du sujet

| Entrée | Résultat attendu | Obtenu |
|---|---|---|
| p = 5, q = 11, e = 3 | n = 55, φ = 40, d = 27 | ✅ |
| chiffrer 9 (n = 55, e = 3) | 14 | ✅ |
| déchiffrer 14 (n = 55, d = 27) | 9 | ✅ |
| chiffrer `BSD` (n = 55, e = 3) | `1 2 27` | ✅ |
| p = 61, q = 53, e = 17 | n = 3233, d = 2753 | ✅ |
| chiffrer 65 (n = 3233, e = 17) | 2790 | ✅ |

### 4.6 Pourquoi ce RSA est « jouet »

- Nos nombres ont 4 à 5 chiffres : la boucle de `factoriser` finit en un instant. Avec un `n` de **2048 bits (617 chiffres)**, elle ne finirait jamais : c'est ce qui fait la sécurité du vrai RSA.
- `puissance_mod` fait **e multiplications** : parfait pour e = 3 ou 17, inutilisable pour un exposant de plusieurs centaines de chiffres. Les vraies bibliothèques utilisent l'exponentiation rapide (élever au carré).
- Chiffrer **lettre par lettre** est très faible : la même lettre donne toujours le même nombre, donc une simple analyse de fréquences casse le message. Le vrai RSA chiffre des blocs avec un remplissage aléatoire (padding).
- En pratique, RSA est lent : il sert à transporter une clé AES tirée au hasard, et les données sont chiffrées en AES (**chiffrement hybride**, le principe de HTTPS).

---

## 5. Brique 3, partie B : empreintes SHA-256

📄 Fichier : **`Hachage.py`** · Menu : **7**

### 5.1 Le principe en quelques lignes

SHA-256 transforme n'importe quelle donnée en une **empreinte de 256 bits**, soit **64 caractères hexadécimaux**. Propriétés :

| Propriété | Signification |
|---|---|
| Déterministe | même entrée → même empreinte |
| Taille fixe | 64 caractères, que l'entrée fasse 1 octet ou 1 Go |
| Sens unique | impossible de retrouver l'entrée à partir de l'empreinte |
| Effet avalanche | un tout petit changement modifie complètement l'empreinte |

**Hacher n'est pas chiffrer** : il n'y a pas de clé et on ne peut pas revenir en arrière.

Effet avalanche (sortie réelle) : on change une seule lettre, 63 caractères de l'empreinte sur 64 sont différents.

```
BSD  →  49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93
BSE  →  a44616f05ef4f6545d49ed023eb3c9a3fc4638ddab9c070de94ff615805da786
```

### 5.2 Les fonctions et leur fonctionnement

| Fonction | Rôle |
|---|---|
| `empreinte_texte(texte)` | SHA-256 d'un texte |
| `empreinte_fichier(chemin)` | SHA-256 d'un fichier |
| `comparer_fichiers(f1, f2)` | renvoie `(identiques, empreinte1, empreinte2)` |
| `retrouver_mot_de_passe(empreinte)` | **bonus** : force brute sur 4 lettres majuscules |

**Texte.** `hashlib` travaille sur des **octets**, pas sur du texte : on encode d'abord en UTF-8.

```python
hashlib.sha256(texte.encode("utf-8")).hexdigest()
```

**Fichier.** On ouvre le fichier en mode **binaire** (`"rb"`) et on le lit **par blocs de 64 Ko** en alimentant le hachage au fur et à mesure avec `update()`. Ainsi, un fichier énorme n'est jamais chargé entièrement en mémoire, et le résultat est identique à celui d'un hachage en une fois.

```python
h = hashlib.sha256()
with open(chemin, "rb") as f:
    while True:
        bloc = f.read(65536)
        if not bloc:
            break
        h.update(bloc)
return h.hexdigest()
```

**Comparer deux fichiers.** On calcule les deux empreintes et on les compare : égales → fichiers **identiques** ; différentes → fichiers **modifiés**. L'empreinte suffit, et c'est exactement ce que font les sites de téléchargement pour vérifier l'intégrité d'un fichier.

**Bonus : retrouver un mot de passe.** On ne peut pas « inverser » SHA-256, mais on peut **tout essayer**. Il y a 26⁴ = **456 976** mots de 4 lettres majuscules. Le programme génère `AAAA, AAAB, AAAC … ZZZZ` (avec `itertools.product`), hache chaque essai et s'arrête dès que l'empreinte est égale à la cible :

```python
for lettres in product(string.ascii_uppercase, repeat=4):
    essai = "".join(lettres)
    if empreinte_texte(essai) == cible:
        return essai
```

### 5.3 Exemples de session (sortie réelle de l'outil)

**Empreinte d'un texte** (menu 7 → 1), texte `abc` :

```
SHA-256 : ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

**Comparer deux fichiers** (menu 7 → 3). Avec deux fichiers contenant `hello`, puis avec un fichier où un seul caractère a changé (`hellO`) :

```
Fichiers IDENTIQUES.
Fichiers DIFFÉRENTS (modifiés).
```

**Retrouver un mot de passe** (menu 7 → 4) :

```
Recherche de AAAA à ZZZZ...
Mot de passe trouvé : GFTF
```

La recherche prend au plus quelques secondes, même dans le pire cas (`ZZZZ`).

### 5.4 Jeu de tests du sujet

| Texte | SHA-256 | Obtenu |
|---|---|---|
| `abc` | `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad` | ✅ |
| (texte vide) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | ✅ |
| `BSD` | `49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93` | ✅ |

### 5.5 Ce que montre le bonus

Un mot de passe court est retrouvé en quelques secondes même s'il est « haché ». Pour bien protéger des mots de passe, un site doit :

- stocker **uniquement l'empreinte**, jamais le mot de passe ;
- ajouter un **sel aléatoire différent pour chaque utilisateur** (deux mots de passe identiques n'ont alors plus la même empreinte, et les tables précalculées deviennent inutiles) ;
- exiger des mots de passe **longs** : chaque lettre en plus multiplie le travail de l'attaquant par 26 (ou plus).

---

## 6. Résolution du challenge (groupe 20)

Les trois questions se résolvent **avec l'outil lui-même**.

| Question | Étapes dans l'outil | Résultat |
|---|---|---|
| **Flag RSA** : clé privée `n = 25591`, `d = 10109`, message `1024 7776 21425 3823 3125 13002 15454 13002` | menu **6** → **3** (déchiffrer), saisir les 8 nombres, `n`, `d` | `EGSYFXZX` |
| **Flag casse RSA** : clé publique `n = 4031`, `e = 11`, message `60 679 2748 2748 3612 622 2048 3584` | menu **6** → **4** (casser), saisir `n`, `e`, les 8 nombres | `p = 29`, `q = 139`, `φ = 3864`, `d = 2459` → `KRJJYFCM` |
| **Bonus** : empreinte `465fbc53…c2c0c6` | menu **7** → **4**, coller l'empreinte | `GFTF` |

Vérification du bonus : `empreinte_texte("GFTF")` redonne bien `465fbc5364c3b7cdd48e6531046e93397652205dc537e095dc9d7708bfe2c0c6`.

Vérification de la casse RSA : 29 × 139 = 4031 ✔, et `e × d mod φ = 11 × 2459 mod 3864 = 1` ✔.

---

## 7. Tests

| Commande | Vérifie |
|---|---|
| `python3 RSA.py` | les 6 exemples du sujet pour RSA (clés, chiffrement, déchiffrement, mot `BSD`) |
| `python3 Hachage.py` | les 3 empreintes du sujet (`abc`, texte vide, `BSD`) |

Chaque test utilise `assert` : si une valeur est fausse, le programme s'arrête en indiquant la ligne ; sinon il affiche « Tous les tests … passent. ».

---

## 8. Limites et remarques

- **Alphabet limité** : seules les lettres majuscules A-Z sont gérées par RSA et les chiffrements de la brique 1.
- **RSA jouet** : réservé à de petites clés (voir 4.6). À ne jamais utiliser pour protéger de vraies données.
- **Fichiers** : si le fichier est introuvable, le menu affiche un message d'erreur au lieu de planter.
- **Casseur de Vigenère** : méthode statistique, fiable seulement sur des textes assez longs (voir section 3).
