# Étape 8 : les bonnes pratiques, expliquées

> Ce document explique **tout** ce qui a été modifié à l'étape 8 et **pourquoi**. Il a deux usages : te permettre de **comprendre** chaque choix, et te permettre de le **défendre** en soutenance.
> Rien n'a été commité. La liste des commits à faire et l'ordre de push sont à la fin.

Le sujet le dit explicitement (page 5, *Good practices mastery*) :

> « You will have to justify your choices and explain why you made them. […] Having an application that just *works* is not enough, far from it! »

Pour chaque modification, ce document suit toujours le même plan :
- **Avant / Après** : ce qui a changé ;
- **Pourquoi** : le problème que ça règle ;
- **Alternatives écartées** : ce qu'on aurait pu faire d'autre, et pourquoi on ne l'a pas fait ;
- **Vérification** : comment on sait que ça marche ;
- **En soutenance** : la question probable et une réponse courte.

---

## Sommaire

| # | Modification | Fichier | Catégorie |
|---|---|---|---|
| 1 | Actions épinglées sur un **SHA de commit** | `chocolatine.yml` | Sécurité |
| 2 | Vérification de la **clé d'hôte SSH** réactivée (fin de `GIT_SSH_NO_VERIFY_HOST`) | `chocolatine.yml` | Sécurité |
| 3 | `permissions: contents: read` | `chocolatine.yml` | Sécurité |
| 4 | `persist-credentials: false` sur les checkouts | `chocolatine.yml` | Sécurité |
| 5 | `timeout-minutes` sur chaque job | `chocolatine.yml` | Robustesse / coût |
| 6 | `concurrency` | `chocolatine.yml` | Robustesse / coût |
| 7 | `ubuntu-24.04` au lieu de `ubuntu-latest`, `apt-get --no-install-recommends` | `chocolatine.yml` | Reproductibilité |
| 8 | `node:24` conservé (choix justifié) | `chocolatine.yml` | Reproductibilité |
| 9 | **Cache npm** avec `actions/cache` | `chocolatine.yml` | Performance |
| 10 | Zéro warning toléré : `-Werror` (C), `--max-warnings 0` (ESLint), correction du `useEffect` | `Makefile`, `package.json`, `App.tsx` | Qualité |
| 11 | `npm audit` sur les dépendances de production | `chocolatine.yml` | Sécurité |
| 12 | URL du miroir dans `env: MIRROR_URL` | `chocolatine.yml` | Maintenabilité |
| 13 | Indentation homogène (2 espaces), commentaires, noms de steps | `chocolatine.yml` | Lisibilité |
| 14 | Ce qu'on a **choisi de ne pas faire**, et pourquoi | — | Décisions |

---

## 1. Épingler les actions sur un SHA de commit

### Avant / Après

```yaml
# Avant
uses: actions/checkout@v7
uses: yesolutions/mirror-action@master

# Après
uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
uses: actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 # v6.1.0
uses: yesolutions/mirror-action@1708f16cdb28634fd3ba10c5c79abc91f5578a14 # v0.7.0
```

### Pourquoi

Quand tu écris `uses: quelqu-un/action@ref`, GitHub télécharge **à chaque run** le code de ce dépôt externe, tel qu'il est **à ce moment-là** pour cette `ref`. Ce code s'exécute ensuite **dans ton job**, avec accès à ce que le job manipule. Pour `mirror-action`, ça inclut ta **clé SSH privée**.

Tout dépend donc du type de `ref` :

| Type de ref | Exemple | Peut changer sans que tu le saches ? |
|---|---|---|
| Branche | `@master` | **Oui**, à chaque commit du mainteneur. C'est le rôle même d'une branche : un pointeur qui avance. |
| Tag | `@v7` | **Oui**. Un tag peut être supprimé et recréé sur un autre commit. `v7` est même *fait pour* bouger : il suit la dernière `v7.x.y`. |
| SHA de commit | `@3d3c42e…` | **Non**. Le SHA est l'empreinte cryptographique du contenu. Un autre contenu donne forcément un autre SHA. |

Seul le SHA garantit que le code exécuté est **exactement** celui que tu as choisi.

**Ce n'est pas théorique.** En mars 2025, l'action populaire `tj-actions/changed-files` a été compromise (CVE-2025-30066). L'attaquant a **redirigé les tags existants** (`v35`, `v44`…) vers un commit malveillant, qui affichait les secrets des workflows dans les logs. Des milliers de dépôts ont été touchés. Ceux qui avaient épinglé un SHA n'ont rien subi.

**Ce qu'un `mirror-action@master` compromis pourrait faire chez toi :**
- **voler `GIT_SSH_PRIVATE_KEY`**, c'est-à-dire l'envoyer vers un serveur externe. Avec cette deploy key en écriture, l'attaquant peut pousser n'importe quoi sur le miroir, le dépôt censé ne contenir **que du code validé**, celui qui part « en production » ;
- **lire le jeton GitHub** laissé par `actions/checkout` (voir le point 4).

### Le commentaire `# v7.0.1`

Un SHA est illisible pour un humain. Le commentaire en fin de ligne (`#` en YAML) indique la version **pour le lecteur**, sans effet sur l'exécution. C'est la convention utilisée partout, et les outils de mise à jour automatique comme Dependabot savent le maintenir à jour en même temps que le SHA.

### Comment les SHA ont été trouvés et vérifiés

Avec l'outil vu à l'étape 7, qui lit les refs d'un dépôt distant sans le cloner :

```bash
git ls-remote --tags https://github.com/actions/checkout      # v7.0.1 -> 3d3c42e5…
git ls-remote --tags https://github.com/actions/cache         # v6.1.0 -> 55cc8345…
git ls-remote --tags https://github.com/yesolutions/mirror-action  # v0.7.0 -> 1708f16c…
```

Petit piège : un tag **annoté** apparaît sur deux lignes. `refs/tags/vX` pointe vers l'objet tag, et `refs/tags/vX^{}` vers le **commit**. Il faut épingler le commit, donc la ligne `^{}` quand elle existe. Les trois tags choisis sont des tags « légers » : leur ligne unique pointe directement vers le commit.

**Passer de `@master` à `v0.7.0` change-t-il quelque chose pour `mirror-action` ?** Non. On l'a vérifié en clonant l'action :

```bash
git diff --stat v0.7.0 master
#  .pre-commit-config.yaml | 2 +-     <- seul fichier modifié : la config d'un outil du mainteneur
```

Le code exécuté (`entrypoint.sh`, `Dockerfile`, `action.yml`) est **identique**. On épingle donc une **version publiée** plutôt qu'un commit quelconque de `master`, pour un comportement strictement identique.

### Alternatives écartées

- **Épingler un tag (`@v0.7.0`)** : c'est mieux que `@master`, mais un tag reste mutable, comme l'a montré `tj-actions`.
- **Garder `@v7` pour `checkout`** au motif que l'action est officielle : un compte GitHub officiel peut aussi être compromis. Par ailleurs, la règle « tout en SHA » est plus simple à vérifier que « SHA sauf pour ceux en qui j'ai confiance ».

### Le coût de ce choix

