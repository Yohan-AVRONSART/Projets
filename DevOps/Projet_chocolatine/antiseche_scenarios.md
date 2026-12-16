# Antisèche : scénarios de soutenance Chocolatine

> Toutes les prédictions marquées ✔ ont été **rejouées** le 10/12. Le CLI l'a été dans le conteneur `ubuntu:24.04` de la CI, et le GUI avec Node 24, sur le code de `2451b2e`. Celles marquées *déduit* viennent de la lecture du workflow, sans avoir été rejouées.
> Les numéros de ligne sont valables pour `2451b2e`. S'ils ont bougé, cherche le texte indiqué.

Légende : ✅ step vert · ❌ step rouge · ⊘ step ou job ignoré (il n'a pas démarré).

---

## La procédure, la même pour chaque scénario

La preuve que le miroir est protégé ne se fait que **sur `main`**. Sur une autre branche, `mirror` est ⊘ de toute façon, à cause de la condition `refs/heads/main`.

```bash
# 0. Relever la référence du miroir
git ls-remote git@github.com:Yohan-AVRONSART/chocolatine-mirror.git main

# 1. Faire la casse (voir les tableaux), puis la vérifier en local (voir plus bas)

# 2. Commit + push
git commit -am "Démo soutenance : <ce qui est cassé>, sera revert"
git push

# 3. Montrer : le graphe des jobs, le step rouge, mirror ⊘, puis le miroir INCHANGÉ (même ls-remote qu'au 0)

# 4. Revenir au vert SANS réécrire l'historique
git revert HEAD          # enregistrer le message proposé dans l'éditeur
git push

# 5. Montrer : tout ✅, mirror ✅, et le ls-remote du miroir = ton nouveau main
```

Rappels à placer à l'oral :
- `mirror` ⊘ dans ces scénarios, ça veut dire **protégé**, pas « en échec ». `needs` contient un `success()` implicite.
- Le miroir recevra ensuite la casse **et** le revert. C'est une copie exacte de l'historique de `main`.
- Si le correcteur choisit lui-même quoi casser, **prédis à voix haute** avant de pousser, avec le raisonnement de la section « Comment prédire ».

### Vérifier en local avant de pousser

```bash
cd infinite_calc/cli && make; echo "build $?"; make tests_run; echo "tests $?"; make lint; echo "lint $?"
cd ../gui && npm run build; echo "build $?"; npm test; echo "tests $?"; npm run lint; echo "lint $?"
```

---

## Scénarios CLI (`infinite_calc/cli/`)

Le job `cli` enchaîne ces steps : Installer ✅, puis Récupérer le dépôt ✅, puis Build, Tests, Couverture et Lint.

| # | Casse à faire | Build | Tests | Couv. | Lint | `cli` | `gui` | `mirror` |
|---|---|---|---|---|---|---|---|---|
| **C1** « la CLI ne compile pas » (exemple du sujet) | `src/eval.c` l.52 : `return res;` devient `return res` (on retire le `;`) | ❌ | ❌ | ⊘ | ❌ | ❌ | ✅ | ⊘ ✔ |
| **C2** warning dans `main.c` | `src/main.c`, dans la fonction `main` (pas `join_args`), sous `char *expr = NULL;`, ajoute `int unused = 0;` | ❌ | ✅ | ✅ | ✅ | ❌ | ✅ | ⊘ ✔ |
| **C2b** warning dans `bignum.c` | `src/bignum.c` l.129 : ajoute une ligne `int unused = 0;` juste avant | ❌ | ❌ | ⊘ | ✅ | ❌ | ✅ | ⊘ ✔ |
| **C3** test faux | `tests/test_bignum.c`, test `add::mixed_signs` : `"3"` devient `"6"` | ✅ | ❌ | ⊘ | ✅ | ❌ | ✅ | ⊘ ✔ |
| **C4** bug dans le code | `src/bignum.c` l.129 : `sum % BASE` devient `sum % BASE + 1` | ✅ | ❌ | ⊘ | ✅ | ❌ | ✅ | ⊘ ✔ |
| **C5** lint seul | `src/bignum.c` l.41 : `'0' + digit` devient `48 + digit` | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ⊘ ✔ |

**Pourquoi, scénario par scénario :**
- **C1** : `make tests_run` **recompile** `src/` et `clang-tidy` **analyse** `src/`, donc l'erreur de syntaxe casse les trois. Le lint signale `clang-diagnostic-error`. La couverture est ⊘ parce que sa condition exige des tests réussis.
- **C2** : c'est **la surprise**. `-Werror` transforme le warning en erreur, donc le build est ❌. Mais `make tests_run` **ne compile pas `main.c`** : il compile `bignum.c`, `eval.c` et les tests. Les tests sont donc ✅. Et clang-tidy ne signale pas cette variable. Ça prouve l'utilité de `-Werror` : **sans lui, C2 passerait au vert**.
- **C2b** : le même warning, mais dans un fichier compilé **aussi** par les tests. Build et tests sont ❌.
- **C3 / C4** : ils compilent sans warning, mais un test échoue. C'est le principe « ça compile ≠ c'est correct ». C3 casse le **test**, C4 casse le **code** : la CI ne peut pas savoir lequel des deux a tort, c'est au développeur de trancher.
- **C5** : le code compile et calcule juste, mais la règle `readability-magic-numbers` le refuse, et `WarningsAsErrors: '*'` en fait une erreur. On voit **un seul step rouge, le dernier** : les steps sont bien indépendants.

---

## Scénarios web (`infinite_calc/gui/`)

Le job `gui` enchaîne ces steps : Récupérer le dépôt, cache, `npm ci` ✅, puis Build, Tests, Couverture, Lint et Audit.

| # | Casse à faire | Build | Tests | Couv. | Lint | Audit | `gui` | `cli` | `mirror` |
|---|---|---|---|---|---|---|---|---|---|
| **G1** erreur de type | `src/bignum.ts` l.4 : `const BASE = 10;` devient `const BASE: string = 10;` | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ⊘ ✔ |
| **G2** « un test web échoue » (exemple du sujet) | `src/bignum.test.ts` l.25 (`handles mixed signs`) : `toBe('3')` devient `toBe('6')` | ✅ | ❌ | ⊘ | ✅ | ✅ | ❌ | ✅ | ⊘ ✔ |
| **G3** lint : erreur | `src/bignum.ts` l.125 : `===` devient `==` | ✅ | ✅ | ✅ | ❌ (`eqeqeq`) | ✅ | ❌ | ✅ | ⊘ ✔ |
| **G4** lint : simple warning | `src/App.tsx` : `}, [result, resultExpression]);` devient `}, [result]);` | ✅ | ✅ | ✅ | ❌ (`react-hooks/exhaustive-deps`, warning) | ✅ | ❌ | ✅ | ⊘ ✔ |
| **G5** bug dans le code | `src/bignum.ts` l.54 : `return stripZeros(res);` devient `return stripZeros(res) + "0";` | ✅ | ❌ | ⊘ | ✅ | ✅ | ❌ | ✅ | ⊘ ✔ |

**Pourquoi, scénario par scénario :**
- **G1** : c'est **la surprise côté web**. Seul `npm run build` (`tsc -b`) vérifie les types. **Vitest exécute le TypeScript sans le vérifier** : il retire les types et lance le code, et à l'exécution `BASE` vaut bien 10. Les tests sont donc ✅. C'est pour ça qu'on a besoin des **deux** steps.
- **G4** : sans `--max-warnings 0`, ESLint renverrait 0 et le step serait **vert**, avec un warning affiché mais ignoré. C'est la démonstration de « aucun problème de lint » (sujet, page 3).
- **G2 / G5** : même logique que C3 et C4. La couverture est ⊘ parce qu'elle exige des tests réussis.

### Les deux versions cassées en même temps

C1 + G2 dans **un seul** commit : `cli` ❌, `gui` ❌, `mirror` ⊘ (*déduit*). Les deux jobs tournent **en parallèle** et en entier. Un seul run montre **tous** les problèmes.

---

## Scénarios sans casse de code

| # | Action | Résultat attendu | Ce que ça montre |
|---|---|---|---|
| **S0** « tout va bien » (exemple du sujet) | push d'un commit valide sur `main` | `cli` ✅ `gui` ✅ `mirror` ✅, et `ls-remote` du miroir = ton SHA ✔ | le chemin nominal |
| **S1** push valide sur une autre branche | `git switch -c demo/x`, commit, `git push -u origin demo/x` | ✅ ✅ ⊘ ✔ | seul `main` va en production ; `PUSH_ALL_REFS: "false"` |
| **S2** lancement manuel | *Actions* → *Chocolatine CI* → *Run workflow* → `main` | ✅ ✅ ✅ (*déduit*) | `workflow_dispatch` : resynchroniser le miroir sans commit |
| **S3** deux pushes rapprochés sur `main` | deux commits poussés à quelques secondes d'intervalle | le 2ᵉ run est **en attente** (*pending*) jusqu'à la fin du 1ᵉʳ (*déduit*) | `concurrency` : le miroir reçoit les pushes **dans l'ordre** |
| **S3b** deux pushes rapprochés sur une branche | idem, sur `demo/x` | le 1ᵉʳ run est **annulé** (*cancelled*) (*déduit*) | `cancel-in-progress` hors de `main` : des minutes économisées |
| **S4** le miroir échoue | sur `main`, `MIRROR_URL` modifiée vers un dépôt qui n'existe pas | ✅ ✅ **❌**, avec `ERROR: Repository not found.` (*déduit*) | `mirror` **❌** veut dire « code bon, push raté », à distinguer de ⊘ « code pas prêt » |
| **S4b** clé refusée | (à **expliquer** seulement, sans le faire : il faudrait toucher à la deploy key) | ✅ ✅ ❌ `Permission denied (publickey)`, testé en local avec Docker ✔ | la deploy key et le secret doivent former une paire |
| **S5** l'installation échoue | dans le workflow, `clang-tidy` devient `clang-tidyy` | Installer ❌, et **tout le reste du job `cli` ⊘**, Récupérer le dépôt compris (*déduit*) | `!cancelled() && install == success` : sans outils, rien ne peut tourner |
| **S6** quelqu'un modifie le miroir à la main | commit direct sur `chocolatine-mirror` | écrasé au prochain push de la source (`--force`) (*déduit*) | le miroir n'est **qu'une copie** : la seule source de vérité, c'est le dépôt Epitech |

---

## Comment prédire n'importe quelle casse

Pose-toi ces questions dans l'ordre :

1. **Quels fichiers sont touchés ?**
   - `cli/src/main.c` : il n'est compilé **que** par `make`, pas par `tests_run`. Il est analysé par le lint.
   - `cli/src/bignum.c` et `cli/src/eval.c` : compilés par `make` **et** `tests_run`, analysés par le lint.
   - `cli/tests/` : compilé par `tests_run` seulement.
   - `gui/src/*.ts(x)` : vérifié par `tsc` (build) et ESLint (lint), exécuté par Vitest (tests).
2. **Quel type d'erreur ?**
   - **syntaxe** : tout ce qui lit le fichier casse ;
   - **warning de compilation** : le step qui compile ce fichier casse, grâce à `-Werror` ;
   - **type TypeScript** : le build seul ;
   - **logique** : les tests seuls ;
   - **style** : le lint seul.
3. **La couverture** est ⊘ dès que les tests sont ❌. Sinon, elle est ✅.
4. **Un job ❌ (`cli` ou `gui`) donne `mirror` ⊘**. Sur une autre branche que `main`, `mirror` est ⊘ dans tous les cas.

---

## Questions probables et réponses courtes

| Question | Réponse |
|---|---|
| Quelle différence entre ⊘ et ❌ ? | ❌ : le job a tourné et une commande a renvoyé un code ≠ 0. ⊘ : le job n'a **pas démarré**, parce que sa condition (`needs` / `if`) n'était pas remplie. Pour `mirror`, ⊘ veut dire « protégé », ❌ veut dire « le push a raté ». |
| Pourquoi le lint tourne-t-il alors que les tests ont échoué ? | Condition `!cancelled() && install == success` : un seul run montre **tous** les problèmes. Seul un échec de l'installation arrête le reste. |
| Comment la CI sait-elle qu'un step a échoué ? | Par le **code de retour** de la commande, et non par ce qu'elle affiche. |
| Pourquoi `git revert` et pas `git reset` ? | L'historique de `main` est **partagé** : on n'efface rien, on ajoute un commit qui annule. |
| Pourquoi des runners `self-hosted` ? | Les runners de GitHub ne démarrent pas dans l'organisation Epitech, faute de minutes Actions. Epitech fournit ses propres runners, éphémères, avec Docker. |
| Pourquoi `cli` dans un conteneur ? | `self-hosted` ne fixe pas l'OS. Le conteneur `ubuntu:24.04` fixe la version de clang, donc un même commit donne le même résultat. Pas de `sudo`, et rien ne reste sur la machine partagée. |
| Où est la clé privée ? | Dans le **secret** `GIT_SSH_PRIVATE_KEY` du dépôt Epitech, nulle part ailleurs. GitHub l'affiche `***` dans les logs, même quand `mirror-action` tente de l'afficher. |
| Pourquoi Actions est désactivé sur le miroir ? | Le miroir contient aussi le workflow, et le push par deploy key le déclencherait. Sans runner self-hosted sur ce compte, les jobs resteraient bloqués. Le code y arrive déjà validé. |
| Qu'est-ce qui empêche de pousser du code cassé sur `main` ? | Dans la source, rien : la protection de branche serait l'étape suivante. Mais le **miroir** est protégé par `needs`. |

---

## Commandes utiles en direct

```bash
git ls-remote git@github.com:Yohan-AVRONSART/chocolatine-mirror.git main   # où en est le miroir
git log --oneline -3                                                          # mes derniers commits
git revert HEAD && git push                                                   # annuler la dernière casse
echo $?                                                                       # code de retour de la dernière commande
```
