# Cropa

Jeu 2D de ferme et de défense, en Java avec libGDX : le jour, on plante et on vend ; la nuit, on défend la ferme du vieux Garry.

Projet du module T-JAV-501 (Epitech), novembre 2026.

## Sommaire

- [Le jeu en quelques lignes](#le-jeu-en-quelques-lignes)
- [Installer et lancer](#installer-et-lancer)
- [Tests, couverture et Javadoc](#tests-couverture-et-javadoc)
- [Documentation](#documentation)
- [Hors scope](#hors-scope)
- [Crédits](#crédits)
- [Équipe](#équipe)

---

## Le jeu en quelques lignes

Titre complet : _Un vieil homme riche a volé l'urne de ma défunte femme, je compte la racheter en vendant mes récoltes mais des monstres attaquent ma plantation. 1_ (**UVHRAVLUDMDFJCLREVMRMDMAMP1**). Long et absurde, c'est voulu.

Le riche M. Chmunks a fait voler l'urne qui contient les cendres de la femme du vieux Garry. Il ne la rendra que contre **10 000 pièces**. Le joueur aide le vieux Garry pendant **8 jours et 8 nuits** :

- **le jour** (60 s au plus), il plante et récolte carottes, citrouilles, navets et ail, achète et améliore ses défenses (catapatate, épouvantail boxeur, ronce), puis lance la nuit ;
- **la nuit** (45 s au plus), une vague de taupes, de sorcières et de chauves-souris attaque ; les défenses et le vieux Garry se battent seuls.

| Fin      | Condition                                                                         |
| -------- | --------------------------------------------------------------------------------- |
| Victoire | acheter l'urne pour 10 000 pièces                                                |
| Défaite | la ferme tombe à 0 PV, ou l'urne n'est pas achetée à l'aube qui suit la nuit 8 |

Le jeu se joue entièrement à la souris. À la première partie, un tutoriel en cinq bulles guide le premier jour. Les règles complètes : [`docs/01_cadrage/regles_du_jeu.md`](docs/01_cadrage/regles_du_jeu.md).

---

## Installer et lancer

### Essayer le jeu en 2 minutes

Pas besoin de compiler quoi que ce soit : le jeu est disponible tout prêt.

1. Installer **Java 21** ou plus récent, si ce n'est pas déjà fait (voir [l'étape 1](#1-installer-java-21) plus bas).
2. Télécharger **[Cropa-1.0.0.jar](https://github.com/Yohan-AVRONSART/Projets/releases/latest/download/Cropa-1.0.0.jar)** (environ 18 Mo), depuis la page [Releases](https://github.com/Yohan-AVRONSART/Projets/releases) du dépôt.
3. Le lancer :
   - **Windows** : double-cliquer sur le fichier. Si rien ne se passe, ouvrir PowerShell dans le dossier de téléchargement et taper `java -jar Cropa-1.0.0.jar` ;
   - **Linux** : `java -jar Cropa-1.0.0.jar`.

Le jeu se joue entièrement à la souris : un clic sur l'écran titre lance l'histoire, puis le tutoriel guide le premier jour.

Les étapes ci-dessous servent à **fabriquer le jeu soi-même** à partir du code source.

### Fabriquer le jeu depuis le code source

Le jeu se fabrique en un seul fichier, `Cropa-1.0.0.jar`, qui se lance avec Java. Il contient les images, la carte, les cinématiques et les bibliothèques pour Windows, Linux et macOS (jamais essayé sur macOS) : une fois fabriqué, il se copie et se lance depuis n'importe quel dossier.

### Ce qu'il faut

| Quoi                                                             | Pourquoi                                                                                  |
| ---------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| **Java 21** (un JDK, pas seulement un JRE) ou plus récent | le jeu est compilé pour Java 21                                                          |
| Une connexion internet, la première fois                        | Gradle se télécharge lui-même, puis les bibliothèques du jeu (environ 230 Mo en tout) |
| Quelques minutes la première fois                               | 30 secondes sur une bonne connexion ; les fois suivantes, quelques secondes               |

Gradle n'a pas besoin d'être installé : le dépôt contient `gradlew` (Linux) et `gradlew.bat` (Windows), qui le téléchargent.

### 1. Installer Java 21

Vérifier d'abord s'il est déjà là, dans un terminal (PowerShell sous Windows) :

```
java -version
```

La première ligne doit afficher une version qui commence par `21` ou plus (par exemple `openjdk version "21.0.12"`). Sinon :

- **Windows** : télécharger **Temurin 21 (LTS)**, fichier `.msi` pour Windows x64, sur https://adoptium.net. Pendant l'installation, choisir **« Set JAVA_HOME variable »** (« Will be installed on local hard drive »). Fermer puis rouvrir le terminal, et refaire `java -version`.
- **Linux (Debian, Ubuntu)** :
  ```
  sudo apt install openjdk-21-jdk
  ```

### 2. Récupérer le projet

Le jeu se trouve dans le dossier `2D_game` du dépôt [Projets](https://github.com/Yohan-AVRONSART/Projets).

- **Avec git** :
  ```
  git clone https://github.com/Yohan-AVRONSART/Projets.git
  cd Projets/2D_game
  ```
- **Sans git** : sur la [page GitHub du dépôt](https://github.com/Yohan-AVRONSART/Projets), bouton **Code**, puis **Download ZIP**. Extraire l'archive, puis ouvrir un terminal dans le dossier `Projets-main/2D_game` (celui qui contient `gradlew` et `gradlew.bat`).

### 3. Fabriquer le jeu

Dans le dossier du projet :

- **Windows** :
  ```
  .\gradlew.bat lwjgl3:jar
  ```
- **Linux** :
  ```
  sh gradlew lwjgl3:jar
  ```

La première fois, la commande affiche le téléchargement de Gradle (`Downloading https://services.gradle.org/...`, jusqu'à `100%`), puis plus rien : le projet demande à Gradle d'être silencieux. Les fois suivantes, elle n'affiche rien du tout. Le jeu est fabriqué dans `lwjgl3/build/libs/Cropa-1.0.0.jar` :

- Windows : `dir lwjgl3\build\libs` doit lister `Cropa-1.0.0.jar` ;
- Linux : `ls lwjgl3/build/libs` doit lister `Cropa-1.0.0.jar`.

### 4. Lancer le jeu

- **Windows** :
  ```
  java -jar lwjgl3\build\libs\Cropa-1.0.0.jar
  ```
- **Linux** :
  ```
  java -jar lwjgl3/build/libs/Cropa-1.0.0.jar
  ```

La fenêtre s'ouvre sur l'écran titre : un clic lance la cinématique de début, puis chaque clic passe à la scène suivante, jusqu'au premier jour. Le jeu n'a pas de son.

### En cas de problème

| Message                                                                                                    | Cause                                                                        | Solution                                                                  |
| ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| « … `java` … n'est pas reconnu … » (Windows) ou `java: command not found` (Linux)                 | Java n'est pas installé, ou le terminal a été ouvert avant l'installation | étape 1, puis rouvrir le terminal                                        |
| `UnsupportedClassVersionError … class file version 65.0`                                                | le Java trouvé est plus ancien que le 21                                    | installer Java 21 (étape 1) ; `java -version` doit afficher 21 ou plus |
| `EGL: Library not found` (Linux sans bureau complet, WSL)                                                | il manque les bibliothèques graphiques EGL                                  | `sudo apt install libegl1 libegl-mesa0`                                 |
| l'étape 3 s'arrête sur une erreur de téléchargement (`services.gradle.org`, `Could not resolve…`) | pas de connexion internet                                                    | se connecter, puis relancer l'étape 3                                    |

### Testé sur

| Système                                                   | Java            | Comment                                                                                                                                                                             | Résultat                                                                                     |
| ---------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| Debian 13 (trixie), sous WSL 2 (Windows 11), le 16/11/2026 | OpenJDK 21.0.12 | projet extrait d'une archive ZIP dans un dossier neuf, sans cache Gradle (comme une machine où le projet n'a jamais été installé) ; étapes 3 et 4 de ce guide, commandes Linux | `.jar` fabriqué en 27 s, copié seul dans un autre dossier, lancé : écran titre affiché |

---

## Tests, couverture et Javadoc

Dans le dossier du projet (commandes Linux ; sous Windows, `.\gradlew.bat` à la place de `sh gradlew`) :

| Commande                    | Ce qu'elle fait                                                                 | Résultat                                          |
| --------------------------- | ------------------------------------------------------------------------------- | -------------------------------------------------- |
| `sh gradlew build`        | compile, lance les 764 tests JUnit, puis écrit le rapport de couverture JaCoCo | `core/build/reports/jacoco/test/html/index.html` |
| `sh gradlew core:javadoc` | génère la documentation du code                                               | `core/build/docs/javadoc/index.html`             |

Comme pour `lwjgl3:jar`, Gradle n'affiche rien quand tout va bien : `echo $?` (Linux) doit afficher `0`. Le rapport des tests est dans `core/build/reports/tests/test/index.html`.

Couverture à la v4.17, le code final : 89 % des branches, 86 % des instructions. La CI (GitHub Actions, `.github/workflows/`) relance `build` à chaque push.

---

## Documentation

| Dossier                                       | Contenu                                                                                                                                                                      |
| --------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`docs/00_consignes/`](docs/00_consignes/)   | Les sujets d'Epitech (PDF)                                                                                                                                                   |
| [`docs/01_cadrage/`](docs/01_cadrage/)       | Règles du jeu, choix techniques, bonnes pratiques, planning, hors MVP, équilibrage, usage de l'IA                                                                          |
| [`docs/02_uml/`](docs/02_uml/)               | Diagramme de classes (`classes.puml`, découpé par package dans `classes_*.puml`), diagrammes de séquence de l'achat et de la nuit, vue d'ensemble ; fichiers PlantUML |
| [`docs/03_gdd/`](docs/03_gdd/)               | Le game design document                                                                                                                                                      |
| [`docs/04_poc/`](docs/04_poc/)               | La preuve de concept (POC) du J5                                                                                                                                             |
| [`docs/05_ppt/`](docs/05_ppt/)               | La présentation de la soutenance (`Cropa_soutenance.pptx`, refaite après le mid-term)                                                                                    |
| [`docs/06_conception/`](docs/06_conception/) | Le document d'architecture et la preuve de jouabilité                                                                                                                       |

---

## Hors scope

Ce que le jeu ne fera pas (détail : [`docs/01_cadrage/hors_mvp.md`](docs/01_cadrage/hors_mvp.md)) :

| Élément                                                                | Raison                                      |
| ------------------------------------------------------------------------ | ------------------------------------------- |
| Fermier qui se déplace                                                  | Le fermier est fixe                         |
| Préférences générales des plantes (attirer ou repousser les ennemis) | Seuls le navet et l'ail ont un effet        |
| Action « Réparer » séparée                                          | Fusionnée dans « Améliorer »            |
| Sauvegarde, plusieurs fermes                                             | Hors du temps du projet                     |
| Inventaire des récoltes                                                 | La récolte est vendue immédiatement       |
| Inventaire des achats                                                    | Chaque achat est posé tout de suite        |
| Combat actif du joueur (clic sur les ennemis)                            | Seuls les défenses et le fermier attaquent |

---

## Crédits

**Images des packs** (gratuits, publiés sur itch.io ; licences recopiées dans [`assets/licences.md`](assets/licences.md)) :

- Cute Fantasy RPG, par Kenmi : https://kenmi-art.itch.io/
- Farm RPG, par Maeve Devs : https://maevedevs.itch.io/
- Tiny Farm Pack et Tiny Adventure Pack, par Vryell : https://vryell.itch.io/

**Images générées par IA :**

- les sprites marqués « Équipe » dans [`assets/sprites.md`](assets/sprites.md), générés avec Pixel Lab à partir des descriptions de l'équipe ;
- les images des cinématiques de début et de victoire ([`assets/cinematics/`](assets/cinematics/)).

---

## Équipe

| Piste                  | Qui     | Contenu                                                                                                                                                                                    |
| ---------------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| A — Monde et cycle    | Antonin | Projet Gradle et CI, carte Tiled, jour et nuit (pattern State), plateau, plantes, argent, boutique, Melda, tutoriel, document d'architecture                                               |
| B — Ennemis et vagues | Yohan   | Sprites et licences, hiérarchie `Enemy`, déplacements (pattern Strategy), taupe, sorcière, chauve-souris, vagues, vieux Garry et chat, diagrammes de séquence, preuve de jouabilité |
| C — Défenses et HUD  | Axel    | Diagramme de classes, défenses (`Defense`, catapatate, épouvantail, ronce, « Améliorer »), écran de jeu libGDX, HUD, boutique, cinématiques, gestion de projet                    |
