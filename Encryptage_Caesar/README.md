# Chiffrement de César

Deux petits scripts Python : l'un **chiffre** un message avec le code de César, l'autre **casse** un message chiffré sans connaître la clé.

Projet perso, écrit pour pratiquer les bases de Python : chaînes de caractères, boucles, fonctions et saisie au clavier.

## Le code de César en deux mots

Chaque lettre est remplacée par la lettre située **un certain nombre de rangs plus loin** dans l'alphabet. Ce nombre est la **clé**. Avec la clé 3 :

```
a b c d e f g h i j k l m n o p q r s t u v w x y z
↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓
d e f g h i j k l m n o p q r s t u v w x y z a b c
```

`je suis un code secret` devient alors `mh vxlv xq frgh vhfuhw`. Après le `z`, on repart au début de l'alphabet.

## Prérequis

Python 3, sans aucune bibliothèque à installer : les scripts n'utilisent que le module standard `string`.

## Chiffrer un message

```bash
python3 encrypt_Caesar_ciphered_text.py
```

Le script demande le message et la clé sur une seule ligne, séparés par `|` :

```
tape un message | une clé :Je suis un code secret | 3
mh vxlv xq frgh vhfuhw
```

- le message est passé en minuscules ;
- les espaces, chiffres et signes de ponctuation sont gardés tels quels.

## Casser un message chiffré

```bash
python3 decrypt_Caesar_ciphered_text.py
```

Il suffit de coller le message chiffré, sans la clé :

```
taper le message crypté mh vxlv xq frgh vhfuhw
Clé 3 : je suis un code secret
```

### Comment il trouve la clé

Le code de César n'a que 25 clés possibles. Le script les **essaie toutes**, c'est une attaque par force brute :

1. il déchiffre le message avec chaque clé, de 1 à 25 ;
2. il donne une **note** à chaque résultat : le nombre de mots qui font partie d'une liste de 30 mots français très courants (`je`, `le`, `de`, `est`, `pour`…) ;
3. il affiche le résultat qui a la meilleure note, avec sa clé.

Un texte correctement déchiffré contient presque toujours quelques-uns de ces petits mots, alors qu'un mauvais déchiffrement n'en contient quasiment jamais.

## Limites connues

| Cas | Ce qui se passe |
| --- | --- |
| Lettre accentuée à chiffrer (`é`, `à`, `ç`…) | le script s'arrête sur une erreur (`ValueError`), car ces lettres ne sont pas dans l'alphabet `a`–`z` |
| Saisie sans `\|` | le script s'arrête sur une erreur (`ValueError`) |
| Clé supérieure à 25 | le décalage est faux (avec `30`, le message n'est pas chiffré du tout) : utiliser une clé de 1 à 25 |
| Message à casser écrit en majuscules | il n'est pas déchiffré : le passer en minuscules d'abord |
| Message à casser très court ou sans mot courant | la clé trouvée peut être fausse, car aucune clé n'obtient de point ; le script affiche alors la clé 1 |

## Fichiers

| Fichier | Rôle |
| --- | --- |
| [`encrypt_Caesar_ciphered_text.py`](encrypt_Caesar_ciphered_text.py) | chiffre un message avec une clé choisie |
| [`decrypt_Caesar_ciphered_text.py`](decrypt_Caesar_ciphered_text.py) | retrouve la clé et le message d'origine par force brute |
