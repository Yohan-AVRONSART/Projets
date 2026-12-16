# Game Design Document | UVHRAVLUDMDFJCLREVMRMDMAMP1

| -------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Projet**           | UVHRAVLUDMDFJCLREVMRMDMAMP1 (code du dépôt : Cropa)                                                                                                                                                |
| **Version**          | v1.0                                                                                                                                                                                               |
| **Date**             | 19/11/2026                                                                                                                                                                                         |
| **Auteurs**          | Axel, Yohan, Antonin                                                                                                                                                                               |
| **Source de vérité** | Pour le design, les règles et ce GDD font foi ; pour les chiffres, `regles_du_jeu.md` §10. Les statuts décrivent le code. La section « Écarts entre la doc et le code » (§8) liste ce qui diffère. |

> [!NOTE]
> Ce document décrit le jeu final, après le feature freeze du 19/11 (`main` = v5.0, partie complète de 8 jours et 8 nuits). Chaque élément porte un statut :
>
> - ✅ **Implémenté** : présent dans le code de `main`.
> - 🟡 **Partiel** : présent mais réduit.
> - ❌ **Non réalisé** : décidé ou envisagé, mais pas fait dans le temps du projet.
> - ⛔ **Hors MVP** : explicitement exclu (`hors_mvp.md`).

## Sommaire

