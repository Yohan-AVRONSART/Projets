# Chocolatine : CI de l'Infinite Calc

Ce dépôt contient un pipeline d'**intégration continue** (GitHub Actions) pour l'**Infinite Calc**, une calculatrice sur entiers de taille arbitraire livrée en deux versions : une en ligne de commande (C) et une page web (TypeScript / React).
À chaque push, le pipeline vérifie que les deux versions **compilent**, **passent leurs tests** et **respectent le lint**. Si tout est vert sur `main`, il pousse le code vers un **dépôt miroir**, qui ne contient donc que du code validé.

L'application est fournie par le projet Epitech *Chocolatine*, dans un état volontairement dégradé. Elle a été corrigée au fil des runs de la CI ; le détail de chaque correction est dans l'historique git. Ce README se suffit à lui-même : il décrit l'application, puis le pipeline.

## Organisation du dépôt

```
.
├── .github/
│   └── workflows/
│       └── chocolatine.yml   ← le pipeline (seul fichier « CI » du dépôt)
├── infinite_calc/            ← l'application (fournie, puis corrigée)
│   ├── README.md             ← README d'origine de l'application (en anglais), conservé tel quel
│   ├── cli/                  ← version C : Makefile, src/, include/, tests/ (Criterion)
│   └── gui/                  ← version web : Vite + React, tests Vitest, ESLint
└── README.md                 ← ce fichier
```

## L'application : Infinite Calc

Une calculatrice qui évalue des expressions sur des **entiers de n'importe quelle taille**, écrite deux fois. Les deux versions partagent le même usage et les mêmes algorithmes : les nombres sont manipulés comme des **chaînes de chiffres décimaux**, sans type « grand entier » natif.

### Ce qu'elle sait calculer

- les opérations `+`, `-`, `*` (ou `x`), `/`, `%` et `^`, en nombre quelconque, avec les **priorités habituelles**, les **parenthèses** et le **moins unaire** ;
- `/` est la division **entière**, tronquée vers zéro (`-7 / 2` donne `-3`), et `%` son reste, du **signe du dividende** (`-7 % 2` donne `-1`) ;
- `^` est la puissance. Elle a la priorité la plus forte et s'associe **à droite** : `2 ^ 3 ^ 2` vaut `2 ^ 9`, soit `512`, et `-2 ^ 2` vaut `-4`. Les exposants négatifs sont refusés.

### Version ligne de commande (`infinite_calc/cli/`)

**Prérequis** : `clang`, `make`, `libcriterion-dev`, `gcovr`, `llvm` (pour `llvm-cov`), `libclang-rt-dev`, `clang-tidy`.
Sur Ubuntu / Debian :

```bash
sudo apt-get install clang make libcriterion-dev gcovr llvm libclang-rt-dev clang-tidy
```

| Commande | Rôle |
|---|---|
| `make` | compile l'exécutable `infinite_calc` |
| `make tests_run` | compile et lance les tests unitaires |
| `make coverage` | affiche le rapport de couverture du dernier `make tests_run` |
| `make lint` | vérifie la qualité du code avec `clang-tidy` |
| `make clean` / `make fclean` / `make re` | règles de nettoyage habituelles |

**Utilisation :**

```bash
./infinite_calc "(2 + 3) * 4 - 10 / 3"                         # 17
./infinite_calc 123456789123456789 x 987654321987654321 + 1    # 121932631356500531347203169112635270
```

Les arguments sont **joints par des espaces**, donc l'expression peut être passée entre guillemets ou non. Mets-la entre guillemets si elle contient `*` ou des parenthèses, car le shell les interprète ; `x` peut remplacer `*`.

Le programme quitte avec le code **84** en cas d'erreur : expression invalide, division par zéro ou exposant négatif.

### Version web (`infinite_calc/gui/`)

**Prérequis** : Node.js 24 (LTS).

| Commande | Rôle |
|---|---|
| `npm ci` | installe les dépendances exactes de `package-lock.json` |
| `npm run build` | vérifie les types et construit le site dans `dist/` |
| `npm test` | lance les tests unitaires |
| `npm run coverage` | lance les tests et affiche le rapport de couverture |
| `npm run lint` | vérifie la qualité du code avec ESLint |
| `npm run dev` | démarre un serveur local pour utiliser la calculatrice |

**Utilisation :** `npm ci`, puis `npm run dev`, puis ouvre l'adresse affichée dans le terminal, en général `http://localhost:5173`. Saisis une expression et valide avec `=`. Le bouton **Result + 1** ajoute 1 au dernier résultat.

## Le pipeline

### Quand se déclenche-t-il ?

