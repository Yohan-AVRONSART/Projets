# Skills Claude Code de l'équipe

Deux skills pour préparer sa journée et retenir ce qu'on a fait. Ils sont dans le dépôt : tout le monde les a après un `git pull`. Les fichiers qu'ils produisent vont dans `.tmp/`, qui est **ignoré par Git** : chacun garde ses propres to-do et mémos sur sa machine.

## `daily-todo` : préparer la to-do du jour

**Quand :** le matin, quand on te donne ce qu'on attend de toi aujourd'hui (un fichier `.md`).

```text
/daily-todo chemin/vers/attentes-du-jour.md
```

Claude lit la doc, le README, l'historique Git et le code, compare avec les attentes, puis écrit `.tmp/daily/<MM-JJ>.md` : tâches concrètes, dans l'ordre, avec les fichiers concernés, déjà cochées si elles existent dans le code. Il termine par un résumé (ce qui est en place, points ambigus, blocages) et **ne modifie aucun fichier de code**.

## `daily-memos` : écrire les mini-cours

**Quand :** après avoir avancé (ou à la fin de la journée), pour comprendre et pouvoir refaire seul ce qui a été fait.

```text
/daily-memos
```

ou avec une to-do précise : `/daily-memos .tmp/daily/11-05.md`.

Claude relit les tâches cochées, vérifie le **code réel** et les commits du jour, puis écrit un mini-cours par tâche dans `.tmp/memos/<NN-theme>/`, avec un sommaire `00-index.md`. Il finit par la liste des cours et les notions à revoir en priorité. Une tâche sans trace claire est signalée, pas inventée. Aucun fichier de code n'est modifié.

## Bon à savoir

- Les deux skills peuvent aussi se déclencher en demandant simplement « prépare ma to-do d'aujourd'hui » ou « écris-moi les mémos de la journée ».
- Les modèles de format sont dans `daily-todo/template.md`, `daily-memos/template-course.md` et `daily-memos/template-index.md` : modifie-les pour changer le format de toute l'équipe.
- Relis toujours ce qui est produit : les skills sont là pour t'aider à comprendre, pas pour remplacer ta relecture.
