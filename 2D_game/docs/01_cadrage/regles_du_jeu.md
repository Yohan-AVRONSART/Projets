# Règles du jeu

> [!NOTE]
> Version 1 du 02/11/2026, mise à jour le 03/11/2026 après la relecture de l'équipe, puis après le diagramme de classes, puis le 16/11/2026 (premier coup à la ferme dès l'arrivée de l'ennemi).

## Sommaire

- [I. Pitch](#1-pitch)
- [II. But du jeu](#2-but-du-jeu)
- [III. Déroulé d'une partie](#3-déroulé-dune-partie)
- [IV. Plateau](#4-plateau)
- [V. Contrôles](#5-contrôles)
- [VI. Plantes](#6-plantes)
- [VII. Défenses](#7-défenses)
- [VIII. Ennemis](#8-ennemis)
- [IX. Personnages](#9-personnages)
- [X. Chiffres d'équilibrage](#10-chiffres-déquilibrage)
- [XI. Boutique](#11-boutique)
- [XII. Hors MVP](#12-hors-mvp)

---

## 1. Pitch

**Titre :** _Un vieil homme riche a volé l'urne de ma défunte femme, je compte la racheter en vendant mes récoltes mais des monstres attaquent ma plantation. 1_, abrégé **UVHRAVLUDMDFJCLREVMRMDMAMP1**. Long et absurde, c'est voulu.

Un vieux fermier, **le vieux Garry**, vit dans une ferme pauvre et délabrée. Le riche et avare **M. Chmunks** a repéré chez lui un magnifique pot et a envoyé ses sbires, **Alexis** et **Hugo**, le voler. Mais ce pot est une urne : elle contient les cendres de la défunte femme du vieux Garry. M. Chmunks s'en moque et ne la rendra que contre un prix exorbitant de **10 000 pièces**.

Le joueur aide le fermier : cultiver le jour, défendre la ferme la nuit, et réunir la somme avant que M. Chmunks ne vende l'urne à quelqu'un d'autre.

**Genre :** farm simulator le jour, tower defense la nuit. Vue top-down, en 2D, sur un écran fixe.

---

## 2. But du jeu

|                      | Condition                                                                                                 |
| -------------------- | --------------------------------------------------------------------------------------------------------- |
| **Victoire**   | Acheter l'urne dans la boutique pour 10 000 pièces.                                                      |
| **Défaite 1** | La ferme tombe à 0 PV.                                                                                   |
| **Défaite 2** | À l'aube qui suit la nuit 8, le joueur n'a pas acheté l'urne : M. Chmunks la vend à quelqu'un d'autre. |

Une partie compte **8 jours et 8 nuits** et dure environ **10 minutes en moyenne**.

---

## 3. Déroulé d'une partie

```text
Jour 1 → Nuit 1 → Jour 2 → Nuit 2 → … → Jour 8 → Nuit 8 → aube : victoire ou défaite
```

### Le jour (60 s maximum)

- Le joueur plante, récolte, achète et améliore.
- Le bouton **« Lancer la nuit »** termine le jour avant la fin du chrono.
- Aucun ennemi n'est présent.

### La nuit (45 s maximum)

- Une vague d'ennemis arrive par la droite, **5 s** après le début de la nuit : aucun ennemi n'apparaît avant.
- Quand tous les ennemis de la vague sont morts ou partis, le jour se lève tout de suite, sans attendre la fin du chrono.
- La boutique reste consultable, mais on ne peut rien y acheter. On ne peut ni récolter ni améliorer.
- **Au lever du jour :**
  - les ennemis encore présents fuient ;
  - les plantes avancent d'un stade.

---

## 4. Plateau

```text
┌──────────────────────── Bulle des commandes ────────────────────────┐
└──────────────────────────────────────────────────────────────────────┘
┌──────────────────────────────────────────────────────────────────────┐
│               ◇      ◇      ◇      ◇      ◇      (défenses du haut)   │
│ ┌──────┐    [1,1]  [1,2]  [1,3]  [1,4]  [1,5]   ← ligne 1            │
│ │FERME │ 🧑  [2,1]  [2,2]  [2,3]  [2,4]  [2,5]   ← ligne 2            │
│ │150 PV│    [3,1]  [3,2]  [3,3]  [3,4]  [3,5]   ← ligne 3            │
│ └──────┘      ◇      ◇      ◇      ◇      ◇      (défenses du bas)    │
└──────────────────────────────────────────────────────────────────────┘
```

- **Bulle des commandes** : bandeau du HUD en haut de l'écran.
- **Ferme** : à gauche, avec **150 PV qui ne se réparent jamais** (100 avant le rééquilibrage du J10, voir §10).
- **Fermier** : devant la ferme, à hauteur de la ligne 2.
- **Champ** : 3 lignes × 5 colonnes, soit 15 cases. La colonne 1 touche la ferme, les ennemis entrent par la colonne 5.
- **Trajet des ennemis** : ils apparaissent à droite, 2 cases avant la colonne 5, traversent le champ, puis 3 cases séparent la colonne 1 de la ferme. Un ennemi parcourt donc 10 cases jusqu'à la ferme.
- **Emplacements de défense** : 10 au total, 5 au-dessus du champ et 5 en dessous, un par colonne.

---

## 5. Contrôles

Le jeu se joue entièrement à la souris.

**Le joueur ne combat pas.** Les défenses et le fermier attaquent seuls, chacun à sa cadence. Le joueur s'occupe de la gestion et du placement : il n'est pas actif en défense.

> ℹ️ Les actions sont réalisables uniquement le jour.

**Pas d'inventaire :** un achat est posé tout de suite, rien ne se met de côté.

**Une case ou un emplacement déjà occupé ne reçoit rien :** la pose est refusée et rien n'est payé.

| Action                    | Comment                                                                                                                                                                 |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Planter                   | Clic sur une case vide, puis choix de la graine : elle est payée et plantée tout de suite                                                                             |
| Acheter une défense      | Clic sur la défense dans la boutique, puis clic sur un emplacement de défense, ou sur une case du champ pour l'épouvantail : elle est payée et posée tout de suite |
| Récolter                 | Clic sur une plante : elle est vendue immédiatement, à la valeur de son stade                                                                                         |
| Améliorer                | Clic sur une défense, puis « Améliorer »                                                                                                                            |
| Lancer la nuit            | Bouton                                                                                                                                                                  |
| Passer une bulle de Melda | Clic                                                                                                                                                                    |

---

## 6. Plantes

Chaque plante a ses propres stades. Elle avance d'un stade par nuit, et sa valeur dépend du stade atteint.

| Plante               | Nb stades | Stades                                     | Effet                                                                      |
| -------------------- | --------- | ------------------------------------------ | -------------------------------------------------------------------------- |
| **Carotte**    | 2         | pousse → mûre                            | Aucun. Pousse vite.                                                        |
| **Citrouille** | 4         | graine → pousse → grande pousse → mûre | Aucun. Vaut le plus cher.                                                  |
| **Navet**      | 3         | graine → pousse → mûre                  | Bloque la sorcière (voir §8).                                            |
| **Ail**        | 3         | graine → pousse → mûre                  | Bloque la chauve-souris (voir §8).                                        |
| **Ronce**      | 2         | graine → mûre                            | Défense (voir §7). Non vendable, mais récoltable pour libérer la case. |

**Le choix risque/récompense :** une plante vendue tôt rapporte peu. Gardée une nuit de plus, elle vaut plus, mais une taupe peut la manger ou une sorcière l'écraser.

---

## 7. Défenses

Toutes les défenses s'achètent le jour, dans la boutique.

- **Durabilité :** chaque défense en a une. À 0 %, elle est détruite.
- **Une seule usure par traversée, jamais cumulée :** sur une case du champ, c'est l'usure de la défense qui compte (ronce -20 %, épouvantail -10 %) ; sur un emplacement de défense, c'est celle de l'ennemi (chauve-souris -10 %, sorcière -20 %). Une sorcière qui traverse une ronce lui retire donc 20 %, pas 40 %.
- **Améliorer :** une seule action, avec 3 niveaux au maximum. Chaque amélioration augmente les dégâts et **remet la durabilité à 100 %**.
- **Ciblage :** une défense ne touche que les ennemis **à portée**, **un seul à la fois**.

| Défense                      | Où                                      | Effet                                                                                                                                                                                                                                                                                                                                            |
| ----------------------------- | ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Catapatate**          | Emplacement de défense                  | Portée de 2 cases : jusqu'à 2 cases en ligne droite (haut, bas, gauche, droite) et les cases en diagonale (une case en avant, puis une à droite ou à gauche). Tire sur le premier ennemi à portée. Une catapatate du haut vise la ligne 1, puis la ligne 2 si la ligne 1 est vide. Une catapatate du bas vise la ligne 3, puis la ligne 2. |
| **Épouvantail boxeur** | Case du champ (à la place d'une plante) | Frappe au corps à corps les ennemis de sa case et des cases voisines en croix (haut, bas, gauche, droite) : portée d'une case.                                                                                                                                                                                                                 |
| **Ronce**               | Case du champ                            | Pique après 1 nuit de pousse : plantée le jour 1, elle pique à partir de la nuit 2. Blesse chaque ennemi qui la traverse. La taupe ne la mange pas.                                                                                                                                                                                           |

**La ligne 2 est la plus faible (voulu) :** quand une catapatate est occupée par un ennemi de la ligne 1 ou 3, elle ne tire pas sur la ligne 2. Le fermier protège cette ligne.

---

## 8. Ennemis

Tuer un ennemi rapporte des pièces. Un ennemi qui atteint la ferme s'arrête devant elle et la frappe à sa cadence (voir §10), jusqu'à ce qu'il meure, qu'il détruise la ferme ou que le jour se lève.

### Taupe

- Ignore la ferme : elle ne fait jamais perdre de PV, son seul danger est de faire perdre de l'argent ou des défenses (ail / navet).
- Attaque une **plante au hasard** du champ, puis attend **11 s** avant la suivante. Elle attaque **2 fois au maximum** (3 avant le J10), puis elle s'en va.
- Se déplace sous terre. Elle sort sur la plante qu'elle mange : pendant ses **3 s de repas**, elle est visible et les défenses et le fermier peuvent l'attaquer. Ensuite elle repart sous terre, où rien ne peut la toucher.
- Peut manger le navet et l'ail : la défense par les plantes n'est donc pas parfaite. Ne mange pas la ronce.

### Sorcière

- Avance sur sa ligne et écrase les plantes sur son passage.
- **Devant un navet, elle n'avance plus.** Elle dévie vers la ligne libre **la plus proche** dans la même colonne, même à deux lignes de la sienne, puis continue. Si deux lignes libres sont aussi proches, elle choisit **au hasard**. Une ligne est libre si sa case ne contient pas de navet : une carotte ne l'arrête pas, elle l'écrase.
- **Si les 3 lignes de la colonne ont un navet**, elle dévie jusqu'à la ligne de défense la plus proche et fuit par cette ligne, en rebroussant chemin : la ligne 1 fuit par le haut, la ligne 3 par le bas, la ligne 2 au hasard.
- Abîme les défenses qu'elle traverse (sur toute la ligne).

### Chauve-souris

- Vole et avance vite vers la ferme.
- Elle n'attaque pas les légumes, **uniquement la ferme**.
- **Même règle avec l'ail** : elle dévie vers la ligne libre la plus proche ; si les 3 lignes de la colonne ont de l'ail, elle fuit par la ligne de défense la plus proche, en rebroussant chemin.
- Comme elle vole, elle ne déclenche ni la ronce ni l'épouvantail. Elle n'abîme que les défenses de la ligne de défense par laquelle elle fuit (voir §10).

---

## 9. Personnages

| Personnage                           | Rôle                                                                                                                                                                                                                                                                                                                                               |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Le vieux Garry**             | Ne se déplace pas. Il somnole devant la ferme, nuit comme jour, et frappe à la fourche les ennemis des lignes 1 à 3, à 3 cases ou moins de la ferme.                                                                                                                                                                                              |
| **Le chat du fermier**         | N'attaque pas. S'enfuit quand un ennemi arrive sur lui. Dit « miaou » au hasard dans une bulle, sans son. Purement décoratif.                                                                                                                                                                                                                    |
| **Melda** (PNJ)                | Apparaît **une seule fois par partie**, un jour tiré au hasard, **jamais le premier**. Elle débite des fun facts nuls et inutiles, en plusieurs bulles dont le texte s'écrit lentement. Le joueur clique pour passer chaque bulle, et le chrono du jour continue de tourner. Son but : faire perdre du temps et stresser le joueur. |
| **M. Chmunks, Alexis et Hugo** | Personnages du pitch. Ils n'apparaissent que dans les cinématiques de début et de fin, générées par IA, jamais pendant la partie.                                                                                                                                                                                                              |

---

## 10. Chiffres d'équilibrage

Ces valeurs ont été fixées par l'équipe le 02/11/2026, après une simulation de l'économie d'une partie (valeurs moyennes, pas une partie jouée), puis réglées au J9 (essai d'Axel) et au J10 (parties entières simulées). Elles seront encore réglées en playtest.

Argent au départ : **250 pièces** (200 avant le J10).

Rééquilibrage du 13-14/11/2026 (J10), par des parties entières simulées (voir « Résultats de la simulation » plus bas) : argent au départ 250 (au lieu de 200), ferme à 150 PV (au lieu de 100), fourche du fermier à 4 dégâts (au lieu de 5), taupes deux fois moins nombreuses et 2 repas au plus (au lieu de 3), citrouille mûre à 1 000 (au lieu de 800). Les chauves-souris, les sorcières, les défenses, les autres plantes et le prix de l'urne ne changent pas.

### Ennemis

| Ennemi        | PV | Vitesse                             | Dégâts par coup à la ferme | Cadence à la ferme | Récompense | Autres                                                    |
| ------------- | -- | ----------------------------------- | ----------------------------- | ------------------- | ----------- | --------------------------------------------------------- |
| Taupe         | 5  | sous terre, d'une plante à l'autre | 0                             | —                  | 20          | Met 3 s à manger une plante, 2 repas au plus             |
| Chauve-souris | 20 | 0,35 case/s                         | 10                            | 1 coup / 5 s        | 30          | Retire 10 % de durabilité aux défenses qu'elle traverse |
| Sorcière     | 45 | 0,3 case/s                          | 20                            | 1 coup / 5 s        | 80          | Retire 20 % de durabilité aux défenses qu'elle traverse |

Le premier coup part directement à l'arrivée de l'ennemi devant la ferme, puis un coup toutes les 5 s. Avant le 16/11 (J11), il partait 5 s après l'arrivée : ce délai est supprimé pour rendre le jeu plus dur, les défenses et le fermier doivent arrêter l'ennemi avant qu'il atteigne la ferme.

Rééquilibrage du 12/11/2026 (J9), décidé par Axel après son essai (« ils nous viennent dessus bien trop vite », avec Plants vs Zombies comme modèle) : la chauve-souris et la sorcière avancent plus lentement, ont plus de PV et frappent plus fort, mais toujours assez vite pour atteindre la ferme dans les 45 s de la nuit. Avant : chauve-souris 9 PV, 0,75 case/s, 5 dégâts ; sorcière 20 PV, 0,5 case/s, 15 dégâts ; 1 coup / 10 s ; ennemis étalés sur 20 s ; citrouille mûre 700. La simulation des 8 vagues (fermier et catapatates, sans plante) donne : sans catapatate, la ferme perd 290 PV sur la partie, donc elle tombe vers la nuit 5 ; avec 4 catapatates, elle en perd 30 ; avec 10, aucun.

### Défenses

| Défense            | Prix        | Dégâts (niv. 1 / 2 / 3) | Cadence        | Usure                            | Améliorer (niv. 2 / 3) |
| ------------------- | ----------- | ------------------------- | -------------- | -------------------------------- | ----------------------- |
| Catapatate          | 150         | 2 / 3 / 5                 | 1 tir/s        | -2 % par tir                     | 100 / 200               |
| Épouvantail boxeur | 120         | 4 / 6 / 9                 | 1 coup / 1,5 s | -10 % par ennemi qui le traverse | 80 / 160                |
| Ronce               | 40 (graine) | 3 / 5 / 8 par traversée  | —             | -20 % par traversée             | 60 / 120                |
| Fermier             | —          | 4 (5 avant le J10)        | 1 coup/s       | —                               | —                      |

### Plantes

| Plante     | Prix de la graine | Nuits pour mûrir | Valeur par stade                                  |
| ---------- | ----------------- | ----------------- | ------------------------------------------------- |
| Carotte    | 10                | 1                 | pousse 5, mûre 40                                |
| Navet      | 20                | 2                 | graine 0, pousse 25, mûre 90                     |
| Ail        | 20                | 2                 | graine 0, pousse 25, mûre 90                     |
| Citrouille | 50                | 3                 | graine 0, pousse 70, grande pousse 210, mûre 1 000 (800 avant le J10) |
| Ronce      | 40                | 1                 | non vendable                                      |

### Vagues

Les taupes arrivent tard : pendant les premières nuits, le joueur met tout son argent dans les graines et n'a pas encore de défense pour protéger le champ.

Dans chaque vague, les ennemis d'un même type arrivent répartis sur 10 s (20 s avant le 12/11), à partir de la 5e seconde de la nuit : le dernier apparaît avant 15 s, et même lent, il peut atteindre la ferme avant le jour.

| Nuit | Taupes | Chauves-souris | Sorcières                         | Intention                                                                                                         |
| ---- | ------ | -------------- | ---------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| 1    | 0      | 2 (ligne 2)    | 0                                  | Le fermier se défend seul ; la première récolte pousse.                                                        |
| 2    | 1      | 4              | 0                                  | Première taupe.                                                                                                  |
| 3    | 1      | 5              | 1 (ligne 2)                        | Première sorcière : la ronce et le navet deviennent utiles.                                                     |
| 4    | 2      | 6              | 2                                  | Les taupes arrivent en nombre : les catapatates, payées par les premières citrouilles, deviennent nécessaires. |
| 5    | 2      | 8              | 2                                  | Il faut améliorer.                                                                                               |
| 6    | 3      | 8              | 3                                  | La pression monte.                                                                                                |
| 7    | 3      | 10             | 4                                  | —                                                                                                                |
| 8    | 4      | 12             | 5 (dont 2 ensemble sur la ligne 2) | Nuit finale.                                                                                                      |

Taupes avant le J10 : 0, 1, 2, 4, 5, 6, 6, 8. Avec 3 repas chacune, elles vidaient le champ chaque nuit à partir de la nuit 4.

**Repères de calcul :**

- Une sorcière passe environ 3,3 s par colonne : chaque catapatate de niveau 1 qui l'a à portée lui tire 4 fois dessus, soit 8 dégâts par colonne.
- Sur la ligne 2, une seule catapatate du haut l'a à portée par colonne (2 cases tout droit) : les 5 catapatates du haut laissent une sorcière de la ligne 2 à 5 PV (8 dégâts × 5 colonnes = 40 pour 45 PV) ; une sixième, en bas, l'achève.
- Sur la ligne 1, chaque catapatate du haut couvre 3 colonnes (la sienne et les deux diagonales), environ 10 s de passage : 10 tirs, 20 dégâts. Deux catapatates voisines laissent une sorcière à 5 PV ; il en faut trois pour la tuer.
- Une chauve-souris passe environ 2,9 s par colonne : sur la ligne 1, une catapatate seule lui tire 9 fois dessus (18 dégâts) et la laisse à 2 PV ; deux catapatates voisines la tuent.
- Un ennemi que rien n'arrête frappe la ferme jusqu'au lever du jour (45 s). Il parcourt 10 cases (§4) et la vague commence à 5 s. Apparue dès 5 s, une chauve-souris (environ 28,6 s de vol) arrive vers 33,6 s et frappe 3 fois (à son arrivée, puis vers 38,6 s et 43,6 s), soit 30 PV. Une sorcière (environ 33,3 s de marche) arrive vers 38,3 s et frappe 2 fois (à son arrivée, puis vers 43,3 s), soit 40 PV : son coup suivant tomberait après le lever du jour. Deux sorcières laissées passer la même nuit retirent 80 PV sur 150.
- Le fermier frappe un ennemi dès qu'il est à 3 cases ou moins de la ferme, sur les lignes 1 à 3 : une sorcière seule met 10 s à faire ces 3 cases et y prend environ 10 coups de 4, soit 40 PV sur 45. Elle atteint donc la ferme avec environ 5 PV et frappe une fois en arrivant (premier coup dès l'arrivée depuis le J11), puis meurt sous la fourche avant son deuxième coup, 5 s plus tard. Avec 5 dégâts (avant le J10), le fermier la tuait seul avant qu'elle arrive.
- Une taupe meurt pendant ses 3 s de repas sur une case couverte : 6 dégâts d'une catapatate de niveau 1, 8 d'un épouvantail, pour 5 PV. Le fermier ne l'atteint jamais : elle ne sort que sur le champ, à plus de 3 cases de la ferme.
- Tuer tous les ennemis de la partie rapporte 3 330 pièces (16 taupes, 55 chauves-souris, 17 sorcières ; 3 650 avec les 32 taupes d'avant le J10).

**Résultats de la simulation** (13-14/11/2026, J10). Des parties entières jouées par le vrai code du jeu (`GameSession`, vagues, fermier, primes), sans écran, par des joueurs programmés. Chaque profil joue 10 parties, avec 10 tirages au hasard différents ; on répète sur une deuxième série de 10 tirages pour vérifier que le résultat tient.

| Profil       | Ce que fait le joueur                                                                                        | Résultat (série 1 / série 2)                                         |
| ------------ | ------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------- |
| Bon joueur   | La meilleure de 136 stratégies essayées (catapatates, navets en colonne 5 contre les sorcières, citrouilles) | gagne 10/10 et 10/10, en moyenne au jour 7,0 et 6,2                  |
| Joueur moyen | Une catapatate par jour, navets en colonne 5 à partir du jour 4                                              | gagne 5/10 et 4/10, vers le jour 7 à 8                               |
| Moyen +      | Deux catapatates par jour, navets dès le jour 3                                                              | gagne 9/10 et 6/10, vers le jour 7 à 8                               |
| Débutant     | Une catapatate par jour, aucun navet                                                                         | ne gagne jamais : sans navets, les sorcières passent et la ferme tombe à la nuit 8 |
| Passif       | Plante des carottes, n'achète aucune défense                                                                 | ne gagne jamais : la ferme tombe vers la nuit 6                      |

Avec les chiffres d'avant le J10, le meilleur joueur trouvé ne gagnait que 5 parties sur 10 et le joueur moyen jamais : les sorcières écrasaient toute leur ligne (plus de 40 plantes par partie) et les taupes vidaient le champ en fin de partie.

Ce que montre la simulation :

- **Sans navets, on ne gagne pas.** Une colonne de navets (colonne 5) fait contourner les sorcières : c'est la parade qui protège les citrouilles.
- Le joueur moyen gagne à peu près au même jour que le bon joueur, mais une partie sur deux seulement, et sa ferme prend plus de coups : la différence entre les deux tient à la régularité, pas au jour de la victoire.

Les anciens repères (simulation de l'économie du 02/11, valeurs moyennes et non des parties jouées) donnaient environ 11 800 pièces au bon joueur et 9 200 au joueur moyen après la nuit 8.

La citrouille rapporte 20 fois le prix de sa graine, mais reste 3 nuits exposée : c'est elle qui fait progresser l'économie, et c'est elle que les taupes et les sorcières menacent.

---

## 11. Boutique

- **Achat le jour seulement.** La nuit, on peut la consulter mais pas acheter.
- Contenu : graines des 5 plantes, 3 défenses, améliorations, et **l'urne (10 000 pièces)**.
- **Pas d'inventaire :** chaque achat est posé tout de suite (voir §5).

---

## 12. Hors MVP

Ce que le jeu ne fera pas, les bonus et les questions gardées pour plus tard sont dans [hors_mvp.md](hors_mvp.md).