| Déclencheur | Effet |
|---|---|
| `push` sur n'importe quelle branche | les vérifications tournent ; le miroir n'est poussé que depuis `main` |
| `workflow_dispatch` (onglet **Actions** → *Chocolatine CI* → **Run workflow**) | relance manuelle, utile pour resynchroniser le miroir sans faire de commit |

### Les trois jobs

```mermaid
flowchart LR
    push([push]) --> cli & gui
    cli["cli<br/>build · tests · couverture · lint"] --> mirror
    gui["gui<br/>build · tests · couverture · lint · audit"] --> mirror
    mirror["mirror<br/>push SSH vers le miroir"]
```

`cli` et `gui` tournent **en parallèle**, sur des machines séparées. `mirror` attend les deux (`needs`).

Les jobs tournent sur les **runners auto-hébergés** (*self-hosted*) de l'organisation Epitech : des machines Ubuntu éphémères, avec Docker, recréées pour chaque job. Les versions de l'OS et des outils ne dépendent pas de ces machines, car `cli` et `gui` tournent chacun dans un **conteneur** dont l'image est fixée dans le workflow.

| Job | Environnement | Étapes (dans l'ordre) |
|---|---|---|
| `cli` | conteneur `ubuntu:24.04` + paquets apt (git, clang, Criterion, gcovr, llvm, clang-tidy) | `make` → `make tests_run` → `make coverage` → `make lint` |
| `gui` | conteneur `node:24`, cache npm | `npm ci` → `npm run build` → `npm test` → `npm run coverage` → `npm run lint` → `npm audit --omit=dev --audit-level=high` |
| `mirror` | runner self-hosted (l'action tourne dans son propre conteneur) | clone complet du dépôt → push de `main` vers le miroir (`yesolutions/mirror-action`) |

Ce qui rend le code « non prêt » :

- **build** : la moindre erreur, et aussi le moindre **warning** (`-Werror` côté C) ;
- **tests** : un seul test en échec ;
- **lint** : la moindre erreur ou le moindre **warning** (`WarningsAsErrors` pour clang-tidy, `--max-warnings 0` pour ESLint) ;
- **audit** : une faille *high* ou *critical* connue dans une dépendance **livrée** à l'utilisateur.

La **couverture** est un rapport informatif, sans seuil : elle ne fait échouer le job que si l'outil lui-même plante.

Dans un job, les vérifications sont **indépendantes** : si les tests échouent, le lint tourne quand même. Un seul run suffit donc pour voir **tous** les problèmes. Seul un échec de l'installation arrête le job, puisque plus rien ne peut tourner.

### Quand le miroir est-il poussé ?

Il faut **les trois** conditions :

1. `cli` **et** `gui` sont verts ;
2. le push est sur `main` ;
3. le workflow tourne dans le dépôt source. C'est l'**anti-boucle** : le miroir contient lui aussi ce workflow, mais il ne doit pas se repousser lui-même.

Seule la branche `main` est poussée, avec ses tags. Le miroir est une copie **exacte** : son `main` est écrasé (`--force`) par celui de la source.

### Lire un résultat

| Ce que tu vois | Ce que ça veut dire |
|---|---|
| `cli` ✅ `gui` ✅ `mirror` ✅ | tout est vérifié et le miroir est à jour |
| `cli` ou `gui` ❌, `mirror` ⊘ | le code n'est **pas prêt** : le miroir est protégé et n'a pas bougé. Ouvre le job rouge pour voir quel step a échoué. |
| `cli` ✅ `gui` ✅ `mirror` ⊘ | c'est normal **hors de `main`**, ou dans le dépôt miroir lui-même (anti-boucle) |
| `cli` ✅ `gui` ✅ `mirror` ❌ | le code est bon, mais **le push vers le miroir a échoué**. Voir [Problèmes fréquents](#problèmes-fréquents). |

⊘ (*skipped*) n'est pas un échec : le job n'a **pas démarré**, parce que ses conditions n'étaient pas remplies.

## Mettre en place la CI sur ses dépôts

Il faut **deux dépôts privés** : une **source**, où l'on travaille et où tourne la CI, et un **miroir**, qui ne reçoit que le code validé. Ici, la source est le dépôt Epitech du projet et le miroir un dépôt personnel.

Il faut aussi des **runners** pour exécuter les jobs :
- **dans l'organisation Epitech**, ce sont les runners `self-hosted` fournis par l'école. Les runners hébergés par GitHub n'y démarrent pas, faute de minutes Actions pour l'organisation ;
- **sur un compte personnel** sans runner auto-hébergé, remplace les trois `runs-on: self-hosted` par `runs-on: ubuntu-24.04`. Les dépôts privés personnels ont 2 000 minutes gratuites par mois. Comme `cli` et `gui` tournent dans des conteneurs, le résultat est le même.

1. **Générer une paire de clés SSH dédiée** au miroir, sur ta machine :
   ```bash
   ssh-keygen -t ed25519 -N "" -C "chocolatine-mirror" -f ~/.ssh/chocolatine_mirror
   ```
   Tu obtiens une clé **privée** (`chocolatine_mirror`) et une clé **publique** (`chocolatine_mirror.pub`). La clé privée ne doit **jamais** être commitée, ni collée ailleurs qu'à l'étape 3.
2. **Dans le dépôt miroir** : *Settings* → *Deploy keys* → *Add deploy key*. Colle la clé **publique** et coche **Allow write access**.
   Une *deploy key* ne donne accès qu'à **ce** dépôt : si elle fuit, seul le miroir est exposé, pas ton compte.
3. **Dans le dépôt source** : *Settings* → *Secrets and variables* → *Actions* → *New repository secret*, avec le nom `GIT_SSH_PRIVATE_KEY` et pour valeur le contenu **complet** de la clé **privée**, lignes `-----BEGIN…` et `-----END…` comprises.
4. **Adapter [`chocolatine.yml`](.github/workflows/chocolatine.yml)** à tes dépôts. Deux valeurs sont à changer, et aucune n'est secrète :
   - `env.MIRROR_URL`, en haut du fichier : l'URL **SSH** du miroir (`git@github.com:<compte>/<miroir>.git`) ;
   - le `if:` du job `mirror` : `github.repository == '<compte>/<source>'`.
5. **Dans le dépôt miroir**, désactiver Actions : *Settings* → *Actions* → *General* → *Disable actions*. Le miroir contient aussi ce workflow, et le push du miroir (fait avec la deploy key) le déclencherait. Sans runner `self-hosted` sur le compte du miroir, `cli` et `gui` y resteraient bloqués en file d'attente. Le code arrive dans le miroir déjà validé, il n'y a rien à y exécuter.
6. **Pousser sur `main`**, puis vérifier que les trois jobs sont verts et que le miroir a reçu le commit :
   ```bash
   git ls-remote git@github.com:<compte>/<miroir>.git main   # doit afficher le même SHA que ton main
   ```

### Problèmes fréquents

| Symptôme (log du job `mirror`) | Cause probable |
|---|---|
| `Permission denied (publickey)` | le secret ne correspond pas à la deploy key, ou la deploy key n'a pas **Allow write access** |
| `Host key verification failed` | la clé d'hôte de github.com (`GIT_SSH_KNOWN_HOSTS` dans le workflow) est fausse ou a changé. Compare-la avec celle que publie GitHub. |
| `mirror` toujours ⊘, même sur `main` | le nom du dépôt dans le `if:` ne correspond pas exactement à `<compte>/<source>` |
| `ERROR: Repository not found` | l'URL de `MIRROR_URL` est fausse |

## Reproduire les vérifications en local

La CI lance **exactement** les commandes décrites dans [L'application](#lapplication--infinite-calc), dans cet ordre. Un vert en local doit donc donner un vert en CI : c'est ce qu'il faut vérifier **avant chaque push**.

**Version CLI** (prérequis : voir [plus haut](#version-ligne-de-commande-infinite_calccli)) :

```bash
cd infinite_calc/cli
make             # build, avec -Werror
make tests_run   # tests unitaires
make coverage    # rapport de couverture (après tests_run)
make lint        # clang-tidy
```

**Version web** (prérequis : Node.js 24) :

```bash
cd infinite_calc/gui
npm ci
npm run build
npm test
npm run coverage
npm run lint                               # --max-warnings 0
npm audit --omit=dev --audit-level=high
```

Chaque commande renvoie **0** si tout va bien. Tu peux le vérifier avec `echo $?`. C'est ce code, et non l'affichage, que la CI utilise pour décider du vert ou du rouge.

> Différence connue avec la CI : selon ta distribution, ta version de clang peut différer de celle du conteneur `ubuntu:24.04` (clang 18). Si un résultat diffère entre ta machine et la CI, c'est la première piste à vérifier. Pour reproduire **exactement** l'environnement de la CI, lance les commandes dans le même conteneur :
> ```bash
> docker run --rm -it -v "$PWD/infinite_calc/cli:/cli" -w /cli ubuntu:24.04 bash
> # puis : apt-get update && apt-get install -y --no-install-recommends clang make libcriterion-dev gcovr llvm libclang-rt-dev clang-tidy
> ```

## Choix techniques

Les choix qui ne relèvent pas du « ça marche », mais du « c'est fait proprement ».

| Choix | Pourquoi |
|---|---|
| Actions épinglées par **SHA de commit** (`@3d3c42e… # v7.0.1`) | Un tag ou une branche peuvent être déplacés par le propriétaire de l'action, ou par un attaquant (cas `tj-actions/changed-files`, 2025). Un SHA garantit que le code exécuté, qui manipule la clé SSH, est celui qui a été vérifié. |
| Seules `actions/checkout`, `actions/cache` et `yesolutions/mirror-action` | Exigence du sujet. Node est fourni par l'image `node:24` plutôt que par `setup-node`, qui est interdite. |
| Vérification de la **clé d'hôte** de github.com (`GIT_SSH_KNOWN_HOSTS` + `GIT_SSH_COMMAND`) | Empêche un serveur imposteur (*man-in-the-middle*) de recevoir le push. `GIT_SSH_COMMAND` contourne un bug de `mirror-action`, qui cherche `known_hosts` dans `/root` au lieu de `$HOME`. La clé d'hôte est **publique**, ce n'est pas un secret. |
| Clé privée dans un **secret** | Aucune valeur sensible dans le dépôt. GitHub masque aussi les secrets dans les logs (`***`). |
| **Deploy key** plutôt qu'un jeton personnel | Elle ne donne accès qu'au dépôt miroir. Une fuite n'expose ni le compte ni les autres dépôts. |
| `permissions: contents: read` | Moindre privilège : le `GITHUB_TOKEN` ne sert qu'à lire le code, puisque le miroir passe par SSH. |
| `persist-credentials: false` | Le jeton n'est pas laissé sur le disque après le clonage, où une action tierce pourrait le lire. |
| `needs: [cli, gui]` + `if:` sur `main` et sur le dépôt source | Le miroir ne reçoit que du code validé, venant de `main`, et ne se repousse pas lui-même. |
| Steps indépendants (`!cancelled() && install == success`) | Un seul run montre **tous** les problèmes, au lieu de s'arrêter au premier. |
| `-Werror`, `--max-warnings 0`, `WarningsAsErrors` | Le sujet exige « aucun problème de lint ». Ces options sont dans le `Makefile` et le `package.json`, pas seulement dans la CI, pour que le local donne **le même verdict** que la CI. |
| Runners `self-hosted` d'Epitech | Imposés par l'école : les runners hébergés par GitHub ne démarrent pas dans l'organisation, faute de minutes Actions. Un job de diagnostic a d'abord mesuré leur environnement (Ubuntu 24.04, Docker, `sudo`, aucun outil préinstallé). Ils sont éphémères : chaque job a un runner différent. |
| `cli` dans un conteneur `ubuntu:24.04` | Reproductibilité : `runs-on: self-hosted` ne dit rien de l'OS, qu'Epitech peut changer. Le conteneur fixe la version de clang, donc un même commit donne le même résultat. Il évite aussi `sudo` (on est root dans le conteneur) et ne modifie pas la machine partagée. |
| Installation **avant** le checkout dans `cli` | L'image `ubuntu:24.04` ne contient pas git, sans lequel `actions/checkout` ne ferait qu'une copie des fichiers, sans dépôt git. On installe donc `git` et `ca-certificates` d'abord. |
| `apt-get --no-install-recommends` + `DEBIAN_FRONTEND=noninteractive` | `apt-get` est l'outil stable pour les scripts (`apt` est fait pour un humain). On n'installe que le nécessaire, et aucun paquet ne peut bloquer le job en posant une question interactive. |
| Cache npm (`actions/cache`, clé = empreinte de `package-lock.json`) | On met en cache les paquets téléchargés, pas `node_modules`, que `npm ci` recrée. Le cache est invalidé automatiquement quand les dépendances changent. |
| `npm audit --omit=dev --audit-level=high` | Bloque une faille grave **connue** dans ce qui est livré à l'utilisateur. Ce n'est pas reproductible, la base de failles évolue chaque jour, et c'est voulu. |
| Couverture sans seuil | Information utile, sans pousser à écrire des tests « pour le chiffre ». |
| `concurrency` (annulation hors de `main` seulement) | Économise des minutes sur les branches. Sur `main`, garantit que les pushes vers le miroir se font **dans l'ordre**, sans qu'un ancien run écrase un plus récent. |
| `timeout-minutes` (10 / 10 / 5) | Un job bloqué libère son runner au bout de quelques minutes, au lieu de 6 heures (la limite par défaut). Sur des runners **partagés** par toute la promo, un job bloqué en prive les autres. Le délai ne compte pas l'attente en file. |
| Ce qui n'a **pas** été fait | Pas d'ancres YAML (chaque step reste lisible seul), pas de cache apt (gain faible, complexité de permissions), pas d'audit des dépendances de dev (non livrées). |
