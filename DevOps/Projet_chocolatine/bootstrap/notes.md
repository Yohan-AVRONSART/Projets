# Notes — Chocolatine

## Plan du projet

Légende : ✅ fait · 🔶 en cours · ⬜ à faire

### ✅ Étape 0 — Bootstrap

- [X] Repos `chocolatine-source` / `chocolatine-mirror`, clé SSH, deploy key, secret
- [X] Mirroring qui fonctionne

### ✅ Étape 1 — Tout faire à la main (en local)

- [X] Installer les outils CLI (apt)
- [X] Lancer les 7 commandes du README, noter les codes de sortie
- [X] Node 24 par défaut (`nvm alias default 24`)
- [X] Répondre aux questions d'analyse (en bas de ce fichier)

### ✅ Étape 2 — Préparer le repo source

- [X] Supprimer `what_time_is_it.yml` et `repository_size.yml` (bootstrap)
- [X] Commit du code de l'Infinite Calc (`cli/`, `gui/`, `README.md`) **sans le corriger**
- [X] Vérifier qu'aucun fichier parasite (Zone.Identifier, `node_modules/`, binaires) n'est commité

### ✅ Étape 3 — Concevoir avant d'écrire

- [X] Décider : 1 job ou plusieurs ? Lesquels ? Dans quel ordre ? (dessiner le schéma)
- [X] Décider : quels événements déclenchent la CI (`push` obligatoire, autres ?)
- [X] Décider : comment avoir Node 24 sur le runner sans `actions/setup-node`

### ✅ Étape 4 — Job(s) CLI

- [X] Installer les dépendances sur le runner
- [X] Build (`make`), tests (`make tests_run`), lint (`make lint`) — un step chacun
- [X] Vérifier dans l'onglet Actions que ça échoue **pour les bonnes raisons**

### ✅ Étape 5 — Job(s) GUI

- [X] Node 24 sur le runner
- [X] `npm ci`, build, tests, lint — un step chacun

### ✅ Étape 6 — Mirroring conditionnel

- [X] Le mirroring ne tourne **que si** tous les checks passent
- [X] Adapter l'anti-boucle du bootstrap
- [X] Aucune valeur sensible en clair (secrets / variables)

### ✅ Étape 7 — Corriger le code, scénario par scénario (CLI ✅, GUI ✅, scénarios de démo ✅)

- [X] Corriger une erreur à la fois, observer la CI à chaque push
- [X] Atteindre le tout vert → le mirror reçoit le code
- [X] Garder de quoi **rejouer** chaque scénario en soutenance (CLI cassée, test web qui échoue, tout va bien…)

### ✅ Étape 8 — Bonnes pratiques (à justifier en soutenance)