1. [Vision et concept](#1-vision-et-concept)
2. [Mécaniques de base](#2-mécaniques-de-base)
3. [Progression et niveaux](#3-progression-et-niveaux)
4. [Économie et systèmes](#4-économie-et-systèmes)
5. [Narratif et univers](#5-narratif-et-univers)
6. [UX et interface](#6-ux-et-interface)
7. [Périmètre et priorités](#7-périmètre-et-priorités)
8. [Écarts entre la doc et le code](#8-écarts-entre-la-doc-et-le-code)
9. [Suivi du document](#9-suivi-du-document)

---

## 1. Vision et concept

### 1.1 Pitch

Un vieux fermier cultive le jour et défend sa ferme la nuit pour réunir 10 000 pièces et racheter l'urne de sa défunte femme, volée par un riche avare.

_Titre complet : « Un vieil homme riche a volé l'urne de ma défunte femme, je compte la racheter en vendant mes récoltes mais des monstres attaquent ma plantation. 1 »._ Long et absurde, c'est voulu (`regles_du_jeu.md`, §1).

| ---------------------- | ------------------------------------------------- |
| ---------------------- | ------------------------------------------------- |
| **Genre**              | Farm simulator le jour, tower defense la nuit     |
| **Vue**                | Top-down, 2D, écran fixe                          |
| **Plateforme**         | Ordinateur, libGDX : un `.jar` pour Windows, Linux et macOS (macOS jamais essayé) |
| **Durée d'une partie** | 8 jours et 8 nuits, environ 10 minutes en moyenne |
| **Entrées**            | Souris uniquement                                 |

Fenêtre : le monde fait 560 × 320 px (35 × 20 tuiles de 16 px). La fenêtre s'ouvre au plus grand multiple entier de cette taille qui tient dans l'écran (3 fois, soit 1 680 × 960, sur un écran 1 920 × 1 080 ; `Lwjgl3Launcher`), pour que chaque pixel du dessin garde la même taille. Redimensionnée, elle garde les proportions (`FitViewport` dans `GameScreen`).

### 1.2 Joueur cible

- **Joueurs occasionnels, à partir de 7 ans** : le jeu est assez enfantin.
- Pas de combat actif : le joueur gère et place, les défenses attaquent seules. Un tutoriel guide le premier jour de la première partie (§6.3).

### 1.3 Émotion principale

**Paisible, humoristique, chaleureux.** Le joueur cultive, récolte et regarde sa ferme se défendre.

### 1.4 Boucle de jeu (core loop)

```text
Jour (60 s max)                          Nuit (45 s max)
planter → acheter des défenses  ───►  les ennemis arrivent par la droite
récolter (= vendre) → améliorer       les défenses et le fermier attaquent seuls
        ▲                                     │
        └──── aube : les plantes avancent d'un stade, les ennemis restants fuient
```

Objectif : cumuler **10 000 pièces** pour acheter l'urne avant la fin de la nuit 8, sans que la ferme tombe à 0 PV.

### 1.5 Différenciation

Références citées par l'équipe : _Plants vs. Zombies_ et d'autres jeux de ferme. Ce qui est propre à ce jeu, d'après les règles :

- Les **plantes sont aussi l'argent** : une plante se vend à la valeur de son stade, ou se garde une nuit de plus pour valoir plus, au risque de la perdre.
- Le **joueur ne combat jamais** : seuls les défenses et le fermier attaquent.
- La **ligne 2 est volontairement la plus faible** : le fermier la protège seul.
- Le navet et l'ail **détournent** la sorcière et la chauve-souris : une plante peut jouer le rôle d'une défense.
- Un ton absurde (titre, Melda).

Aucune analyse détaillée des concurrents n'a été faite : l'équipe s'en est tenue à ces références.

### 1.6 Piliers de design

1. **Risque / récompense** : garder une plante rapporte plus, mais l'expose (taupe, sorcière).
2. **Gérer, pas combattre** : le placement et l'argent sont les seules décisions du joueur.
3. **Humour absurde** : titre, fun facts inutiles de Melda, personnages.
4. **Lisibilité** : un écran fixe, un champ de 3 × 5 cases, une règle par ennemi.
5. **Partie courte** : 8 jours et 8 nuits, environ 10 minutes.

---

## 2. Mécaniques de base

### 2.1 Le plateau

| Élément                 | Règle                                                                                                                                                                                | Statut                                                          |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------- |
| Champ                   | 3 lignes × 5 colonnes = 15 cases, numérotées de 1 à 3 et de 1 à 5. `Board.getCell` lève une exception hors du champ.                                                                 | ✅                                                              |
| Ferme                   | À gauche, 150 PV qui ne se réparent jamais (100 avant le J10). Son image change avec ses PV : intacte au-dessus de la moitié, à moitié détruite de la moitié à 1 PV, détruite à 0.     | ✅ (`Farm`, `EnemyConfig.getFarmHealth`, `FarmRenderer`)        |
| Fermier                 | Fixe, devant la ferme, ligne 2. Frappe à la fourche (4 dégâts, 1 coup/s ; 5 avant le J10) les ennemis à 3 cases ou moins de la ferme, sur les lignes 1 à 3.                              | ✅ (`Farmer`)                                                   |
| Emplacements de défense | 10 : 5 au-dessus du champ, 5 en dessous, un par colonne.                                                                                                                             | ✅ (`DefenseSlots`, `DefenseSlot`, `SlotSide`, rectangles lus dans la carte) |
| Trajet des ennemis      | Apparition à droite, 2 cases avant la colonne 5, puis 10 cases jusqu'à la ferme (3 cases séparent la colonne 1 de la ferme).                                                         | ✅ (`EnemyConfig.getSpawnCellsToFarm` = 10)                     |
| Carte                   | Carte Tiled `assets/maps/map_v1.tmx` (35 × 20 tuiles de 16 px) avec 3 calques d'objets : `cells` (15 rectangles `r1c1` à `r3c5`), `slots` (10) et `spots` (`farm`, `farmer`, `cat`). | ✅ (`TiledLayoutReader`, `BoardLayout`)                         |

### 2.2 Le cycle jour / nuit

| Phase               | Règle                                                                                                                                             | Statut                                                     |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| **Jour** (60 s max) | Le joueur plante, récolte, achète, améliore, retire. Aucun ennemi. Le bouton « Lancer la nuit » termine le jour.                                  | ✅ (`DayState`, `DayNightCycle`, bouton du `Hud`)          |
| **Nuit** (45 s max) | La vague arrive par la droite 5 s après le début de la nuit. On ne peut ni récolter, ni améliorer, ni acheter ; la boutique reste consultable. Quand toute la vague est sortie et qu'aucun ennemi ne reste, le jour se lève tout de suite. | ✅ (`NightState`, `WaveSpawner`, `WaveTable`)              |
| **Aube**            | Les ennemis encore présents fuient (`flee()`), chaque plante avance d'un stade (`grow()`), une seule fois.                                        | ✅                                                         |

Dans le code, `GameSession.update(delta)` donne aux ennemis `Math.min(delta, tempsRestant)` : un seul `update(100f)` ne fait jamais frapper un ennemi après l'aube.

### 2.3 État final du jeu

`main` (v5.0, après le feature freeze du 19/11) contient le **jeu complet des règles** :

- l'écran titre, la cinématique de début, 8 jours et 8 nuits, les 8 vagues de `regles_du_jeu.md` §10 ;
- les 3 ennemis, les 3 défenses et leurs améliorations, les 4 plantes vendables, la boutique, la jauge de l'urne ;
- le vieux Garry, son chat et Melda ;
- le tutoriel du premier jour (J14, après le mid-term) ;
- la victoire, avec sa cinématique, et les deux défaites, chacune avec son écran de fin (« Rejouer », « Quitter »).

### 2.4 Actions du joueur

Le jeu se joue entièrement à la souris. Toutes les actions de la partie ont lieu le jour. Pas d'inventaire : un achat est posé tout de suite.

| Action                       | Comment                                                                                                  | Statut |
| ---------------------------- | -------------------------------------------------------------------------------------------------------- | ------ |
| Planter                      | Clic sur une case vide, puis choix de la graine : payée et plantée tout de suite.                        | ✅ (`Shop.buySeed`, liste « Planter » de `ShopWindow`) |
| Acheter une défense          | Clic dans la liste « Défenses », puis sur un emplacement de défense (ou sur une case du champ pour l'épouvantail et la ronce). Un clic sur un emplacement vide ouvre directement la liste « Défenses » : la catapatate s'y achète d'un clic. | ✅ (`Shop.buyDefense`, `ShopWindow`) |
| Récolter                     | Clic sur une plante : vendue tout de suite à la valeur de son stade.                                     | ✅ (`Shop.sell`) |
| Améliorer                    | Clic sur une défense, puis « Améliorer ».                                                                | ✅ (`Shop.upgrade`) |
| Retirer une défense          | Clic sur une défense, puis « Retirer » : elle disparaît pour 0 pièce et libère sa case ou son emplacement (la ronce depuis le J10, l'épouvantail et la catapatate depuis le J14). | ✅ (`ShopWindow`) |
| Lancer la nuit               | Bouton.                                                                                                  | ✅ (`Hud`) |
| Acheter l'urne               | Bouton de l'urne, en bas à droite, le jour.                                                              | ✅ (`GameSession.buyUrn`) |
| Passer une bulle de Melda    | Bouton « Passer à la suite ».                                                                            | ✅ (`MeldaRenderer`) |
| Passer une bulle du tutoriel | Bouton « Suivant », puis « Commencer à jouer » sur la dernière.                                          | ✅ (`Tutorial`) |
| Avancer dans une cinématique | Clic : image suivante.                                                                                   | ✅ (`Cinematic`) |

Une case ou un emplacement déjà occupé refuse la pose, et rien n'est payé (`Cell.place`).

### 2.5 Plantes

Une plante avance d'**un stade par nuit**. Les stades sont numérotés à partir de 0 ; `Crop.grow()` ne fait rien une fois la plante mûre.

| Plante         | Stades                                     | Effet                                                   | Statut                              |
| -------------- | ------------------------------------------ | ------------------------------------------------------- | ----------------------------------- |
| **Carotte**    | 2 : pousse → mûre                          | Aucun. Pousse vite.                                     | ✅ modèle et affichage              |
| **Navet**      | 3 : graine → pousse → mûre                 | Bloque la sorcière.                                     | ✅ modèle, effet (`DeviateStrategy`) et affichage |
| **Ail**        | 3 : graine → pousse → mûre                 | Bloque la chauve-souris.                                | ✅ modèle, effet (`DeviateStrategy`) et affichage |
| **Citrouille** | 4 : graine → pousse → grande pousse → mûre | Aucun. Vaut le plus cher.                               | ✅ modèle et affichage              |
| **Ronce**      | 2 : graine → mûre                          | Défense, non vendable, retirable pour libérer la case.  | ✅ comme défense (`Bramble`, voir §2.6 et §8) |

Chaque plante a une image par stade (`SpriteCatalog`) et un point de couleur qui montre sa croissance (`GrowthRenderer`).

### 2.6 Défenses

Toutes s'achètent le jour dans la boutique. **Statut : ✅** (`Catapatate`, `Scarecrow`, `Bramble`, `Durability`, `DefenseConfig`).

| Défense                | Où                                      | Effet                                                                                                                                                                        |
| ---------------------- | --------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Catapatate**         | Emplacement de défense                  | Portée de 2 cases (en ligne et en diagonale). Tire sur le premier ennemi à portée. Celles du haut visent la ligne 1, puis la 2 ; celles du bas visent la ligne 3, puis la 2. |
| **Épouvantail boxeur** | Case du champ (à la place d'une plante) | Frappe au corps à corps les ennemis de sa case et des cases voisines en croix.                                                                                               |
| **Ronce**              | Case du champ                           | Pique après 1 nuit de pousse, blesse chaque ennemi qui la traverse. La taupe ne la mange pas.                                                                                |

Règles communes :

- **Durabilité** : à 0 %, la défense est détruite.
- **Une seule usure par traversée, jamais cumulée** : sur une case du champ, c'est l'usure de la défense ; sur un emplacement de défense, c'est celle de l'ennemi.
- **Améliorer** : 3 niveaux au maximum ; chaque amélioration augmente les dégâts et remet la durabilité à 100 %.
- **Ciblage** : une défense ne touche que les ennemis à portée, un seul à la fois.
- **Ligne 2 volontairement la plus faible** : une catapatate occupée par un ennemi de la ligne 1 ou 3 ne tire pas sur la ligne 2.
- **Image d'attaque** : 0,3 s après chaque tir ou coup, la catapatate lance ses patates et l'épouvantail lève le poing (`Defense.isAttacking`).
- **Niveau et durabilité toujours affichés** : « N1 » au-dessus de « 92% » à côté d'un emplacement, « N1 92% » au-dessus d'une défense du champ (`DefenseRenderer`).

### 2.7 Ennemis

Un ennemi qui atteint la ferme s'arrête devant elle et la frappe à sa cadence, jusqu'à ce qu'il meure, détruise la ferme ou que le jour se lève. Tuer un ennemi rapporte des pièces ; un ennemi qui fuit ne rapporte rien. Vitesses, PV, dégâts et récompenses : `regles_du_jeu.md` §10.

| Ennemi            | Comportement                                                                                                                                                                      | Statut                                                                                            |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| **Chauve-souris** | Vole et avance vite vers la ferme. Dévie devant l'ail vers la ligne libre la plus proche ; si les 3 lignes de la colonne en ont, elle fuit par la ligne de défense la plus proche. Ne déclenche ni ronce ni épouvantail. | ✅ (`Bat`, `Flyable`, `DeviateStrategy`) |
| **Sorcière**      | Lente et résistante, écrase les plantes. Dévie devant le navet vers la ligne libre la plus proche (au hasard à égalité) ; sinon fuit. Abîme les défenses traversées.               | ✅ (`Witch`, `Walker`, `DeviateStrategy`)                                                          |
| **Taupe**         | Ignore la ferme. Mange une plante au hasard, attend 11 s, 2 repas au maximum (3 avant le J10). Sous terre, intouchable ; visible 3 s pendant son repas. Peut manger navet et ail, pas la ronce. | ✅ (`Mole`)                                                   |

Hiérarchie : `Enemy` → `LaneEnemy` → `Bat`, `Witch` ; `Enemy` → `Mole` (elle ne suit aucune ligne). Les ennemis sont créés par `EnemyFactory`. Le premier coup à la ferme part dès l'arrivée de l'ennemi (depuis le J11).

Images (J14) : la chauve-souris et la sorcière montrent leur image d'attaque 0,3 s après chaque coup à la ferme, et repartent de dos quand elles fuient (`LaneEnemy`, clés `_attack` et `_back` de `SpriteCatalog`).

### 2.8 Personnages

| Personnage                   | Rôle                                                                                                                                                                     | Statut                                                     |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------- |
| **Le vieux Garry**           | Fermier fixe devant la ferme. Le jour, il somnole dans son fauteuil ; la nuit, il se lève, se tourne vers l'ennemi qu'il frappe (4 directions) et montre son image d'attaque 0,3 s après chaque coup de fourche. | ✅ (`Farmer`, `Facing`, `FarmRenderer`)                    |
| **Le chat**                  | Assis en haut de la ligne 1, près de la ferme. N'attaque pas, s'enfuit quand un ennemi arrive sur lui, et dit « MEOW » dans une bulle, au hasard (une fois toutes les 32 s en moyenne), sans son. Décoratif. | ✅ (`Cat`, `FarmRenderer`)                                  |
| **Melda**                    | Apparaît une seule fois par partie, un jour tiré au hasard, jamais le premier (jours 2 à 8). Elle traverse la forêt, vient face à Garry, débite ses fun facts dans des bulles (7, écrites à 20 lettres par seconde, d'autres textes après « Rejouer »), puis repart. Pendant qu'elle parle, un clic sert à passer sa bulle ; le chrono du jour continue. | ✅ (`Melda`, `MeldaRenderer`, textes dans `GameConfig`) |
| **M. Chmunks, Alexis, Hugo** | Personnages du pitch, uniquement hors de la partie.                                                                                                                      | ✅ Écran titre, cinématiques et écrans de fin (`TitleScene`, `Cinematic`, `EndScene`) |

### 2.9 Conditions de victoire et de défaite

|               | Condition                                              | Statut                                                  |
| ------------- | ------------------------------------------------------ | ------------------------------------------------------- |
| **Victoire**  | Acheter l'urne pour 10 000 pièces. À l'aube qui suit la nuit 8, l'urne est achetée d'office si le solde suffit. | ✅ (`GameSession.buyUrn`, `GameResult.VICTORY`) |
| **Défaite 1** | La ferme tombe à 0 PV.                                 | ✅ (`GameResult.DEFEAT_FARM_DESTROYED`)                  |
| **Défaite 2** | À l'aube qui suit la nuit 8, le solde ne suffit pas : l'urne est vendue. | ✅ (`GameResult.DEFEAT_URN_SOLD`)              |

Chaque fin a son écran (`EndScene`) avec « Rejouer » et « Quitter » ; la victoire passe d'abord par sa cinématique. Une fois la partie finie, plus rien ne bouge.

---

## 3. Progression et niveaux

### 3.1 Structure

Un seul « niveau » linéaire : 8 jours puis 8 nuits en alternance.

```text
Jour 1 → Nuit 1 → Jour 2 → Nuit 2 → … → Jour 8 → Nuit 8 → aube : victoire ou défaite
```

- Pas de rejouabilité, de difficulté ou de score : **hors scope MVP**.
- Pas de sauvegarde ni de plusieurs fermes (`hors_mvp.md`).

### 3.2 Courbe de difficulté

La table des vagues, avec l'intention de chaque nuit, est dans `regles_du_jeu.md` §10 : la seule source des chiffres, copiée dans `equilibrage.xlsx`. La première taupe arrive à la nuit 2, la première sorcière à la nuit 3. Statut : ✅ (`WaveTable`, `WaveSpawner`).

### 3.3 Déblocage des mécaniques

Pas de déblocage au sens strict : toute la boutique est disponible dès le jour 1. La progression vient des vagues et de l'argent. Melda ne peut pas apparaître le jour 1.

### 3.4 Première partie (jour 1)

- Le joueur commence avec **250 pièces** (200 avant le J10).
- La nuit 1 ne compte que 2 chauves-souris sur la ligne 2 : le fermier suffit.
- À la première partie, le tutoriel guide le jour 1 (§6.3) ; le chrono du jour attend sa fin. Après « Rejouer », ni écran titre, ni cinématique de début, ni tutoriel.

---

## 4. Économie et systèmes

### 4.1 Ressource et objectif

Une seule monnaie : les **pièces**. Départ à 250 (200 avant le J10) ; objectif : 10 000. Statut : ✅ (`GameConfig`, `Wallet`, `Shop`).

| Gains                                                    | Dépenses            |
| -------------------------------------------------------- | ------------------- |
| Récolter une plante (valeur de son stade)                | Graines             |
| Tuer un ennemi (taupe 20, chauve-souris 30, sorcière 80) | Défenses            |
|                                                          | Améliorations       |
|                                                          | **L'urne : 10 000** |

### 4.2 Plantes (`CropConfig` ✅)

Prix des graines, nuits pour mûrir et valeur par stade : voir `regles_du_jeu.md` §10, repris dans `CropConfig` (`getSeedPrice` et valeurs par stade).

La citrouille rapporte 20 fois le prix de sa graine (mûre à 1 000 depuis le J10), mais reste 3 nuits exposée.

### 4.3 Défenses (`DefenseConfig` ✅)

Prix, dégâts, cadence, usure et prix d'amélioration, fermier compris : voir `regles_du_jeu.md` §10.

### 4.4 Ennemis (`EnemyConfig` ✅)

PV, vitesse, dégâts à la ferme, cadence, récompense et usure : voir `regles_du_jeu.md` §10.

Ferme : 150 PV (100 avant le J10), jamais réparés.

### 4.5 Équilibrage

- **02/11 :** une simulation de l'économie (valeurs moyennes, pas des parties jouées) fixe les premiers chiffres.
- **12/11 (J9) :** après un essai d'Axel, la chauve-souris et la sorcière avancent plus lentement, avec plus de PV et des coups plus forts.
- **13-14/11 (J10) :** des **parties entières simulées** avec le vrai code du jeu (`GameSession`, sans écran), jouées par des joueurs programmés, 10 parties par profil sur deux séries de tirages. Elles ont fixé : 250 pièces au départ, ferme à 150 PV, fourche à 4 dégâts, taupes deux fois moins nombreuses et 2 repas au plus, citrouille mûre à 1 000.

Résultats et chiffres retenus : `regles_du_jeu.md` §10. Tuer tous les ennemis de la partie rapporte 3 330 pièces (3 650 avant le J10). `equilibrage.xlsx` reprend toutes ces variables (sa copie est identique à `regles_du_jeu.md` ; il sert à faire des essais).

### 4.6 Boutique

- Achat le jour seulement ; la nuit, rien ne s'achète ni ne s'améliore.
- Contenu : graines des 4 plantes vendables (liste « Planter », avec le prix de la graine et la valeur de la plante mûre, par exemple « Carotte 10 -> 40 »), 3 défenses (liste « Défenses », la ronce comprise), améliorations et retrait (panneau de la défense), l'urne (bouton en bas à droite).
- Pas d'inventaire. Statut : ✅ (`Shop`, `ShopWindow`).

---

## 5. Narratif et univers

### 5.1 Histoire

**Le vieux Garry** vit dans une ferme pauvre et délabrée. Le riche et avare **M. Chmunks** a repéré un magnifique pot chez lui et envoie ses sbires, **Alexis** et **Hugo**, le voler. Ce pot est l'**urne contenant les cendres de la défunte femme** de Garry. M. Chmunks ne la rendra que contre **10 000 pièces**, avant de la vendre à quelqu'un d'autre. Le joueur aide Garry : cultiver le jour, défendre la ferme la nuit.

### 5.2 Personnages

Voir §2.8. Les images existent dans `assets/` : fermier, chat, Melda, M. Chmunks, Alexis, Hugo, la femme, l'urne.

**Melda ASLAN** : l'équipe l'a interviewée ; ses fun facts dans le jeu viennent de cette interview.

### 5.3 Ton

Humoristique et absurde (titre, fun facts de Melda), mais chaleureux.

Cinématiques (décision du 14/11) : une suite d'images fixes générées par IA, une ligne de texte sous chacune, on passe à la suivante au clic. Statut : ✅ (`Cinematic`, images dans `assets/cinematics/intro/` et `assets/cinematics/victory/`).

| Cinématique | Quand | Texte des scènes (`Cinematic.java`) |
| ----------- | ----- | ----------------------------------- |
| Début (5 scènes) | Après l'écran titre, avant le jour 1 ; pas après « Rejouer ». | « Le vieux Garry vivait seul dans sa ferme délabrée, avec son chat. » · « Sur la cheminée trônait une urne : les cendres de sa défunte femme. » · « Le riche et avare M. Chmunks trouva ce pot magnifique. Il le voulut. » · « Une nuit, ses sbires Alexis et Hugo volèrent l'urne. » · « Prix de rachat : 10 000 pièces. Garry n'a que des graines... et une fourche. » |
| Victoire (3 scènes) | Après l'achat de l'urne, avant l'écran de fin. | « Récolte après récolte, nuit après nuit, Garry réunit les 10 000 pièces. » · « L'urne retrouva sa cheminée. Sa femme n'était jamais vraiment partie. » · « Garry put enfin se reposer. Fin du tome 1. » |

L'origine des monstres (taupe, sorcière, chauve-souris) et la raison de leurs attaques ne sont pas racontées : la question est restée ouverte (`hors_mvp.md`, §7.6).

### 5.4 Direction artistique

- Pixel art 2D, vue du dessus.
- **Sprites de `assets/` : 32 × 32 px** (la ferme 56 × 56, le fermier 48 × 48), **générés avec Pixel Lab** (outil d'IA), une image par état et par direction (`south-`, `west-`, `east-`, `north-` et diagonales). Les plantes sont vues de face (`south-`), les ennemis vont vers l'ouest (`west-`).
- La carte utilise des tuiles de 16 × 16 px issues de 2 packs gratuits itch.io (Kenmi, Maeve Devs). La pièce vient d'un pack de Vryell. Tous sont crédités dans `assets/licences.md`.
- La liste des images par élément, état et stade est dans `assets/sprites.md`.

Aucune palette ni planche de références visuelles n'a été fixée par écrit. Les conditions d'utilisation de Pixel Lab ne sont pas recopiées dans le projet (§8, écart 5).

### 5.5 Son

Le jeu n'a pas de son (❌) : la question ouverte de `hors_mvp.md` (musique et effets, piste : les générer par IA) n'a pas été traitée dans le temps du projet. Le « MEOW » du chat est une bulle de texte.

---

## 6. UX et interface

### 6.1 HUD

| Élément                                                                                                                                                                                                                          | Statut |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| En haut à gauche : l'argent, les PV de la ferme, le jour ou la nuit et son chrono (`Hud`, abonné à `GameListener`).                                                                                                              | ✅     |
| Bouton « Lancer la nuit » ; la veille de la dernière nuit, il passe au rouge (« Lancer la dernière nuit ») et prévient que rien ne se vendra après.                                                                               | ✅     |
| Jauge de l'urne : l'argent face au prix de l'urne, en texte et en barre.                                                                                                                                                         | ✅     |
| Alerte rouge pendant la dernière nuit.                                                                                                                                                                                           | ✅     |
| Boutique : listes « Planter » (prix et valeur mûre) et « Défenses », panneau d'une défense (niveau, durabilité, « Améliorer », « Retirer ») ou d'une plante (`ShopWindow`).                                                       | ✅     |
| Niveau et durabilité de chaque défense, toujours affichés (`DefenseRenderer`).                                                                                                                                                  | ✅     |
| Bulles de Melda (texte qui s'écrit à 20 lettres par seconde, bouton « Passer à la suite »).                                                                                                                                      | ✅ (`MeldaRenderer`) |
| Bulle « MEOW » du chat.                                                                                                                                                                                                          | ✅ (`FarmRenderer`) |

### 6.2 Écrans

| Écran | Statut |
| ----- | ------ |
| Écran titre : le titre complet, M. Chmunks tenant l'urne entre Hugo et Alexis, « Cliquer pour jouer » (`TitleScene`). | ✅ |
| Cinématique de début, après le clic sur l'écran titre (§5.3). | ✅ (`Cinematic`) |
| Partie (`GameScreen`), avec le tutoriel au premier jour de la première partie. | ✅ |
| Cinématique de victoire, avant l'écran de fin (§5.3). | ✅ (`Cinematic`) |
| Écrans de victoire et des deux défaites, avec « Rejouer » et « Quitter » (`EndScene`). « Rejouer » relance sans écran titre, sans cinématique de début et sans tutoriel. | ✅ |

### 6.3 Onboarding

Un **tutoriel** de cinq bulles guide le jour 1 de la première partie (J14, après le retour du jury du mid-term ; il était hors MVP jusque-là). Statut : ✅ (`Tutorial`).

1. Planter : cliquer sur une case vide du champ, puis sur une graine.
2. Défendre : cliquer sur un emplacement autour du champ, puis sur la catapatate.
3. Les chauves-souris n'aiment pas l'ail.
4. Les sorcières n'aiment pas le navet.
5. Améliorer : cliquer sur une défense, puis sur « Améliorer ».

Le tutoriel est modal : tant qu'il est affiché, il prend tous les clics, le reste de l'écran est assombri, une flèche jaune montre ce qu'il faut regarder (une catapatate fantôme pour l'amélioration), et le chrono du jour ne bouge pas. Chaque bulle passe avec « Suivant » ; la dernière se ferme avec « Commencer à jouer ».

Les infobulles sur les éléments interactifs, prévues avant le mid-term, n'ont pas été faites (❌) : le tutoriel les remplace.

### 6.4 Retours visuels et sonores

| Retour | Statut |
| ------ | ------ |
| Teinte rouge sur la ferme, un ennemi ou une défense qui vient de prendre un coup ; bleue sur une défense qui vient d'être améliorée (`HitFlash`). | ✅ |
| Image d'attaque 0,3 s après chaque coup : catapatate, épouvantail, chauve-souris, sorcière et Garry (§2.6 à §2.8). | ✅ |
| Ennemis de dos quand ils fuient ; Garry tourné vers l'ennemi qu'il frappe. | ✅ |
| Image de la ferme selon ses PV : intacte, à moitié détruite, détruite (`FarmRenderer`). | ✅ |
| Voile sombre la nuit, avec un fondu au crépuscule et à l'aube (`NightRenderer`). | ✅ |
| Point de couleur sur chaque plante, selon sa croissance (`GrowthRenderer`). | ✅ |
| Portée de la défense sélectionnée mise en évidence (`OutlineRenderer`). | ✅ |
| Sons | ❌ (§5.5) |

L'outil de débogage `F1` (contours des cases en vert, des emplacements en jaune) existe (`OutlineRenderer`), uniquement pour l'équipe.

### 6.5 Contrôles

Souris uniquement (voir §2.4).

---

## 7. Périmètre et priorités

### 7.1 MVP

Le MVP est le jeu décrit dans `regles_du_jeu.md` : une partie complète de 8 jours et 8 nuits, 3 ennemis, 3 défenses, 5 plantes, boutique, Melda, victoire et défaite. Il est entièrement livré (§2.3).

### 7.2 Jalons (`planning.md`)

| Jalon                         | Date                | Contenu                                                                                   | État |
| ----------------------------- | ------------------- | ----------------------------------------------------------------------------------------- | ---- |
| **M1 — POC**                  | 06/11 (J5)          | Une nuit : carte, carottes qui poussent, une chauve-souris, la ferme perd des PV.         | ✅   |
| **M2 — Jeu complet**          | 13/11 (J10)         | Partie entière jouable, boutique, victoire et défaite.                                    | ✅ (v4.5) |
| **M3 — Fin de la production** | 17/11 au soir (J12) | Le jeu des règles terminé : Melda, chat et cinématiques compris.                          | ✅ (v4.11) |
| **Feature freeze**            | 19/11 au soir (J14) | Les retours du jury du mid-term : tutoriel, ennemis et Garry orientés, défenses qui attaquent, ferme qui s'abîme. | ✅ (v4.17) |
| **M4 — Rendu**                | 20/11 (J15)         | Jeu, tests, documentation, guide d'installation.                                          | Documents finaux en v5.0 (19/11) |

### 7.3 Indispensable / souhaitable

Seule la distinction MVP / bonus / hors scope a été faite, sans répartition plus fine à l'intérieur du MVP. Le planning prévoyait de sacrifier en premier la cinématique de victoire si le J11 débordait : ce ne fut pas nécessaire, elle est dans le jeu.

### 7.4 Bonus (si le MVP est fini avant le feature freeze)

| Bonus | Statut |
| ----- | ------ |
| Défense autodestructrice : détruit à la fois la plante et l'ennemi. | ❌ |
| Tutoriel du premier jour (hors MVP jusqu'au mid-term, demandé par le jury). | ✅ (§6.3) |

### 7.5 Hors scope ⛔

| Élément                               | Raison                                                  |
| ------------------------------------- | ------------------------------------------------------- |
| Fermier qui se déplace                | Le fermier est fixe.                                    |
| Préférences générales des plantes     | Seuls le navet et l'ail ont un effet.                   |
| Action « Réparer » séparée            | Fusionnée dans « Améliorer ».                           |
| Sauvegarde, plusieurs fermes          | Hors du temps du projet.                                |
| Inventaire des récoltes et des achats | Récolte vendue tout de suite, achat posé tout de suite. |
| Combat actif du joueur                | Seuls les défenses et le fermier attaquent.             |
| Rejouabilité (difficultés, scores)    | Hors scope MVP (décision de l'équipe).                  |

### 7.6 Questions ouvertes

Restées ouvertes à la fin du projet :

- Origine et histoire des monstres.
- Menu d'inventaire pour acheter plusieurs éléments à l'avance.
- Son et musique : piste de génération par IA.

---

## 8. Écarts entre la doc et le code

Le design suit les règles, et le code les a rattrapées au fil du planning. Voici l'état à la fin du projet.

### Écarts ouverts

| #   | Doc                                                                                                                                                              | Code                                                                                                                                                                           | Décision prise dans ce GDD                                                                    |
| --- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------- |
| 3   | La ronce est une plante (`regles_du_jeu.md` §6 : 2 stades, 40 pièces).                                                                                            | Pas de `CropType.BRAMBLE` : la ronce est une défense (`Bramble`), vendue dans la liste « Défenses » et retirée par « Retirer ».                                                   | La ronce est traitée comme défense à tous égards (§2.5, §2.6).                                |
| 5   | `assets/licences.md` et `assets/sprites.md` indiquent les images générées avec Pixel Lab.                                                                        | —                                                                                                                                                                              | Les conditions d'utilisation de l'outil ne sont pas recopiées dans le projet.                 |

### Écarts résolus

| #   | Écart                                                                                              | Résolu par                                                        |
| --- | -------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| 1   | La vague partait à t = 0 au lieu de 5 s après le début de la nuit.                                 | `WaveTable.getStartDelay()` = 5 s, lu par `WaveSpawner` (J10).    |
| 2   | Durée du jour, nombre de nuits et prix de l'urne de `GameConfig` n'étaient lus nulle part.        | Lus par `DayNightCycle`, `GameSession` et `Shop`.                 |
| 4   | Pas de `README.md` à la racine (README v0 dans `docs/04_poc/POC.md`).                                | `README.md` final : jeu, installation, tests, documentation, hors scope, crédits, équipe (J13). |
| 6   | `regles_du_jeu.md` §9 : le fermier frappait les ennemis de la ligne 2.                             | §9 corrigé : lignes 1 à 3, à 3 cases ou moins de la ferme, comme `Farmer`. |

---

## 9. Suivi du document

- **Version actuelle :** v1.0, mise à jour le 19/11/2026 sur la v5.0 (le jeu du feature freeze), document final. v0.3 : 15/11, sur la v4.5.1 (fin du J10). v0.2 : fin du POC (J5).
- **Propriétaire :** Axel, dans sa gestion de projet.
- **Règle :** ne documenter que ce qui est décidé ; les idées vont dans `hors_mvp.md`.

- **Sources :** `docs/01_cadrage/regles_du_jeu.md`, `hors_mvp.md`, `choix_techniques.md`, `planning.md`, `equilibrage.xlsx`, `assets/sprites.md`, `assets/licences.md` et le code de `core/src/main/java/com/cropa/`.
