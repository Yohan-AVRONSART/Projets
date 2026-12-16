# Usage de l'IA

Le groupe s'est servi de **l'intelligence artificielle** comme d'un **outil** de travail, encadré et contrôlé, au service de décisions prises par l'équipe. Ci-dessous, chaque membre décrit l'usage qu'il en a fait dans sa partie.

---

## Défenses, HUD et gestion de projet — Axel

J'utilise principalement **Claude Code**. Son intérêt tient surtout au **cadre** dans lequel il travaille.

### Le cadre de mon IA

- **Des règles écrites.** Via un *hook*, mon IA lit un dossier de règles au début de chaque session. Ces règles fixent sa façon de travailler et insistent sur l'**exactitude** : un fait annoncé doit avoir été vérifié dans le code ou dans le dépôt.
- **Les règles du projet.** Mon IA suit les mêmes consignes que l'équipe : le code et ses commentaires en anglais, la méthode de commentaires de la piscine Java, la *Javadoc* sur chaque classe et chaque méthode publique, et **aucune modification du fichier d'un autre membre** (`planning.md`).
- **Git hors de portée.** Un contrôle automatique empêche mon IA de créer un *commit* ou de pousser.

### La gestion de projet

Mon IA m'a beaucoup aidé à **cadrer le travail** de l'équipe. Après notre journée de réflexion commune sur le *scope* du projet et la **définition des attendus**, elle a complété le travail de recherche et corrigé les erreurs.

J'ai repris le système de *tasks* des piscines. Chaque journée est découpée en tâches pour chacun, avec le rendu attendu, et chaque membre reçoit sa fiche du jour. Mon IA rédige ces fiches avec mon *skill* rédactionnel, à partir de **mes décisions**, puis je les relis avant de les envoyer. Le but : atteindre les **objectifs de production** fixés dans notre planning.

### La relecture

Mon IA vérifie aussi les documents **contre le code**. Elle compare le diagramme de classes aux classes compilées, méthode par méthode, et contrôle les commandes et les chiffres du README (nombre de tests, couverture) en les relançant.

### L'apprentissage

Après chaque journée, avec un *skill* d'Antonin, nos IA rédigent des **fiches de compte rendu** qui comparent ce qui était attendu au code réellement livré. Nous nous en sommes servis pour comprendre les productions des autres membres du groupe et pour garder, tout au long du projet, une **vue d'ensemble** des réalisations et de l'avancée.

Comme je n'avais eu que la piscine Java pour me familiariser avec ce langage, mon IA a joué le rôle de **professeur** pendant le projet. Mes assistants IA m'accompagnaient déjà pendant les piscines et suivent la pédagogie qui me convient. Leur méthode : d'abord la **théorie**, notion par notion, avec ce que j'ai besoin d'apprendre et sa raison d'être, puis je l'applique de mon mieux. En répondant à mes questions et en me conseillant pour écrire et relire mon code, mon IA me pousse à la **réflexion**.

**Ce que je ne sais pas expliquer, je ne le livre pas.** Pour m'en assurer, je fais un *quiz* chaque soir pour valider mes acquis : mon IA connaît mes faiblesses et oriente ses questions pour me mettre en difficulté.

### Les images

Les images des cinématiques de début et de victoire et certains sprites du jeu ont été générés avec *Pixel Lab* ; les crédits du README les signalent comme **images générées par IA**.

---

## Monde et cycle — Antonin

J'utilise **Claude Code**. Je m'en sers comme d'un **guide** : il m'aide à organiser mes journées, à
**comprendre** ce que j'ai à faire et à **vérifier** ce que je livre.

### Le cadre de mon IA

- **Git hors de portée.** Mon IA n'a pas le droit de lancer une commande Git qui modifie le dépôt (_commit_,
  _push_, _fetch_, changement de branche…). Je fais toutes ces opérations moi-même.
- **Les permissions.** La seule commande que mon IA lance sans me demander est `./gradlew test`. Pour toute
  autre commande, elle attend mon accord.