- [ ] Cache npm avec `actions/cache` (autorisé) — déplacé ici : d'abord le fonctionnel, ensuite l'optimisation
- [ ] Passer en revue le workflow : noms, versions des actions, durée, permissions, déclenchements inutiles, cache…
- [ ] Pour chaque choix : savoir dire **pourquoi** (et pourquoi pas l'alternative)

### ✅ Étape 9 — Documentation

- [X] README racine autonome (app + pipeline + mise en place + local + choix techniques), français

### ✅ Étape 10 — Rendu et soutenance (technique terminée le 10/12 ; reste l'entraînement oral)

- [X] Décision pédago : le **dépôt Epitech est la SOURCE**, `chocolatine-mirror` (perso) le miroir ; runners **self-hosted** Epitech
- [X] Workflow + code poussés sur le dépôt Epitech, miroir alimenté depuis Epitech
- [X] Antisèche des scénarios : `/home/yohan/Projet_chocolatine/antiseche_scenarios.md` (11 scénarios rejoués)
---

## Étape 1 : tout faire à la main

### Installation

Commande apt (sans backticks : en shell, `` `clang` `` exécuterait clang !) :

```bash
sudo apt update
sudo apt install clang make libcriterion-dev gcovr llvm libclang-rt-dev clang-tidy
```

Node : `nvm install 24` → `v24.23.0` (npm 11.21.3). ⚠️ Pas encore la version par défaut (nouveau terminal → v22).

### Résultats

Code de sortie : `0` = succès, autre = échec. C'est **lui** que GitHub Actions regarde.

| Version | Commande           | Code | ✅ / ❌ | Cause (résumé)                                                             |
| ------- | ------------------ | ---- | ------- | ---------------------------------------------------------------------------- |
| CLI     | `make`           | 2    | ❌      | `No rule to make target 'src/bignom.c'`                                    |
| CLI     | `make tests_run` | 2    | ❌      | même erreur `src/bignom.c`                                                |
| CLI     | `make lint`      | 2    | ❌      | `bignom.c` introuvable + erreurs dans `main.c`                           |
| GUI     | `npm ci`         | 0    | ✅      | installe 185 paquets — ⚠️ `npm audit` : 2 vulnérabilités (1 critique) |
| GUI     | `npm run build`  | 1    | ❌      | 3 erreurs TypeScript dans `App.tsx`                                        |
| GUI     | `npm test`       | 1    | ❌      | 10 tests échouent sur 41 (2 fichiers)                                       |
| GUI     | `npm run lint`   | 1    | ❌      | 9 erreurs + 1 warning ESLint                                                 |

### Logs détaillés

**CLI — `make` / `make tests_run`**

```
make: *** No rule to make target 'src/bignom.c', needed by 'infinite_calc'.  Stop.
make: *** No rule to make target 'src/bignom.c', needed by 'tests_run'.  Stop.
```

**CLI — `make lint`** (extrait)

```
error: no such file or directory: '.../cli/src/bignom.c' [clang-diagnostic-error]
main.c:39:16: error: 84 is a magic number; consider replacing it with a named constant [readability-magic-numbers]
main.c:42:12: error: incompatible integer to pointer conversion assigning to 'char *' from 'int'
main.c:42:14: error: call to undeclared function 'bignum_eval'; ISO C99 and later do not support implicit function declarations
main.c:46:16: error: 84 is a magic number; consider replacing it with a named constant [readability-magic-numbers]
make: *** [Makefile:26: lint] Error 1
```

**GUI — `npm run build`**

```
src/App.tsx(3,10): error TS2724: '"./evaluate"' has no exported member named 'evalute'. Did you mean 'evaluate'?
src/App.tsx(7,48): error TS2345: Argument of type 'number' is not assignable to parameter of type 'string | (() => string)'.
src/App.tsx(38,75): error TS2345: Argument of type 'number' is not assignable to parameter of type 'string'.
```

**GUI — `npm test`** (extrait)

```
FAIL  src/evaluate.test.ts > evaluate > goes left to right        ('1 - 2 - 3')
FAIL  src/evaluate.test.ts > evaluate > raises powers before unary minus
      expected '-4' to be '4'
Test Files  2 failed (2)
     Tests  10 failed | 31 passed (41)
```

**GUI — `npm run lint`**

```
App.tsx    11:29  error    Expected '===' and instead saw '=='            eqeqeq
App.tsx    12:6   warning  React Hook useEffect has a missing dependency   react-hooks/exhaustive-deps
App.tsx    18:19  error    Unexpected any                                  @typescript-eslint/no-explicit-any
bignum.ts   4:1   error    Unexpected var, use let or const instead        no-var
bignum.ts   5:1   error    Unexpected var, use let or const instead        no-var
bignum.ts  24:7   error    'neg' is never reassigned. Use 'const'          prefer-const
bignum.ts  26:28  error    Expected '!==' and instead saw '!='             eqeqeq
bignum.ts  82:17  error    Expected '===' and instead saw '=='             eqeqeq
bignum.ts 145:16  error    Unexpected any                                  @typescript-eslint/no-explicit-any
bignum.ts 146:9   error    'tmp' is assigned a value but never used        @typescript-eslint/no-unused-vars
✖ 10 problems (9 errors, 1 warning)
```

### À analyser (toi)

- Pourquoi `src/bignom.c` fait échouer les **trois** commandes CLI ? (`ls cli/src` vs `SRC` dans le Makefile)
- `84 is a magic number` : bug ou qualité de code ? Et `bignum_eval` non déclarée ?
- Est-ce que le **warning** ESLint seul ferait échouer `npm run lint` ? Est-ce souhaitable ?
- `npm ci` réussit mais signale une vulnérabilité **critique** : la CI devrait-elle s'en soucier ?

### Questions

- Nouveau terminal, `node --version` → ? Comment rendre la 24 par défaut ?
- Le runner GitHub a-t-il Node ? Quelle version ? (`actions/setup-node` est interdit) --> **`container: node:24`**
- 1 seul job ou plusieurs jobs pour les 6 vérifications ? Pourquoi ? --> **2 jobs (`cli` et `gui`) en parallèle, puis `mirror`**
- --> on ne mirrore que `main`

---

## Étape 3 : décisions de conception

### Décision A — Structure des jobs : 2 jobs de vérification + 1 job de mirroring

```
  push / workflow_dispatch
   │
   ├──▶ cli  : checkout → install apt → build → tests → lint ─┐
   │                                                          ├──(needs)──▶ mirror
   └──▶ gui  : checkout → npm ci     → build → tests → lint ─┘
```

**Pourquoi 2 jobs (et pas 1 ni 6) :**

- **Pas 1 seul job** : CLI et GUI sont indépendants. Si la CLI ne compile pas, on veut quand même savoir si la GUI va bien. Deux jobs = exécution **en parallèle** + résultats séparés dans l'onglet Actions.
- **Pas 6 jobs** : chaque job démarre sur une machine neuve → il faudrait réinstaller les outils (apt ×3, `npm ci` ×3). Plus lent, et plus coûteux : 2 000 min/mois en privé, et chaque job est **arrondi à la minute supérieure**.
- **`mirror` attend les deux** avec `needs: [cli, gui]` : si l'un échoue, `mirror` est ignoré → le code cassé n'atteint jamais le mirror.

**Lancer tous les checks même si l'un échoue :** les steps de vérification (build, tests, lint) ont la condition `if: ${{ !cancelled() }}`.

- Par défaut, le premier step en échec arrête le job → si `make` échoue, on ne saurait pas si le lint passe.
- `!cancelled()` = « exécuter sauf si **j'ai annulé** le run ». Le job reste rouge si un step a échoué.
- **Pourquoi pas `always()`** : `always()` s'exécute **même après une annulation** → impossible d'arrêter proprement un run lancé par erreur.
- (Équivalent : `success() || failure()`.)

### Décision B — Déclencheurs et mirroring de `main` seulement

**Déclencheurs :**

- `push` — **obligatoire** (sinon le projet n'est pas évalué). Les vérifications tournent sur **toutes** les branches : savoir si une branche est prête **avant** de la fusionner dans `main`.
- `workflow_dispatch` — bouton « Run workflow » dans l'onglet Actions : lance un **nouveau** run sur le **dernier** commit d'une branche, sans commit vide. Utile en soutenance.
  - ≠ « Re-run all jobs », qui rejoue **le même run** (même commit, même version du workflow).

**Mirroring : uniquement `main`, avec deux réglages complémentaires :**

| Réglage                                | Où                                    | Ce qu'il empêche                                                                                   |
| --------------------------------------- | -------------------------------------- | --------------------------------------------------------------------------------------------------- |
| `if: github.ref == 'refs/heads/main'` | sur le job `mirror`                  | qu'un push sur une autre branche soit mirroré                                                      |
| `PUSH_ALL_REFS: "false"`              | dans le `with:` de `mirror-action` | qu'un push sur `main` emporte **toutes** les branches (défaut : `refs/remotes/origin/*`) |

- **`github.ref` plutôt que `github.ref_name`** : `ref_name` vaut `main` pour la branche `main` **mais aussi pour un tag nommé `main`**. `github.ref` (`refs/heads/main`) désigne **uniquement** la branche.
- Shell ↔ expression : `$GITHUB_REF` (dans `run:`) = `github.ref` (dans `if:`).

### Décision C — Environnement : `container: node:24` pour la GUI, `ubuntu` + apt pour la CLI

> ⚠️ **Dépassé (10/12)** : runners `self-hosted` Epitech, et `cli` tourne maintenant dans `container: ubuntu:24.04` (voir Contexte de reprise).

| Option pour Node 24                 | ✅                                                             | ❌                                                                |
| ----------------------------------- | -------------------------------------------------------------- | ----------------------------------------------------------------- |
| Node préinstallé du runner        | zéro config                                                   | version choisie par GitHub, **peut changer sans prévenir** |
| Installation à la main (nvm)       | version contrôlée                                            | lent, script à maintenir                                         |
| **`container: node:24`** ✔ | version **garantie et reproductible**, rien à installer | notions Docker nécessaires                                       |

- `container:` est un **mot-clé** de GitHub Actions (comme `runs-on`), **pas une action** → autorisé par le sujet.
- `node:24` = image **officielle** de Docker Hub, exactement la version demandée par le README.
- Variantes `-slim` / `-alpine` : plus légères, mais il leur manque des outils (ex. `git` pour `actions/checkout`) → à étudier à l'étape 8.
- **CLI** : `runs-on: ubuntu-…` + la commande `apt` de l'étape 1. Question pour l'étape 8 : `ubuntu-latest` ou version fixe (`ubuntu-24.04`) ? Même raisonnement que pour Node.

### ⚠️ Pièges YAML repérés pour l'étape 4

- `if: !cancelled()` → **erreur YAML** : `!` en début de valeur est un symbole spécial en YAML. Toujours écrire `if: ${{ !cancelled() }}`.
- Si l'**installation** échoue, inutile de lancer build/tests/lint : `!cancelled()` seul les lancerait quand même → à affiner à l'étape 4.

---

## Étape 7 : journal des corrections

### CLI ✅ (branche `fix/cli`) — build ✅ · tests 41/41 ✅ · lint ✅

| #  | Vérif.      | Problème                                                                                         | Correction                                                                    | Type                                                                                      |
| -- | ------------ | ------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| 1  | build        | Makefile : `src/bignom.c` au lieu de `bignum.c` → build, tests et lint KO                    | nom du fichier                                                                | faute de frappe (config)                                                                  |
| 2  | build        | `bignum.c` : `;` manquant (`int carry = 0`) + variable `count` inutilisée                | `;` + suppression                                                           | syntaxe                                                                                   |
| 3  | build        | `main.c` : appel à `bignum_eval`, qui n'existe pas (header : `bignum_evaluate`)            | nom de la fonction                                                            | faute de frappe                                                                           |
| 4  | build + lint | `int len = strlen(...)` : warning signé/non signé **et** lint *narrowing conversion*  | `size_t len` (type de retour de `strlen`)                                 | type — **une cause, deux alertes**                                                 |
| 5  | lint         | `main.c` : nombre magique `84`                                                                | `#define EXIT_ERROR 84`                                                     | qualité                                                                                  |
| 6  | tests        | `mag_add` : dernière retenue perdue (`999 + 1 = 0`)                                          | allouer `len + 1` chiffres, écrire la retenue dans `res[0]`              | logique                                                                                   |
| 7  | tests        | **4 tests faux** : `10-3=6`, `12*12=124`, `100/7=15`, `2^10=2048`                   | attendus corrigés : 7, 144, 14, 1024                                         | **le test avait tort** (preuve : calcul à la main + Python, `pow::huge` passait) |
| 8  | tests        | `parse` ne retire pas les zéros de tête → `normalize("007")`, et `sub("009","10") = 999` | `strip_zeros(strdup(...))` dans `parse`                                   | logique — **corrigé à la source, pas dans normalize**                            |
| 9  | tests        | `op_div` oublie le signe (`-7 / 2 = 3`)                                                       | `with_sign(lhs.neg != rhs.neg, ...)` comme `op_mul`                       | logique                                                                                   |
| 10 | tests        | `-` associatif à droite (`1 - 2 - 3 = 2`)                                                    | boucle au lieu de récursion dans `parse_expr`                              | logique (associativité)                                                                  |
| 11 | tests        | `^` associatif à gauche (`2 ^ 3 ^ 2 = 64`)                                                   | récursion au lieu de boucle dans `parse_power` (= la grammaire du fichier) | logique (associativité)                                                                  |
| 12 | lint         | `if` sans accolades                                                                             | accolades                                                                     | qualité (piège *goto fail*)                                                           |
| 13 | lint         | nombre magique `48`                                                                             | `'0'` (code ASCII de zéro, déjà utilisé ailleurs)                       | qualité                                                                                  |
| 14 | lint         | paramètres `a`, `b` trop courts                                                              | `lhs`, `rhs` (convention du fichier)                                      | qualité                                                                                  |

**Leçons à ressortir en soutenance :**

- Une erreur en cache d'autres (Makefile → `;` → `bignum_eval` → tests → lint).
- On ne modifie un test **que** si son attendu est prouvé faux — jamais pour masquer un bug.
- Corriger la **cause**, pas le symptôme (`size_t`, `parse`).
- Une CI verte ≠ code sans bug : `main.c` ne libère pas `result` et ne vérifie pas le retour de `join_args` — ni le compilateur ni le linter ne le voient.

### GUI ✅ (branche `fix/gui`) — build ✅ · tests 41/41 ✅ · lint ✅ (1 warning `useEffect`, non bloquant)

| # | Vérif. | Problème | Correction | Type |
|---|---|---|---|---|
| 1 | build | `App.tsx` importe `evalute` (n'existe pas) | `evaluate` (import + appel) | faute de frappe |
| 2 | build | `useState<string>(0)` : nombre au lieu de chaîne | `''` (et **pas** `'0'` : compile, mais affiche un « 0 » au démarrage) | type — **compiler ≠ correct** |
| 3 | build | `add(result \|\| '0', 1)` | `'1'` (les nombres sont des chaînes) | type |
| 4 | tests | **4 tests faux** : `-2+5=-3`, `-4*-5=-20`, `9/3=3.0`, `-2^2=4` | 3, 20, 3, `-4` (README : « `-2 ^ 2` is `-4` ») | **le test avait tort** |
| 5 | tests | `/` rangé avec `+ -` dans le parseur (`2 + 6 / 2 = 4`) | `/` dans `term` (= la grammaire du fichier) | priorité |
| 6 | tests | regex `isValid` non ancrée (`'12a'` accepté) | `/^-?[0-9]+$/` | logique |
| 7 | tests | `mulMag` ne retire qu'un zéro (`0 * 123 = 000`) | `stripZeros` (bonus : supprime un `==`) | logique |
| 8 | tests | raccourci de `sub` sans signe (`3 - 5 = 2`, et donc `1 - 2 - 3 = 2`) | raccourci supprimé, `addNum` gère les signes | logique — **un bug, deux tests** |
| 9 | tests | `mod` prend le signe du diviseur (`-7 % 2 = 1`) | signe du **dividende** (README) | logique |
| 10 | lint | `==`/`!=`, `var`, `let` jamais réassigné, `any`, `tmp` inutilisée | `===`/`!==`, `const`, `unknown` (catch) / inférence (`sub`), suppression | qualité |

### Scénario « tout va bien » ✅ (09/12)

- `fix/cli` puis `fix/gui` fusionnées dans `main` (fast-forward).
- **source** : `cli` ✅ `gui` ✅ `mirror` ✅
- **mirror** : 1 seule branche (`main`), dernier commit `3dcd022` = source ; workflow : `cli` ✅ `gui` ✅ `mirror` ⊘ (anti-boucle)

### Scénarios d'échec — prédictions (CI sur `main`)

| # | Casse | cli | gui | mirror | build | tests | lint |
|---|---|---|---|---|---|---|---|
| S1 | `;` manquant dans `cli/src/eval.c` | ❌ | ✅ | ⊘ | ❌ | ❌ (`tests_run` recompile `src/`) | ❌ (clang-tidy parse `src/`) |
| S2 | attente de test fausse (`cli/tests/test_bignum.c`) | ❌ | ✅ | ⊘ | ✅ | ❌ | ✅ |
| S3 | `==` au lieu de `===` dans `gui/src/bignum.ts` | ✅ | ❌ | ⊘ | ✅ | ✅ | ❌ (`eqeqeq`) |

- `mirror` n'est **jamais rouge** : il ne démarre pas (`needs` + `success()` implicite) → **⊘ skipped, 0s**. Dire « ignoré / protégé », pas « en échec ».
- Tous les steps du job cassé **tournent** grâce à `!cancelled()` (décision A) : rouge = a tourné et échoué ; ⊘ = n'a pas tourné.
- **Piège** : sur une branche de démo, `mirror` est ⊘ à cause du `if: refs/heads/main` → ne prouve rien sur `needs`. La preuve doit se faire **sur `main`**.

### Scénario S2 rejoué sur `main` ✅ (09/12)

1. Référence : `git ls-remote git@github.com:Yohan-AVRONSART/chocolatine-mirror.git main` → `3dcd022` (= `git rev-parse main`).
2. Casse : `add::mixed_signs` attend `"6"` au lieu de `"3"` → commit `17c2f15` « Démo soutenance : attente volontairement fausse … sera revert ». Vérif locale avant push : build 0 / tests ≠0 / lint 0.
3. CI run #23 : `cli` ❌ (build ✅, tests ❌, **lint ✅ après l'échec**), `gui` ✅, `mirror` ⊘ 0s. Log Criterion : `test_bignum.c:9` (ligne du helper `expect`, pas du test → le **nom** du test fait foi), `Error 1` (unit_tests) puis exit code 2 (make).
4. Miroir toujours à `3dcd022` alors que source = `17c2f15` → **le code cassé n'a pas été copié**.
5. Retour au vert **sans réécrire l'historique** : `git revert HEAD` → `c526d67` (1 ligne inversée, « This reverts commit 17c2f15… »). Local 0/0/0 (`make` : « Nothing to be done » = code 0, pas une erreur).
6. Push → `cli` ✅ `gui` ✅ `mirror` ✅ ; `ls-remote` → `c526d67`. Le miroir reçoit **B et B'** (il pousse la ref `main`, dont l'historique contient la casse).

À la soutenance : rejouer S2 (ou S3 côté GUI) exactement ainsi — référence `ls-remote`, casse, ⊘ + miroir inchangé, `revert`, ✅ + miroir à jour.

---

## 🤖 Contexte de reprise (pour Claude, après compactage) — à jour du 10/12/2026 au soir

### Où on en est en une phrase
**Le projet est techniquement TERMINÉ.** `main` = dépôt Epitech = miroir = `b91ce9d`, tout est vert, tout est documenté. Il ne reste que l'entraînement à la soutenance et deux options facultatives.

### Rôle et façon de travailler (inchangé)
- **Je suis le prof**, en **français** : j'explique, je pose des questions, je fais **prédire avant de pousser**, je relis avant commit.
- « Corrige-moi X / fais-moi X » → je le **fais** et j'explique en détail (cause, alternatives écartées, vérification). Sinon je donne des pistes.
- Je ne **commite / pousse jamais** : je donne les commandes et les messages (`git add -p` pour séparer). Yohan commite lui-même.
- Règles martelées : une idée = un commit (et **chaque commit doit laisser la CI verte**) · vérifier en local avant de pousser · corriger la cause pas le symptôme · ne modifier un test que s'il est prouvé faux · compile ≠ correct · CI verte ≠ sans bug · comparer **step par step**, jamais sur la durée totale · méfiance envers les **dégradations silencieuses** (ex. `hashFiles` d'un chemin faux → clé vide, tout reste vert).
- **Toujours vérifier soi-même** (lire le fichier, lancer la commande, rejouer dans Docker) avant d'affirmer. Marquer « déduit » ce qui n'a pas été rejoué.
- Habitudes de Yohan : saute souvent les prédictions (relancer, puis donner la réponse) ; messages de commit parfois vagues (« refacto et correction path », « création du readme ») ; a déjà poussé directement sur `main` ; oublie le ménage des branches. Il apprécie les listes claires d'étapes numérotées.

### Organisation du dépôt local
- Chemin : `/home/yohan/Projet_chocolatine/bootstrap` (le nom du dossier est resté « bootstrap »).
- Arborescence suivie : `.github/workflows/chocolatine.yml`, `README.md` (le **README du projet**, en français, autonome), `infinite_calc/` (= l'application : `README.md` d'origine en anglais, `cli/`, `gui/`). Déplacement fait le 10/12 (`adf0097`, en un seul commit avec les chemins CI).
- Sources de l'app en **CRLF** (préserver : python `newline=''`). `package.json` aussi en CRLF.
- **Remotes** : `origin` = `git@github.com:EpitechMscProPromo2029/T-DOP-502-PAR-5-1-chocolatine-3.git` (source, `main` le suit) ; `perso` = `chocolatine-source` (ARCHIVE : ne plus y pousser, Actions désactivé, plus de secret).
- Hors dépôt (jamais commités) : `notes.md` (exclu via `.git/info/exclude`), `/home/yohan/Projet_chocolatine/explications_tache8.md` (étape 8 expliquée + section self-hosted + antisèche « une phrase par choix »), `/home/yohan/Projet_chocolatine/antiseche_scenarios.md`.
- Env : WSL Ubuntu 26.04, Node 24 via nvm (`source ~/.nvm/nvm.sh; nvm use 24`), clang 21 local, Docker dispo (images locales : `ubuntu:24.04`, `alpine`, `rhysd/actionlint`, `mirror-action-test`). Sujet : `/mnt/c/Users/yohan/Documents/Projets_Epitech/chocolatine/projet/chocolatine-project.pdf`.

### GitHub
- **Source** : dépôt Epitech (organisation `EpitechMscProPromo2029`). Les runners hébergés par GitHub n'y démarrent **pas** (« recent account payments have failed or your spending limit… » = facturation de l'organisation). Le prof a dit d'utiliser **`runs-on: self-hosted`**.
- Runners self-hosted Epitech (mesurés par un job `diag` temporaire) : Ubuntu 24.04.5 x86_64, user `runner` avec sudo sans mot de passe, Docker 29.10.1, **aucun outil préinstallé**, **éphémères** (nom différent à chaque job → pods Kubernetes), serveur de cache interne Epitech (actions/cache fonctionne).
- **Miroir** : `git@github.com:Yohan-AVRONSART/chocolatine-mirror.git`. Deploy key **`epitech-chocolatine`** (write) ; ancienne clé du bootstrap **supprimée**. **Actions désactivé** sur le miroir (sinon cli/gui y attendraient un runner self-hosted inexistant).
- Clés locales : `~/.ssh/epitech_mirror_key` (actuelle, privée → secret `GIT_SSH_PRIVATE_KEY` du dépôt Epitech) ; `~/.ssh/bootstrap_key` (ancienne, plus utilisée). Ne jamais afficher une clé privée.
- `chocolatine-source` : secret supprimé, Actions désactivé. `GIT_SSH_KNOWN_HOSTS` (secret) supprimé depuis l'étape 8.