Les mises à jour ne sont plus automatiques. Pour monter de version, il faut aller chercher le nouveau SHA avec `ls-remote`, lire ce qui a changé, puis mettre à jour la ligne et son commentaire. C'est **voulu** : on ne fait entrer du code tiers qu'après l'avoir regardé. Dans un vrai projet, on confie ce travail à **Dependabot**, qui ouvre une pull request à chaque nouvelle version.

### En soutenance

> **Q : Pourquoi ces longues chaînes à la place de `@v7` ?**
> R : Un tag ou une branche peuvent être déplacés par le propriétaire de l'action, ou par un attaquant qui a volé son compte, comme pour `tj-actions` en 2025. Un SHA est l'empreinte du contenu : il garantit que le code exécuté, qui manipule ma clé SSH privée, est exactement celui que j'ai vérifié. Le commentaire donne la version lisible.

---

## 2. Réactiver la vérification de la clé d'hôte SSH

C'est le changement le plus technique de l'étape. Il supprime le **compromis de sécurité** qu'on avait accepté pendant le bootstrap.

### Avant / Après

```yaml
# Avant
with:
  GIT_SSH_NO_VERIFY_HOST: "true"

# Après
env:
  GIT_SSH_COMMAND: 'ssh -i "$HOME/.ssh/id_rsa" -o IdentitiesOnly=yes -o UserKnownHostsFile="$HOME/.ssh/known_hosts" -o StrictHostKeyChecking=yes'
with:
  GIT_SSH_KNOWN_HOSTS: github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl
```

### Pourquoi `NO_VERIFY_HOST` posait problème

En SSH, **deux** vérifications ont lieu :

1. **Le serveur vérifie le client.** C'est le rôle de ta clé privée et de la deploy key : GitHub s'assure que c'est bien toi.
2. **Le client vérifie le serveur.** C'est le rôle du fichier `known_hosts` : il s'assure qu'il parle bien à **github.com**, et pas à un imposteur placé au milieu du réseau (attaque *man-in-the-middle*).

`GIT_SSH_NO_VERIFY_HOST: "true"` désactivait la vérification n°2. Concrètement, l'action configurait `StrictHostKeyChecking=no` et `UserKnownHostsFile=/dev/null` : « accepte n'importe quel serveur qui prétend être github.com ». Le risque est faible sur le réseau d'un runner GitHub, mais c'était un **trou de sécurité désactivé volontairement**, à justifier en soutenance. Il vaut mieux qu'il n'y ait rien à justifier.

### Pourquoi `GIT_SSH_KNOWN_HOSTS` ne marchait pas : le diagnostic

Voici ce que fait le script de l'action (`entrypoint.sh`) quand on lui donne `GIT_SSH_KNOWN_HOSTS` :

```bash
echo "${GIT_SSH_KNOWN_HOSTS}" > ~/.ssh/known_hosts
git config --global core.sshCommand "ssh -i ~/.ssh/id_rsa -o IdentitiesOnly=yes -o UserKnownHostsFile=~/.ssh/known_hosts"
```

Le `~` apparaît deux fois, mais il n'est **pas développé par le même programme** :

| Où | Qui développe le `~` | À partir de quoi | Résultat dans le conteneur de l'action |
|---|---|---|---|
| `> ~/.ssh/known_hosts` (ligne `echo`) | **bash** | la variable `$HOME` | `/github/home/.ssh/known_hosts` |
| `-i ~/.ssh/id_rsa` | le **shell** lancé par git (un `~` en début de mot) | `$HOME` | `/github/home/.ssh/id_rsa` ✅ |
| `UserKnownHostsFile=~/.ssh/known_hosts` | **ssh lui-même**, car le shell ne développe pas un `~` placé après un `=` | le dossier personnel **déclaré dans le système** pour l'utilisateur `root`, soit `/root` | `/root/.ssh/known_hosts` ❌ |

GitHub lance les actions Docker avec `HOME=/github/home`, alors que le dossier système de `root` est `/root`. Le fichier est donc **écrit** dans `/github/home/.ssh/`, mais ssh le **cherche** dans `/root/.ssh/`, où il n'existe pas. ssh ne connaît donc pas github.com et refuse la connexion : `Host key verification failed`. C'est exactement l'erreur qu'on avait eue pendant le bootstrap.

### Le correctif