- **Les règles du projet.** Elle suit les consignes de l'équipe : le code et les commentaires en anglais, la
  _Javadoc_, le texte du joueur en français, et uniquement les fichiers de mon périmètre (ma piste et ce
  qu'Axel autorise par écrit dans la fiche du jour).

### Mes deux _skills_

J'ai écrit deux _skills_ Claude Code et je les ai partagés dans le dépôt (`.claude/skills/`, le 05/11), pour
que toute l'équipe puisse s'en servir :

- **`daily-todo`** : le matin, à partir de la fiche du jour d'Axel, l'IA lit la documentation, l'historique
  Git et le code, puis m'aide à découper ma journée en tâches, dans l'ordre, avec les fichiers concernés. Une
  tâche n'est cochée que si elle a été **vue dans le code**, et les points ambigus de la fiche sont signalés
  au lieu d'être devinés. J'en ai fait 13, du 03/11 au 19/11.
- **`daily-memos`** : le soir, l'IA m'aide à rédiger un **mini-cours** par tâche faite : pourquoi, les notions
  nouvelles, des extraits du **code réel** et les pièges. Une tâche sans trace dans le code est signalée, pas
  inventée. J'ai un dossier par journée, 96 mini-cours en tout ; c'est aussi l'outil des fiches de compte
  rendu dont parle Axel.

Les `daily-memos` ne sont pas dans le dépôt (`.tmp/`, ignoré par Git) : ce sont des notes de travail, pas des
livrables. Ils servent la **compréhension globale du projet** par tous les membres de l'équipe : nous nous les
partageons en interne, sur Discord.

### Un guide pour écrire le code

- **Un guide.** Pour chaque tâche, l'IA m'aide à avancer étape par étape : le but de l'étape, ce qui est
  attendu et la façon de s'y prendre. Je comprends mieux ce qu'on attend de moi et pourquoi choisir telle ou
  telle approche.
- **Une force de proposition.** Quand plusieurs solutions sont possibles, elle me les présente avec leurs
  avantages et leurs limites ; je choisis celle qui convient au projet.
- **Un correcteur.** Elle relit mon travail, lance les tests Gradle et lit le rapport JaCoCo avant de passer à
  l'étape suivante. Sur le tutoriel du J14, par exemple, elle a mesuré la largeur des textes avec la police du
  jeu et repéré que le bouton « Suivant » était trop étroit de 2 px.
- **Une aide à la compréhension.** Elle répond à mes questions et m'explique les notions nouvelles (les
  _patterns_, les tests, la couverture), pour que je sache expliquer chaque partie de ma piste.

### La documentation du code

La règle de l'équipe demande une _Javadoc_ en anglais sur chaque classe et chaque méthode publique, et un
commentaire `//` qui explique le pourquoi au-dessus de chaque méthode (la méthode de la piscine Java). L'IA
**génère** une première version de cette _Javadoc_ à partir du code : ce que fait la classe ou la méthode, ses
paramètres (`@param`) et ce qu'elle rend (`@return`). Je la relis ensuite et je la corrige si elle ne
correspond pas au code ou si elle n'est pas assez claire. Cela me fait gagner du temps sur la rédaction, et la
relecture m'oblige à vérifier que je comprends chaque méthode.

### Ce que je garde pour moi

- Les **choix** : l'IA propose, je décide. Les points ambigus d'une fiche et les livrables sont validés avec
  Axel, pas par l'IA.
- La **livraison** : `./gradlew build`, la relecture du `git diff`, le test dans le jeu, le _commit_ et le
  _push_ sont faits par moi.

---

## Ennemis et vagues — Yohan

J'utilise principalement Claude Code dans VS Code comme professeur.

Je l'utilise surtout pour me montrer de **nouvelles notions** que j'essaie d'appliquer par la suite, quand je bloque sur des points que je ne connais pas, en complément de *cours en ligne*, pour acquérir la compréhension de nouveaux éléments du langage Java. 

### Organisation de la journée

L'IA nous a beaucoup aidé pour **cadrer le travail**. 
Chaque matin nous recevions une fiche d'attendus pour la journée afin de respecter au mieux possible le planning que nous nous étions fixés. 

Cela nous a permis, lors de ce premier projet Java, à **garder une ligne directrice dans notre organisation** et à adapter nos attendus du projet quand il le fallait.

### Réalisation du code

Je fais **la base du code moi-même**, puis, une fois terminé, je demande l'avis de l'IA et discute des points d'améliorations qu'elle me propose. 
J'ai paramétré mon IA afin qu'elle suive la façon de penser de l'équipe et qu'elle se base sur les documents références du projet (notamment `bonnes_pratiques.md`).

J'ai également cadré mon IA pour qu'elle ne puisse pas atteindre Git, donc pas de faire commit, ni pousser des modifications. Je veux rester maitre de mes décisions. 

Si elle devait modifier un document, elle devait me justifier et détailler ses modifications. Je relisais constamment les documents modifiés afin de **contrôler mes classes et les liens entre elles** pour que cela représente la logique de jeu voulue.

### Comptes-rendus

A la fin de chaque journée, grâce à un *skill* d'Antonin, nous avons rédigé des comptes-rendus de chacune de nos journée afin d'assurer une tracabilité de notre avancée. 
Ceci était également très utile pour tenir les autres membres du projet au courant de notre avancée. 

### Assets

J'ai également fais appel à l'IA via le site PixelLab pour **générer nos assets** afin d'avoir un rendu le plus proche possible de l'univers du jeu que nous nous sommes imaginés avec l'équipe. 
Les images générées par IA sont référencées en tant que telles dans la documentation du projet.
