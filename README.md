# Projets

Mes projets de cours (Epitech, MSc Pro) et mes projets perso, réunis dans un seul dépôt. Chaque dossier a son propre README, avec l'installation et le lancement en détail.

| Projet | En bref | Technologies |
| --- | --- | --- |
| [Cropa](2D_game) | Jeu 2D de ferme et de défense | Java 21, libGDX, Gradle |
| [Y.I.A Jobs](Projet_JobBoard) | Plateforme d'annonces d'emploi | React, Flask, SQLite |
| [Popeye](DevOps/Projet_popeye) | Application de sondage conteneurisée | Docker Compose, Python, Java, Node.js, Redis, PostgreSQL |
| [Chocolatine](DevOps/Projet_chocolatine) | Pipeline d'intégration continue | GitHub Actions, C, TypeScript / React |
| [Chiffrement de César](Encryptage_Caesar) | Chiffrer et casser un message codé | Python |

---

## Cropa : jeu 2D (Java)

Le jour, on plante, on récolte et on achète des défenses. La nuit, des vagues de taupes, de sorcières et de chauves-souris attaquent la ferme. Le but : réunir 10 000 pièces en 8 jours pour racheter l'urne du vieux Garry.

- Projet du module T-JAV-501, réalisé à trois (Antonin, Axel et moi).
- **Ma partie :** les ennemis et les vagues, avec la hiérarchie `Enemy` et les déplacements en pattern Strategy, puis le vieux Garry et son chat, les sprites et leurs licences, les diagrammes de séquence et la preuve de jouabilité.
- Le jeu se fabrique en un seul `.jar` exécutable sous Windows et Linux. Le dossier [`docs/`](2D_game/docs) contient le cadrage, l'UML, le GDD et le support de soutenance.

🎮 **Essayer le jeu :** avec Java 21 installé, télécharger [Cropa-1.0.0.jar](https://github.com/Yohan-AVRONSART/Projets/releases/latest/download/Cropa-1.0.0.jar) puis le lancer avec `java -jar Cropa-1.0.0.jar`.

➡️ [README du jeu](2D_game/README.md) (installation détaillée, fabrication depuis le code source)

## Y.I.A Jobs : job board (React + Flask)

Une plateforme d'annonces d'emploi avec des comptes candidat, recruteur et administrateur. On y trouve les candidatures avec CV en PDF, la confirmation de l'adresse e-mail, une limite des essais de connexion et une interface d'administration des tables.

- Projet réalisé à trois : Axel FOLLET (chef de projet, front-end), Ismail BASSIT (back-end : comptes et sécurité) et moi.
- **Ma partie :** le back-end, côté données et métier (schéma SQLite, API des annonces et des candidatures, espace recruteur, données de test, contrat d'API).

➡️ [README du job board](Projet_JobBoard/README.md)

## DevOps

### Popeye : conteneurisation avec Docker

Une application de sondage en 5 services, lancée en une commande avec Docker Compose : une page de vote (Flask), une file d'attente (Redis), un worker qui enregistre les votes (Java), une base de données (PostgreSQL) et une page de résultats en direct (Node.js).

➡️ [README de Popeye](DevOps/Projet_popeye/README.md)

### Chocolatine : intégration continue avec GitHub Actions

Un pipeline de CI pour une calculatrice sur entiers de taille arbitraire, en deux versions : C en ligne de commande et page web React. À chaque push, il vérifie la compilation, les tests et le lint des deux versions. Quand tout est vert sur `main`, il pousse le code vers un dépôt miroir. L'application était fournie volontairement cassée, et je l'ai corrigée au fil des runs de la CI.

➡️ [README de Chocolatine](DevOps/Projet_chocolatine/README.md)

## Chiffrement de César (Python)

Deux petits scripts :

- [`encrypt_Caesar_ciphered_text.py`](Encryptage_Caesar/encrypt_Caesar_ciphered_text.py) chiffre un message avec une clé choisie (saisie : `message | clé`) ;
- [`decrypt_Caesar_ciphered_text.py`](Encryptage_Caesar/decrypt_Caesar_ciphered_text.py) casse un message chiffré **sans connaître la clé**. Il essaie les 25 décalages et garde celui qui donne le plus de mots français courants.

```bash
python3 Encryptage_Caesar/encrypt_Caesar_ciphered_text.py
python3 Encryptage_Caesar/decrypt_Caesar_ciphered_text.py
```

---

## Contact

Yohan AVRONSART · [github.com/Yohan-AVRONSART](https://github.com/Yohan-AVRONSART)
