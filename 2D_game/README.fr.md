# Cropa

[English](README.md) · **Français**

Jeu 2D de ferme et de défense, en Java avec libGDX : le jour, on plante et on vend ; la nuit, on défend la ferme du vieux Garry.

Projet Epitech (module T-JAV-501), novembre 2026, réalisé en équipe de trois. Le jeu existe en français et en anglais : il démarre dans la langue de l'ordinateur (en français s'il est en français, en anglais sinon), et un bouton en haut à droite de l'écran titre passe à l'autre langue.

## Sommaire

- [Le jeu en quelques lignes](#le-jeu-en-quelques-lignes)
- [Installer et lancer](#installer-et-lancer)
- [Version web](#version-web)
- [Tests, couverture et Javadoc](#tests-couverture-et-javadoc)
- [Documentation](#documentation)
- [Crédits](#crédits)

---

## Le jeu en quelques lignes

Titre complet : _Un vieil homme riche a volé l'urne de ma défunte femme, je compte la racheter en vendant mes récoltes mais des monstres attaquent ma plantation. 1_, abrégé en **UVHRAVLUDMDFJCLREVMRMDMAMP1**. Long et absurde, c'est voulu.

Le riche M. Chmunks a fait voler l'urne qui contient les cendres de la femme du vieux Garry. Il ne la rendra que contre **10 000 pièces**. Le joueur aide le vieux Garry pendant **8 jours et 8 nuits** :

- **le jour** (60 s au plus), il plante et récolte carottes, citrouilles, navets et ail, achète et améliore ses défenses (catapatate, une catapulte à patates ; épouvantail boxeur ; ronce), puis lance la nuit ;
- **la nuit** (45 s au plus), une vague de taupes, de sorcières et de chauves-souris attaque ; les défenses et le vieux Garry se battent seuls.

| Fin | Condition |
| --- | --- |
| Victoire | acheter l'urne pour 10 000 pièces |
| Défaite | la ferme tombe à 0 PV, ou l'urne n'est pas achetée à l'aube qui suit la nuit 8 |

Le jeu se joue entièrement à la souris. À la première partie, un tutoriel en cinq bulles guide le premier jour. Les règles complètes, avec les chiffres d'équilibrage (en anglais) : [`docs/rules.md`](docs/rules.md).

---

## Installer et lancer

### Essayer le jeu en 2 minutes

Pas besoin de compiler quoi que ce soit : le jeu est disponible tout prêt.

1. Installer **Java 21** ou plus récent, si ce n'est pas déjà fait (voir [l'étape 1](#1-installer-java-21) plus bas).
2. Télécharger **[Cropa-1.0.0.jar](https://github.com/Yohan-AVRONSART/Projets/releases/latest/download/Cropa-1.0.0.jar)** (environ 22 Mo), depuis la page [Releases](https://github.com/Yohan-AVRONSART/Projets/releases) du dépôt.
3. Le lancer :
   - **Windows** : double-cliquer sur le fichier. Si rien ne se passe, ouvrir PowerShell dans le dossier de téléchargement et taper `java -jar Cropa-1.0.0.jar` ;
   - **Linux** : `java -jar Cropa-1.0.0.jar`.

Le jeu se joue entièrement à la souris : un clic sur l'écran titre lance l'histoire et la musique, puis le tutoriel guide le premier jour.

Les étapes ci-dessous servent à **fabriquer le jeu soi-même** à partir du code source.

### Fabriquer le jeu depuis le code source

Le jeu se fabrique en un seul fichier, `Cropa-1.0.0.jar`, qui se lance avec Java. Il contient les images, la carte, les cinématiques, les sons et les bibliothèques pour Windows, Linux et macOS (jamais essayé sur macOS) : une fois fabriqué, il se copie et se lance depuis n'importe quel dossier.

### Ce qu'il faut

| Quoi | Pourquoi |
| --- | --- |
| **Java 21** (un JDK, pas seulement un JRE) ou plus récent | le jeu est compilé pour Java 21 |
| Une connexion internet, la première fois | Gradle se télécharge lui-même, puis les bibliothèques du jeu (environ 230 Mo en tout) |

Gradle n'a pas besoin d'être installé : le dossier contient `gradlew` (Linux) et `gradlew.bat` (Windows), qui le téléchargent.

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

Le jeu se trouve dans le dossier `2D_game/` du dépôt [Projets](https://github.com/Yohan-AVRONSART/Projets).

- **Avec git** :
  ```
  git clone https://github.com/Yohan-AVRONSART/Projets.git
  cd Projets/2D_game
  ```
- **Sans git** : sur la [page GitHub du dépôt](https://github.com/Yohan-AVRONSART/Projets), bouton **Code**, puis **Download ZIP**. Extraire l'archive, puis ouvrir un terminal dans le dossier `Projets-main/2D_game/` (celui qui contient `gradlew` et `gradlew.bat`).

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

La fenêtre s'ouvre sur l'écran titre : le bouton « English » (ou « Français ») en haut à droite change la langue, un clic n'importe où ailleurs lance la cinématique de début, puis chaque clic passe à la scène suivante, jusqu'au premier jour. Ce premier clic lance aussi la musique ; le bouton « Son : oui », en bas à droite, coupe le son et le remet.

### En cas de problème

| Message | Cause | Solution |
| --- | --- | --- |
| « … `java` … n'est pas reconnu … » (Windows) ou `java: command not found` (Linux) | Java n'est pas installé, ou le terminal a été ouvert avant l'installation | étape 1, puis rouvrir le terminal |
| `UnsupportedClassVersionError … class file version 65.0` | le Java trouvé est plus ancien que le 21 | installer Java 21 (étape 1) ; `java -version` doit afficher 21 ou plus |
| `EGL: Library not found` (Linux sans bureau complet, WSL) | il manque les bibliothèques graphiques EGL | `sudo apt install libegl1 libegl-mesa0` |
| l'étape 3 s'arrête sur une erreur de téléchargement (`services.gradle.org`, `Could not resolve…`) | pas de connexion internet | se connecter, puis relancer l'étape 3 |

### Testé sur

| Système | Java | Comment | Résultat |
| --- | --- | --- | --- |
| Debian 13 (trixie), sous WSL 2 (Windows 11), le 16/11/2026 | OpenJDK 21.0.12 | projet extrait d'une archive ZIP dans un dossier neuf, sans cache Gradle (comme une machine où le projet n'a jamais été installé) ; étapes de fabrication et de lancement de ce guide, commandes Linux | `.jar` fabriqué en 27 s, copié seul dans un autre dossier, lancé : écran titre affiché |

---

## Version web

Le module `teavm` fabrique le même jeu pour un navigateur web, avec [gdx-teavm](https://github.com/xpenatan/gdx-teavm) 1.6.1 : TeaVM transforme son code Java en JavaScript, sans Java du côté du joueur. Dans le dossier du projet :

```
sh gradlew teavm:gdx_teavm_web_js_build
```

La page est écrite dans `teavm/build/dist/js/webapp/` (`index.html`, `app.js`, les images et les sons dans `assets/`, environ 6 Mo). La fabrication ajoute des fichiers à ce dossier sans retirer les anciens : supprimer `teavm/build/dist/` avant de fabriquer une version à publier. N'importe quel serveur web peut servir ce dossier. Le jeu occupe toute la page et démarre dans la langue indiquée dans l'adresse, `index.html?lang=fr` ou `index.html?lang=en` ; sans elle, dans la langue du navigateur.

Sur le web, « Quitter » à la fin d'une partie envoie le message `game-quit` à la page qui intègre le jeu, pour que cette page puisse le fermer.

---

## Tests, couverture et Javadoc

Dans le dossier du projet (commandes Linux ; sous Windows, `.\gradlew.bat` au lieu de `sh gradlew`) :

| Commande | Ce qu'elle fait | Résultat |
| --- | --- | --- |
| `sh gradlew build` | compile, lance les 787 tests JUnit, puis écrit le rapport de couverture JaCoCo | `core/build/reports/jacoco/test/html/index.html` |
| `sh gradlew core:javadoc` | génère la documentation du code | `core/build/docs/javadoc/index.html` |

Comme pour `lwjgl3:jar`, Gradle n'affiche rien quand tout se passe bien : `echo $?` (Linux) doit afficher `0`. Le rapport des tests se trouve dans `core/build/reports/tests/test/index.html`.

Couverture à la v4.17, le code final : 89 % des branches, 86 % des instructions.

---

## Documentation

Les documents sont en anglais.

| Fichier | Contenu |
| --- | --- |
| [`docs/rules.md`](docs/rules.md) | Les règles du jeu : plateau, commandes, plantes, défenses, ennemis, personnages, chiffres d'équilibrage, boutique, ce que le jeu ne fait pas |
| [`docs/uml/`](docs/uml/) | Les diagrammes PlantUML : le diagramme de classes (`classes.puml`, découpé par package dans `classes_*.puml`), les séquences d'un achat (`sequence_purchase.puml`) et d'une nuit (`sequence_night.puml`), et une vue d'ensemble des packages (`overview.puml`) |
| [`docs/sprites.md`](docs/sprites.md) | L'image affichée pour chaque élément du jeu, dans chaque état, et les planches de tuiles de la carte |
| [`docs/sounds.md`](docs/sounds.md) | La musique et les sons : ce qui les déclenche, leurs volumes, comment ils sont fabriqués |
| [`tools/sounds/`](tools/sounds/) | Les scripts Python qui fabriquent les sons ; `python3 -B tools/sounds/render_sounds.py` les réécrit dans `assets/sounds/` |
| [`tools/Tiles.java`](tools/Tiles.java) | Le programme qui dessine, pixel par pixel, les quatre planches de tuiles de la carte ; `java tools/Tiles.java assets/maps/assets` les réécrit |

---

## Crédits

En 2026, des programmes Python écrits avec Codex ont redessiné les sprites du monde de l'équipe au double de leur taille d'origine, et dessiné pixel par pixel les nouvelles images.

- L'équipe a créé les sprites d'origine des personnages et du monde avec Pixel Lab. Les cinématiques de début et de victoire utilisent les images Pixel Lab de l'équipe ; Codex a redessiné les deux hommes de main en chevaliers sur une image de chacune. [Cinématiques](docs/sprites.md#cinematics)
- Les cultures, la ferme, l'urne, les objets à ramasser et les arbres ont été redessinés à partir des images de l'équipe. De nouvelles images montrent les feuilles qui se balancent, les cultures qui se font manger et la ferme qui subit des dégâts. Le décor s'enrichit de papillons, de lucioles et d'ombres de nuages. [Plantes](docs/sprites.md#plants) · [Ferme et urne](docs/sprites.md#farm-and-urn) · [Décor](docs/sprites.md#scenery)
- Les quatre planches de tuiles de la carte ont été dessinées avec Codex pour la publication, afin de remplacer des planches tierces dont les licences interdisent la redistribution. Les planches agrandies gardent les positions d'origine des tuiles. [Carte](docs/sprites.md#map)
- Les personnages et les ennemis ont été redessinés et ont reçu de nouvelles images d'animation. Les écrans de victoire et de défaite ont de nouveaux fonds. [Personnages](docs/sprites.md#characters) · [Ennemis](docs/sprites.md#enemies) · [Écrans de fin](docs/sprites.md#end-screens)
- Les défenses, la ronce et la bulle de dialogue du voisin ont été redessinées à partir des images de l'équipe ; le miaulement du chat garde la bulle de l'équipe. Des programmes écrits avec Codex ont dessiné les améliorations, l'usure et les effets d'attaque, les cadres d'interface, les boutons, les icônes, les portraits et la jauge de l'urne. [Défenses](docs/sprites.md#defenses) · [Interface](docs/sprites.md#interface)
- Des programmes écrits avec Codex ont dessiné les particules, les halos et les glyphes de la police pixel. Les polices reprennent les espacements de la police `lsans-15` de libGDX. L'écran de chargement web réutilise les quatre images du fermier dans son rocking-chair. [Effets et lumière](docs/sprites.md#effects-and-light)

La musique du jour est un morceau d'Anto, créé avec Suno ; les deux boucles de nuit en sont tirées. Tous les autres sons sont synthétisés par du code, sans enregistrement ni son tiers ([`docs/sounds.md`](docs/sounds.md)).
