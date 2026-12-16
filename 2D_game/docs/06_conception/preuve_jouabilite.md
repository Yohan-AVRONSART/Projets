# Preuve de jouabilité

> [!NOTE]
> Version 1 du 17/11/2026 : préparation de l'enregistrement (déroulé, outil, réglages). Version 2 du 18/11/2026 : mise à jour avec la v4.11 (le chat et Melda à l'écran). Version 3 du 19/11/2026 : la prise, sur la v4.15 et les changements du jour de la branche `feat/ennemis-orientes` (les ennemis attaquent à chaque coup et reculent de dos, Garry se tourne vers sa cible). Une seule prise de 10 min 10 s, en 1680 × 960, sans piste son ; le minutage de chaque moment est relevé sur la vidéo.

## Sommaire

- [I. But de la preuve](#1-but-de-la-preuve)
- [II. L'outil d'enregistrement](#2-loutil-denregistrement)
- [III. Avant d'enregistrer](#3-avant-denregistrer)
- [IV. Le déroulé, moment par moment](#4-le-déroulé-moment-par-moment)
- [V. Les risques et le plan B](#5-les-risques-et-le-plan-b)

---

## 1. But de la preuve

La vidéo montre **une partie complète, jouée du début à la fin**, sur le `.jar` livré : de l'écran titre à la cinématique de victoire. Elle prouve que :

- le jeu se lance et se joue sans plantage, sans outil de développement ;
- chaque règle de [regles_du_jeu.md](../01_cadrage/regles_du_jeu.md) est visible à l'écran : le jour et la nuit (§3), les plantes (§6), les défenses (§7), les trois ennemis (§8), les personnages (§9) et la boutique (§11) ;
- la victoire est atteignable : l'urne s'achète pour 10 000 pièces avant l'aube qui suit la nuit 8 (§2).

**Une seule prise, sans coupe :** la preuve vaut parce que la partie est d'un seul tenant. Les temps morts se raccourcissent dans le jeu (« Lancer la nuit »), jamais au montage.

**Le jeu n'a pas de son :** la vidéo est muette. Ce document dit ce qu'il faut regarder à chaque moment.

---

## 2. L'outil d'enregistrement

### Le choix

| Outil | Pour | Contre |
| --- | --- | --- |
| **Xbox Game Bar** (retenu, essayé le 17/11) | Déjà dans Windows, rien à installer. `Win` + `Alt` + `R` démarre et arrête l'enregistrement de la fenêtre active, sans le bureau ni les autres fenêtres. MP4 direct, rangé dans `Vidéos\Captures`. Filme bien la fenêtre du jeu lancé depuis WSL (« Cropa (Ubuntu) »). | Filme **la fenêtre active** : un clic ailleurs avant `Win` + `Alt` + `R`, et c'est cette autre fenêtre qui est filmée. Enregistre le son du système par défaut. |
| OBS Studio (plan B) | La source « Capture de fenêtre » ne filme que la fenêtre choisie, même si une autre passe devant. Format, résolution et son réglables un par un. | Une installation, et quelques réglages au premier lancement. |

### Les réglages de la Game Bar

Dans Paramètres Windows → Jeux → Captures :

| Réglage | Valeur | Pourquoi |
| --- | --- | --- |
| Fréquence d'images | 30 i/s | Suffit à un jeu lent, et le fichier reste plus léger qu'à 60 i/s. |
| Enregistrer l'audio | Désactivé | Le jeu n'a pas de son : aucune notification ni aucun bruit du PC ne doit s'entendre. |
| Capturer le curseur de la souris | Activé | On voit où le joueur clique : sans son, le curseur explique chaque action. |
| Durée maximale d'un enregistrement | 30 min ou plus | Une partie dure au plus 14 min (voir §4). |

La résolution n'a pas à se régler : la Game Bar filme la fenêtre à sa taille, 1680 × 960 sur un écran 1920 × 1080. C'est un multiple entier du monde (560 × 320), donc les pixels du dessin restent nets.

### L'essai du 17/11

Une partie de `main` (v4.8.1), lancée depuis WSL, filmée avec la Game Bar. Valeurs lues dans l'en-tête du fichier MP4.

| | Résultat de l'essai |
| --- | --- |
| Outil | Xbox Game Bar (`Win` + `Alt` + `R`) |
| Fenêtre filmée | « Cropa (Ubuntu) » : la fenêtre du jeu seule |
| Résolution et images/s | 1680 × 960, 26,8 i/s en moyenne (la Game Bar enregistre moins d'images quand l'écran change peu) |
| Format du fichier, durée, taille | MP4 (vidéo H.264), 10 min 23 s, 572 Mo (environ 55 Mo par minute) |
| Son | Une piste son est enregistrée : désactiver « Enregistrer l'audio » avant mercredi |
| Curseur visible | Oui : la souris se voit sur la vidéo d'essai |
| Problème rencontré | Une deuxième capture a filmé la fenêtre de VS Code : la Game Bar filme la fenêtre active, il faut cliquer dans le jeu avant `Win` + `Alt` + `R` |

---

## 3. Avant d'enregistrer

Le jour de l'enregistrement, dans l'ordre :

1. `main` à jour : `527ef46 v4.15`, avec les premiers retours du jury faits par Axel (niveau des défenses, ferme qui s'abîme, images d'attaque des défenses). Par-dessus, la branche du jour `feat/ennemis-orientes` : les ennemis attaquent à chaque coup et reculent de dos, Garry se tourne vers sa cible. Le chat et Melda sont à l'écran depuis la v4.11 (`f05b10c`).
2. `./gradlew build`, puis `echo $?` → `0`.
3. `./gradlew lwjgl3:jar` construit `lwjgl3/build/libs/Cropa-1.0.0.jar`.
4. Une partie de contrôle, non filmée : le dernier playtest de l'équipe, le 18/11. Le chat et Melda s'affichent.
5. Windows en mode « Ne pas déranger » : aucune notification pendant la prise.
6. Paramètres Windows → Jeux → Captures : son désactivé, curseur activé (voir §2).
7. `java -jar lwjgl3/build/libs/Cropa-1.0.0.jar` : l'écran titre attend un clic, le jeu reste figé derrière. On a le temps de lancer l'enregistrement.
8. Un clic sur la **barre de titre** de la fenêtre « Cropa », pour qu'elle soit la fenêtre active (un clic dans le jeu fermerait déjà l'écran titre), puis `Win` + `Alt` + `R` : le compteur de la Game Bar apparaît. Laisser l'écran titre quelques secondes à l'image avant le premier clic.
9. `F1` n'est jamais pressé : il affiche les contours de debug.
10. À la fin, `Win` + `Alt` + `R` arrête l'enregistrement ; le fichier est dans `Vidéos\Captures`.

---

## 4. Le déroulé, moment par moment

Les vagues de [regles_du_jeu.md](../01_cadrage/regles_du_jeu.md) §10 fixent l'ordre d'arrivée des ennemis : la chauve-souris dès la nuit 1, la taupe à partir de la nuit 2, la sorcière à partir de la nuit 3. Les trois sont donc vus avant le jour 4. Une partie dure au plus 8 × (60 s + 45 s), soit 14 min, et environ 10 min avec « Lancer la nuit ».

| # | Quand | Ce qu'on fait à l'écran | Ce que la vidéo montre | Règle | Minutage |
| --- | --- | --- | --- | --- | --- |
| 1 | Lancement | Le `.jar` s'ouvre sur l'écran titre. | Le titre complet en trois lignes ; M. Chmunks, Alexis et Hugo de face, avec l'urne ; la ferme figée derrière. | §1, §9 | 00:00 |
| 2 | Cinématique de début | Un clic par image, après avoir laissé lire le texte. | Les 5 images de l'histoire (Garry et son chat, l'urne, M. Chmunks, le vol, la rançon de 10 000 pièces), avec « Cliquer pour continuer ». | §1 | 00:03 |
| 3 | Jour 1 | Lecture du HUD. | Le jour 1, le chrono de 60 s, les 250 pièces de départ, les 150 PV de la ferme. | §2, §3 | 00:40 |
| 4 | Jour 1 | Planter : un clic sur une case vide, puis le choix d'une graine. | La graine payée et posée tout de suite : l'argent baisse. | §5, §6 | 00:53 |
| 5 | Jour 1 | Acheter une défense : « Défenses », puis la catapatate (150), puis un emplacement. | La défense posée tout de suite, payée. | §5, §7 | 00:57 |
| 6 | Jour 1 | « Lancer la nuit ». | Le jour finit avant la fin du chrono. | §3 | 01:03 |
| 7 | Nuit 1 | Rien à faire : on regarde. | Le voile de la nuit ; aucun ennemi pendant 5 s ; puis les chauves-souris par la droite. La catapatate tire ; l'ennemi touché clignote en rouge ; chaque mort rapporte des pièces (l'argent monte dans le HUD). | §3, §8, §10 | 01:10 (chauves-souris), 01:31 (premier ennemi tué) |
| 8 | Dès qu'un ennemi passe les défenses | Un ennemi entre dans les 3 cases devant la ferme. | **La fourche de Garry** : assis dans son fauteuil le jour, Garry se lève à la nuit, tourné vers le champ. Sans aucune défense autour, il frappe une fois par seconde (4 dégâts par coup) un ennemi des lignes 1, 2 ou 3 : il se tourne vers lui (vers le haut, le bas, le champ, ou la ferme si l'ennemi est passé derrière lui), lève sa fourche, et l'ennemi clignote en rouge. | §9, §10 | 01:04 (Garry se lève) |
| 9 | Dès qu'un ennemi atteint la ferme | Un ennemi s'arrête devant la ferme. | L'ennemi frappe la ferme dès son arrivée, puis toutes les 5 s : à chaque coup, il prend son image d'attaque, la ferme clignote en rouge et ses PV baissent. Dans la prise, la ferme reste au-dessus de la moitié de ses PV : son image à moitié détruite (75 PV sur 150 ou moins) n'apparaît pas. | §8, §10 | 04:57 |
| 10 | Aube du jour 2 | Les ennemis restants s'en vont. | Ils fuient ; les plantes avancent d'un stade (le point de couleur change). | §3 | 01:37 |
| 11 | Jour 2 | Vendre : un clic sur une carotte mûre, puis « Vendre ». | La plante vendue à la valeur de son stade (40 pour une carotte mûre). | §5, §6 | 01:41 |
| 12 | Jour 2 | Améliorer : un clic sur la catapatate, puis « Améliorer (100) ». | Le niveau passe à N2, la durabilité revient à 100 %, la défense clignote en bleu. | §7, §10 | 01:45 |
| 13 | Nuit 2 | On regarde le champ. | **La taupe** sort sur une plante au hasard, la mange pendant 3 s (visible et attaquable), puis repart sous terre. | §8 | 02:09 |
| 14 | Nuit 3 | Trois navets sont plantés dans une même colonne, sur les lignes 1, 2 et 3. | **La sorcière** écrase les plantes de sa ligne, s'arrête devant la colonne de navets, rejoint la ligne de défense la plus proche et fuit en rebroussant chemin : elle recule **de dos**. | §8 | 03:26 |
| 15 | Une nuit, ligne 1 ; ses « meow » à tout moment | Un ennemi arrive devant la ferme sur la ligne 1. | **Le chat**, assis à côté de la ferme, dit « meow » dans une bulle au-dessus de lui pendant 2 s, au hasard : 1 chance sur 30 par seconde, soit environ une fois toutes les 30 s. Dans la prise, aucun ennemi n'arrive devant la ferme sur la ligne 1 : le chat ne s'enfuit pas (il se tournerait vers l'ouest, sans miauler), seuls ses « meow » se voient. | §9 | 01:37 |
| 16 | Jour 8, dès l'aube : le jour de Melda est tiré du jour 2 au jour 8, et dans la prise c'est le dernier | Pendant sa promenade et son arrivée, finir les achats du jour. Quand elle parle, lire chaque bulle, puis cliquer sur « Passer à la suite ». | **Melda** se promène 8 s dans la forêt, met 6 s à venir sous Garry, de dos, puis parle : ses fun facts s'écrivent mot par mot dans un cadre sombre sous la clôture du bas, avec une petite bulle à sa gauche. « Passer à la suite » reste gris tant que la bulle s'écrit. « Lancer la nuit » est gris pendant toute sa visite, et pendant qu'elle parle, aucun autre clic ne marche (ni boutique, ni champ). Après sa dernière bulle, elle repart en 6 s par le chemin de terre. Le chrono du jour continue de tourner : la nuit peut la couper. | §9 | 08:30 |
| 17 | Jours 4 à 8 | Planter, vendre, défendre, sans commentaire. | L'argent monte nuit après nuit ; les citrouilles mûres valent 1 000. | §6, §10 | à partir de 03:50 |
| 18 | Le jour où l'argent atteint 10 000, après le passage de Melda | Un clic sur « Urne, 10000 pièces » dans la boutique. | **L'urne achetée** : la victoire. | §2, §11 | 09:25 |
| 19 | Cinématique de victoire | Un clic par image. | Les 3 images : les 10 000 pièces réunies, l'urne sur la cheminée, Garry au repos. | §2 | 09:25 |
| 20 | Écran de fin | Fin de la prise sur l'écran, sans cliquer. | « Rachetée au jour N » et les boutons « Rejouer » et « Quitter ». | §2 | 09:50 |

Les moments 13 à 16 viennent dans l'ordre de la partie : la nuit de chaque ennemi est fixée par les vagues, le jour de Melda et la fuite du chat ne le sont pas. On les montre là où ils tombent.

**Le minutage** est relevé sur la vidéo de la prise du 19/11 (10 min 10 s) : l'instant où chaque moment apparaît pour la première fois. Il ne suit pas toujours l'ordre du tableau : le chat se voit dès la première aube (01:37), et le premier coup sur la ferme ne vient qu'à 04:57. Une nuit se termine dès que toute la vague est sortie et que tous les ennemis sont morts ou partis : la première aube arrive donc à 01:37, 34 s après « Lancer la nuit ».

**La visite de Melda prend presque tout son jour :** 8 s de promenade, 6 s d'arrivée, environ 30 s d'écriture pour ses 7 bulles (20 lettres par seconde), le temps de lire et de cliquer, puis 6 s de départ. Avec le jour de 60 s, il reste peu de temps pour agir : les achats se font pendant ses 14 premières secondes, avant qu'elle ne parle.

---

## 5. Les risques et le plan B

| Risque | Ce qu'on fait |
| --- | --- |
| La partie est perdue : la ferme tombe à 0 PV, ou l'aube suit la nuit 8 sans urne. | La prise ne compte pas : on relance une partie, avec une nouvelle prise. La vidéo de la défaite se garde à part (elle montre l'écran de défaite). |
| L'urne est achetée avant le jour de Melda. | On attend son passage avant d'acheter : son jour est tiré entre le 2 et le 8, donc elle passe toujours avant la dernière occasion d'acheter. |
| Aucun ennemi n'approche de la ferme : la fourche ne se voit pas. | Une seule catapatate les premières nuits : la ligne 2 est la plus faible (§7), une chauve-souris y passe et entre dans la portée de Garry. |
| Aucun ennemi n'atteint le chat sur la ligne 1. | Sa fuite se montre dès qu'elle arrive ; ses « meow » (près d'une vingtaine dans une partie de 10 min) suffisent à le montrer s'il ne fuit jamais. Le noter dans le minutage. |
| Melda arrive un jour où il reste des achats importants à faire. | Faire ces achats pendant sa promenade et son arrivée (14 s) : ensuite, plus aucun clic ne marche pendant qu'elle parle. |
| La Game Bar filme une autre fenêtre que le jeu. | Arrêter, cliquer sur la barre de titre du jeu, relancer `Win` + `Alt` + `R`. Sinon, OBS Studio et sa « Capture de fenêtre » (§2). |

**La vidéo :** https://youtu.be/kZ3hBqvgGlE (YouTube, non répertoriée). Le fichier pèse 554 Mo et GitHub refuse un fichier de plus de 100 Mo : l'équipe a décidé de mettre le lien dans ce document plutôt que le fichier dans le dépôt.