Git consulte la variable d'environnement `GIT_SSH_COMMAND` **en priorité** sur le réglage `core.sshCommand` fixé par l'action (c'est documenté dans `man git`). On fournit donc notre propre commande ssh, avec des chemins **sans `~`** : `"$HOME/.ssh/known_hosts"`.

Git lance cette commande **à travers un shell**, qui remplace `$HOME` par `/github/home`. ssh reçoit ainsi le bon chemin. On ajoute `StrictHostKeyChecking=yes` pour rendre explicite qu'on **refuse** tout serveur inconnu.

Ce correctif suppose que les variables `env:` d'un step soient transmises au conteneur d'une action Docker. C'est le cas : c'est le mécanisme standard par lequel on configure ce type d'action.

### La clé d'hôte n'est **pas** un secret

```
github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl
```

C'est la **clé publique du serveur** github.com, publiée par GitHub dans sa documentation. N'importe qui la reçoit en se connectant. La mettre en clair dans le workflow ne viole donc **pas** la règle du sujet sur les valeurs sensibles.

Elle a été vérifiée par **deux canaux indépendants** :
1. `ssh-keyscan -t ed25519 github.com`, puis `ssh-keygen -lf`, donne l'empreinte `SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU`, celle publiée par GitHub ;
2. l'API HTTPS `https://api.github.com/meta`, protégée par TLS, liste **la même clé**.

Un attaquant devrait falsifier les deux canaux à la fois, c'est le principe d'une vérification croisée.

**Conséquence :** le secret `GIT_SSH_KNOWN_HOSTS` créé pendant le bootstrap ne sert plus à rien. **Supprime-le** (Settings → Secrets and variables → Actions). Un secret inutile, c'est de la confusion pour le prochain lecteur.

### Vérification : 4 tests en local avec Docker

On a construit en local l'image exacte de `mirror-action` v0.7.0, et on l'a lancée comme le fait GitHub (`HOME=/github/home`), avec une **clé SSH jetable** et un dépôt distant qui n'existe pas. Le message d'erreur indique **jusqu'où** la connexion est allée :

| Test | Configuration | Résultat | Interprétation |
|---|---|---|---|
| A | `GIT_SSH_KNOWN_HOSTS` seul (sans correctif) | `Host key verification failed.` | **Bug reproduit.** On échoue avant même l'authentification. |
| B | `GIT_SSH_KNOWN_HOSTS` + `GIT_SSH_COMMAND` (**le correctif**) | `Permission denied (publickey).` | **github.com est reconnu.** On échoue ensuite uniquement parce que la clé jetable n'a aucun droit, ce qui est normal. |
| C | Correctif + une **fausse** clé d'hôte | `Host key verification failed.` | La vérification est **réellement active** : un serveur à la mauvaise clé est refusé. |
| D | `GIT_SSH_NO_VERIFY_HOST` (ancienne config) | `Warning: Permanently added 'github.com'…` puis `Permission denied` | L'ancienne config acceptait le serveur **sans rien vérifier**. |

Le test C est indispensable. Sans lui, on aurait pu croire au succès alors que la vérification serait simplement restée désactivée.

### Alternatives écartées

- **Garder `NO_VERIFY_HOST`** : ça fonctionne, mais ça laisse un trou de sécurité qu'on sait maintenant boucher.
- **Remplacer `mirror-action` par un step `run:` qui fait `git push` à la main** : ce serait plus transparent, mais le sujet nous autorise explicitement cette action, et la réécrire ajoute du code à maintenir.
- **Mettre la clé d'hôte dans un secret** : ça marche, mais c'est trompeur, puisque ce n'est pas un secret. Une *variable* de dépôt (`vars`) serait acceptable, mais on la perdrait de vue en lisant le workflow.

### En soutenance

> **Q : Pourquoi ne pas avoir simplement mis `GIT_SSH_NO_VERIFY_HOST` ?**
> R : Parce que ça désactive la vérification de l'identité du serveur, et donc ouvre la porte à un *man-in-the-middle*. L'option `GIT_SSH_KNOWN_HOSTS` de l'action a un bug : ssh développe le `~` avec le dossier système `/root`, alors que l'action écrit le fichier dans `$HOME`, qui vaut `/github/home`. Je le contourne avec `GIT_SSH_COMMAND`, prioritaire sur la config de l'action. Je l'ai testé en local avec Docker, y compris le cas d'une fausse clé, qui est bien refusée.

---

## 3. `permissions: contents: read`

### Avant / Après

```yaml
# Avant : rien. Ce sont les permissions par défaut du dépôt qui s'appliquent.
# Après, en haut du workflow :
permissions:
  contents: read
```

### Pourquoi

Chaque job reçoit automatiquement un jeton `GITHUB_TOKEN`. Selon les réglages du dépôt ou de l'organisation, ce jeton peut avoir des droits **en écriture** par défaut : pousser du code, créer des releases, modifier des issues…

Nos jobs n'ont besoin que de **lire** le code (pour `actions/checkout`). Le miroir n'utilise **pas** ce jeton, il pousse en SSH avec la deploy key. C'est le **principe du moindre privilège** : chaque composant reçoit les droits dont il a besoin, et rien de plus. Si une étape est compromise, les dégâts sont limités à ce que permet le jeton : ici, lire.

Le déclarer dans le fichier a un autre avantage. Le comportement ne dépend plus d'un réglage du dépôt, invisible et modifiable par n'importe quel admin : il est **écrit dans le code**, versionné et relu. C'est important à l'étape 10, quand le workflow sera copié dans un autre dépôt, aux réglages inconnus.

### Alternatives écartées

`permissions: {}` (aucun droit) : impossible, `actions/checkout` a besoin de `contents: read` pour cloner un dépôt **privé**.

### En soutenance

> **Q : À quoi sert `permissions` ?**
> R : À réduire les droits du `GITHUB_TOKEN` au strict nécessaire, ici la lecture du code. Personne n'écrit sur le dépôt source avec ce jeton, et le miroir passe par SSH.

---

## 4. `persist-credentials: false`

### Avant / Après

```yaml
- uses: actions/checkout@… # v7.0.1
  with:
    persist-credentials: false   # ajouté dans les trois jobs
```

### Pourquoi

Par défaut, `actions/checkout` **garde le `GITHUB_TOKEN` sur le disque** après le clonage, dans la configuration git. Ça permet aux steps suivants de faire `git push` ou `git fetch` sans s'authentifier. Mais **n'importe quel step suivant** peut aussi le lire, y compris une action tierce comme `mirror-action`.

Aucun de nos steps n'a besoin de parler à GitHub avec ce jeton après le clonage :
- `cli` et `gui` ne font que compiler et tester ;
- `mirror-action` pousse vers le miroir avec **sa propre** clé SSH, et ne fait pas de `fetch` sur l'origine, car on a `PUSH_ALL_REFS: "false"` et le checkout avec `fetch-depth: 0` a déjà tout récupéré.

On le retire donc : ce qui n'est pas là ne peut pas fuiter.

### Comment ça se combine avec le point 3

C'est de la **défense en profondeur**. Même lu par une action malveillante, le jeton ne permettrait que la lecture (point 3). Mais sur un dépôt **privé**, la lecture permet déjà de voler tout le code source. On ferme donc les deux portes.

### En soutenance

> **Q : Pourquoi `persist-credentials: false` ?**
> R : Pour que le jeton GitHub ne reste pas sur le disque après le clonage, où une action tierce comme `mirror-action` pourrait le lire. Aucun step n'en a besoin ensuite.

---

## 5. `timeout-minutes`

### Avant / Après

```yaml
cli:    timeout-minutes: 10
gui:    timeout-minutes: 10
mirror: timeout-minutes: 5
```

### Pourquoi

Sans rien préciser, un job peut tourner jusqu'à **6 heures** (360 minutes) avant d'être tué par GitHub. Un test qui boucle à l'infini, un `npm ci` bloqué sur le réseau ou un `ssh` qui attend une réponse peuvent donc brûler **360 minutes** de ton quota mensuel de **2 000 minutes** pour un dépôt privé (chiffre du sujet, page 1). Ça fait près d'un cinquième du quota pour **un seul** run raté.

Les durées normales observées sont d'environ 30 secondes pour `cli`, 35 secondes pour `gui` et quelques secondes pour `mirror`. Les limites choisies laissent une **large marge**, environ dix fois la durée normale. On évite ainsi un faux échec un jour où le runner est lent, tout en coupant vite un job réellement bloqué.

### En soutenance

> **Q : Pourquoi 10 minutes ?**
> R : Le job dure moins d'une minute. Dix minutes laissent une marge confortable, et un job bloqué coûte au plus dix minutes au lieu de six heures, sur un quota de 2 000 minutes par mois.

---

## 6. `concurrency`

### Avant / Après

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: ${{ github.ref != 'refs/heads/main' }}
```

### Ce que ça fait

- **`group`** : deux runs du même workflow sur la **même branche** (`github.ref`) appartiennent au même groupe. Un groupe n'a jamais **plus d'un run en cours** à la fois. Les autres attendent, et si plusieurs attendent, seul le plus récent est gardé.
- **`cancel-in-progress`** : faut-il **annuler** le run en cours quand un nouveau arrive ?
  - **sur une branche de travail** : oui. Si tu pousses trois commits en une minute sur `fix/gui`, seul le résultat du dernier t'intéresse, et les deux premiers runs sont des minutes gaspillées ;
  - **sur `main`** : **non**. Le run en cours est peut-être en train de pousser le miroir.

### Pourquoi c'est important pour le miroir

`mirror-action` pousse avec `--force`. Imagine deux pushes rapprochés sur `main`, le commit A puis le commit B, **sans** `concurrency` :
1. les deux runs tournent en parallèle ;
2. le run de B finit le premier et pousse B sur le miroir ;
3. le run de A finit ensuite et pousse A **avec `--force`**. Le miroir **recule** à A, un code plus ancien que celui de la source.

Avec `concurrency`, le run de B **attend** la fin de celui de A. Le miroir reçoit A, puis B : l'ordre est garanti.

### En soutenance

> **Q : Pourquoi ne pas annuler aussi sur `main` ?**
> R : Parce qu'on interromprait peut-être un push vers le miroir en plein milieu. Et sans file d'attente, deux runs pourraient pousser dans le désordre et faire reculer le miroir, puisque le push est en `--force`.

---

## 7. `ubuntu-24.04`, `apt-get` et `--no-install-recommends`

### Avant / Après

```yaml
# Avant
runs-on: ubuntu-latest
run: |
  sudo apt update
  sudo apt install -y clang make …

# Après
runs-on: ubuntu-24.04
run: |
  sudo apt-get update
  sudo apt-get install -y --no-install-recommends clang make …
```

### Pourquoi `ubuntu-24.04` plutôt que `ubuntu-latest`

`ubuntu-latest` est un **alias** : GitHub décide vers quelle version il pointe, et le change lors de ses migrations. Le jour où il passe à la version suivante, **sans aucun commit de ta part** :
- clang change de version majeure, avec de nouveaux warnings, et ton `-Werror` les transforme en erreurs ;
- clang-tidy ajoute de nouvelles règles, et ton lint passe au rouge ;
- un paquet change de nom, et l'installation échoue.

Ta CI passerait au rouge sur du code **qui n'a pas changé**. C'est le pire type d'échec : on cherche le bug dans son code alors qu'il est dans l'environnement. Avec `ubuntu-24.04`, la montée de version devient **une décision**, prise dans un commit et testée.

C'est la même logique que le point 1 (« épingler ») et que `npm ci` avec `package-lock.json` : **un même commit doit donner le même résultat**. On appelle ça la *reproductibilité*.

**Vérifié :** les paquets s'installent et `make` / `make tests_run` / `make lint` passent dans une image `ubuntu:24.04` (clang 18.1.3), lancée en local avec Docker. Note que ta machine WSL utilise clang 21 : la CI et ton poste n'ont **pas** la même version. Si un jour un résultat diffère entre les deux, c'est la première piste à regarder.

### Pourquoi `apt-get` plutôt que `apt`

`apt` est fait pour un **humain** devant un terminal : barre de progression, couleurs, et une interface qui peut changer d'une version à l'autre. Il affiche d'ailleurs lui-même, quand on l'utilise dans un script :

```
WARNING: apt does not have a stable CLI interface. Use with caution in scripts.
```

`apt-get` est l'outil prévu pour les **scripts**, avec une interface stable.

### Pourquoi `--no-install-recommends`

Par défaut, apt installe aussi les paquets « recommandés », ceux qui sont utiles mais pas indispensables : documentation, outils annexes… En CI, c'est du temps de téléchargement pour rien. Cette option n'installe que les dépendances **obligatoires**. Elle a été testée dans `ubuntu:24.04`, et les trois commandes passent.

### En soutenance

> **Q : Pourquoi pas `ubuntu-latest` ?**
> R : C'est un alias qui change sans prévenir. Une nouvelle version de clang ou de clang-tidy pourrait faire passer ma CI au rouge sans que mon code ait changé. J'épingle la version pour que le résultat ne dépende que de mon commit.

---

## 8. `node:24` : conservé, mais c'est un choix

Ici, on n'a **rien changé**, mais il faut savoir justifier pourquoi.

- **Pourquoi un conteneur ?** `actions/setup-node` est **interdit** par le sujet, seules trois actions externes sont autorisées. L'image officielle `node:24` fournit Node 24, la version exigée par le README de l'application.
- **Pourquoi pas `node:24-alpine` ou `node:24-slim`, plus légères ?** Elles n'ont pas `git`. Sans git, `actions/checkout` ne clone pas vraiment le dépôt : il télécharge une archive, sans historique ni dossier `.git`. Alpine utilise en plus une autre bibliothèque C (musl), source de différences subtiles avec certains paquets npm. On gagnerait quelques secondes au prix de comportements différents.
- **Pourquoi pas un digest (`node:24@sha256:…`), comme pour les actions ?** Ce serait le maximum de reproductibilité, mais on se priverait des **correctifs de sécurité** de Node 24.x, publiés régulièrement. Épingler la version **majeure**, celle qu'exige le README, est le compromis habituel. Pour les actions, le risque est différent : il s'agit de code tiers qui manipule tes secrets.

---

## 9. Le cache npm (`actions/cache`)

### Avant / Après

```yaml
# Ajouté dans le job gui, avant npm ci :
- name: Trouver le dossier du cache npm
  id: npm-cache-dir
  run: echo "dir=$(npm config get cache)" >> "$GITHUB_OUTPUT"

- name: Restaurer le cache npm
  uses: actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 # v6.1.0
  with:
    path: ${{ steps.npm-cache-dir.outputs.dir }}
    key: npm-${{ runner.os }}-node24-${{ hashFiles('gui/package-lock.json') }}
    restore-keys: npm-${{ runner.os }}-node24-
```

### Ce qu'on met en cache, et ce qu'on n'y met pas

npm garde un cache des **paquets téléchargés** (les archives `.tgz`) dans un dossier personnel, en général `~/.npm`. On sauvegarde **ce dossier**, et **pas** `node_modules`.

Pourquoi pas `node_modules` ? Parce que `npm ci` **supprime** `node_modules` avant d'installer, pour garantir une installation propre qui correspond exactement au `package-lock.json`. Mettre `node_modules` en cache serait inutile, puisqu'il serait effacé, ou dangereux si on contournait `npm ci`, puisqu'on réutiliserait un état non garanti. Avec le cache npm, `npm ci` reste propre, mais il lit les paquets **sur le disque** au lieu de les retélécharger.

### La clé, ligne par ligne

- **`path`** : le dossier à sauvegarder. On le **demande à npm** (`npm config get cache`) au lieu de l'écrire en dur, car dans le conteneur `node:24`, le dossier personnel est `/github/home` et pas `/root`. C'est la méthode recommandée par la documentation d'`actions/cache`.
- **`key`** : l'identifiant du cache. `hashFiles('gui/package-lock.json')` calcule l'empreinte du fichier de verrouillage. Tant que les dépendances ne changent pas, la clé est la même et le cache est réutilisé. Si tu modifies une dépendance, le lock change, la clé change, et un nouveau cache est créé. `runner.os` et `node24` évitent de mélanger des caches d'environnements différents.
- **`restore-keys`** : le plan B. Si aucune clé exacte n'existe, par exemple après une mise à jour d'une dépendance, on restaure le cache **le plus récent** qui commence par ce préfixe. La plupart des paquets n'ont pas changé, et npm ne téléchargera que les nouveaux.

### Comportements à connaître

- **Premier run : `Cache not found`**, c'est normal. Le cache est **sauvegardé à la fin** du job, seulement si le job réussit (étape « Post Restaurer le cache npm »). Il sert à partir du run suivant.
- **Les caches sont rangés par branche.** Une branche peut utiliser les caches de `main`, mais `main` ne voit pas ceux d'une branche de travail. Le premier run sur `main` après la fusion d'une branche refera donc un `Cache not found`.
- **Comment vérifier que ça marche :** au deuxième run, le log du step affiche `Cache restored from key: npm-Linux-node24-…`, et `npm ci` est plus rapide. Compare les durées des deux runs dans l'onglet Actions.

### Pourquoi c'est une bonne pratique, au-delà de la vitesse

- **moins de minutes consommées**, et donc de quota ;
- **moins de dépendance au registre npm** : si `registry.npmjs.org` est lent ou en panne, une grande partie des paquets vient du cache.

### Alternatives écartées

- **Mettre en cache les paquets apt du job `cli`** : `apt-get` écrit dans `/var/cache/apt`, un dossier qui appartient à root. Le cacher demande des contorsions de permissions, pour un gain de quelques secondes. Le rapport coût/bénéfice est mauvais.
- **`actions/setup-node` avec `cache: npm`** : c'est la méthode la plus courante… mais l'action est **interdite** par le sujet.

### En soutenance

> **Q : Que se passe-t-il si je change une dépendance ?**
> R : `package-lock.json` change, donc son empreinte change, donc la clé change. Il n'y a pas de correspondance exacte, alors `restore-keys` restaure le cache le plus proche. npm ne télécharge que ce qui manque, et un nouveau cache est sauvegardé à la fin.

---

## 10. Zéro warning toléré

Le sujet (page 3) dit : « there are **no linting problems** ». Un warning **est** un problème de lint. Avant cette étape, la CI était verte avec **un** warning ESLint, ce qui ne respectait pas le sujet à la lettre.

### 10a. CLI : `-Werror` dans le Makefile

```makefile
# Avant
CFLAGS		=	-Wall -Wextra
# Après
CFLAGS		=	-Wall -Wextra -Werror
```

`-Werror` transforme tout **warning** de compilation en **erreur**. Un code qui génère un warning ne « build » plus, donc la CI est rouge et le miroir est protégé. Souviens-toi du warning `sign-compare` du début de l'étape 7 (comparaison `int` / `size_t`). Avec `-Werror`, il aurait bloqué la CI au lieu de passer inaperçu.

**Pourquoi dans le Makefile, et pas seulement dans le workflow ?** On aurait pu écrire `make CFLAGS="-Wall -Wextra -Werror"` dans le YAML. Mais alors :
- **ton `make` local et celui de la CI ne feraient plus la même chose** : tu aurais un build vert chez toi et rouge en CI, sans comprendre pourquoi ;
- les options seraient **recopiées** à deux endroits. Le jour où le Makefile change ses flags, la copie du workflow ne suit pas.

Règle : **la CI doit lancer exactement les commandes que tu lances en local.** C'est ce qui te permet de vérifier avant de pousser, comme on l'a fait tout au long de l'étape 7.

**Et clang-tidy ?** Il n'y avait rien à faire. Le fichier `cli/.clang-tidy` contient déjà `WarningsAsErrors: '*'`, donc tout warning de lint en C est déjà une erreur.

**Vérifié :** `make`, `make tests_run` (41/41) et `make lint` passent avec `-Werror`, en local (clang 21) et dans `ubuntu:24.04` (clang 18).

### 10b. GUI : `--max-warnings 0`

```json
// Avant
"lint": "eslint ."
// Après
"lint": "eslint . --max-warnings 0"
```

Par défaut, ESLint ne renvoie un code d'erreur (≠ 0) que s'il y a des **erreurs**. Les warnings s'affichent, mais le code de retour reste 0, donc le step est vert. `--max-warnings 0` dit : « au-delà de 0 warning, échoue ». Il est placé dans `package.json` pour la même raison que `-Werror` dans le Makefile : `npm run lint` fait la même chose chez toi et en CI.

**Vérifié :** avec l'**ancien** `App.tsx`, `npm run lint` renvoie maintenant `1` (`ESLint found too many warnings (maximum: 0)`). Avec le nouveau, il renvoie `0`.

### 10c. La correction du warning `useEffect` dans `App.tsx`

Le warning était :

```
React Hook useEffect has a missing dependency: 'expression'  react-hooks/exhaustive-deps
```

**Le problème.** L'effet lit `expression` et `result`, mais ne déclare que `[result]` comme dépendance. React ne relance donc l'effet que quand `result` change. C'est un piège classique (*stale closure*) : si tu calcules `2+3` puis `1+4`, le résultat reste `5`, donc l'effet ne se relance pas, et le titre de l'onglet affiche toujours `2+3 = 5`.

**Pourquoi la correction « évidente » serait mauvaise.** Ajouter `expression` aux dépendances fait taire le warning, mais l'effet se relance alors **à chaque frappe** dans le champ. Si tu tapes `2+3*` après avoir calculé `2+3`, le titre devient `2+3* = 5`, ce qui est faux. On ferait taire l'outil en créant un bug. C'est le principe « corriger la cause, pas le symptôme ».

**La vraie correction.** Le titre doit afficher **l'expression qui a produit le résultat**, pas le contenu actuel du champ. On mémorise donc cette expression au moment du calcul :

```tsx
const [resultExpression, setResultExpression] = useState('');

useEffect(() => {
  document.title = result === '' ? 'Infinite Calc' : `${resultExpression} = ${result.slice(0, 20)}`;
}, [result, resultExpression]);          // toutes les dépendances sont déclarées

function run(compute: () => string) {
  try {
    setResult(compute());
    setResultExpression(expression);     // l'expression qui a donné ce résultat
    setError('');
  } catch (err: unknown) {
    setResult('');
    setResultExpression('');
    setError(err instanceof Error ? err.message : String(err));
  }
}
```

Résultat :
- le titre ne bouge que lors d'un **calcul** ;
- il est mis à jour même quand deux calculs donnent le même résultat ;
- l'effet déclare toutes ses dépendances, donc le warning disparaît **parce que le code est juste**, et pas parce qu'on l'a masqué.

**Limite connue, non modifiée :** le bouton « Result + 1 » utilise aussi l'expression du champ (`2+3` donne un titre `2+3 = 6`). C'était déjà le cas avant. Ce n'est pas un warning, et changer ce comportement relèverait d'une décision produit, pas de la CI.

**Alternative écartée : `// eslint-disable-next-line`.** On masquerait le warning sans corriger le bug. Un correcteur qui voit un `eslint-disable` demandera pourquoi, et « pour que la CI passe » n'est pas une réponse acceptable.

**Vérifié :** `npm run build` ✅, `npm test` 41/41 ✅, `npm run lint` ✅ (0 warning).

### En soutenance

> **Q : Pourquoi rendre les warnings bloquants ?**
> R : Le sujet demande « no linting problems ». Un warning ignoré aujourd'hui devient un bug demain, comme le `useEffect`, qui affichait un titre faux. Et je l'ai mis dans le Makefile et le `package.json`, pas seulement dans la CI, pour que mes commandes locales et la CI donnent le même verdict.

**Nouveau scénario de démo possible :** ajoute une variable inutilisée dans un `.c`. Le build ❌ en CI grâce à `-Werror`, alors que sans ce flag, le code aurait été poussé sur le miroir.

---

## 11. `npm audit` sur les dépendances de production

### Ajouté

```yaml
- name: Audit des dépendances de production (npm audit)
  if: ${{ !cancelled() && steps.install-gui.outcome == 'success' }}
  run: npm audit --omit=dev --audit-level=high
```

### Ce que ça fait

`npm audit` compare les versions installées à une base publique de failles connues. Il renvoie un code d'erreur si une faille dépasse le seuil choisi.

- **`--omit=dev`** : on n'audite que les dépendances **de production** (`react`, `react-dom`), celles qui partent chez l'utilisateur dans `dist/`. Les dépendances de développement (ESLint, Vitest, Vite…) ne tournent que sur ta machine et en CI, jamais chez l'utilisateur.
- **`--audit-level=high`** : seules les failles **high** et **critical** bloquent. Les failles « low » et « moderate » s'affichent sans bloquer, ce qui évite d'être paralysé par des alertes mineures.

### État actuel

- Dépendances **de production** : `found 0 vulnerabilities` ✅.
- Dépendances **de développement** : **1 critique** dans `cross-spawn` et 1 faible dans `minimatch`. Les trois failles de `cross-spawn` concernent l'exécution de fichiers batch **sous Windows**. Elles n'ont pas d'impact sur un runner Linux, et ne sont pas livrées à l'utilisateur. C'est pour ça qu'on ne les rend pas bloquantes.

**Recommandation, hors CI :** lance `npm audit fix` dans `gui/`, vérifie build, tests et lint, puis fais-en un **commit séparé** (« GUI : mise à jour de cross-spawn et minimatch (npm audit fix) »). Ça modifie `package-lock.json` : c'est une autre idée, donc un autre commit.

### Le compromis, à connaître absolument

Contrairement à build, tests et lint, `npm audit` **n'est pas reproductible**. La base de failles change **tous les jours**. Un même commit peut être vert aujourd'hui et rouge demain, le jour où une faille est découverte dans `react`.

On l'accepte, parce que c'est précisément ce qu'on veut : ne pas pousser en « production » du code qui embarque une faille grave **connue**. Mais il faut le savoir. Si l'audit passe au rouge un jour sans que tu aies rien changé, ce n'est pas un bug de ta CI : c'est une nouvelle faille, et il faut mettre à jour la dépendance.

### Alternatives écartées

- **Auditer aussi les dépendances de dev** : la CI serait **rouge aujourd'hui**, à cause d'une faille Windows sans impact ici.
- **Ne pas auditer du tout** : le sujet parle de « production-ready code ». Embarquer une faille critique connue n'est pas « prêt pour la production ».

---

## 12. L'URL du miroir dans `env: MIRROR_URL`

### Avant / Après

```yaml
# Avant : l'URL au milieu du job mirror
REMOTE: git@github.com:Yohan-AVRONSART/chocolatine-mirror.git

# Après : en haut du fichier, puis utilisée dans le job
env:
  MIRROR_URL: git@github.com:Yohan-AVRONSART/chocolatine-mirror.git
…
REMOTE: ${{ env.MIRROR_URL }}
```

### Pourquoi

La **configuration** (ce qui change d'une installation à l'autre) est maintenant visible **en haut du fichier**, séparée de la **logique** (les jobs). À l'étape 10, tu sauras immédiatement quoi modifier.

### Pourquoi le nom du dépôt source reste écrit en dur dans le `if:` du job `mirror`

Le contexte `env` **n'est pas disponible** dans `jobs.<job_id>.if`. GitHub n'y autorise que `github`, `needs`, `vars` et `inputs` (c'est dans la documentation, et actionlint le signale). On ne peut donc pas écrire `if: github.repository == env.SOURCE_REPO`.

### Pourquoi pas des variables de dépôt (`vars.MIRROR_URL`) ?

Elles sont faites pour ça, mais elles ont un défaut **dangereux** ici. Si la variable n'est pas définie, par exemple après une copie du workflow dans un autre dépôt, elle vaut une chaîne vide. La condition du `if:` devient fausse, et le job `mirror` est ⊘ **silencieusement**, à chaque run, sans aucune erreur. Tu pourrais croire ton miroir à jour pendant des semaines. Une valeur écrite dans le fichier est visible, relue et versionnée.

Ces valeurs ne sont **pas sensibles** : une URL de dépôt et un nom de dépôt ne donnent aucun accès. La seule valeur sensible, la clé privée, est dans un **secret**.

---

## 13. Lisibilité : indentation, commentaires, noms

- **Indentation homogène à 2 espaces.** Avant, le job `cli` mélangeait 2 et 4 espaces, et il y avait une ligne vide parasite après `mirror:`. C'était valide, mais difficile à relire. On a choisi **2 espaces** parce que c'est la convention de la documentation GitHub, et surtout parce que c'est ce que produit **Prettier**. Ton VS Code a `formatOnSave`, donc à chaque sauvegarde, Prettier réindente le fichier. Avec 4 espaces, tu te battrais contre ton propre éditeur, et c'est probablement ce qui avait mélangé l'indentation du job `cli`.
- **Commentaires sur le *pourquoi*, pas sur le *quoi*.** `# Un seul run à la fois par branche…` explique une intention que le code seul ne dit pas. Un commentaire qui répéterait le code (`# lance make`) serait du bruit.
- **Noms de steps homogènes**, avec une majuscule et le format « Action (commande) », comme `Build (make)` ou `Tests (npm test)`. Dans l'onglet Actions, on voit tout de suite **quelle commande** a échoué.

---

## 14. Ce qu'on a choisi de **ne pas** faire, et pourquoi

Le sujet insiste : « beyond deciding what to do, **and what not to do** ». Ces choix-là se justifient aussi.

| Idée | Décision | Raison |
|---|---|---|
| **Ancres YAML** (`&cond` / `*cond`) pour ne pas répéter 7 fois `if: ${{ !cancelled() && … }}` | Non | La condition n'est pas identique entre `cli` et `gui` (`install-cli` contre `install-gui`). Chaque step reste lisible **seul**, sans remonter chercher une définition. On privilégie la clarté sur la concision. |
| **Ne pas lancer la CI sur le dépôt miroir** (elle y tourne aussi, et `mirror` y est ⊘) | Non | Coût : environ 2 minutes de quota par push (2 jobs, chacun arrondi à la minute), sur 2 000. Bénéfice : la preuve, visible sur le miroir, que le code qu'il contient passe la CI. Et l'anti-boucle (`github.repository == …`) y est démontrée. Si les minutes deviennent un problème, la bonne solution est de **désactiver Actions** dans les réglages du miroir (Settings → Actions), sans rien changer au code. |
| **Retirer `workflow_dispatch`** (un lancement manuel sur `main` pousse aussi le miroir) | Non, c'est voulu | Ça permet de **resynchroniser** le miroir à la main, par exemple après la rotation de la deploy key ou si quelqu'un a modifié le miroir par erreur, sans faire un commit vide. Le job `mirror` reste protégé par les checks. |
| **`paths-ignore`** (ne pas lancer la CI quand seul le README change) | Non | Le miroir doit recevoir **aussi** les changements de documentation. Sans run, rien ne serait poussé. |
| **Cache apt** | Non | Voir le point 9 : gain de quelques secondes, complexité de permissions. |
| **Auditer les dépendances de dev** | Non | Voir le point 11 : la faille actuelle ne concerne que Windows et n'est pas livrée. |
| **Protection de la branche `main`** (interdire le push direct, exiger une CI verte via une PR) | À faire à la main si possible | C'est un **réglage GitHub**, pas du code (Settings → Branches / Rules). Sur un dépôt **privé**, il faut un compte GitHub **Pro**, offert avec le *GitHub Student Developer Pack*. À mentionner en soutenance comme l'étape suivante logique : aujourd'hui, c'est le `needs` du job `mirror` qui protège le miroir, mais rien n'empêche un push direct d'un code rouge sur `main` de la **source**. |

---

## Vérifications réalisées

| Vérification | Outil | Résultat |
|---|---|---|
| Syntaxe et sémantique du workflow (contextes, `steps.<id>`, expressions, types) | **actionlint** (lancé dans Docker) | 0 erreur. Contrôle fait aussi avec une copie volontairement cassée, détectée comme attendu. |
| CLI avec `-Werror`, sur clang 21 (WSL) | `make`, `make tests_run`, `make lint` | 0 / 41/41 / 0 |
| CLI dans `ubuntu:24.04`, avec `apt-get --no-install-recommends` (clang 18) | Docker | install ok, 0 / 41/41 / 0 |
| GUI avec `--max-warnings 0` et le nouveau `App.tsx` (Node 24) | `npm run build`, `npm test`, `npm run lint` | 0 / 41/41 / 0 |
| L'ancien `App.tsx` est bien refusé | `npm run lint` | 1, « too many warnings » ✅ |
| Audit des dépendances de production | `npm audit --omit=dev` | 0 vulnérabilité |
| Correctif SSH : bug reproduit, correctif OK, fausse clé refusée | image `mirror-action` v0.7.0 dans Docker | tests A/B/C/D (point 2) |
| SHA des actions | `git ls-remote` et `git diff v0.7.0 master` | OK |
| Clé d'hôte de github.com | `ssh-keyscan` et `api.github.com/meta` | identiques, empreinte `+DiY3wvv…` |

### Ce qui ne peut être vérifié **que** sur GitHub, à contrôler après ton push

1. [ ] Les trois jobs démarrent : pas d'erreur `Unable to resolve action`, qui signalerait un SHA mal recopié.
2. [ ] `gui` → step « Restaurer le cache npm » : `Cache not found` au premier run, puis `Cache restored from key: npm-Linux-node24-…` au run suivant **sur la même branche**.
3. [ ] `gui` → step « Post Restaurer le cache npm » : `Cache saved` au premier run.
4. [ ] `mirror` (sur `main` uniquement) : le push passe. C'est **le** test réel du correctif SSH. Dans le log, il ne doit plus y avoir `Warning: Permanently added 'github.com'`, puisque la clé est déjà connue.
5. [ ] `git ls-remote git@github.com:Yohan-AVRONSART/chocolatine-mirror.git main` donne le même SHA que ton `main`.

**Si le point 4 échoue** (`Host key verification failed`) : le correctif SSH ne s'applique pas sur le vrai runner. Fais un `git revert` du commit du workflow (étape 7), puis envoie-moi le log du step.

---

### Résultats réels sur GitHub (09/12) ✅

| Vérification | Preuve dans les logs |
|---|---|
| Actions épinglées | `Download action repository 'actions/checkout@3d3c42e…' (SHA:3d3c42e…)` et `Build yesolutions/mirror-action@1708f16…` |
| `persist-credentials: false` | Dernière ligne du checkout : `Removing auth` |
| Cache npm | Run 1 : `Cache not found` puis `Cache saved`. Re-run : cache restauré, `npm ci` passe de 4 s à 2 s, pas de re-sauvegarde. **Gain réel : environ 5 s.** La baisse de 1 min 0 s à 41 s vient surtout de `Initialize containers` (37 s puis 22 s), c'est-à-dire de la variation du téléchargement de l'image `node:24`. Leçon : **on compare step par step, jamais sur la durée totale.** |
| Lint strict / audit | `eslint . --max-warnings 0` sans sortie ; `npm audit --omit=dev` affiche `found 0 vulnerabilities`, alors que `npm ci` (qui audite tout) signale 2 vulnérabilités en dev |
| **Correctif SSH** | `docker run … -e "GIT_SSH_COMMAND"`, donc la variable est transmise au conteneur ; `-v …_github_home:/github/home` confirme le `HOME` ; push `c526d67..87fac32 main -> main` ; **aucun** `Warning: Permanently added 'github.com'`. github.com a été reconnu, pas accepté à l'aveugle. |
| Miroir | `git ls-remote …chocolatine-mirror.git main` donne `87fac32` |

**L'observation à citer en soutenance.** `mirror-action` affiche toutes ses commandes, à cause d'un bug de son script : `[[ "${DEBUG}" -eq "true" ]]` compare des nombres, donc le mode debug est toujours actif. Elle a donc tenté d'afficher la clé privée dans les logs, et on y lit `GIT_SSH_PRIVATE_KEY='***'`. GitHub **masque automatiquement** toute valeur venant de `secrets.*`. Si la clé avait été écrite en clair dans le dépôt ou dans une variable normale, elle serait lisible par toute personne ayant accès aux logs. C'est la démonstration concrète de l'obligation d'utiliser des secrets. La clé d'hôte, elle, s'affiche en clair, ce qui est normal puisqu'elle est publique.

## Commits proposés (une idée = un commit)

**L'ordre compte** : le commit 3 rend le lint strict, donc la correction du warning (commit 2) doit être **avant**. Sinon, le commit 3 serait rouge à lui seul.

```bash
git add cli/Makefile
git commit -m "CLI : -Werror, tout warning de compilation devient une erreur"

git add gui/src/App.tsx
git commit -m "GUI : le titre affiche l'expression qui a produit le résultat (corrige le warning exhaustive-deps)"

git add gui/package.json
git commit -m "GUI : lint strict, aucun warning ESLint toléré (--max-warnings 0)"

git add .github/workflows/chocolatine.yml
git commit
```

Pour le dernier commit, ton éditeur s'ouvre. Écris un titre et un corps qui liste les changements. Le diff du workflow touche **toutes les lignes** à cause de la réindentation, donc le corps du message est le seul endroit où le relecteur verra ce qui a vraiment changé :

```
CI : bonnes pratiques (sécurité, reproductibilité, cache)

- actions épinglées sur un SHA de commit (checkout v7.0.1, cache v6.1.0, mirror-action v0.7.0)
- vérification de la clé d'hôte SSH réactivée (GIT_SSH_KNOWN_HOSTS + GIT_SSH_COMMAND), fin de NO_VERIFY_HOST
- permissions: contents: read et persist-credentials: false
- timeout-minutes et concurrency (pas d'annulation sur main)
- ubuntu-24.04 au lieu de ubuntu-latest, apt-get --no-install-recommends
- cache npm avec actions/cache (clé sur package-lock.json)
- npm audit sur les dépendances de production (niveau high)
- URL du miroir dans env.MIRROR_URL
- indentation homogène à 2 espaces
```

**Remarque honnête** : idéalement, on aurait fait un commit par changement du workflow, en commençant par la réindentation seule. Comme celle-ci modifie toutes les lignes, ça rendait l'exercice très lourd. Le corps détaillé du message compense. En soutenance, si on te pose la question, dis-le : c'est un compromis conscient.

### Ordre de push conseillé

1. **D'abord une branche** : `git switch -c ci/bonnes-pratiques`, les 4 commits, puis `git push -u origin ci/bonnes-pratiques`. `cli` et `gui` tournent avec la nouvelle config, et `mirror` est ⊘ puisqu'on n'est pas sur `main`. Vérifie les points 1 à 3 de la liste ci-dessus. Pousse un second commit, ou relance le run avec « Re-run », pour voir le cache restauré.
2. **Ensuite `main`** : `git switch main`, `git merge ci/bonnes-pratiques` (fast-forward), puis `git push`. C'est **seulement là** que le job `mirror` teste le correctif SSH (point 4).

---

## À faire sur GitHub, à la main

- [ ] **Supprimer le secret `GIT_SSH_KNOWN_HOSTS`** dans `chocolatine-source` (Settings → Secrets and variables → Actions). Il ne sert plus : la clé d'hôte, publique, est dans le workflow.
- [ ] *(optionnel)* Protection de branche sur `main`, si ton compte a GitHub Pro (Student Pack).
- [ ] *(recommandé, commit séparé)* `npm audit fix` dans `gui/`, puis build, tests et lint, puis commit.

## Impact sur l'étape 10 (repo Epitech)

> **Décision de l'équipe pédagogique (10/12)** : le **dépôt Epitech est la source** de la CI, et un dépôt **perso** (`chocolatine-mirror`) reste le miroir. Cette décision remplace les deux versions précédentes de ce paragraphe.

Ce qui change :
1. **le `if:` du job `mirror`** : `github.repository == 'EpitechMscProPromo2029/T-DOP-502-PAR-5-1-chocolatine-3'` ;
2. **le secret `GIT_SSH_PRIVATE_KEY`**, à créer dans le dépôt Epitech. Idéalement, ce sera une **nouvelle** paire de clés dédiée, avec sa propre deploy key sur le miroir ;
3. **`MIRROR_URL` ne change pas**, puisque le miroir reste `chocolatine-mirror`.

Une fois le `if:` modifié, `chocolatine-source` ne pousse plus le miroir : son job `mirror` sera ⊘. C'est voulu, car **une seule source** doit alimenter un miroir. Deux sources qui poussent en `--force` sur le même dépôt s'écraseraient mutuellement.

Grâce à `permissions:` (point 3), le comportement du jeton ne dépend pas des réglages de l'organisation Epitech.

---

## Mise à jour (10/12) : passage aux runners self-hosted d'Epitech

Ce changement **remplace le point 7** (`ubuntu-24.04`) : le dépôt Epitech est devenu la source de la CI.

**Le problème.** Dans l'organisation Epitech, les runners hébergés par GitHub ne démarrent pas. L'annotation affichée était : *« The job was not started because recent account payments have failed or your spending limit needs to be increased »*. C'est la facturation Actions de l'organisation, sur laquelle on n'a aucune prise. L'équipe pédagogique a indiqué d'utiliser `runs-on: self-hosted`.

**La méthode : diagnostiquer avant de concevoir.** Un job temporaire `diag`, poussé sur une branche pour que le miroir reste ⊘, a mesuré l'environnement :
- **Ubuntu 24.04.5**, x86_64 ;
- l'utilisateur `runner`, avec `sudo` sans mot de passe ;
- **Docker 29.10.1** ;
- **aucun** outil préinstallé : ni clang, ni make, ni node.

Les `Runner name` de chaque job sont **tous différents** (`gzbb9`, `mq5qm`, `d6mdt`) : ce sont des runners **éphémères**, très probablement des pods Kubernetes (le serveur de cache est en `.svc.cluster.local`), un par job. Le cache npm fonctionne avec le serveur de cache d'Epitech.

**La décision : `cli` dans un conteneur `ubuntu:24.04`** (option B).
- `runs-on: self-hosted` ne garantit pas l'OS. Le conteneur **rétablit la reproductibilité** que donnait `ubuntu-24.04` : c'est le workflow qui fixe la version de clang, pas Epitech.
- Pas de `sudo` (on est root dans le conteneur), et aucune modification de la machine partagée.
- Cohérence : `cli` et `gui` tournent tous les deux dans un conteneur.
- Ça a été testé en local, avec la même image et les mêmes commandes.

**Deux détails à savoir expliquer :**
1. **L'installation se fait avant le checkout.** L'image `ubuntu:24.04` n'a pas git. Sans git, `actions/checkout` télécharge une simple archive, sans dépôt git. On installe donc `git` et `ca-certificates` d'abord, ce dernier pour le HTTPS. Ce step utilise `working-directory: .`, car `infinite_calc/cli` n'existe pas encore avant le checkout.
2. **`DEBIAN_FRONTEND: noninteractive`.** Dans un conteneur vierge, certains paquets, comme `tzdata`, peuvent poser une question à l'installation. Sans terminal pour y répondre, le job resterait bloqué jusqu'au `timeout-minutes`.

**Le `if:` du job `mirror`** désigne maintenant `EpitechMscProPromo2029/T-DOP-502-PAR-5-1-chocolatine-3`. Seul le dépôt Epitech alimente le miroir, et `chocolatine-source` devient une archive.

**`timeout-minutes` prend un nouveau sens.** Sur des runners **partagés** par toute la promo, un job bloqué ne coûte plus des minutes facturées : il **prive les autres étudiants** d'un runner. Le délai ne compte pas le temps passé en file d'attente.

---

## Antisèche soutenance, en une phrase par choix

| Choix | En une phrase |
|---|---|
| SHA épinglés | Un tag peut être déplacé (`tj-actions`, 2025), un SHA non : le code qui touche ma clé est celui que j'ai vérifié. |
| `known_hosts` | Je vérifie l'identité de github.com au lieu de faire confiance à n'importe quel serveur. Bug de l'action contourné par `GIT_SSH_COMMAND`, et testé. |
| `permissions` | Moindre privilège : le jeton ne fait que lire, le miroir passe par SSH. |
| `persist-credentials` | Le jeton ne reste pas sur le disque, où une action tierce pourrait le lire. |
| `timeout-minutes` | Un job bloqué coûte 10 minutes, pas 6 heures sur 2 000 par mois. |
| `concurrency` | Pas de runs inutiles sur les branches, et sur `main`, les pushes vers le miroir restent dans l'ordre. |
| `ubuntu-24.04` puis conteneur `ubuntu:24.04` | Même commit, même résultat. Sur les runners self-hosted d'Epitech, c'est le conteneur qui fixe l'OS et la version de clang. |
| `node:24` | Version exigée par le README. `setup-node` est interdit, alpine et slim n'ont pas git. |
| Cache npm | Clé = empreinte du lock. On cache les téléchargements, pas `node_modules`, puisque `npm ci` le recrée. |
| `-Werror` / `--max-warnings 0` | Le sujet dit « no linting problems ». C'est dans le Makefile et `package.json` pour que local = CI. |
| `useEffect` | Corrigé à la cause (expression mémorisée), pas masqué par un `eslint-disable`. |
| `npm audit` | Seulement la production, seulement high et critical. Je sais qu'il n'est pas reproductible, et c'est voulu. |
| Pas d'ancres YAML | Chaque step reste lisible seul, la clarté avant la concision. |
