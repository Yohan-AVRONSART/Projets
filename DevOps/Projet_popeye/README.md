# Popeye — Application de sondage conteneurisée

Ce dépôt permet de lancer, **en quelques commandes**, une petite application web de sondage : on vote sur une page, et on voit les résultats s'afficher en direct sur une autre.

Tout fonctionne avec **Docker** : vous n'avez besoin d'installer ni Python, ni Java, ni Node.js, ni base de données. Docker s'occupe de tout.

---

## Sommaire

1. [Ce que fait l'application](#1-ce-que-fait-lapplication)
2. [Ce qu'il vous faut avant de commencer](#2-ce-quil-vous-faut-avant-de-commencer)
3. [Récupérer le projet](#3-récupérer-le-projet)
4. [Configurer les mots de passe (obligatoire)](#4-configurer-les-mots-de-passe-obligatoire)
5. [Lancer l'application](#5-lancer-lapplication)
6. [Utiliser l'application](#6-utiliser-lapplication)
7. [Arrêter l'application](#7-arrêter-lapplication)
8. [En cas de problème](#8-en-cas-de-problème)
9. [Architecture technique](#9-architecture-technique)
10. [Choix techniques](#10-choix-techniques)

---

## 1. Ce que fait l'application

L'application est composée de **5 éléments**, appelés *services*. Chacun tourne dans son propre *conteneur* (une sorte de mini-ordinateur isolé, créé par Docker) :

| Service | Rôle | Technologie |
|---|---|---|
| **poll** | La page web où l'on **vote** | Python (Flask) |
| **redis** | Une **file d'attente** : les votes y patientent avant d'être traités | Redis 8.12 |
| **worker** | Un programme qui **prend les votes** dans la file et les **enregistre** dans la base de données | Java 25 |
| **db** | La **base de données** qui conserve tous les votes | PostgreSQL 18 |
| **result** | La page web qui **affiche les résultats** en direct | Node.js 24 |

Le trajet d'un vote :

```
 Vous ──vote──► poll ──► redis ──► worker ──► db ◄── result ◄──consulte── Vous
               (page de    (file      (traite    (base de    (page des
                 vote)    d'attente)  les votes)  données)   résultats)
```

---

## 2. Ce qu'il vous faut avant de commencer

### 2.1. Docker doit être installé

Ce projet a été testé avec **Docker 29.10.1** et **Docker Compose v5.8.1**. Une version récente de Docker suffit.

Si Docker n'est pas installé, suivez le guide officiel : <https://docs.docker.com/get-started/get-docker/>

- **Sous Windows ou macOS** : installez **Docker Desktop**.
- **Sous Linux** : installez **Docker Engine** et le plugin **Docker Compose**.

### 2.2. Vérifier que Docker fonctionne

**Sous Windows et macOS**, lancez d'abord l'application **Docker Desktop** et attendez qu'elle indique que Docker est démarré.

Puis pour **windows, macOS et Linux** tapez ces deux commandes dans votre terminal :

```bash
docker --version
docker compose version
```

Vous devez obtenir quelque chose comme :

```
Docker version 29.10.1, build c48360f
Docker Compose version v5.8.1
```

Si vous obtenez une erreur (par exemple `command not found` ou `n'est pas reconnu`), Docker n'est pas installé correctement : reprenez l'étape 2.1.

Les deux commandes ci-dessus vérifient seulement que Docker est **installé**. Vérifiez maintenant que vous avez bien le **droit de l'utiliser**, avec cette commande qui lance un petit conteneur de test :

```bash
docker run --rm hello-world
```

Vous devez voir s'afficher, entre autres, la ligne :

```
Hello from Docker!
```

Si c'est le cas, tout est prêt : passez à l'étape 3.

### 2.3. Sous Linux : si vous obtenez `permission denied`

Sous Linux, Docker n'est utilisable par défaut que par l'administrateur (`root`). Si la commande précédente affiche une erreur qui contient `permission denied while trying to connect to the docker API`, vous avez **deux solutions**, au choix :

- **Solution 1 — Utiliser `sudo`** : ajoutez `sudo` devant **toutes** les commandes `docker` de ce guide. Par exemple :
  ```bash
  sudo docker run --rm hello-world
  sudo docker compose up -d
  ```
  Votre mot de passe de session vous sera demandé.

- **Solution 2 — Ajouter votre utilisateur au groupe `docker`** (à faire une seule fois) :
  ```bash
  sudo usermod -aG docker $USER
  ```
  Puis **déconnectez-vous et reconnectez-vous** à votre session (ou redémarrez l'ordinateur) pour que le changement soit pris en compte. Relancez ensuite `docker run --rm hello-world` : il doit maintenant fonctionner sans `sudo`.

> **À savoir** : être membre du groupe `docker` donne des droits équivalents à ceux de l'administrateur sur la machine. Sur un ordinateur partagé, préférez la solution 1.
>
> Avec **Docker Desktop** (Windows, macOS), ce problème ne se pose pas : aucune de ces deux solutions n'est nécessaire.

---

## 3. Récupérer le projet

### Option A — Avec Git (recommandé)

Si Git est installé sur votre machine, mettez vous dans votre dossier consacré au projet et tapez :

```bash
git clone https://github.com/EpitechMscProPromo2029/T-DOP-501-PAR-5-1-popeye-4.git
```

> Si vous avez configuré une clé SSH sur GitHub, vous pouvez aussi utiliser `git clone git@github.com:EpitechMscProPromo2029/T-DOP-501-PAR-5-1-popeye-4.git`.

Cela crée un dossier `T-DOP-501-PAR-5-1-popeye-4` qui contient le projet.

### Option B — Sans Git

Sur la page GitHub du projet, cliquez sur le bouton vert **Code**, puis sur **Download ZIP**. Décompressez ensuite le fichier téléchargé.

### Entrer dans le dossier du projet

**Toutes les commandes qui suivent doivent être lancées depuis le dossier du projet.** Pour y aller :

```bash
cd T-DOP-501-PAR-5-1-popeye-4
```

Si vous avez décompressé le ZIP ailleurs, indiquez le chemin complet du dossier, par exemple `cd Téléchargements/T-DOP-501-PAR-5-1-popeye-4`.

Pour vérifier que vous êtes au bon endroit, listez le contenu du dossier :

```bash
ls
```

Vous devez voir, entre autres : `compose.yaml`, `poll`, `result`, `worker` et `schema.sql`.

---

## 4. Configurer les mots de passe (obligatoire)

### Pourquoi cette étape ?

La base de données et la file d'attente sont protégées par des **mots de passe**. Pour des raisons de sécurité, **aucun mot de passe n'est enregistré dans ce dépôt** : c'est à vous de les choisir, dans un fichier nommé **`.env`** qui reste **uniquement sur votre ordinateur**.

**Sans ce fichier, l'application refuse de démarrer.** C'est volontaire : elle ne tournera jamais sans mot de passe.

### 4.1. Créer le fichier `.env`

Le dépôt contient un **modèle** nommé `.env.example`. Copiez-le sous le nom `.env` :

- **Linux, macOS ou WSL** :
  ```bash
  cp .env.example .env
  ```
- **Windows (PowerShell)** :
  ```powershell
  Copy-Item .env.example .env
  ```

> **Attention** : le nom du fichier commence par un **point** (`.env`). Sur la plupart des systèmes, les fichiers qui commencent par un point sont **cachés** dans l'explorateur de fichiers. C'est normal : ils existent bien.
> - macOS (Finder) : appuyez sur `Cmd` + `Maj` + `.` pour afficher les fichiers cachés.
> - Windows (Explorateur) : onglet **Affichage**, puis cochez **Éléments masqués**.

### 4.2. Générer des mots de passe solides

Il vous faut **deux mots de passe différents** : un pour la base de données, un pour la file d'attente.

- **Linux, macOS ou WSL** : lancez cette commande **deux fois**, elle génère un mot de passe aléatoire à chaque fois que vous pourrez copier coller dans le .env :
  ```bash
  openssl rand -hex 16
  ```
  Exemple de résultat (ne réutilisez pas celui-ci) : `3f9a1c7e5b2d8f4a6c0e9b1d7a3f5c2e`
- **Windows** : choisissez vous-même deux mots de passe **longs** (au moins 20 caractères), composés **uniquement de lettres et de chiffres**.

> **Évitez les caractères spéciaux** (`$`, `#`, `"`, `'`, espaces…) : ils peuvent être mal interprétés. Des lettres et des chiffres suffisent, à condition que le mot de passe soit long.

### 4.3. Remplir le fichier `.env`

Ouvrez le fichier `.env` avec un éditeur de texte :

- **Linux, macOS ou WSL** : `nano .env` (pour enregistrer et quitter : `Ctrl` + `O`, `Entrée`, puis `Ctrl` + `X`) ;
- **Windows** : `notepad .env` ;
- ou n'importe quel éditeur de code (VS Code, etc.).

Remplissez **les 4 lignes entre les guillements**. Voici à quoi chacune correspond :

| Variable | À quoi elle sert | Exemple |
|---|---|---|
| `POSTGRES_USER` | Le **nom d'utilisateur** de la base de données (au choix) | `poll_user` |
| `POSTGRES_PASSWORD` | Le **mot de passe** de la base de données | *(1er mot de passe généré)* |
| `POSTGRES_DB` | Le **nom de la base de données** (au choix) | `votes` |
| `REDIS_PASSWORD` | Le **mot de passe** de la file d'attente | *(2e mot de passe généré)* |

Votre fichier doit ressembler à ceci (avec **vos** valeurs) :

```
POSTGRES_USER=poll_user
POSTGRES_PASSWORD=3f9a1c7e5b2d8f4a6c0e9b1d7a3f5c2e
POSTGRES_DB=votes
REDIS_PASSWORD=8b2e6d4f1a9c3e7b5d0f2a8c6e4b1d9f
```

Règles à respecter :

- **une variable par ligne**, au format `NOM=valeur` ;
- **pas d'espace** autour du signe `=` ;
- **aucune ligne vide** pour les 4 variables : toutes doivent avoir une valeur.

Enregistrez le fichier.

> **Ne partagez jamais ce fichier** (ni par message, ni en capture d'écran) et ne l'ajoutez jamais au dépôt. Il est déjà exclu automatiquement de Git par le fichier `.gitignore`.

---

## 5. Lancer l'application

### 5.1. Construire les images

Docker doit d'abord **préparer** les trois programmes du projet (poll, worker et result). On appelle ça « construire les images » :

```bash
docker compose build --no-cache
```

- La **première fois**, cette étape prend **plusieurs minutes** : Docker télécharge tout ce dont il a besoin.
- L'option `--no-cache` force une construction **complète, depuis zéro**.
- C'est terminé quand le terminal vous rend la main, sans message `ERROR`.

### 5.2. Démarrer l'application

```bash
docker compose up -d
```

- Docker démarre les 5 services. L'option `-d` les fait tourner **en arrière-plan** : vous pouvez continuer à utiliser votre terminal, et même le fermer.

### 5.3. Vérifier que tout fonctionne

Attendez une vingtaine de secondes, puis tapez :

```bash
docker compose ps
```

Dans la colonne `STATUS`, **les 5 services** doivent afficher `Up … (healthy)` :

```
SERVICE   STATUS
db        Up 30 seconds (healthy)
poll      Up 25 seconds (healthy)
redis     Up 30 seconds (healthy)
result    Up 25 seconds (healthy)
worker    Up 25 seconds (healthy)
```

- `(health: starting)` : le service est en train de démarrer. Attendez quelques secondes et relancez la commande.
- `(unhealthy)`, `Restarting` ou un service absent de la liste : consultez la section [8. En cas de problème](#8-en-cas-de-problème).

---

## 6. Utiliser l'application

Ouvrez votre navigateur web (Chrome, Firefox, Edge, Safari…) :

| Page | Adresse |
|---|---|
| **Voter** | <http://localhost:8080> |
| **Voir les résultats** | <http://localhost:8081> |

1. Sur la page de vote, cliquez sur l'une des 4 propositions.
2. Sur la page des résultats, votre vote apparaît **en une seconde environ**, sans avoir besoin de recharger la page.

> **Bon à savoir** : chaque navigateur ne compte que pour **une seule personne**. Si vous revotez depuis le même navigateur, votre vote est **modifié**, pas ajouté. Pour simuler un autre votant, ouvrez une **fenêtre de navigation privée**.

---

## 7. Arrêter l'application

Toujours depuis le dossier du projet :

| Ce que vous voulez faire | Commande | Les votes sont… |
|---|---|---|
| Arrêter l'application | `docker compose down` | **conservés** : ils seront toujours là au prochain lancement |
| Arrêter **et tout effacer** | `docker compose down -v` | **définitivement supprimés** |

Pour relancer l'application plus tard, il suffit de refaire `docker compose up -d` (inutile de reconstruire les images).

> **Attention** : `docker compose down -v` (avec le `-v`) efface la base de données. N'utilisez cette commande que si vous voulez vraiment repartir de zéro.

---

## 8. En cas de problème

Pour voir ce qu'un service a écrit dans son journal (ses *logs*), remplacez `<service>` par `poll`, `redis`, `worker`, `db` ou `result` :

```bash
docker compose logs <service>
```

| Message ou symptôme | Cause | Solution |
|---|---|---|
| `… manquant dans .env` (par exemple `REDIS_PASSWORD manquant dans .env`) | Le fichier `.env` est absent, mal nommé, ou l'une des 4 variables est vide | Reprenez l'[étape 4](#4-configurer-les-mots-de-passe-obligatoire). Vérifiez que le fichier s'appelle exactement `.env`, qu'il est dans le dossier du projet, et que **les 4 lignes** ont une valeur. |
| `Cannot connect to the Docker daemon` | Docker n'est pas démarré | Windows et macOS : lancez **Docker Desktop**. Linux : `sudo systemctl start docker`. |
| `permission denied while trying to connect to the docker API` | (Linux) Votre utilisateur n'a pas le droit d'utiliser Docker | Ajoutez `sudo` devant les commandes `docker`, ou ajoutez votre utilisateur au groupe `docker`. Voir la [section 2.3](#23-sous-linux--si-vous-obtenez-permission-denied). |
| `port is already allocated` | Un autre programme ou un autre conteneur utilise déjà le port 8080 ou 8081 | Fermez ce programme ou arrêtez l'autre conteneur Docker qui l'utilise( trouver le conteneur : docker ps --filter publish=8080, fermer le conteneur et libérer le port : docker stop [NOM_DE_VOTRE_CONTENEUR]), puis relancez `docker compose up -d`. |
| `password authentication failed` dans les logs de `worker` ou `result` | Vous avez **changé** `POSTGRES_PASSWORD` après le premier lancement. La base de données garde le mot de passe défini lors de **sa création**. | Si vous pouvez perdre les votes existants : `docker compose down -v`, puis `docker compose up -d`. |
| Un service reste `(health: starting)` | Il est encore en train de démarrer | Attendez 30 secondes et relancez `docker compose ps`. |
| La page ne s'affiche pas dans le navigateur | Les services ne sont pas encore prêts | Vérifiez avec `docker compose ps` que tout est `(healthy)`, puis rechargez la page. |

---

## 9. Architecture technique

> Cette partie et les suivantes s'adressent à un public technique.

### 9.1. Organisation du dépôt

```
.
├── compose.yaml        Description des 5 services, des réseaux et du volume
├── .env.example        Modèle du fichier de secrets (à copier en .env)
├── schema.sql          Création de la table "votes", appliquée au 1er démarrage de PostgreSQL
├── poll/               Application de vote (Python/Flask) + son Dockerfile
├── worker/             Traitement des votes (Java/Maven) + son Dockerfile
└── result/             Page des résultats (Node.js) + son Dockerfile
```

Le détail de chaque application est décrit dans son propre README : [poll](poll/README.md), [worker](worker/README.md), [result](result/README.md).

### 9.2. Les images

| Service | Image | Construction |
|---|---|---|
| poll | `python:3.14-slim` | Dockerfile du projet |
| worker | `maven:3.9-eclipse-temurin-25` (build) → `eclipse-temurin:25-jre-alpine` (exécution) | Dockerfile du projet |
| result | `node:24-slim` | Dockerfile du projet |
| redis | `redis:8.12` | image officielle |
| db | `postgres:18` | image officielle |

### 9.3. Les réseaux

Chaque service n'est branché que sur les réseaux dont il a besoin :

```
 navigateur ─8080─┐                                ┌─8081─ navigateur
            ┌─────┴──────────── front ─────────────┴─────┐   (réseau normal)
            │    poll                            result    │
            └─────┬──────────────────────────────────┬────┘
        ┌─────────┴── redis-net ───────┐  ┌──────── db-net ─┴────────┐
        │  poll    redis    worker ────┼──┼── worker    db    result  │  (réseaux internes)
        └──────────────────────────────┘  └──────────────────────────┘
```

| Réseau | Type | Services | Rôle |
|---|---|---|---|
| `front` | normal | poll, result | Seul réseau qui permet de **publier des ports** vers l'extérieur |
| `redis-net` | **interne** | poll, redis, worker | Accès à la file d'attente |
| `db-net` | **interne** | worker, db, result | Accès à la base de données |

Conséquences :

- **poll ne peut pas joindre la base de données**, et **result ne peut pas joindre Redis** : depuis ces services, les noms `db` et `redis` sont introuvables ;
- redis, db et worker n'ont **aucun accès à internet** (réseaux `internal`) ;
- seuls poll (**8080**) et result (**8081**) publient un port. Redis et PostgreSQL ne sont **pas** accessibles depuis la machine hôte.

### 9.4. Le stockage

Les données de PostgreSQL sont stockées dans le volume nommé **`db-data`**, monté sur `/var/lib/postgresql` (le chemin utilisé à partir de PostgreSQL 18). Les votes survivent donc à l'arrêt et à la suppression des conteneurs (`docker compose down`).

Le fichier `schema.sql` est monté en lecture seule dans `/docker-entrypoint-initdb.d/` : PostgreSQL l'exécute automatiquement lors de la **création** de la base, c'est-à-dire quand le volume est vide.

### 9.5. Démarrage et surveillance

- Chaque service possède un **healthcheck** : `redis-cli ping` pour Redis, `pg_isready` pour PostgreSQL, et la route `/readyz` pour les trois applications.
- Les applications attendent que leurs dépendances soient **saines** avant de démarrer (`depends_on` avec `condition: service_healthy`) : poll attend redis, worker attend redis et db, result attend db.
- Tous les services utilisent `restart: unless-stopped` : ils redémarrent automatiquement s'ils s'arrêtent (par exemple quand le worker ou result perdent leur connexion à la base), sauf s'ils ont été arrêtés volontairement.

---

## 10. Choix techniques

### Gestion des secrets

- Les mots de passe sont lus depuis un fichier **`.env` non versionné** (exclu par `.gitignore` et par chaque `.dockerignore`). Le dépôt ne contient que le modèle `.env.example`, dont les mots de passe sont **vides**.
- Toutes les variables du `.env` sont injectées avec la syntaxe **`${VARIABLE:?message}`** : si l'une d'elles est absente ou vide, Docker Compose **refuse de démarrer** avec un message clair, au lieu de lancer un service mal configuré ou sans protection (Redis, en particulier, fonctionnerait sans mot de passe si celui-ci était vide).
- Chaque service ne reçoit **que les secrets dont il a besoin** : poll n'a pas le mot de passe de la base, result n'a pas celui de Redis.
- Redis est protégé par `--requirepass`. Son healthcheck s'authentifie via la variable `REDISCLI_AUTH`, lue directement par `redis-cli`, pour que le mot de passe n'apparaisse dans aucune commande.

### Dockerfiles

- **Images de base légères et officielles** (`slim`, `alpine`) : moins de paquets, donc des images plus petites et moins de vulnérabilités potentielles.
- **Versions fixées** au niveau qui apporte les nouvelles fonctionnalités (`node:24`, `python:3.14`, `redis:8.12`, `postgres:18`), tout en laissant passer les correctifs de sécurité.
- **Ordre des instructions optimisé pour le cache** : les fichiers de dépendances (`package*.json`, `requirements.txt`, `pom.xml`) sont copiés et installés **avant** le code. Modifier le code ne réinstalle donc pas les dépendances.
- **Utilisateur non-root** dans chaque image (`node`, `poll`, `worker`), placé juste avant le `CMD` : principe du moindre privilège. Si une application est compromise, l'attaquant ne peut ni modifier son code, ni installer d'outils.
- **`.dockerignore`** dans chaque service : ni secret (`.env`), ni fichier généré localement (`node_modules`, `__pycache__`, `target/`), ni fichier inutile à l'exécution n'entre dans les images.
- **poll** est servi par **gunicorn**, un serveur de production, et non par le serveur de développement de Flask.
- **result** installe ses dépendances avec **`npm ci`**, qui respecte exactement les versions du `package-lock.json`.
- **worker** utilise un **build multi-stage** : il est compilé avec Maven et le JDK, puis seul le `.jar` est copié dans une image qui ne contient qu'un JRE. L'image finale pèse environ **320 Mo**, contre environ **800 Mo** pour l'étape de compilation, et ne contient aucun outil de compilation.
- **`init: true`** sur les trois applications : Docker lance un mini-processus d'initialisation (`tini`) en PID 1, qui transmet les signaux à l'application et nettoie les processus zombies. C'est indispensable pour **result** : Node.js ignore le signal d'arrêt (`SIGTERM`) quand il est PID 1, et `docker compose down` attendait 10 secondes avant de le tuer brutalement (arrêt mesuré à 0,4 s avec `init`). gunicorn et la JVM gèrent déjà les signaux, mais l'option est appliquée aux trois applications par cohérence et par précaution.
- Les healthchecks utilisent **les outils déjà présents** dans chaque image (Python, Node.js, `wget` d'Alpine) : aucun outil supplémentaire comme `curl` n'est installé.