### Le workflow actuel (`.github/workflows/chocolatine.yml`)
- `on: [push, workflow_dispatch]` ; `permissions: contents: read` ; `concurrency` (groupe workflow+ref, `cancel-in-progress` sauf sur `main`) ; `env.MIRROR_URL`.
- Actions épinglées par SHA : checkout `3d3c42e…` v7.0.1, cache `55cc834…` v6.1.0, mirror-action `1708f16…` v0.7.0 (= master fonctionnellement). Toutes avec `persist-credentials: false`.
- **cli** : `runs-on: self-hosted`, `container: ubuntu:24.04`, `env DEBIAN_FRONTEND: noninteractive`, timeout 10. Steps : Installer les paquets (**avant** le checkout, `working-directory: .`, `apt-get` sans sudo, + `git ca-certificates`) → checkout → Build (`make`) → Tests (`make tests_run`, id `tests-cli`) → Couverture (`make coverage`, si tests OK) → Lint (`make lint`). Conditions : `!cancelled() && steps.install-cli.outcome == 'success'`.
- **gui** : `runs-on: self-hosted`, `container: node:24`, timeout 10. Checkout → dossier cache npm → `actions/cache` (clé `npm-${{ runner.os }}-node24-${{ hashFiles('infinite_calc/gui/package-lock.json') }}`) → `npm ci` (id `install-gui`) → build → test (id `tests-gui`) → coverage (si tests OK) → lint (`--max-warnings 0` dans package.json) → `npm audit --omit=dev --audit-level=high`.
- **mirror** : `needs: [cli, gui]`, `if: github.repository == 'EpitechMscProPromo2029/T-DOP-502-PAR-5-1-chocolatine-3' && github.ref == 'refs/heads/main'`, self-hosted, timeout 5. Checkout `fetch-depth: 0` → mirror-action avec `env GIT_SSH_COMMAND` (contourne le bug `~` : ssh cherchait `/root/.ssh/known_hosts` au lieu de `$HOME`=`/github/home`), `GIT_SSH_KNOWN_HOSTS` = clé ed25519 publique de github.com (empreinte `SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU`), `PUSH_ALL_REFS: "false"`.
- Code : `-Werror` dans le Makefile ; `.clang-tidy` a déjà `WarningsAsErrors: '*'` ; `App.tsx` corrigé (`resultExpression`) ; `main.c` libère `result` (fuite trouvée avec ASan).
- Bug annexe de mirror-action : `[[ "${DEBUG}" -eq "true" ]]` → `set -x` toujours actif → la clé apparaît `***` dans les logs (argument « secrets » en soutenance).

