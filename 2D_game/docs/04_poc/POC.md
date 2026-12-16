# Un vieil homme riche a volé l'urne de ma défunte femme, je compte la racheter en vendant mes récoltes mais des monstres attaquent ma plantation. 1

> [!NOTE]
> README v0 du 06/11/2026, écrit pour la preuve de concept (POC).

Abrégé **UVHRAVLUDMDFJCLREVMRMDMAMP1**. Long et absurde, c'est voulu. Le dépôt et le code s'appellent **Cropa**.

## Le jeu

Un farm simulator le jour, un tower defense la nuit, en vue top-down sur un écran fixe, écrit en Java avec libGDX. Le joueur aide le vieux Garry à cultiver et à défendre sa ferme, pour réunir les 10 000 pièces qui lui permettront de racheter l'urne de sa défunte femme à M. Chmunks.

## Ce que montre le POC

Une seule nuit de 45 s, qui se lance toute seule :

- la carte, la ferme, le vieux Garry et le chat ;
- deux carottes, qui poussent d'un stade à l'aube ;
- une chauve-souris, qui part de la droite sur la ligne 2 et arrive devant la ferme ;
- la ferme, qui passe de 100 à 85 PV en 3 coups : le HUD affiche 95, 90, puis 85 ;
- à l'aube, la chauve-souris fuit. Ensuite, plus rien ne bouge : ferme la fenêtre pour quitter.

**F1** affiche ou masque les contours des cases et des emplacements de défense.

Pas encore dans le POC : le jour, l'argent et la boutique, les défenses, les autres ennemis et plantes, la victoire et la défaite.

## Lancer et tester

Il faut un **JDK 21**. Gradle n'a pas besoin d'être installé : le dépôt fournit `gradlew`.

| But | Commande |
| ---------------------- | ---------------------- |
| Lancer le jeu | `./gradlew lwjgl3:run` |
| Compiler et tester | `./gradlew build` |

`./gradlew build` n'affiche rien quand tout va bien : `echo $?` doit alors afficher `0`.

Les rapports sont dans `core/build/reports/` : `tests/test/index.html` pour les tests, `jacoco/test/html/index.html` pour la couverture.

## Les documents

| Sujet | Fichier |
| ---------------------- | --------------------------------------------------- |
| Règles du jeu | [regles_du_jeu.md](../01_cadrage/regles_du_jeu.md) |
| Planning | [planning.md](../01_cadrage/planning.md) |
| Choix techniques | [choix_techniques.md](../01_cadrage/choix_techniques.md) |
| Bonnes pratiques | [bonnes_pratiques.md](../01_cadrage/bonnes_pratiques.md) |
| Hors MVP | [hors_mvp.md](../01_cadrage/hors_mvp.md) |
| Diagramme de classes | [classes.puml](../02_uml/classes.puml) |
| Diagrammes de séquence | [sequence_nuit.puml](../02_uml/sequence_nuit.puml), [sequence_achat.puml](../02_uml/sequence_achat.puml) |

## L'équipe

| Piste | Qui | Périmètre |
| ---------------------- | ------- | ------------------------------------------------------------------------------------------------------- |
| **A — Monde et cycle** | Antonin | Projet Gradle et CI, carte Tiled, game loop, jour et nuit, plateau, plantes, argent, boutique, victoire et défaite, Melda |
| **B — Ennemis et vagues** | Yohan | Sprites et licences, diagrammes de séquence, ennemis, déplacements, vagues, ferme, fermier, chat |
| **C — Défenses et HUD** | Axel | Diagramme de classes, défenses, durabilité et « Améliorer », écran de jeu, HUD, boutique et Melda à l'écran, écrans et cinématiques, README |
