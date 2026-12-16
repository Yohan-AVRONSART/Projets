# Bonnes pratiques

> [!NOTE]
> Version 1 du 02/11/2026, mise à jour le 03/11/2026 après la relecture de l'équipe. Trinôme : Axel, Yohan, Antonin. Ces règles valent pour tout le projet, code et documents.

## Dépôts

| Dépôt | Remote | Rôle |
| --- | --- | --- |
| Cropa | `origin` | Dépôt de travail : toute l'équipe y pousse ses branches. |
| Dépôt de rendu Epitech | `epitech` | Copie de `main`, poussée par Axel seul. |

- **`main` est géré par Axel.** Lui seul y merge et y pousse, sur Cropa puis sur le dépôt de rendu (`git push origin main`, puis `git push epitech main`).
- **Personne ne travaille directement sur `main`.** Tout passe par une branche.

## Branches

**Format :** `feat/<sujet>`, en minuscules, mots séparés par des tirets, sans accent.

| Exemple | Contenu |
| --- | --- |
| `feat/taupe` | L'ennemi taupe : classe, comportement, tests |
| `feat/boutique` | L'achat de graines et de défenses |
| `feat/choix-techniques` | Le document des choix techniques |

- **Une branche, un sujet.** Une feature du jeu ou un document, pas les deux : une branche courte se merge vite et produit moins de conflits.
- **Partir d'un `main` à jour.** Avant de créer la branche : `git switch main`, `git pull origin main`, puis `git switch -c feat/<sujet>`.
- **Pousser au moins une fois par jour.** Le travail non poussé n'existe que sur une machine.
- **Rester dans sa piste.** Chaque piste du planning (A, B, C) a ses packages et un seul propriétaire. Toucher le package d'une autre piste se décide d'abord avec son propriétaire.
- **Supprimer la branche après le merge**, sur Cropa et en local.

## Commits

### Sur une branche : un message explicite

**Format :** `<type>: <ce qui change>`, en français.

| Type | Pour |
| --- | --- |
| `feat` | Une feature du jeu, ou une partie d'une feature |
| `fix` | La correction d'un bug |
| `test` | Des tests seuls |
| `assets` | Sprites, sons, tileset, carte Tiled |
| `build` | Gradle, CI, configuration du projet |
| `docs` | Un document, la Javadoc seule ou le README |

Exemples :

```
feat: la taupe attend 11 s entre deux attaques
fix: la sorcière ne dévie plus hors du champ
test: valeur de chaque plante à chaque stade
docs: choix techniques (Gradle, JUnit, JaCoCo, CI)
```

- **Le message se comprend sans ouvrir le diff.** Il nomme l'élément touché et ce qui change. Interdits : `maj`, `modif`, `wip`, `test` seul, `fix` seul.
- **Un commit, un changement.** Si le message a besoin d'un « et » entre deux sujets sans rapport, ce sont deux commits.
- **Le code d'un commit compile et ses tests passent.**

### Sur `main` : un numéro de version

Chaque merge d'une branche sur `main` est un commit dont le message est seulement le numéro de version :

```
v1.0, v1.1, v1.2 … v1.9, v2.0, v2.1 …
```

- **Le premier merge du jeu sur `main` est `v1.0`.**
- **Chaque merge sur `main` augmente la version de 0.1.** Après `v1.9` vient `v2.0`.
- **Un merge, un push, une version.** Axel merge une branche à la fois et pousse avant le merge suivant.
- **Toute branche prend une version**, qu'elle touche au jeu, aux documents, aux assets ou à la configuration.

Commandes d'Axel pour merger une branche :

```bash
git switch main
git pull origin main
git merge --no-ff feat/taupe -m "v1.3"
git push origin main
git push epitech main
```

`--no-ff` force la création du commit de merge, même quand Git pourrait simplement avancer `main` : sans lui, aucun commit ne porterait la version. Les commits de la branche restent dans l'historique, au nom de leur auteur.

L'historique des versions se lit avec :

```bash
git log --first-parent --oneline main
```

## Avant de demander un merge

1. Lancer les tests en local.
2. Pousser la branche et attendre que la CI passe sur Cropa.
3. Prévenir Axel : nom de la branche et ce qu'elle apporte.

