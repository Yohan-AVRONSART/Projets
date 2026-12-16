# Architecture

Cropa sépare les règles du jeu de leur affichage : le modèle calcule, la vue dessine, et une seule couche
parle à libGDX. **Ce découpage permet de tester le modèle et la vue sans ouvrir de fenêtre, et de changer de
bibliothèque graphique en réécrivant cette seule couche.**

## Plan

1. [Les packages et leurs dépendances](#1-les-packages-et-leurs-dépendances)
2. [Les patterns de conception](#2-les-patterns-de-conception)
3. [La couverture des tests](#3-la-couverture-des-tests)
4. [Les choix justifiés](#4-les-choix-justifiés)

---

## 1. Les packages et leurs dépendances

| Package                                          | Rôle                               | Classes principales                                                           | Dépend de                                                                 |
| ------------------------------------------------ | ---------------------------------- | ----------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| `com.cropa.model.world`                          | Le plateau : cases, plantes, ferme | `Board`, `Cell`, `Crop`, `Farm`                                               | —                                                                         |
| `com.cropa.model.economy`                        | L'argent et la boutique            | `Wallet`, `Shop`                                                              | `model.world`, `model.defense`, `model.game`                              |
| `com.cropa.model.enemy`                          | Les ennemis et les vagues          | `Enemy`, `WaveSpawner`, `EnemyFactory`                                        | `model.world`                                                             |
| `com.cropa.model.defense`                        | Les défenses et leurs emplacements | `Defense`, `Catapatate`, `Scarecrow`, `Bramble`, `DefenseSlots`               | `model.world`, `model.enemy`                                              |
| `com.cropa.model.game`                           | La partie : jour, nuit, fin        | `GameSession`, `DayNightCycle`, `DayState`, `NightState`, `Melda`             | `model.world`, `model.enemy`, `model.defense`, `model.economy`            |
| `com.cropa.view` (et `view.enemy`, `view.world`) | Ce qu'on dessine, et les clics     | `Canvas`, `Hud`, `ShopWindow`, `EndScene`, `MeldaRenderer`, `OutlineRenderer` | `model.world`, `model.defense`, `model.game`, `model.enemy`               |
| `com.cropa.view.gdx`                             | Le seul pont vers libGDX           | `GameScreen`, `GdxCanvas`, `TiledLayoutReader`                                | `view`, `view.world`, `view.enemy`, `model.game`, `model.defense`, libGDX |
| `com.cropa`                                      | Le point d'entrée du jeu           | `CropaGame`                                                                   | `view.gdx`, `model.game`, libGDX                                          |
| module `lwjgl3`                                  | Le lancement sur ordinateur        | `Lwjgl3Launcher`                                                              | `com.cropa`, libGDX                                                       |

Le diagramme `docs/02_uml/vue_ensemble.puml` montre ces dépendances : une flèche par import réel.

Un seul aller-retour existe entre deux packages du modèle : `model.game` crée la boutique (`Shop`, `Wallet`),
et `Shop` lit le prix de l'urne dans `GameConfig`, qui est dans `model.game`.

### La règle de dépendance

Les dépendances vont dans un seul sens : `view.gdx` → `view` → `model`.

- **`model` n'importe rien de libGDX ni de la vue.** Les règles (dégâts, vagues, argent, jour et nuit) sont du
  Java pur.
- **`view` dessine à travers l'interface `Canvas`, sans libGDX.** `Hud`, `ShopWindow` ou `EndScene` appellent
  `canvas.drawText(...)` ou `canvas.drawOutline(...)`, sans savoir qui dessine vraiment.
- **`view.gdx` est la seule partie qui parle à libGDX.** `GdxCanvas` implémente `Canvas` avec un `SpriteBatch`
  ; `GameScreen.render(delta)`, appelé par libGDX à chaque image, fait avancer le modèle
  (`session.update(delta)`) puis dessine la vue, et transmet les clics.

La vue apprend ce qui change dans le modèle de deux façons : elle lit l'état à chaque image
(`session.getBoard()`, `session.getWallet()`, `session.getMelda()`, `session.getCat()`), ou elle écoute les
événements de `GameListener` (`Hud` et `EndScene`). Le modèle ne connaît que l'interface `GameListener`,
jamais une classe de la vue.

Melda et le chat passent par la première façon, sans aucun événement. `GameScreen` donne `session.getMelda()`
à `MeldaRenderer` et `session.getCat()` à `FarmRenderer` à chaque image. `MeldaRenderer` dessine la marche de
Melda, sa petite bulle et son dialogue. Pendant qu'elle parle, il prend tous les clics (`handleClick`) : le
joueur ne peut que cliquer sur « Passer à la suite ». Melda arrive le jour de sa visite et repart sans que le
modèle prévienne la vue : la vue lit sa phase (`Melda.Phase`) et l'avancement de sa marche
(`getWalkProgress()`).

**Pourquoi :**

- **Tester sans fenêtre.** JUnit crée un `GameSession` et joue une nuit entière en appelant `update(delta)` :
  aucune fenêtre, aucune carte graphique. Les tests de la vue dessinent sur un `RecordingCanvas`, un faux
  `Canvas` qui note chaque appel en texte : `ShopWindowTest` vérifie qu'une ligne est grise, `EndSceneTest`
  qu'une phrase est écrite.
- **Changer de bibliothèque sans toucher aux règles ni au dessin.** Passer à JavaFX demanderait de réécrire la
  couche libGDX : un nouveau `Canvas`, un nouvel écran, le lecteur de carte, le point d'entrée et le lanceur.
  Ni le modèle ni la vue ne changeraient.
- **Ajouter du contenu sans toucher au reste.** Un nouvel ennemi demande une sous-classe d'`Enemy`, une valeur
  d'`EnemyType`, un `case` dans `EnemyFactory`, ses chiffres dans `EnemyConfig` et `WaveTable`, et ses images
  dans `SpriteCatalog` : ni les autres ennemis ni `EnemyRenderer` ne changent.

---

## 2. Les patterns de conception

Quatre patterns sont marqués par un stéréotype dans `docs/02_uml/classes.puml`. Chacun règle un problème
précis de Cropa ; aucun n'est là « pour faire un pattern ».

| Pattern  | Classes                                                  | Problème réglé                                                      |
| -------- | -------------------------------------------------------- | ------------------------------------------------------------------- |
| State    | `PhaseState`, `DayState`, `NightState` (`DayNightCycle`) | Le jeu change de règles entre le jour et la nuit                    |
| Observer | `GameListener`, `Hud`, `EndScene` (`GameSession`)        | La vue doit apprendre ce qui change sans que le modèle la connaisse |
| Strategy | `MoveStrategy`, `DeviateStrategy` (`LaneEnemy`)          | La façon de choisir sa ligne varie d'un ennemi à l'autre            |
| Factory  | `EnemyFactory` (`WaveSpawner`)                           | Créer le bon ennemi à partir de son type, en un seul endroit        |

### State : le jour et la nuit

**Le problème.** Le jour, le joueur achète, plante et améliore ; la nuit, il ne peut plus agir, les vagues
arrivent, et la nuit peut finir avant son chrono si tous les ennemis sont morts ou enfuis. À l'aube, les
plantes poussent et Melda peut venir.

**La solution.** `DayNightCycle` garde la phase en cours dans un champ `PhaseState current` et lui délègue
tout ce qui en dépend : `enter(session)` au début de la phase, `update(session, delta)` à chaque image,
`canAct()` avant un achat, `isOver(session)` pour finir plus tôt. Changer de phase, c'est mettre l'autre objet
dans le champ (`startDay`, `startNight`).

- `DayState` : `enter` fait l'aube (`session.dawn()`, puis Melda si c'est son jour) ; `canAct()` rend `true`.
- `NightState` : `enter` renvoie Melda et lance la vague de la nuit ; `update` fait apparaître les ennemis ;
  `isOver` est vrai quand la vague est finie et que chaque ennemi est mort ou enfui ; `canAct()` rend `false`.

**Sans le pattern.** `DayNightCycle` se remplirait de `if (night)` : dans `update`, au changement de phase,
dans la fin de phase et dans `canAct()`, avec le code des deux phases mêlé dans la même classe. Une troisième
phase (un crépuscule, par exemple) obligerait à retrouver et modifier tous ces `if`. Avec State, ce serait une
classe de plus. `isNight()` reste pour ce qui regarde la phase de l'extérieur : le voile de la nuit, les
événements `onDayStarted` / `onNightStarted`, et `GameSession` qui repère l'aube après la dernière nuit pour
régler la partie. Ce que la phase change dans le jeu (agir, l'aube, les vagues, la fin de phase) ne passe
jamais par un `if`.

### Observer : le modèle prévient la vue sans la connaître

**Le problème.** Le HUD affiche l'argent, la vie de la ferme, le chrono et le numéro du jour ; l'écran de fin
doit savoir quand la partie se termine et comment. Mais `model` ne doit rien importer de `view` (section 1).

**La solution.** `GameSession` garde une liste de `GameListener` et les appelle quand une valeur change :
`onMoneyChanged`, `onFarmHealthChanged`, `onDayStarted`, `onNightStarted`, `onTimerChanged`, `onGameOver`.
`Hud` et `EndScene` implémentent cette interface, et `GameScreen` les abonne avec `session.addListener(...)`.
La session compare chaque valeur avec la dernière envoyée : elle ne prévient que de ce qui a changé, à la fin
de l'image, une fois les valeurs définitives. `onGameOver` est une méthode `default` : un abonné que la fin de
partie n'intéresse pas n'a rien à écrire.

**Sans le pattern.** `GameSession` appellerait `hud.setMoney(...)` directement : le modèle importerait la vue,
ne se testerait plus sans elle, et chaque nouvel écran (statistiques, fin de partie) obligerait à modifier
`GameSession`. Avec Observer, `GameSessionTest` abonne un faux `GameListener` pour vérifier les événements, et
un nouvel écran est une classe de plus.

### Strategy : comment un ennemi choisit sa ligne

**Le problème.** La sorcière et la chauve-souris avancent ligne par ligne vers la ferme et contournent une
plante qui les bloque : le navet pour la sorcière, l'ail pour la chauve-souris. La règle de contournement
(aller sur la ligne libre la plus proche, au hasard en cas d'égalité, fuir si les trois lignes sont bloquées)
ne doit pas être écrite deux fois, ni mêlée au code qui fait marcher l'ennemi.

**La solution.** `LaneEnemy` reçoit une `MoveStrategy` à sa création et lui demande
`nextRow(row, column, board, random)` avant chaque colonne, sans savoir laquelle il tient. `DeviateStrategy`
porte la règle de contournement ; elle reçoit la plante qui bloque : `new DeviateStrategy(CropType.TURNIP)`
pour `Witch`, `new DeviateStrategy(CropType.GARLIC)` pour `Bat`. Le `Random` est passé de l'extérieur, donc un
test fixe les tirages.

**Sans le pattern.** La règle serait dans `LaneEnemy`, avec un `if` sur le type d'ennemi pour savoir quelle
plante le bloque, ou recopiée dans `Witch` et dans `Bat`. Un ennemi qui ne dévie jamais, ou qui zigzague,
obligerait à modifier `LaneEnemy`. Avec Strategy, c'est une nouvelle classe qui implémente `MoveStrategy`, et
`DeviateStrategyTest` teste la règle seule, sur un plateau préparé.

### Factory : créer le bon ennemi

**Le problème.** Une vague n'est qu'une liste de `SpawnEntry` : un type, une ligne et un délai (« une sorcière
sur la ligne 2, 12 s après le début de la vague »). Pour créer l'objet, il faut connaître la classe (`Mole`,
`Bat`, `Witch`) et lui passer le plateau, la ferme, les réglages, les défenses qu'il use en fuyant, et le
`Random` partagé.

**La solution.** `EnemyFactory` reçoit une fois pour toutes ce qui ne change pas d'un ennemi à l'autre
(plateau, ferme, `EnemyConfig`, `DefenseLine`, `Random`), et `create(type, row)` transforme un `EnemyType` en
objet avec un `switch` sans `default`. `WaveSpawner` ne fait que lui demander l'ennemi au bon moment : il
n'écrit jamais `new Witch(...)` et ne voit ni le plateau ni la ferme. C'est le seul endroit du jeu qui appelle
ces constructeurs.

**Sans le pattern.** `WaveSpawner` devrait connaître les trois classes d'ennemis et tout ce que leurs
constructeurs demandent. Ajouter un ennemi toucherait au code qui gère le temps des vagues. Avec Factory, le
`switch` sans `default` fait même échouer la compilation tant qu'une nouvelle valeur d'`EnemyType` n'a pas son
`case` : l'oubli est impossible.

## 3. La couverture des tests

Mesurée avec JaCoCo sur le code final, celui de la v4.17 (`8bf23ba`, après le tutoriel et les ennemis
orientés du J14). `./gradlew build` lance les 764 tests JUnit (0 échec), puis écrit le rapport dans
`core/build/reports/jacoco/test/html/index.html`. Les pourcentages sont ceux de ce rapport, qui arrondit à
l'unité inférieure.

**Total : 89 % des branches (946 couvertes sur 1 057) et 86 % des instructions.** Le total cache deux
mondes : les règles et le dessin sont couverts presque entièrement ; la couche libGDX ne l'est presque pas.

| Package                              | Instructions | Branches                          |
| ------------------------------------ | ------------ | --------------------------------- |
| `com.cropa.model.world`              | 100 %        | 100 % (0 manquée sur 38)          |
| `com.cropa.model.economy`            | 100 %        | 100 % (0 sur 26)                  |
| `com.cropa.model.enemy`              | 99 %         | 100 % (0 sur 193)                 |
| `com.cropa.model.game`               | 99 %         | 99 % (1 sur 117)                  |
| `com.cropa.model.defense`            | 100 %        | 99 % (1 sur 115)                  |
| `com.cropa.view`                     | 99 %         | 97 % (11 sur 453)                 |
| `com.cropa.view.enemy`, `view.world` | 100 %        | 100 % (0 sur 4 chacun)            |
| `com.cropa.view.gdx`                 | 7 %          | 8 % (94 sur 103)                  |
| `com.cropa`                          | 0 %          | 0 % (4 sur 4)                     |
| **Total**                            | **86 %**     | **89 % (111 manquées sur 1 057)** |

Le total des branches était de 90 % le 17/11. Il est à 89 % depuis la v4.11, qui a ajouté du code dans
`view.gdx` (`GameScreen`, `GdxCanvas`), sans tests unitaires ; le J14 y ajoute le dessin du tutoriel
(`drawArrow`, `drawShade`).

### Ce que mesure la couverture

- **Les instructions et les lignes** : la part du code exécutée au moins une fois par les tests.
- **Les branches** : chaque condition doit être parcourue vraie **et** fausse. `a || b` compte une branche par
  côté de chaque condition, soit 4.

100 % des lignes ne veut donc pas dire 100 % des branches. Dans `Scarecrow`, la ligne
`if (isDestroyed() || delta <= 0)` était exécutée par tous les tests, mais toujours avec un épouvantail intact
et un temps positif : la ligne était couverte, 2 de ses 4 branches ne l'étaient pas. Deux tests les parcourent
maintenant (`aDestroyedScarecrowNoLongerPunches`, `aNonPositiveDeltaDoesNotPunch`).

### Pourquoi `view.gdx` et `com.cropa` n'ont presque pas de tests unitaires

Ces classes ont besoin d'une vraie fenêtre : elles créent des objets libGDX qui demandent un contexte OpenGL,
et JUnit n'en ouvre pas.

| Classe              | Branches | Ce qui demande une fenêtre                                                                                       |
| ------------------- | -------- | ---------------------------------------------------------------------------------------------------------------- |
| `GameScreen`        | 0 %      | Crée le `SpriteBatch`, charge la carte et ses images (`TmxMapLoader`), lit la souris et le clavier (`Gdx.input`) |
| `GdxCanvas`         | 0 %      | Crée les textures (`Texture`, `Pixmap`) et la police (`BitmapFont`)                                              |
| `CropaGame`         | 0 %      | Étend `Game` de libGDX ; ne fait que créer l'écran (`setScreen(new GameScreen(...))`)                            |
| `TiledLayoutReader` | 90 %     | Rien : son test construit la carte à la main, sans charger d'image                                               |

**Ce code ne contient aucune règle du jeu.** `GameScreen` fait avancer le modèle, transmet les clics et
appelle la vue ; tout ce qui décide (dégâts, argent, achats, clics de la boutique) est dans `model` et `view`,
couverts à 97-100 %. Le découpage de la section 1 sert à garder cette couche mince : **291 des 296 lignes que
les tests n'exécutent pas sont dans `view.gdx` et `com.cropa`** (273 et 18). Elle est testée à l'écran, en
jouant (playtests).

### Ce qui reste non couvert dans le modèle et la vue

Treize branches. Deux peuvent être atteintes dans une partie, sans qu'aucun test les parcoure. Les onze autres
sont impossibles à atteindre, et ne sont pas forcées par des tests artificiels.

**Testables, sans test :**

- **`Melda`, ligne 228, le `default -> 0f` de `getWalkProgress()`.** Le `switch` donne l'avancement d'une
  marche (`WANDERING`, `ARRIVING`, `LEAVING`) ; le `default` couvre une Melda qui ne marche pas (`ABSENT`,
  `TALKING`, `GONE`). Aucun test n'appelle `getWalkProgress()` hors d'une marche : un test de plus suffirait.
- **`DefenseRenderer`, ligne 129, la catapatate d'un emplacement du bas en train de lancer.** Le test de la
  pose d'attaque (J14) ne prend qu'une catapatate du haut (`drawsATopCatapatateThrowingRightAfterAShot`) :
  le même test sur un emplacement du bas suffirait.

**Impossibles à atteindre :**

- **`Scarecrow`, ligne 156, `isTargetable()` faux.** Seule `Mole` redéfinit `isTargetable()`, et
  `Mole.isOnBoard()` le contient déjà : une taupe sous terre est écartée par `isOnBoard()` avant.
- **`EndScene` ligne 183, `OutlineRenderer` ligne 63 et `Tutorial` ligne 201.** Un `switch` sur un enum dont
  toutes les valeurs sont testées : la branche manquée est le `default` que le compilateur ajoute, atteint
  seulement par une valeur ajoutée à l'enum sans recompiler la classe.
- **`ShopWindow` ligne 501.** Acheter la catapatate depuis un emplacement vide : `canBuyHere` vient de vérifier
  le prix, et l'emplacement est forcément vide, donc l'achat ne peut pas être refusé.
- **`ShopWindow` ligne 521 (2 branches).** Planter depuis une case vide : la case est forcément vide et le
  prix vient d'être vérifié, donc l'achat ne peut pas être refusé.
- **`ShopWindow` ligne 677.** Une défense du champ détruite quitte sa case et `DefenseSlots` l'oublie avant ce
  filtre.
- **`MeldaRenderer`, ligne 182.** La boucle cherche la partie du chemin où se trouve Melda. Elle s'arrête
  toujours par un `return` sur la dernière partie : sa sortie normale n'arrive jamais.
- **`MeldaRenderer`, ligne 187, `left <= length || lastPart`.** `lastPart` ne sert que si la distance restante
  dépasse la dernière partie, ce qui n'arrive que par un arrondi des `float`. C'est une sécurité.
- **`MeldaRenderer`, ligne 188, `length == 0 ? 0 : …`.** Une partie de longueur nulle : aucun chemin n'a deux
  points identiques à la suite. C'est une sécurité contre une division par zéro.

## 4. Les choix justifiés

Chaque choix ci-dessous en écarte un autre. Pour chacun : ce qu'on a choisi, l'autre option, pourquoi, et où
le voir dans le projet. Les outils (libGDX, Tiled, Gradle, GitHub Actions) sont comparés, avec leurs sources,
dans `docs/01_cadrage/choix_techniques.md` ; cette partie les relie au code.

| Choix                            | Autre option                         | Raison                                             | Où le voir                                                 |
| -------------------------------- | ------------------------------------ | -------------------------------------------------- | ---------------------------------------------------------- |
| libGDX                           | JavaFX                               | Boucle de jeu, carte Tiled et viewport fournis     | `GameScreen`, `CropaGame`                                  |
| Gradle et la CI                  | Maven, des tests lancés à la main    | La même construction partout, testée à chaque push | `gradlew`, `.github/workflows/build.yml`                   |
| La carte dans Tiled              | Des positions écrites dans le code   | Déplacer un point sans toucher au Java             | `assets/maps/map_v1.tmx`, `TiledLayoutReader`              |
| Une interface `Canvas`           | Une vue qui appelle libGDX           | Tester la vue sans fenêtre                         | `Canvas`, `GdxCanvas`, `RecordingCanvas`                   |
| Des classes de réglages          | Des constantes dans chaque classe    | Un nombre changé à un seul endroit                 | `GameConfig`, `CropConfig`, `EnemyConfig`, `DefenseConfig` |
| Le `Random` donné de l'extérieur | Un `new Random()` dans chaque classe | Des tests aux tirages connus                       | `GameSession`, `Melda`, `Cat`, `DeviateStrategy`           |
| `Optional`                       | `null`                               | Le cas vide traité de force                        | `Cell.getOccupant()`, `DefenseSlot.getDefense()`           |

### libGDX plutôt que JavaFX

**Le choix.** libGDX, une bibliothèque Java pour les jeux.

**L'autre option.** JavaFX, une plateforme d'applications pour ordinateur. Le sujet propose les deux
(`docs/00_consignes/`).

**Pourquoi :**

- **La boucle de jeu est fournie.** libGDX appelle `GameScreen.render(delta)` à chaque image, avec le temps
  écoulé depuis la précédente ; `session.update(delta)` fait avancer chaque chrono de ce temps. Avec JavaFX,
  un `AnimationTimer` donne l'heure de l'image, et l'écart reste à calculer.
- **La carte Tiled se charge en une ligne.** `new TmxMapLoader().load("maps/map_v1.tmx")` lit le fichier de
  Tiled, sans bibliothèque de plus.
- **Le même écran sur toutes les machines.** `new FitViewport(560, 320, camera)` garde un monde de 560 × 320
  px (35 × 20 tuiles de 16 px) et ses proportions, quelle que soit la taille de la fenêtre, avec des bandes
  sur les bords si besoin.
- **Le modèle reste du Java pur.** libGDX n'entre que par `view.gdx` (section 1) : le choix de la bibliothèque
  ne touche ni les règles ni leurs tests.

**Où le voir.** `GameScreen.show()` (la carte, la caméra, le viewport) et `GameScreen.render(delta)` ;
`CropaGame` étend `Game` de libGDX.

### Gradle et la CI

**Le choix.** Gradle, lancé par le wrapper du projet (`gradlew`, `gradlew.bat`), et GitHub Actions, qui
construit le jeu et lance les tests à chaque push.

**L'autre option.** Maven pour construire ; des tests lancés à la main, par chacun, avant un merge.

**Pourquoi :**

- **La même version partout.** Le wrapper exécute la version de Gradle déclarée dans le projet : sous Windows
  comme sous macOS, toute l'équipe construit avec la même. Le projet créé par gdx-liftoff est déjà un projet
  Gradle en deux modules (`core`, `lwjgl3`) ; avec Maven, il faudrait réécrire leur construction.
- **Une seule commande.** `./gradlew build` compile, lance les tests JUnit et écrit le rapport JaCoCo. La CI
  lance exactement la même commande que nos machines.
- **Des tests qui ne dépendent de la mémoire de personne.** Chaque push lance la CI, et Axel ne merge sur
  `main` qu'une branche dont la CI est verte : un test cassé se voit avant le merge, pas au playtest.
- **Des tests indépendants de nos postes.** La CI tourne sur une machine Ubuntu qui n'est aucune des nôtres :
  un test qui y passe ne dépend ni d'un fichier local ni d'un réglage personnel.

**Où le voir.** `.github/workflows/build.yml` : à chaque push (`on: push`), JDK 21 (Temurin),
`./gradlew build`, puis le rapport JaCoCo téléversé (`jacoco-report`), même si le build échoue. Le résultat
est dans l'onglet **Actions** du dépôt Cropa.

### La carte dans Tiled

**Le choix.** Le décor et les positions du jeu sont dessinés dans Tiled, un éditeur de cartes, et enregistrés
dans `assets/maps/map_v1.tmx`.

**L'autre option.** Une image de fond, avec la position de chaque case et de chaque personnage écrite dans le
code Java.

**Pourquoi :**

- **Déplacer un point sans toucher au code.** La carte a trois calques d'objets : `cells` (les 15 cases du
  champ), `slots` (les 10 emplacements de défense) et `spots` (la ferme, le fermier et le chat). Déplacer le
  chat, c'est déplacer son point dans Tiled : aucune classe Java ne change.
- **Une erreur de nom se voit au lancement.** `TiledLayoutReader.read` vérifie une fois les 28 noms attendus.
  S'il en manque un, il lève une exception qui le nomme, au lieu de dessiner un personnage au mauvais endroit.
- **Tiled ne sort pas de `view.gdx`.** `TiledLayoutReader` transforme les calques en `BoardLayout`, de simples
  tableaux de `Bounds` et de `Point` : la vue place ses dessins sans connaître Tiled, et le test du lecteur
  construit la carte à la main.
- **Les règles restent dans le modèle.** La carte ne porte que le décor et des positions. La grille de 3 × 5
  cases, les emplacements et les règles sont dans `model`.

**Où le voir.** `assets/maps/map_v1.tmx`, `TiledLayoutReader`, `BoardLayout` ; `GameScreen.show()` charge la
carte puis appelle `TiledLayoutReader.read(map)`.

### Une interface `Canvas` entre la vue et libGDX

**Le choix.** La vue dessine à travers l'interface `Canvas` (`drawMap`, `drawSprite`, `drawText`,
`drawDialog`, `drawOutline`…). `GdxCanvas`, dans `view.gdx`, l'implémente avec libGDX.

**L'autre option.** Des renderers qui appellent directement le `SpriteBatch` et la `BitmapFont` de libGDX.

**Pourquoi :**

- **La vue se teste sans fenêtre.** En test, les renderers dessinent sur un `RecordingCanvas`, un faux
  `Canvas` qui note chaque appel en texte. Douze classes de test l'utilisent : `ShopWindowTest` vérifie qu'une
  ligne est grise, `EndSceneTest` qu'une phrase est écrite. Avec le `SpriteBatch`, chaque test demanderait un
  contexte OpenGL, que JUnit n'ouvre pas.
- **La vue dit quoi dessiner, jamais comment.** `Canvas` n'a ni `begin` ni `end` : `GdxCanvas` ouvre et ferme
  ce dont il a besoin, donc un renderer ne peut pas dessiner au mauvais moment.
- **Changer de bibliothèque ne touche pas aux renderers.** Côté dessin, passer à JavaFX demanderait un nouveau
  `Canvas`, et aucun renderer ne changerait.

**Où le voir.** `core/src/main/java/com/cropa/view/Canvas.java`, `view/gdx/GdxCanvas.java`, et
`core/src/test/java/com/cropa/view/RecordingCanvas.java`.

### Les chiffres du jeu dans des classes de réglages

**Le choix.** Les chiffres d'équilibrage sont dans quatre classes : `GameConfig` (argent de départ, prix de
l'urne, nombre de nuits, durées du jour et de la nuit, fun facts de Melda), `CropConfig`, `EnemyConfig` et
`DefenseConfig`. `GameConfig` porte les trois autres. C'est un objet ordinaire, sans `static`, passé en
paramètre : `new GameSession(config, random)`.

**L'autre option.** Des constantes écrites dans chaque classe : les points de vie de la sorcière dans `Witch`,
le prix d'une défense dans `Shop`, la durée de la nuit dans `NightState`.

**Pourquoi :**

- **L'équilibrage change un nombre à un seul endroit.** Rendre la sorcière plus solide, c'est un nombre dans
  `EnemyConfig` : `Witch` ne change pas. Les valeurs suivent la section 10 de
  `docs/01_cadrage/regles_du_jeu.md`.
- **Un test ou un playtest prend d'autres chiffres.** Comme `GameConfig` est un objet, un test peut en créer
  un avec d'autres réglages, sans toucher à la logique.
- **Une partie reçoit tous ses chiffres d'un seul objet.** `CropaGame` crée un `GameConfig` et le donne à la
  session et à l'écran : le HUD affiche l'argent que les règles donnent vraiment.
  `GameConfig(boolean firstGame)` choisit aussi les fun facts de Melda : la v2 à la première partie, la v1
  après « Rejouer ».

**Où le voir.** `model/game/GameConfig.java`, `model/world/CropConfig.java`, `model/enemy/EnemyConfig.java`,
`model/defense/DefenseConfig.java`.

### Le `Random` donné de l'extérieur

**Le choix.** Les classes du jeu ne créent pas leur propre hasard. `CropaGame` crée un seul `Random` et le
donne à `GameSession`, qui le passe à `Melda` et à `EnemyFactory`. Le chat reçoit un `Random` à lui, tiré une
fois de celui de la partie (`new Random(random.nextLong())`), pour que ses tirages ne décalent pas ceux des
taupes et des sorcières. `DeviateStrategy` reçoit le `Random` à chaque appel de `nextRow`.

**L'autre option.** Un `new Random()` (ou `Math.random()`) dans chaque classe qui tire au sort.

**Pourquoi :**

- **Un test connaît chaque tirage.** Un test donne `new Random(seed)` : le jour de Melda, la ligne d'une taupe
  ou le côté où dévie une sorcière sont toujours les mêmes, et le test vérifie un résultat précis. Avec un
  `new Random()` caché, le même test passerait ou échouerait selon les tirages.
- **Une partie se rejoue.** La même graine donne la même partie : `FullGameTest` joue des parties entières
  avec une graine fixée.
- **Une exception, sans tirage.** Le constructeur court de `LaneEnemy`, utilisé par des tests
  (`new Bat(row, farm, config)`), crée un `new Random()`. Son ennemi traverse un champ vide, où la stratégie
  ne tire jamais.

**Où le voir.** `CropaGame` (`new GameSession(config, new Random())`), le constructeur de `GameSession`,
`Melda`, `Cat`, `DeviateStrategy.nextRow` ; les tests `GameSessionTest`, `MeldaTest` et `FullGameTest`.

### `Optional` plutôt que `null`

**Le choix.** Une valeur qui peut manquer est rendue dans un `Optional` : `Cell.getOccupant()` (une case peut
être vide), `DefenseSlot.getDefense()` (un emplacement peut être libre). Le champ interne peut valoir `null`,
mais `Optional.ofNullable(...)` le transforme : l'appelant ne voit jamais `null`.

**L'autre option.** Renvoyer `null` pour dire « rien ».

**Pourquoi :**

- **Le cas vide ne s'oublie pas.** Le type de retour dit qu'il peut ne rien y avoir, et le compilateur refuse
  d'utiliser un `Optional<Defense>` comme une `Defense` : l'appelant doit traiter le cas vide (`isPresent()`,
  `map`, `filter`, `ifPresent`). Avec `null`, un oubli compile, et ne se voit qu'à l'exécution, par une
  `NullPointerException`, parfois en pleine partie.
- **Le code se lit comme une phrase.** `ShopWindow.fieldDefense()` enchaîne
  `clickedCell.flatMap(cell -> ….getDefenseOn(cell)).filter(defense -> !defense.isDestroyed())` : « la défense
  de la case cliquée, s'il y en a une et qu'elle n'est pas détruite », sans un seul `if (… != null)`.

**Où le voir.** `Cell.getOccupant()`, `DefenseSlot.getDefense()`, `ShopWindow.fieldDefense()`.
