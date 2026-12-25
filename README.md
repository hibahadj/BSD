# CryptoBox

Un petit outil en **Python 3** pour chiffrer, dechiffrer et **casser** des chiffrements, des plus anciens (Cesar) aux plus modernes (RSA, SHA-256).

> Tout est code **a la main**, sans bibliotheque de cryptographie. Seule exception, voulue par le sujet : `hashlib` pour SHA-256 (brique 3, partie B).

**Sommaire**

1. [Contenu du depot](#1-contenu-du-depot)
2. [Comment lancer l'outil](#2-comment-lancer-loutil)
3. [Briques 1 et 2 : chiffrements classiques](#3-briques-1-et-2--chiffrements-classiques)
4. [Brique 3, partie A : RSA jouet](#4-brique-3-partie-a--rsa-jouet)
5. [Brique 3, partie B : empreintes SHA-256](#5-brique-3-partie-b--empreintes-sha-256)
6. [Resolution du challenge (groupe 20)](#6-resolution-du-challenge-groupe-20)
7. [Enquete : l'interro a fuite](#7-enquete--linterro-a-fuite)
8. [Tests](#8-tests)
9. [Limites et remarques](#9-limites-et-remarques)

---

## 1. Contenu du depot

| Fichier | Brique | Role |
|---|---|---|
| `Cryptobox.py` | - | **Menu principal** : c'est le fichier a lancer |
| `Cesar.py` | 1 | Cesar : chiffrer, dechiffrer, force brute des 25 cles |
| `Substitution.py` | 1 | Substitution avec une cle de 26 lettres |
| `Transposition.py` | 1 | Transposition par colonnes avec un mot-cle |
| `Vigenere.py` | 1 | Vigenere : chiffrer et dechiffrer avec un mot-cle (code sans accents) |
| `Casseur_vigenere.py` | 2 | Casseur de Vigenere par analyse de frequences |
| `score.py` | Enquete | Score de comparaison trace / empreinte (OpenCV) |
| `enquete.py` | Enquete | Compare la trace a tous les suspects, ecrit `resultats.md`, dechiffre le message |
| `annoter.py` | Enquete (bonus) | Dessine sur l'empreinte du coupable l'endroit ou la trace a ete prise |
| `trace.png`, `suspect/`, `message_vole.txt` | Enquete | Donnees : trace, empreintes des suspects, message chiffre |
| `resultats.md`, `empreinte_annotee.png` | Enquete | Resultats generes par `enquete.py` et `annoter.py` |
| `captures/` | - | Captures d'ecran du menu |
| `RSA.py` | 3 · A | **RSA jouet** code a la main : cles, chiffrer, dechiffrer, casser |
| `Hachage.py` | 3 · B | **SHA-256** : texte, fichier, comparaison, force brute d'un mot de passe |

Organisation du code : chaque fichier est un **module independant** qui contient la logique du chiffrement. Seul `Cryptobox.py` gere l'interface (menus, saisie, affichage). On peut donc reutiliser un module dans un autre script :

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
  Cesar.py  Substi-  Transpo-  Vigenere.py  RSA.py   Hachage.py
            tution.py sition.py     │
                                    ▼
                          Casseur_vigenere.py
```

---

## 2. Comment lancer l'outil

**Prerequis :** Python 3 (teste avec 3.11). Pour le menu (`Cryptobox.py`) : aucune installation, aucun `pip install`. Seuls les scripts de l'enquete (`score.py`, `enquete.py`, `annoter.py`) ont besoin d'OpenCV : `pip install opencv-python-headless` (voir section 7).

1. Mettre tous les fichiers `.py` **dans le meme dossier** (les modules s'importent entre eux).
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

Captures d'ecran du menu (sorties reelles du programme) :

![Menu principal](captures/01_menu_principal.png)

| Cesar, avec une lettre invalide | Vigenere | RSA : fabriquer des cles |
|---|---|---|
| ![Cesar](captures/02_cesar.png) | ![Vigenere](captures/03_vigenere.png) | ![RSA](captures/04_rsa_cles.png) |

Autres sous-menus (memes captures, sorties reelles du programme) :

| Substitution | Transposition | Casseur de Vigenere |
|---|---|---|
| ![Substitution](captures/05_substitution.png) | ![Transposition](captures/06_transposition.png) | ![Casseur](captures/07_casseur_vigenere.png) |

| RSA : chiffrer `BSD` | SHA-256 : texte | SHA-256 : bonus force brute |
|---|---|---|
| ![RSA chiffrer](captures/08_rsa_chiffrer.png) | ![Hachage texte](captures/09_hachage_texte.png) | ![Hachage bonus](captures/10_hachage_bonus.png) |

Dans la capture du casseur, la cle trouvee est `SOLAIL` alors que la vraie cle etait `SOLEIL` : la methode est statistique et se trompe sur une colonne avec un texte court (voir la limite en section 3). Le texte reste presque lisible.

On tape le numero voulu puis Entree. Chaque sous-menu pose ensuite ses questions une par une. **`0`** quitte l'outil.

### Lancer les tests d'un module seul

Les deux modules de la brique 3 contiennent les exemples du sujet et les verifient automatiquement :

```
python3 RSA.py        →  Tous les tests RSA passent.
python3 Hachage.py    →  Tous les tests SHA-256 passent.
```

### Conventions de saisie

- Messages en **majuscules A-Z**, sans espaces ni accents (le menu convertit automatiquement les minuscules en majuscules).
- Pour **RSA**, les nombres chiffres se tapent **separes par des espaces** : `1 2 27`.
- Une saisie invalide ne fait pas planter l'outil : un message d'erreur clair s'affiche et on revient au menu. Pour une lettre interdite, il dit laquelle est en cause, par exemple :

```
Erreur : Caractère invalide : ' '. Seules les lettres majuscules A-Z sont acceptées (pas d'espace, de chiffre, d'accent ni de ponctuation).
```

- Dans le module Vigenere, les accents sont retires automatiquement (`e` → `E`) et les minuscules sont passees en majuscules ; espaces et ponctuation sont recopies tels quels.

---

## 3. Briques 1 et 2 : chiffrements classiques

Rappel rapide (details dans les docstrings de chaque fichier). On note A = 0, B = 1 … Z = 25.

| Chiffrement | Principe | Exemple |
|---|---|---|
| Cesar | Decalage de `k` lettres : `C = (M + k) mod 26` | `BONJOUR`, k = 3 → `ERQMRXU` |
| Substitution | Chaque lettre est remplacee par la lettre de meme rang dans une cle de 26 lettres | cle `QWERTYUIOPASDFGHJKLZXCVBNM`, `ATTAQUE` → `QZZQJXT` |
| Transposition | On ecrit le message en lignes sous le mot-cle, puis on lit les colonnes dans l'ordre alphabetique des lettres du mot-cle | mot-cle `PORTE`, `RENDEZVOUSAMIDI` → `ESIEVMRZANOIDUD` |
| Vigenere | Cesar dont le decalage change a chaque lettre selon un mot-cle | cle `LEMON`, `ATTACKATDAWN` → `LXFOPVEFRNHR` |

### Casseur de Vigenere (brique 2)

La cle de Vigenere se **repete** tous les `L` caracteres. Donc les lettres 1, 1+L, 1+2L… ont toutes ete decalees de la **meme** valeur : chaque colonne est un simple Cesar. Et en francais, la lettre la plus frequente est le **E**.

1. **Ne garder que les lettres** (on enleve espaces, ponctuation, accents).
2. **Decouper en `L` colonnes** : lettres 1, 1+L, 1+2L… dans la colonne 1, etc.
3. **Trouver la lettre la plus frequente** de chaque colonne : c'est tres probablement un E chiffre.
4. **Calculer le decalage** : `(lettre − E) mod 26`. Exemple : si la lettre la plus frequente est `W` (22), alors 22 − 4 = 18, soit la lettre de cle `S`.
5. **Assembler** les `L` lettres : c'est la cle. Il reste a dechiffrer pour verifier que le texte est lisible.

*Limite :* la methode est statistique. Avec un texte court ou une cle longue, une colonne a trop peu de lettres et le E n'est plus forcement le plus frequent : une lettre de cle peut etre fausse. Le texte reste alors presque lisible et on repere l'erreur a la main.

---

## 4. Brique 3, partie A : RSA jouet

📄 Fichier : **`RSA.py`** · Menu : **6**

### 4.1 Le principe en quelques lignes

RSA est un chiffrement **asymetrique** : il y a **deux cles**.

| Cle | Contenu | Qui la connait | Usage |
|---|---|---|---|
| Publique | `(n, e)` | tout le monde | chiffrer |
| Privee | `(n, d)` | le proprietaire seulement | dechiffrer |

La securite repose sur une **fonction a sens unique** : multiplier deux nombres premiers `p × q` est facile, mais retrouver `p` et `q` a partir du produit `n` est tres difficile quand `n` est grand.

### 4.2 Conventions du sujet

- A = 0, B = 1 … Z = 25.
- **Chaque lettre est chiffree seule** : un mot de 8 lettres donne 8 nombres.
- Il faut **n > 25**, sinon deux lettres differentes auraient le meme reste et le dechiffrement serait ambigu. La fonction `fabriquer_cles` refuse donc ce cas.
- Aucune bibliotheque RSA et **pas de `pow(m, e, n)`** : tout est ecrit avec des boucles.

### 4.3 Les fonctions et leur fonctionnement

| Fonction | Entree → Sortie | Role |
|---|---|---|
| `verifier_e(e, phi)` | `e, φ` → `True/False` | e est-il premier avec φ ? |
| `trouver_d(e, phi)` | `e, φ` → `d` | cherche l'inverse de e modulo φ |
| `fabriquer_cles(p, q, e)` | `p, q, e` → `(n, φ, d)` | enchaine tout : n, φ, verification de e, d |
| `puissance_mod(m, e, n)` | `m, e, n` → `mᵉ mod n` | **le cœur du programme** |
| `chiffrer_nombre` / `dechiffrer_nombre` | nombre → nombre | `c = mᵉ mod n` et `m = cᵈ mod n` |
| `chiffrer_mot(mot, e, n)` | texte → liste de nombres | chiffre lettre par lettre |
| `dechiffrer_mot(nombres, d, n)` | liste de nombres → texte | dechiffre lettre par lettre |
| `factoriser(n)` | `n` → `(p, q)` | essaie les diviseurs 2, 3, 4… |
| `casser(n, e, nombres)` | cle publique + message → tout | factorise, calcule φ et d, dechiffre |

#### a) Fabriquer les cles - `fabriquer_cles`

```python
n   = p * q
phi = (p - 1) * (q - 1)
```

Puis deux sous-etapes :

**Verifier e** (`verifier_e`). Pour qu'un `d` existe, `e` doit etre **premier avec φ**, c'est-a-dire qu'aucun nombre de 2 a e ne divise a la fois e et φ :

```python
for i in range(2, e + 1):
    if e % i == 0 and phi % i == 0:
        return False
return True
```

Exemple avec φ = 40 : `e = 3` est accepte (3 ne divise pas 40) ; `e = 4` est refuse (2 divise a la fois 4 et 40).

**Trouver d** (`trouver_d`). On cherche `d` tel que `(e × d) mod φ = 1`, en essayant `d = 1, 2, 3…` jusqu'a ce que ca tombe juste :

```python
for d in range(1, phi):
    if (e * d) % phi == 1:
        return d
```

Exemple (e = 3, φ = 40) : on essaie d = 1 → 3, d = 2 → 6 … d = 27 → 81 mod 40 = **1** ✔. Donc `d = 27`.

#### b) La puissance modulo - `puissance_mod`

C'est la fonction demandee par le sujet a la place de `pow(m, e, n)` :

```python
def puissance_mod(m, e, n):
    r = 1
    for _ in range(e):
        r = (r * m) % n
    return r
```

**Pourquoi reduire a chaque etape ?** Calculer `18²⁷` en entier donnerait un nombre de 34 chiffres, et avec de vraies cles on atteindrait des milliers de chiffres. Or on a la propriete :

> (a × b) mod n = ((a mod n) × (b mod n)) mod n

On peut donc reduire modulo `n` **apres chaque multiplication** : `r` reste toujours inferieur a `n`, et le resultat final est exactement le meme.

**Exemple pas a pas : 9³ mod 55**

| Etape | Calcul | r |
|---|---|---|
| depart | | 1 |
| 1 | 1 × 9 = 9 | 9 |
| 2 | 9 × 9 = 81 → 81 mod 55 | 26 |
| 3 | 26 × 9 = 234 → 234 mod 55 | **14** |

Donc `9³ mod 55 = 14` ✔ (valeur donnee dans le sujet).

#### c) Chiffrer et dechiffrer

```
chiffrer :    c = puissance_mod(m, e, n)       (clé publique)
déchiffrer :  m = puissance_mod(c, d, n)       (clé privée)
```

Pour un mot, `chiffrer_mot` convertit chaque lettre en nombre avec `ALPHABET.index(lettre)`, la chiffre, et range les resultats dans une liste. `dechiffrer_mot` fait l'inverse avec `ALPHABET[m]`, et leve une erreur si un resultat depasse 25 (signe d'une mauvaise cle ou d'un message corrompu).

**Pourquoi ca marche ?** `d` est construit pour que `e × d = 1 + k × φ`. D'apres le theoreme d'Euler, `m^φ ≡ 1 (mod n)` (quand m est premier avec n), donc :

```
(mᵉ)ᵈ = m^(e×d) = m^(1 + k·φ) = m × (m^φ)ᵏ ≡ m × 1 = m   (mod n)
```

Dechiffrer annule donc exactement l'effet de chiffrer.

#### d) Casser RSA - `factoriser` puis `casser`

On ne connait que la cle publique `(n, e)`. Si `n` est petit, on retrouve `p` et `q` en testant les diviseurs :

```python
for p in range(2, n):
    if n % p == 0:
        return p, n // p
```

Une fois `p` et `q` connus, on **refait exactement ce que fait le proprietaire** de la cle : `φ = (p−1)(q−1)`, puis `d` avec `trouver_d`, puis dechiffrement.

```
clé publique (n, e)  ──factoriser──►  p, q  ──►  φ  ──►  d  ──►  message en clair
```

### 4.4 Exemples de session (sortie reelle de l'outil)

**Fabriquer des cles** (menu 6 → 1) avec p = 61, q = 53, e = 17 :

```
n = 3233, phi = 3120, d = 2753
Clé publique : (n = 3233, e = 17)
Clé privée   : (n = 3233, d = 2753)
```

**Chiffrer un mot** (menu 6 → 2), `BSD` avec n = 55, e = 3 :

```
Résultat : 1 2 27
```

Verification a la main : B = 1 → 1³ mod 55 = 1 ; S = 18 → 18³ = 5832, 5832 mod 55 = 2 ; D = 3 → 3³ = 27.

**Dechiffrer** (menu 6 → 3), `1 2 27` avec n = 55, d = 27 :

```
Résultat : BSD
```

**Casser une cle publique** (menu 6 → 4), n = 4031, e = 11, message `2048 1924 2064` :

```
p = 29, q = 139
phi = 3864, d = 2459
Message déchiffré : CLE
```

### 4.5 Jeu de tests du sujet

| Entree | Resultat attendu | Obtenu |
|---|---|---|
| p = 5, q = 11, e = 3 | n = 55, φ = 40, d = 27 | ✅ |
| chiffrer 9 (n = 55, e = 3) | 14 | ✅ |
| dechiffrer 14 (n = 55, d = 27) | 9 | ✅ |
| chiffrer `BSD` (n = 55, e = 3) | `1 2 27` | ✅ |
| p = 61, q = 53, e = 17 | n = 3233, d = 2753 | ✅ |
| chiffrer 65 (n = 3233, e = 17) | 2790 | ✅ |

### 4.6 Pourquoi ce RSA est « jouet »

- Nos nombres ont 4 a 5 chiffres : la boucle de `factoriser` finit en un instant. Avec un `n` de **2048 bits (617 chiffres)**, elle ne finirait jamais : c'est ce qui fait la securite du vrai RSA.
- `puissance_mod` fait **e multiplications** : parfait pour e = 3 ou 17, inutilisable pour un exposant de plusieurs centaines de chiffres. Les vraies bibliotheques utilisent l'exponentiation rapide (elever au carre).
- Chiffrer **lettre par lettre** est tres faible : la meme lettre donne toujours le meme nombre, donc une simple analyse de frequences casse le message. Le vrai RSA chiffre des blocs avec un remplissage aleatoire (padding).
- En pratique, RSA est lent : il sert a transporter une cle AES tiree au hasard, et les donnees sont chiffrees en AES (**chiffrement hybride**, le principe de HTTPS).

---

## 5. Brique 3, partie B : empreintes SHA-256

📄 Fichier : **`Hachage.py`** · Menu : **7**

### 5.1 Le principe en quelques lignes

SHA-256 transforme n'importe quelle donnee en une **empreinte de 256 bits**, soit **64 caracteres hexadecimaux**. Proprietes :

| Propriete | Signification |
|---|---|
| Deterministe | meme entree → meme empreinte |
| Taille fixe | 64 caracteres, que l'entree fasse 1 octet ou 1 Go |
| Sens unique | impossible de retrouver l'entree a partir de l'empreinte |
| Effet avalanche | un tout petit changement modifie completement l'empreinte |

**Hacher n'est pas chiffrer** : il n'y a pas de cle et on ne peut pas revenir en arriere.

Effet avalanche (sortie reelle) : on change une seule lettre, 63 caracteres de l'empreinte sur 64 sont differents.

```
BSD  →  49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93
BSE  →  a44616f05ef4f6545d49ed023eb3c9a3fc4638ddab9c070de94ff615805da786
```

### 5.2 Les fonctions et leur fonctionnement

| Fonction | Role |
|---|---|
| `empreinte_texte(texte)` | SHA-256 d'un texte |
| `empreinte_fichier(chemin)` | SHA-256 d'un fichier |
| `comparer_fichiers(f1, f2)` | renvoie `(identiques, empreinte1, empreinte2)` |
| `retrouver_mot_de_passe(empreinte)` | **bonus** : force brute sur 4 lettres majuscules |

**Texte.** `hashlib` travaille sur des **octets**, pas sur du texte : on encode d'abord en UTF-8.

```python
hashlib.sha256(texte.encode("utf-8")).hexdigest()
```

**Fichier.** On ouvre le fichier en mode **binaire** (`"rb"`) et on le lit **par blocs de 64 Ko** en alimentant le hachage au fur et a mesure avec `update()`. Ainsi, un fichier enorme n'est jamais charge entierement en memoire, et le resultat est identique a celui d'un hachage en une fois.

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

**Comparer deux fichiers.** On calcule les deux empreintes et on les compare : egales → fichiers **identiques** ; differentes → fichiers **modifies**. L'empreinte suffit, et c'est exactement ce que font les sites de telechargement pour verifier l'integrite d'un fichier.

**Bonus : retrouver un mot de passe.** On ne peut pas « inverser » SHA-256, mais on peut **tout essayer**. Il y a 26⁴ = **456 976** mots de 4 lettres majuscules. Le programme genere `AAAA, AAAB, AAAC … ZZZZ` (avec `itertools.product`), hache chaque essai et s'arrete des que l'empreinte est egale a la cible :

```python
for lettres in product(string.ascii_uppercase, repeat=4):
    essai = "".join(lettres)
    if empreinte_texte(essai) == cible:
        return essai
```

### 5.3 Exemples de session (sortie reelle de l'outil)

**Empreinte d'un texte** (menu 7 → 1), texte `abc` :

```
SHA-256 : ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

**Comparer deux fichiers** (menu 7 → 3). Avec deux fichiers contenant `hello`, puis avec un fichier ou un seul caractere a change (`hellO`) :

```
Fichiers IDENTIQUES.
Fichiers DIFFÉRENTS (modifiés).
```

**Retrouver un mot de passe** (menu 7 → 4) :

```
Recherche de AAAA à ZZZZ...
Mot de passe trouvé : CLEF
```

(exemple avec l'empreinte de `CLEF`, pas celle du challenge)

La recherche prend au plus quelques secondes, meme dans le pire cas (`ZZZZ`).

### 5.4 Jeu de tests du sujet

| Texte | SHA-256 | Obtenu |
|---|---|---|
| `abc` | `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad` | ✅ |
| (texte vide) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | ✅ |
| `BSD` | `49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93` | ✅ |

### 5.5 Ce que montre le bonus

Un mot de passe court est retrouve en quelques secondes meme s'il est « hache ». Pour bien proteger des mots de passe, un site doit :

- stocker **uniquement l'empreinte**, jamais le mot de passe ;
- ajouter un **sel aleatoire different pour chaque utilisateur** (deux mots de passe identiques n'ont alors plus la meme empreinte, et les tables precalculees deviennent inutiles) ;
- exiger des mots de passe **longs** : chaque lettre en plus multiplie le travail de l'attaquant par 26 (ou plus).

---

## 6. Resolution du challenge (groupe 20)

Les trois questions se resolvent **avec l'outil lui-meme**.

| Question | Etapes dans l'outil | Resultat |
|---|---|---|
| **Flag RSA** : cle privee `n = 25591`, `d = 10109`, message `1024 7776 21425 3823 3125 13002 15454 13002` | menu **6** → **3** (dechiffrer), saisir les 8 nombres, `n`, `d` | *(flag masque, saisi sur la plateforme)* |
| **Flag casse RSA** : cle publique `n = 4031`, `e = 11`, message `60 679 2748 2748 3612 622 2048 3584` | menu **6** → **4** (casser), saisir `n`, `e`, les 8 nombres | `p = 29`, `q = 139`, `φ = 3864`, `d = 2459` → *(flag masque)* |
| **Bonus** : empreinte `465fbc53…c2c0c6` | menu **7** → **4**, coller l'empreinte | *(mot de passe masque, 4 lettres majuscules)* |

Verification du bonus : le mot trouve par la force brute, repasse dans `empreinte_texte(...)`, redonne bien l'empreinte `465fbc5364c3b7cdd48e6531046e93397652205dc537e095dc9d7708bfe2c0c6`.

> Les flags ne sont volontairement **pas ecrits en clair** dans ce depot : pour les retrouver, il suffit de refaire les manipulations indiquees.

Verification de la casse RSA : 29 × 139 = 4031 ✔, et `e × d mod φ = 11 × 2459 mod 3864 = 1` ✔.

---

## 7. Enquete : l'interro a fuite

Mission : une trace de doigt est relevee sur une cle USB (`trace.png`). On la compare a toutes les empreintes des suspects (dossier `suspect/`, 49 empreintes rassemblees avec les autres teams). Si un score depasse **0,60**, la cle ecrite sous cette empreinte est la cle de Vigenere du message vole (`message_vole.txt`).

### 7.1 Methode

- `score.py` : programme de score donne dans l'enonce (OpenCV). La trace est reduite de moitie, tournee de -60° a +60° par pas de 3°, on en garde le **centre** (le fond gris de la cle fausserait le score), puis `cv2.matchTemplate` (correlation normalisee) la cherche dans l'empreinte. Le score est le meilleur resultat sur tous les angles.
- `enquete.py` : calcule le score de chaque suspect, trie, ecrit `resultats.md`, et, si le meilleur score depasse le seuil, dechiffre le message avec la cle du coupable grace a `Vigenere.dechiffrer`.
- **Seuil utilise : 0,60** (celui de l'enonce).

```
pip install opencv-python-headless
python3 enquete.py            # utilise le dossier suspect/
python3 annoter.py            # bonus : annote l'empreinte du coupable
```

Capture de `enquete.py` (extrait, code masque) :

![Enquete](captures/11_enquete.png)

### 7.2 Tableau de tous les scores

<details>
<summary>Les 49 suspects, du plus au moins ressemblant (cliquer pour derouler)</summary>

| Rang | Cle (suspect) | Score |
|---|---|---|
| 1 | CUMIN | 0.854 |
| 2 | TILLEUL | 0.425 |
| 3 | VANILLE | 0.366 |
| 4 | COTON | 0.357 |
| 5 | PEUPLIER | 0.332 |
| 6 | MIMOSA | 0.330 |
| 7 | ORANGER | 0.323 |
| 8 | GLYCINE | 0.306 |
| 9 | POIVRIER | 0.291 |
| 10 | MYRTILLE | 0.290 |
| 11 | CYPRES | 0.284 |
| 12 | OLIVIER | 0.283 |
| 13 | NOYER | 0.283 |
| 14 | CANNELLE | 0.281 |
| 15 | PIMENT | 0.271 |
| 16 | ERABLE | 0.270 |
| 17 | HETRE | 0.260 |
| 18 | SEQUOIA | 0.259 |
| 19 | AMANDE | 0.251 |
| 20 | CHENE | 0.243 |
| 21 | NOISETTE | 0.242 |
| 22 | TULIPE | 0.232 |
| 23 | CORIANDRE | 0.232 |
| 24 | JASMIN | 0.230 |
| 25 | SAFRAN | 0.224 |
| 26 | FRAMBOISE | 0.217 |
| 27 | LILAS | 0.217 |
| 28 | FIGUIER | 0.216 |
| 29 | CITRON | 0.213 |
| 30 | FUSAIN | 0.211 |
| 31 | ROMARIN | 0.208 |
| 32 | EBENE | 0.206 |
| 33 | BOULEAU | 0.206 |
| 34 | MUSCADE | 0.205 |
| 35 | PLATANE | 0.205 |
| 36 | BASILIC | 0.204 |
| 37 | ANIS | 0.204 |
| 38 | PIVOINE | 0.201 |
| 39 | BAMBOU | 0.197 |
| 40 | LAVANDE | 0.195 |
| 41 | MELEZE | 0.195 |
| 42 | CERISIER | 0.194 |
| 43 | ACACIA | 0.193 |
| 44 | SAPIN | 0.188 |
| 45 | GINGEMBRE | 0.186 |
| 46 | PECHER | 0.179 |
| 47 | TAMARIN | 0.179 |
| 48 | MENTHE | 0.171 |
| 49 | ORCHIDEE | 0.171 |

</details>

Extrait :

| Rang | Cle | Score | Verdict |
|---|---|---|---|
| 1 | **CUMIN** (team 51) | **0,854** | au-dessus du seuil 0,60 : **coupable** |
| 2 | TILLEUL (team 48) | 0,425 | sous le seuil : ecarte |
| 3 | VANILLE | 0,366 | sous le seuil |
| … | … | … | … |
| 49 | ORCHIDEE | 0,171 | sous le seuil |

Un seul suspect depasse 0,60, et l'ecart avec le suivant est tres grand (0,854 contre 0,425).

### 7.3 Resultat

- Coupable : cle **CUMIN** (empreinte de la team 51), score 0,854.
- Message dechiffre avec la cle CUMIN :

```
LES EMPREINTES NE MENTENT PAS, MAIS MOI SI :
IL N'Y A JAMAIS EU DE FUITE. LE CODE EST
[code masqué]
```

Le code (dernier mot de la phrase) a ete saisi sur la plateforme ; il n'est pas ecrit ici. Le message dit lui-meme que l'enquete etait un jeu : il n'y a jamais eu de vraie fuite.

### 7.4 Le piege : le faux jumeau

Le piege de ce sujet est le **faux jumeau** : une empreinte qui ressemble beaucoup a la trace a l'œil nu, mais dont le score est nettement plus bas. Ici, le meilleur candidat « a l'œil » est **TILLEUL** (team 48, dans notre carnet) : comme la trace, c'est une empreinte en **tourbillon** (boucles concentriques autour d'un centre), donc on pourrait la prendre pour la bonne. Son score n'est que de **0,425**, tres loin de 0,854 et sous le seuil de 0,60 : les lignes ne se superposent pas, ce n'est pas le meme doigt.

On ne choisit donc pas « la plus ressemblante a l'œil » mais celle qui **depasse le seuil**. Le seuil de 0,60 sert aussi a reperer l'autre piege, le **faux doigt** : si le meilleur score avait ete sous 0,60, personne n'aurait eu ce doigt et la reponse aurait ete `INCONNU`. Ce n'est pas le cas ici.

> Remarque honnete : l'enonce ne dit pas quelle empreinte est le faux jumeau ; nous avons retenu TILLEUL parce que c'est la deuxieme meilleure et qu'elle a la meme forme de tourbillon que la trace.

### 7.5 Bonus : empreinte du coupable annotee

`annoter.py` refait le calcul du score en gardant la position et l'angle du meilleur resultat, puis dessine un cadre rouge sur l'empreinte de CUMIN.

![Empreinte CUMIN annotee](empreinte_annotee.png)

La trace a ete prise **a droite du centre du tourbillon** (autour de x = 212-362, y = 178-328 sur l'image de 440×632), avec une rotation d'environ **39°** par rapport a l'empreinte complete. Le cadre correspond au centre de la trace (la moitie centrale de l'image), celle qui est comparee.

---

## 8. Tests

| Commande | Verifie |
|---|---|
| `python3 RSA.py` | les 6 exemples du sujet pour RSA (cles, chiffrement, dechiffrement, mot `BSD`) |
| `python3 Hachage.py` | les 3 empreintes du sujet (`abc`, texte vide, `BSD`) |

Chaque test utilise `assert` : si une valeur est fausse, le programme s'arrete en indiquant la ligne ; sinon il affiche « Tous les tests … passent. ».

---

## 9. Limites et remarques

- **Alphabet limite** : seules les lettres majuscules A-Z sont gerees par RSA et les chiffrements de la brique 1.
- **RSA jouet** : reserve a de petites cles (voir 4.6). A ne jamais utiliser pour proteger de vraies donnees.
- **Fichiers** : si le fichier est introuvable, le menu affiche un message d'erreur au lieu de planter.
- **Casseur de Vigenere** : methode statistique, fiable seulement sur des textes assez longs (voir section 3).