Axel ne merge pas une branche dont la CI échoue.

## Code

- **Principes SOLID.**
- **Tout le code en anglais** : identifiants (classes, méthodes, variables), commentaires et Javadoc.
- **Commentaires `//` au-dessus de chaque élément**, sur le modèle de `CropaGame.java` et `view/gdx/GameScreen.java` : un au-dessus des imports (rôle de chaque classe importée), un au-dessus de la classe (`extends` / `implements` et pourquoi), des bandeaux `//-------------------- FIELDS --------------------`, et au-dessus de chaque méthode : quand elle est appelée, ce que fait la ligne, ce qui se passerait sans.
- **Aucun import de libGDX dans le modèle** (plateau, plantes, ennemis, défenses, vagues, argent) : voir `choix_techniques.md`.
- **Chaque classe du modèle arrive avec ses tests JUnit**, dans le même commit ou la même branche.
- **Javadoc sur chaque classe et chaque méthode publique**, toujours en plus des `//`, dès l'écriture du code : le sujet demande « a full documentation of your project (Javadoc!) ». Les `//` expliquent le code au lecteur du fichier ; le bloc `/** */`, placé juste au-dessus de la déclaration (et de son `@Override`), dit ce que fait la classe ou la méthode, avec `@param` et `@return`, pour le site généré par `javadoc`.

### Idiomes Java

- **Aucun nombre magique :** chaque chiffre d'équilibrage vit dans une classe `*Config`, jamais en dur dans la logique.
- **`enum` pour les listes fermées :** types de plante, stades, niveaux de défense.
- **Attributs `private`, et `final` dès que possible.** Un accesseur n'existe que s'il sert.
- **Ne jamais renvoyer `null` :** une collection vide, ou un `Optional` quand une valeur peut manquer (une case vide).
- **Ne pas exposer une liste interne :** renvoyer `List.copyOf(...)`.
- **Programmer vers l'interface :** `Defense` plutôt que `Catapatate` dans les signatures, `List` plutôt que `ArrayList`.
- **`@Override` sur chaque méthode redéfinie**, et `equals` redéfini avec `hashCode`, jamais l'un sans l'autre.

### Design patterns

Le sujet demande des diagrammes UML qui font apparaître les design patterns. Chaque pattern est nommé dans la Javadoc de ses classes et porte un stéréotype dans `docs/02_uml/classes.puml`.

| Pattern | Où | Pourquoi |
| --- | --- | --- |
| State | `DayState` / `NightState` (piste A) | Ce qui est permis le jour et la nuit, sans `if` sur la phase partout |
| Strategy | `MoveStrategy` (piste B) | Déplacement et déviation de chaque ennemi, interchangeables |
| Factory | `EnemyFactory` (piste B) | La table des vagues crée des ennemis sans connaître leurs classes |
| Observer | `GameListener` (piste A, écouté par C) | Le HUD se met à jour sans que le modèle connaisse l'affichage |

Un nouveau pattern ne s'ajoute que s'il règle un problème réel du code, et il entre dans le diagramme le jour même.

### Tests : TDD dès le départ

Chaque comportement du modèle suit le cycle du TDD :

1. **Rouge :** écrire un test JUnit qui décrit le comportement attendu. Il échoue, puisque le code n'existe pas encore.
2. **Vert :** écrire le code le plus simple qui le fait passer.
3. **Refactor :** nettoyer le code ; les tests restent verts.

- **Un test, un comportement**, avec un nom de méthode qui dit ce qui est vérifié : `witchDeviatesWhenTurnipAhead`.
- **Le hasard et le temps sont injectés** (voir [planning.md](planning.md)) : un test ne dépend jamais du hasard.
- **Pas de merge d'une classe du modèle sans ses tests.**

## Documents

- **Emplacement :** `docs/`, un dossier numéroté par phase (`00_consignes`, `01_cadrage`…), en minuscules.
- **Nom de fichier :** en minuscules, mots séparés par des tirets bas, sans accent (`choix_techniques.md`).
- **Format :** Markdown.
- **En-tête :** une note avec la version et la date pour les documents qui changent au fil du projet, comme `regles_du_jeu.md` et `planning.md`.
