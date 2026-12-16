# Planning

> [!NOTE]
> Version 1 du 02/11/2026, mise à jour le 03/11/2026 après la relecture de l'équipe, le 06/11/2026 après les retours sur le POC, puis le 14/11/2026 : la production finit un jour plus tôt, le J14 sert au hors MVP ; le 18/11/2026, après le mid-term : le J14 sert aux retours du jury sur le jeu, le J15 à la relecture et au push final. Jeu : UVHRAVLUDMDFJCLREVMRMDMAMP1.
> Trinôme : Axel, Yohan, Antonin. Stack : Java + libGDX, décor sous Tiled, tests JUnit 6 et JaCoCo, UML sous PlantUML.

Suivi jour après jour, il aboutit au jeu défini dans [regles_du_jeu.md](regles_du_jeu.md).

## Sommaire

- [I. Contraintes](#contraintes)
- [II. Jalons](#jalons)
- [III. Pistes de travail](#pistes-de-travail)
- [IV. Décisions prises d'avance](#décisions-prises-davance)
- [V. Planning jour par jour](#planning-jour-par-jour)
- [VI. Bilan des heures](#bilan-des-heures-par-personne)
- [VII. Heures réelles](#heures-réelles)

---

## Contraintes

- **Période :**
  - **Début :** lundi 02/11/2026 ;
  - **Fin :** vendredi 20/11/2026, soit 15 jours ouvrés, 11/11 compris (jour travaillé), week-ends non planifiés ;
  - **Échéance :** dimanche 22/11/2026.
- **Numérotation :** J1 = lundi 02/11 (fait), J2 = mardi 03/11 … J15 = vendredi 20/11.
- **Charge :** 5 h 30 par jour et par personne, soit 82 h 30 par personne. Pour les retours du 06/11, 6 h 30 au maximum : Antonin et Yohan de J6 à J10, Axel en J6 et J7.
- **Hors de ce planning :** la gestion de projet d'Axel (merges, suivi des pistes, GDD), qui s'ajoute à ses heures. Chacun remplit le GDD au fur et à mesure, au besoin ; Axel en est le propriétaire.
- **Niveau en Java :** équivalent pour les trois membres.
- **Imprévus prévus dans le planning :**
  - le 1er follow-up et un mid-terms, chacun comptant pour 1 h 30 par personne ;
  - une journée tampon le 20/11 (5 h 30), plus un dernier playtest le 18/11 ; l'équilibrage a été fait le 13-14/11 par des parties simulées.

> [!WARNING]
> Les dates du follow-up (vendredi 06/11) et du mid-terms (vendredi 13/11) sont des hypothèses, à corriger quand elles seront connues : seule la journée commune glisse, les pistes ne changent pas. La soutenance a lieu environ 4 semaines après le 02/11, date exacte non fournie.

---

## Jalons

| Jalon                   | Date                    | Contenu attendu                                                                                                                                        |
| ----------------------- | ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **M1 — POC**            | J5, ven. 06/11          | Une nuit jouable : la carte, des carottes qui poussent, une chauve-souris qui avance, la ferme qui perd des PV. Règles et UML prêts pour le follow-up. |
| **M2 — Jeu complet**    | J10, ven. 13/11         | Une partie entière jouable : 8 jours et 8 nuits, 3 ennemis, 3 défenses, boutique, victoire et défaite.                                                 |
| **M3 — Fin de la production** | J12, mar. 17/11 au soir | Le jeu des règles terminé : Melda, chat et cinématiques compris. Le J13 écrit les livrables, le J14 sert aux retours du mid-term.                        |
| **Feature freeze**      | J14, jeu. 19/11 au soir | Plus aucune nouvelle feature ensuite : uniquement des corrections et la mise à jour des documents.                                                     |
| **M4 — Rendu**          | J15, ven. 20/11         | Jeu, tests, documentation et guide d'installation poussés. Marge jusqu'au 22/11.                                                                       |

```mermaid
gantt
    title 2D Game — phases
    dateFormat YYYY-MM-DD
    excludes weekends
    section Cadrage
    Règles, UML, setup              :c1, 2026-11-02, 3d
    POC                             :c2, after c1, 2d
    Follow-up 1 (hypothèse)         :milestone, m1, 2026-11-06, 0d
    section Cœur du jeu
    Features cœur                   :f1, 2026-11-09, 4d
    Intégration du jeu complet      :f2, after f1, 1d
    Mid-terms (hypothèse)           :milestone, m2, 2026-11-13, 0d
    section Finition
    Melda, chat, cinématiques       :p1, 2026-11-16, 2d
    Fin de la production            :milestone, m3, 2026-11-17, 0d
    Livrables et dernier playtest   :p2, after p1, 1d
    Hors MVP                        :p3, after p2, 1d
    Tampon et rendu                 :p4, after p3, 1d
```

---

## Pistes de travail

Chaque piste possède ses packages et a un seul propriétaire : deux pistes ne modifient jamais le même fichier.

| Piste                     | Propriétaire | Contenu (modèle + sa partie de l'affichage)                                                                                                                                                                                            |
| ------------------------- | ------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **A — Monde et cycle**    | **Antonin**  | Projet Gradle et CI, carte Tiled, game loop, jour et nuit (pattern State), chronos, plateau 3 × 5, plantes (données par type), argent, boutique (modèle), victoire et défaite, Melda (modèle)                                          |
| **B — Ennemis et vagues** | **Yohan**    | Choix des sprites et licences, diagrammes de séquence, hiérarchie `Enemy`, déplacements et déviations (pattern Strategy), taupe, sorcière, chauve-souris, table des vagues (pattern Factory), PV de la ferme, fourche du fermier, chat |
| **C — Défenses et HUD**   | **Axel**     | Diagramme de classes, classe abstraite `Defense`, catapatate, épouvantail, ronce, durabilité et « Améliorer », écran de jeu libGDX, HUD, interface de la boutique, bulles de Melda, écrans et cinématiques, README                     |

---

## Décisions prises d'avance

### Projet

- **JDK 21 (Temurin) pour les trois**, la version recommandée dans [choix_techniques.md](choix_techniques.md) : installé et vérifié avec gdx-liftoff au J2 par chacun.
- **Package racine `com.cropa`**, modules `core` (le jeu) et `lwjgl3` (le lancement), générés par gdx-liftoff au J3.
- **Aucun import de libGDX dans `com.cropa.model`**, pour tester le modèle avec JUnit sans fenêtre.
- **Dans la vue, libGDX reste dans `com.cropa.view.gdx`** (`view/world` et `view/enemy` y passent au J6) : les renderers dessinent sur l'interface `Canvas`. La frontière est un package, pas un module Gradle.
- **Le hasard et le temps sont injectés** (un `java.util.Random` et le temps écoulé passés en paramètre) : les tests fixent la graine et le temps, donc ils ne dépendent jamais du hasard.
- **Tests unitaires dès le départ, en TDD** : le test s'écrit avant le code (voir [bonnes_pratiques.md](bonnes_pratiques.md)).

### Relecture du 03/11

- **GitHub Projects :** se renseigner, pour savoir s'il remplace ou complète le Trello.
- **Tableur d'équilibrage :** un fichier Excel qui reprend toutes les variables de [regles_du_jeu.md](regles_du_jeu.md) §10, pour les régler avant de les reporter dans les classes `*Config`.
- **Idiomes Java, design patterns et TDD :** règles écrites dans [bonnes_pratiques.md](bonnes_pratiques.md).
- **Hors scope, bonus et questions pour plus tard :** rangés dans [hors_mvp.md](hors_mvp.md).

### Retours du 06/11 sur le POC

Les retours demandent plus d'abstraction et moins de relations. Les durées sont des estimations, pas des mesures.

| Lot                  | Quoi                                                                                                                             | Antonin     | Yohan       | Axel        |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------- | ----------- | ----------- | ----------- |
| **L2 interfaces**    | `Damageable`, `Updatable`, `Flyable` / `Walker`, `Occupant.onCrossedBy`, `spriteKey()` : un comportement, jamais un test de type | 1 h 30      | 2 h         | 30 min      |
| **L3 encapsulation** | Champs privés, vues en lecture seule (`FieldView`, `EnemyView`) pour la vue                                                      | 45 min      | 30 min      | 15 min      |
| **L4 libGDX**        | `WorldRenderer` et `EnemyRenderer` sur `Canvas`                                                                                  | 1 h 30      | 1 h 30      | fait (v2.5) |
| **L5 doublons**      | Une seule taille de plateau, configs injectées, `EnemyConfig` en tables, un seul parcours des cases                              | 1 h         | 1 h         | fait (v2.5) |
| **L6 noms**          | `GameSession`, `model.world.Farm`, `cellsToFarm`, lignes                                                                         | fait (v2.3) | fait (v2.3) | fait (v2.3) |
| **L7 relations**     | Moins de flèches dans le code, puis une vue d'ensemble et un diagramme par package                                               | 1 h         | 30 min      | 1 h         |
| **Total**            |                                                                                                                                  | **5 h 45**  | **5 h 30**  | **1 h 45**  |

- **Le J6 commence par L2, L3 et L4,** pour que personne n'écrive les nouveaux ennemis sur l'ancien modèle.
- **Le retard pris sur les features au J6 est rattrapé fin J9,** avec l'heure ajoutée de J7, J8 et J9. L5 et L7 se font sur J10 et J11.
- **M2 reste au 13/11, et le tampon du J15 reste entier.**

### Packages et fichiers : qui écrit quoi

| Chemin                                                             | Propriétaire                     | Contenu                                                                                                                                                                                |
| ------------------------------------------------------------------ | -------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `core/src/main/java/com/cropa/model/world/`                        | Antonin                          | `Occupant`, `Board`, `Cell`, `CropType`, `Crop`, `CropConfig`, `Farm`                                                                                                                  |
| `core/src/main/java/com/cropa/model/economy/`                      | Antonin                          | `Wallet`, `Shop`                                                                                                                                                                       |
| `core/src/main/java/com/cropa/model/game/`                         | Antonin                          | `GameConfig`, `GameResult`, `GameListener`, `PhaseState`, états `DayState` / `NightState`, `DayNightCycle`, `GameSession`, `Melda`                                                     |
| `core/src/main/java/com/cropa/model/enemy/`                        | Yohan                            | `EnemyType`, `Enemy`, `LaneEnemy`, `Mole`, `Bat`, `Witch`, `MoveStrategy`, `DeviateStrategy`, `EnemyFactory`, `SpawnEntry`, `WaveTable`, `WaveSpawner`, `EnemyConfig`, `Farmer`, `Cat` |
| `core/src/main/java/com/cropa/model/defense/`                      | Axel                             | `Defense`, `Durability`, `DefenseType`, `Catapatate`, `Scarecrow`, `Bramble`, `SlotSide`, `DefenseSlot`, `DefenseSlots`, `DefenseOffer`, `DefenseConfig`                               |
| `core/src/main/java/com/cropa/CropaGame.java`                      | Axel                             | Classe principale, générée par Antonin au J3 sous ce nom, puis confiée à Axel                                                                                                          |
| `core/src/main/java/com/cropa/view/`                               | Axel                             | `Canvas`, `Bounds`, `Point`, `SpriteCatalog`, `BoardLayout`, `FarmRenderer`, `OutlineRenderer`, HUD, boutique, écrans, cinématiques                                                    |
| `core/src/main/java/com/cropa/view/gdx/`                           | Axel                             | Tout ce qui dépend de libGDX : `GameScreen`, `GdxCanvas`, `TiledLayoutReader`                                                                                                          |
| `core/src/main/java/com/cropa/view/world/`                         | Antonin                          | Affichage de la carte et des plantes                                                                                                                                                   |
| `core/src/main/java/com/cropa/view/enemy/`                         | Yohan                            | Affichage des ennemis, du fermier et du chat                                                                                                                                           |
| `core/src/test/java/com/cropa/…`                                   | le propriétaire du package testé | Les tests suivent les packages du code                                                                                                                                                 |
| `build.gradle`, `settings.gradle`, `gradle/`, `.github/workflows/` | Antonin                          | Construction et CI                                                                                                                                                                     |
| `lwjgl3/`                                                          | Antonin                          | Lancement sur ordinateur                                                                                                                                                               |
| `assets/maps/`                                                     | Antonin                          | Carte Tiled et tilesets                                                                                                                                                                |
| `assets/` (hors `maps/` et `cinematics/`)                          | Yohan                            | Images des packs, `assets/licences.md`                                                                                                                                                 |
| `assets/cinematics/`                                               | Axel                             | Images des cinématiques, générées par IA                                                                                                                                               |
| `docs/02_uml/classes.puml`                                         | Axel                             | Diagramme de classes                                                                                                                                                                   |
| `docs/02_uml/sequence_*.puml`                                      | Yohan                            | Diagrammes de séquence                                                                                                                                                                 |
| `docs/01_cadrage/`, `README.md`                                    | Axel                             | Cadrage, planning, README                                                                                                                                                              |
| `docs/03_gdd/game-design-document.md`                              | Axel                             | GDD, rempli par chacun au besoin                                                                                                                                                       |
| `docs/04_poc/POC.md`                                               | Axel                             | README du POC                                                                                                                                                                          |
| `docs/06_conception/architecture.md`                               | Antonin                          | Document d'architecture (J13)                                                                                                                                                          |
| `docs/06_conception/preuve_jouabilite.md`                          | Yohan                            | Preuve de jouabilité (J13)                                                                                                                                                             |
| `docs/01_cadrage/usage_IA.md`                                     | Axel ; chacun écrit sa partie    | Usage de l'IA (J14) |
| `core/src/main/java/com/cropa/view/Tutorial.java`                  | Antonin                          | Tutoriel (J14), branché dans `GameScreen` avec l'accord d'Axel |

Un besoin dans le fichier d'un autre (une méthode de plus, une dépendance Gradle) se demande à son propriétaire, qui l'ajoute sur sa branche. Personne ne modifie le fichier d'un autre, même pour une ligne.

### Contrats entre pistes

Les signatures sont fixées dans `docs/02_uml/classes.puml` au J2. Après le J2, une signature de frontière ne change que si Axel modifie le diagramme, et les deux pistes concernées le savent le jour même.

| Contrat                                                               | Fourni par   | Utilisé par | Rôle                                                                                                                                                                                                                                            |
| --------------------------------------------------------------------- | ------------ | ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Occupant`                                                            | A            | B, C        | Ce qui occupe une case : une plante ou une défense posée sur le champ (épouvantail, ronce). `onCrossedBy`, `onBittenByMole`, `spriteKey` : le comportement est dans l'occupant                                                                  |
| `Board` / `Cell`                                                      | A            | B, C        | Les 15 cases, leurs lignes et colonnes, ce qui les occupe                                                                                                                                                                                       |
| `Wallet`                                                              | A            | B, C        | Ajouter (vente, prime) ou dépenser des pièces                                                                                                                                                                                                   |
| `GameListener`                                                        | A            | C           | Les événements que le HUD écoute (argent, PV, nuit, victoire, défaite) : pattern Observer                                                                                                                                                       |
| `Enemy`                                                               | B            | C           | PV, ligne, cases restantes, dégâts reçus, `isTargetable()` (faux pour une taupe sous terre), `spriteKey()`. Voler ou marcher est un comportement (`Flyable`, `Walker`), jamais un test ; une défense attaque un `Enemy` sans connaître son type |
| `Defense`                                                             | C            | B           | Usure (`wear`), niveau, destruction à 0 %. Une défense posée sur le champ réagit par `onCrossedBy(Damageable)` quand un ennemi entre sur sa case ; un ennemi abîme une `Defense` sans connaître son type                                        |
| `Damageable`                                                          | A            | B, C        | Ce qui peut recevoir des dégâts : un ennemi, la ferme                                                                                                                                                                                           |
| `Canvas`, `SpriteCatalog`                                             | C            | A, B        | Dessiner sans libGDX ; une clé de sprite donne un fichier                                                                                                                                                                                       |
| Articles de défense de la boutique                                    | C            | A           | Prix et création d'une défense, fournis par C : la boutique ne connaît pas les classes de défense                                                                                                                                               |
| `*Config` (`CropConfig`, `EnemyConfig`, `DefenseConfig`, `WaveTable`) | chaque piste | tous        | Tous les chiffres d'équilibrage, une classe par piste : réglage en playtest sans toucher à la logique                                                                                                                                           |

### Contrat de la carte Tiled

Antonin adapte `assets/maps/map_v1.tmx` au plateau des règles au J3. Elle garde ses calques de tuiles et reçoit trois calques d'objets, que l'affichage lit au lieu de positions écrites en dur :

- **`cells`** : 15 rectangles nommés `r1c1` à `r3c5` (ligne puis colonne) ;
- **`slots`** : 10 rectangles nommés `top1` à `top5` et `bottom1` à `bottom5` ;
- **`spots`** : 3 points nommés `farm`, `farmer`, `cat`.

### Git au quotidien

- **Une branche par personne et par jour**, nommée dans sa fiche du jour (`feat/<sujet>`), créée depuis `main` à jour.
- **Avant 17 h**, chacun lance `./gradlew build` (tests compris), pousse sa branche, et prévient Axel.
- **Le soir, Axel merge dans l'ordre A, B, C**, un merge et un push par branche, selon [bonnes_pratiques.md](bonnes_pratiques.md) (`--no-ff`, version `vX.Y`). Le lendemain matin, chacun part du `main` du soir.
- **v1.0 est le premier merge qui contient du code** : le projet libGDX d'Antonin, au J3. Depuis, tout merge sur `main` prend une version, documents et images compris.

---

## Planning jour par jour

Toutes les durées sont données par personne. Un jour compte 5 h 30, et 6 h 30 au maximum pour les retours du 06/11. Le détail de chaque journée (branche, attendus, fichiers, dépendances, questions du jury, « je révise ») est dans la fiche du jour de chacun, écrite et envoyée par Axel la veille.

### Semaine 1 : cadrage et POC

| Jour              | Tous                                                                                         | A — Antonin                                                                                             | B — Yohan                                                                                                | C — Axel                                                                                                                                           |
| ----------------- | -------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| **J1 lun. 02/11** | 5 h 30 : présentation du prof, idée du jeu, règles v1 (fait)                                 | —                                                                                                       | —                                                                                                        | —                                                                                                                                                  |
| **J2 mar. 03/11** | 1 h : relecture des règles et du planning<br>3 h 30 : diagramme de classes PlantUML ensemble | 1 h : images manquantes de la carte, JDK 21                                                             | 1 h : licences des packs, JDK 21                                                                         | 1 h : JDK 21, PlantUML, anciennes branches supprimées (rangement et cadrage sur `main` depuis le 02/11 au soir)                                    |
| **J3 mer. 04/11** | —                                                                                            | 3 h : projet gdx-liftoff, Gradle, JUnit 6, JaCoCo, CI (v1.0)<br>2 h 30 : carte Tiled adaptée au plateau | 2 h 30 : sprites choisis pour chaque élément du jeu<br>3 h : diagrammes de séquence (une nuit, un achat) | 2 h 30 : diagramme de classes mis au propre (packages, stéréotypes des patterns)<br>3 h : `CropaGame` et `GameScreen` vides qui affichent la carte |
| **J4 jeu. 05/11** | —                                                                                            | 5 h 30 : plateau, `Occupant`, `Crop`, pousse par nuit, tests                                            | 5 h 30 : `Enemy` de base, chauve-souris qui avance sur une ligne, PV de la ferme, tests                  | 5 h 30 : affichage des cases et des sprites depuis la carte, HUD minimal                                                                           |
| **J5 ven. 06/11** | 1 h 30 : **follow-up 1** (hypothèse)<br>4 h : intégration du POC (M1)                        | plantes dans la nuit du POC                                                                             | chauve-souris et ferme dans la nuit du POC                                                               | `GameScreen` du POC, README v0                                                                                                                     |

### Semaine 2 : cœur du jeu

| Jour               | Tous                                                                               | A — Antonin                                                                                                                                                                       | B — Yohan                                                                           | C — Axel                                                                                                                                                                                                                                                            |
| ------------------ | ---------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **J6 lun. 09/11**  | —                                                                                  | 3 h 45 : L2, L3, L4<br>Puis jour et nuit (State), chronos 60 s / 45 s, « Lancer la nuit », actions permises le jour et interdites la nuit (ni récolter, ni améliorer, ni acheter) | 4 h : L2, L3, L4<br>Puis sorcière, déviation devant le navet et l'ail, fuite        | 45 min : L2, L3<br>5 h 30 : `Defense`, catapatate, ciblage à portée, ligne 2                                                                                                                                                                                        |
| **J7 mar. 10/11**  | —                                                                                  | 5 h 30 : `Wallet`, vente immédiate par stade, événements (Observer)                                                                                                               | 5 h 30 : taupe (sous terre, visible 3 s, 11 s d'attente, 3 repas, `Random` injecté) | 1 h : L7<br>5 h 30 : durabilité, « Améliorer » (clic sur une défense, puis bouton « Améliorer »), destruction à 0 %                                                                                                                                                 |
| **J8 mer. 11/11**  | —                                                                                  | 5 h 30 : boutique (achat le jour, consultation la nuit), plantation case puis graine                                                                                              | 5 h 30 : table des 8 vagues, Factory, fuite au lever du jour                        | 5 h 30 : épouvantail (croix), ronce                                                                                                                                                                                                                                 |
| **J9 jeu. 12/11**  | —                                                                                  | 5 h 30 : victoire (urne), défaites (0 PV, aube après la nuit 8)                                                                                                                   | 5 h 30 : fourche du fermier, primes, usure des défenses par les ennemis             | 5 h 30 : interface de la boutique et du choix de graine, achat d'une défense posée tout de suite (clic dans la boutique, puis sur un emplacement, ou sur une case pour l'épouvantail), récolte (clic sur une plante), HUD complet avec le bouton « Lancer la nuit » |
| **J10 ven. 13/11** | 1 h 30 : **mid-terms** (hypothèse)<br>4 h : intégration d'une partie complète (M2) | cycle et boutique dans la partie<br>1 h : L5                                                                                                                                      | vagues et ennemis dans la partie<br>1 h : L5                                        | écran de jeu complet                                                                                                                                                                                                                                                |

### Semaine 3 : finition et livrables

| Jour               | Tous                                                  | A — Antonin                                                                             | B — Yohan                                                                                  | C — Axel                                                                                                 |
| ------------------ | ----------------------------------------------------- | --------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------- |
| **J11 lun. 16/11** | —                                                     | 3 h 45 : Melda côté modèle (jours 2 à 8, une fois, `Random` injecté), dans la partie, tests<br>1 h : L7<br>45 min : tests manquants de `model/economy` | 3 h : chat, dans la partie, tests, couverture des ennemis, L7<br>30 min : Javadoc de `model/enemy`<br>2 h : diagrammes de séquence finaux | 30 min : fun facts de Melda<br>2 h 15 : cinématiques de début et de victoire<br>30 min : diagramme de classes<br>2 h : `.jar` exécutable |
| **J12 mar. 17/11** | Le soir : **fin de la production (M3)**               | 5 h 30 : couverture JaCoCo, tests manquants, début du document d'architecture           | 5 h 30 : Javadoc complète, préparation de la preuve de jouabilité                          | 2 h : bulles de Melda, chat à l'écran<br>3 h 30 : guide d'installation testé sur une autre machine      |
| **J13 mer. 18/11** | 1 h : dernier playtest                                | 4 h 30 : document d'architecture (choix et patterns justifiés)                          | 4 h 30 : preuve de jouabilité (enregistrement d'une partie), diagrammes de séquence relus  | 4 h 30 : diagramme de classes final, fidèle au code ; README final, hors scope                           |
| **J14 jeu. 19/11** | Le soir : fusions, feature freeze ; présentation refaite par Axel | 3 h : tutoriel (`view/Tutorial.java`)<br>1 h 30 : démo rapide de la défaite et des fonctionnalités (branche jamais fusionnée)<br>1 h : sa partie de `usage_IA.md` | 2 h 30 : ennemis qui se retournent, vieux Garry tourné vers sa cible<br>1 h 30 : démo rapide de la victoire et de la stratégie (branche jamais fusionnée)<br>1 h : vidéo de la preuve de jouabilité<br>30 min : sa partie de `usage_IA.md` | Fait le 18/11 au soir : niveau des défenses, valeur des récoltes, ferme selon ses PV, liste des défenses sur un emplacement vide, images d'attaque, « Retirer » pour l'épouvantail et la catapatate, `usage_IA.md`<br>Jeudi : documents, présentation |
| **J15 ven. 20/11** | Relecture, dernières corrections, push final (M4) | — | — | — |

Mise à jour du 18/11 : après le mid-term, le J14 reprend les retours du jury sur le jeu (niveau des défenses, valeur des récoltes, ferme abîmée, liste des défenses sur un emplacement, images d'attaque, ennemis et vieux Garry orientés, tutoriel) et les démos rapides de la présentation ; le J15 sert à la relecture et au push final.

Mise à jour du 14/11 : l'écran titre, les écrans de victoire et de défaite (J10) et l'équilibrage (parties simulées, 13-14/11) sont déjà faits. Chacun garde ses 5 h 30 par jour, la production finit le J12 au soir au lieu du J13, et les livrables du J14 passent au J13. Mesuré le 14/11 sur la v4.5 : le modèle est couvert à 98-100 % des branches, et la Javadoc de `model/enemy` n'a plus que 4 avertissements ; le contenu du J12 d'Antonin et de Yohan sera précisé dans leur fiche.

---

## Bilan des heures (par personne)

| Poste                                                  | Heures                              |
| ------------------------------------------------------ | ----------------------------------- |
| Cadrage et conception (J1 à J3)                        | 16 h 30                             |
| Développement et intégration (J4 à J11, hors réunions) | 41 h                                |
| Follow-up et mid-terms                                 | 3 h                                 |
| Playtest, équilibrage, livrables (J12 à J14)           | 16 h 30                             |
| Tampon (J15)                                           | 5 h 30                              |
| **Total prévu au départ**                              | **82 h 30**                         |
| Retours du 06/11, ajoutés                              | Antonin et Yohan + 5 h ; Axel + 2 h |

Depuis le 14/11, le même total se répartit autrement : production jusqu'au J12, livrables et dernier playtest au J13, hors MVP au J14, tampon au J15. Depuis le 18/11 : retours du mid-term au J14, relecture et push final au J15.

> [!TIP]
> Si une piste prend du retard, l'ordre de sacrifice suit le scope : les cinématiques et le chat d'abord, puis Melda, puis l'épouvantail. Le POC (une nuit, la ferme, les plantes, un ennemi) ne se sacrifie jamais. Chaque fiche du jour dit aussi ce qu'on laisse si la journée déborde.

---

## Heures réelles

| Semaine          | Axel | Yohan | Antonin |
| ---------------- | ---- | ----- | ------- |
| S1 (02 au 06/11) |      |       |         |
| S2 (09 au 13/11) |      |       |         |
| S3 (16 au 20/11) |      |       |         |