### Chronologie des commits importants sur main
`87fac32` bonnes pratiques étape 8 · `ea802ee` free(result) · `86463e3` couverture · `adf0097` déplacement dans infinite_calc/ · `b40440b`/`7406822` README · `4d7e18e` self-hosted + diag (temporaire) · `d2d8589` cli en conteneur, diag supprimé · `865019a` bascule du `if:` vers Epitech · `2451b2e` README self-hosted · `b91ce9d` README : désactiver Actions sur le miroir.

### Scénarios (détail dans antiseche_scenarios.md)
Rejoués : C1 `;` manquant → build/tests/lint ❌ ; **C2 warning dans main.c → build ❌ seul** (tests_run ne compile pas main.c) ; C2b warning dans bignum.c → build+tests ❌ ; C3/C4 → tests ❌ ; C5 `48` → lint ❌ seul ; **G1 erreur de type → build ❌ seul** (Vitest ne vérifie pas les types) ; G2/G5 → tests ❌ ; G3 `==` / G4 warning useEffect → lint ❌. Couverture ⊘ dès que les tests échouent. Procédure de démo : ls-remote miroir → casse → commit/push sur main → montrer mirror ⊘ + miroir inchangé → `git revert HEAD` + push → mirror ✅.

### Ce qui reste (facultatif)
1. Entraînement oral : prédire 3 casses au hasard sans regarder l'antisèche.
2. **Avant la deadline : `main` du dépôt Epitech ne doit jamais rester sur une démo cassée** (toujours `git revert`).
3. Options : messages d'erreur du CLI sur stderr (`fprintf(stderr, …)`, commit séparé) ; `npm audit fix` dans `infinite_calc/gui` (dev deps : cross-spawn critique Windows-only, minimatch low), commit séparé, via branche.
4. Points à savoir défendre : Epitech = source (choix pédago, malgré la phrase p.2 du sujet) ; runners self-hosted partagés/éphémères ; Actions désactivé sur le miroir (réglage, documenté README étape 5) ; double « Vitest Test Report » dans le summary (cosmétique, tests relancés par la couverture) ; pas de protection de branche (étape suivante possible).
