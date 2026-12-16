# -*- coding: utf-8 -*-
"""Fiches de révision du projet Chocolatine (soutenance).

Usage : python build_fiches_chocolatine.py ../fiches_revision_chocolatine.pdf
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fiches_lib import *  # noqa: F401,F403

OUT = sys.argv[1]

# ✔ / ✘ en couleur dans le texte (la police n'a pas les émojis ✅ ❌)
_VERT = '<font color="#1a7f37"><b>✔</b></font>'
_ROUGE = '<font color="#c62828"><b>✘</b></font>'


def _col(t):
    return t.replace("✔", _VERT).replace("✘", _ROUGE) if isinstance(t, str) else t


_P, _L, _BOX, _TBL = P, L, BOX, TBL


def P(t):
    _P(_col(t))


def L(*items):
    _L(*[_col(x) for x in items])


def BOX(kind, text, label=None):
    _BOX(kind, _col(text), label)


def TBL(rows, widths, header=True):
    _TBL([[_col(x) for x in r] for r in rows], widths, header)



def DEFS(*lignes):
    """Tableau « Définitions » en tête de fiche : les notions nouvelles de la fiche (3 à 8 termes)."""
    H2("Définitions")
    TBL([["Terme", "Définition"]] + [list(l) for l in lignes], [42, 132])


MIRROR = "git@github.com:Yohan-AVRONSART/chocolatine-mirror.git"
EPITECH = "EpitechMscProPromo2029/T-DOP-502-PAR-5-1-chocolatine-3"

# ---------------------------------------------------------------- couverture + sommaire
page_titre(
    "PROJET CHOCOLATINE",
    "Soutenance — CI GitHub Actions · Mirroring · Bonnes pratiques",
    intro="Tout ce qu'il faut pour <b>expliquer, défendre et rejouer</b> le projet en soutenance : "
          "le sujet, le workflow job par job, le mirroring en SSH, la sécurité, les runners self-hosted d'Epitech, "
          "les corrections de l'Infinite Calc, le travail avec git et les scénarios de démonstration.<br/><br/>"
          "Chaque fiche contient les notions, le code ou les commandes exactes, des exemples, "
          "ce qui s'est réellement passé pendant le projet, et la réponse courte à donner au jury.",
    techno="GitHub Actions · runners self-hosted Epitech · ubuntu:24.04 (clang 18) · node:24 · "
           "checkout v7.0.1 · cache v6.1.0 · mirror-action v0.7.0",
)
sommaire(
    ("info", "Pour chaque choix, sache dire <b>quoi</b>, <b>pourquoi</b> et <b>pourquoi pas l'alternative</b>. "
             "Le sujet le dit : « Having an application that just works is not enough, far from it! »",
     "Le réflexe n°1"),
    ("tip", "La fiche 12 est la version « veille de soutenance » : une phrase par choix, et les questions probables du jury. "
            "La fiche 11 est celle à avoir ouverte pendant la démo.", "Si tu n'as que 15 minutes"),
)

# ================================================================ FICHE 0 : DÉFINITIONS
H1("0", "Définitions : les grandes notions du projet")
P("Les termes de cette page reviennent dans toutes les fiches. Chacun doit pouvoir être expliqué au jury en une phrase. "
  "Chaque fiche commence ensuite par ses propres définitions, plus précises.")

H2("L'intégration continue")
TBL([
    ["Terme", "Définition", "Dans ton projet"],
    ["<b>CI</b> (intégration continue)", "Vérifier automatiquement chaque modification (build, tests, qualité) dès qu'elle est poussée.",
     "À chaque push : build, tests, couverture, lint (et audit côté web)."],
    ["<b>Pipeline</b>", "L'enchaînement des vérifications, puis de ce qui suit (ici le mirroring).",
     "cli + gui en parallèle, puis mirror."],
    ["<b>Code « prêt »</b>", "Code qui passe <b>toutes</b> les vérifications. Sinon : « not ready for integration ».",
     "Un seul step rouge suffit à bloquer le miroir."],
    ["<b>Miroir</b>", "Un second dépôt qui ne reçoit que le code validé (« production-ready »).", c("chocolatine-mirror")],
    ["<b>Dépôt source</b>", "Le dépôt où l'on travaille et où tourne la CI.", "Le dépôt Epitech (décision de l'équipe pédagogique)."],
    ["<b>Code de retour</b>", "Le nombre renvoyé par une commande : 0 = succès, autre chose = échec. C'est <b>lui</b> que regarde la CI.",
     c("make") + " renvoie 2, " + c("npm test") + " renvoie 1, le CLI renvoie 84."],
], [36, 78, 60])

H2("GitHub Actions")
TBL([
    ["Terme", "Définition", "Dans ton projet"],
    ["<b>Workflow</b>", "Un fichier YAML dans " + c(".github/workflows/") + " qui décrit un pipeline.", c("chocolatine.yml")],
    ["<b>Événement</b>", "Ce qui déclenche le workflow (" + c("on:") + ").", c("push") + ", " + c("workflow_dispatch")],
    ["<b>Job</b>", "Un groupe de steps qui s'exécute sur <b>un</b> runner. Les jobs tournent en parallèle par défaut.",
     c("cli") + ", " + c("gui") + ", " + c("mirror")],
    ["<b>Step</b>", "Une étape d'un job : une commande (" + c("run:") + ") ou une action (" + c("uses:") + ").", c("Build (make)")],
    ["<b>Action</b>", "Un bout de code réutilisable, publié dans un dépôt GitHub.", "Seules 3 autorisées : checkout, cache, mirror-action."],
    ["<b>Runner</b>", "La machine qui exécute un job.", "Runners " + c("self-hosted") + " d'Epitech."],
    ["<b>Conteneur</b>", "Environnement isolé, créé à partir d'une <b>image</b> Docker, dans lequel tourne le job.",
     c("ubuntu:24.04") + " (cli), " + c("node:24") + " (gui)."],
    ["<b>needs</b>", "Dépendance entre jobs : attendre qu'un autre job ait <b>réussi</b>.", c("mirror: needs: [cli, gui]")],
    ["<b>Expression</b>", "Ce qui est entre " + c("${{ }}") + " : évalué par GitHub, pas par le shell.",
     c("${{ !cancelled() }}")],
    ["<b>Contexte</b>", "Un objet d'informations disponible dans les expressions.",
     c("github.ref") + ", " + c("steps.<id>.outcome") + ", " + c("secrets.*")],
    ["<b>Secret</b>", "Valeur chiffrée stockée dans les réglages GitHub, masquée " + c("***") + " dans les logs.",
     c("GIT_SSH_PRIVATE_KEY")],
    ["<b>Cache</b>", "Fichiers sauvegardés à la fin d'un job et restaurés au suivant pour gagner du temps.",
     "Le cache des paquets npm."],
], [30, 82, 62])

H2("SSH et git")
TBL([
    ["Terme", "Définition", "Dans ton projet"],
    ["<b>Paire de clés SSH</b>", "Une clé <b>privée</b> (secrète, prouve ton identité) et une clé <b>publique</b> (qu'on peut donner).",
     c("~/.ssh/epitech_mirror_key") + " et son " + c(".pub")],
    ["<b>Deploy key</b>", "Clé publique attachée à <b>un seul</b> dépôt, avec ou sans droit d'écriture.",
     c("epitech-chocolatine") + " sur le miroir, en écriture."],
    ["<b>known_hosts</b>", "Liste des clés publiques des <b>serveurs</b> connus : le client vérifie qu'il parle au bon serveur.",
     "Clé ed25519 de github.com dans le workflow."],
    ["<b>MITM</b>", "<i>Man-in-the-middle</i> : un imposteur entre toi et le serveur.", "Ce que la vérification de clé d'hôte empêche."],
    ["<b>SHA (commit)</b>", "L'empreinte d'un commit, qui l'identifie de façon unique et non falsifiable.",
     c("b91ce9d") + ", état final de main."],
    ["<b>Remote</b>", "Un dépôt distant connu de ton dépôt local.", c("origin") + " (Epitech), " + c("perso") + " (archive)."],
    ["<b>revert</b>", "Nouveau commit qui annule un commit précédent, sans réécrire l'historique.", c("git revert HEAD") + " après une démo."],
], [32, 82, 60])

H2("Qualité du code")
TBL([
    ["Terme", "Définition", "Dans ton projet"],
    ["<b>Build</b>", "Compiler / construire l'application.", c("make") + ", " + c("npm run build") + " (" + c("tsc -b && vite build") + ")"],
    ["<b>Test unitaire</b>", "Petit programme qui vérifie qu'une fonction donne le résultat attendu.",
     "Criterion (C, 41 tests), Vitest (web, 41 tests)."],
    ["<b>Lint / linter</b>", "Analyse du code <b>sans l'exécuter</b>, pour repérer erreurs probables et mauvais style.",
     "clang-tidy (C), ESLint (web)."],
    ["<b>Warning</b>", "Alerte qui n'empêche pas de compiler, mais signale un problème probable.",
     "Rendu bloquant : " + c("-Werror") + ", " + c("--max-warnings 0") + "."],
    ["<b>Couverture</b>", "Part du code exécutée par les tests.", c("make coverage") + " (gcovr), " + c("npm run coverage") + " (v8)."],
    ["<b>Reproductibilité</b>", "Un même commit donne toujours le même résultat.", "Images Docker et actions épinglées."],
    ["<b>Moindre privilège</b>", "Chaque composant n'a que les droits dont il a besoin.", c("permissions: contents: read")],
], [32, 82, 60])
NEW()

# ================================================================ FICHE 1 : LE PROJET
H1("1", "Le projet : sujet, architecture, chronologie")
DEFS(
    ["<b>Infinite Calc</b>", "La calculatrice fournie : entiers de taille quelconque, en deux versions (CLI en C, web en TypeScript/React). Code volontairement « en mauvais état »."],
    ["<b>Bootstrap</b>", "Le mini-projet préparatoire : créer les dépôts, la clé SSH, la deploy key, le secret, et un premier mirroring."],
    ["<b>Production-ready</b>", "Code prêt à être livré : il compile, passe les tests et le lint. C'est ce que doit contenir le miroir."],
    ["<b>Soutenance</b>", "Évaluation orale et entièrement en direct : démonstration de scénarios + justification des choix."],
)

H2("Ce que demande le sujet (citations exactes)")
TBL([
    ["Exigence", "Texte du sujet", "Comment tu y réponds"],
    ["Déclenchement", "« must be at least triggered by a push » (sinon : non évalué)", c("on: [push, workflow_dispatch]")],
    ["Vérifications", "« builds without any errors; passes all tests; there are no linting problems », pour <b>chaque version</b>",
     "Job " + c("cli") + " et job " + c("gui") + ", un step par vérification."],
    ["Mirroring", "« If the code is ready for integration, the pipeline will have to push the code to the mirror »",
     "Job " + c("mirror") + " avec " + c("needs: [cli, gui]") + "."],
    ["Actions externes", "seulement « actions/checkout, actions/cache, yesolutions/mirror-action »",
     "Node via l'image " + c("node:24") + " (pas de " + c("setup-node") + ")."],
    ["Secrets", "« If any sensitive value is found anywhere in the repository, your project will not be evaluated at all »",
     "Clé privée uniquement dans le secret " + c("GIT_SSH_PRIVATE_KEY") + "."],
    ["Documentation", "« do not forget to document your project »", "README racine en français, autonome."],
    ["Soutenance", "« run the pipeline live in various scenarios » + « justify your choices »", "Fiches 11 et 12."],
], [28, 76, 70])

BOX("warn", "Le sujet (page 2) dit d'utiliser des dépôts <b>personnels</b>, « different from the Epitech one used for turning the project in ». "
            "L'équipe pédagogique a ensuite demandé l'inverse pour la source : <b>le dépôt Epitech est la source</b>, "
            "et ton dépôt personnel <b>" + c("chocolatine-mirror") + "</b> reste le miroir. Si le jury pose la question, "
            "dis-le simplement : c'est une consigne de l'équipe pédagogique, donnée en cours de projet.",
    "Une ambiguïté à savoir expliquer")

GARDER_ENSEMBLE(110)
H2("L'architecture finale")
CODE('''              push (n'importe quelle branche)
                         |
        Dépôt SOURCE : EpitechMscProPromo2029/T-DOP-502-PAR-5-1-chocolatine-3
                         |
           +-------------+-------------+        runners self-hosted Epitech
           |                           |
     job cli                       job gui
     conteneur ubuntu:24.04        conteneur node:24 + cache npm
     make / tests_run /            npm ci / build / test /
     coverage / lint               coverage / lint / audit
           |                           |
           +-------------+-------------+
                         |  needs: [cli, gui]  +  if: dépôt Epitech ET refs/heads/main
                         v
                     job mirror  (yesolutions/mirror-action, SSH + deploy key)
                         |
                         v
        Dépôt MIROIR : Yohan-AVRONSART/chocolatine-mirror   (Actions désactivé)''', "Schéma du pipeline")

H2("L'organisation du dépôt")
CODE('''.
|-- .github/workflows/chocolatine.yml   le pipeline (le seul fichier « CI »)
|-- infinite_calc/                      l'application (fournie, puis corrigée)
|   |-- README.md                       README d'origine de l'app, en anglais
|   |-- cli/                            Makefile, src/, include/, tests/, .clang-tidy
|   `-- gui/                            Vite + React, tests Vitest, ESLint
`-- README.md                           le README du projet (français, autonome)''', "Arborescence de main")
L("Hors dépôt, jamais commités : " + c("notes.md") + " (exclu par " + c(".git/info/exclude") + "), "
  + c("explications_tache8.md") + ", " + c("antiseche_scenarios.md") + " et ces fiches.",
  "Les sources de l'application sont en fins de ligne <b>CRLF</b> (Windows). On les a conservées telles quelles pour ne pas produire de diffs parasites.")

GARDER_ENSEMBLE(90)
H2("La chronologie, étape par étape")
TBL([
    ["Étape", "Ce qui a été fait", "Ce qu'il faut en retenir"],
    ["0 Bootstrap", "Dépôts " + c("chocolatine-source") + " / " + c("chocolatine-mirror") + ", clé SSH, deploy key, secret, mirroring.",
     "Premier contact avec " + c("Host key verification failed") + " (fiche 5)."],
    ["1 À la main", "Installer les outils, lancer les 7 commandes du README, noter les codes de retour.",
     "Tout était rouge sauf " + c("npm ci") + " (fiche 9)."],
    ["2 Préparer", "Supprimer les workflows du bootstrap, commiter l'app <b>sans la corriger</b>.",
     "Voir la CI échouer pour les bonnes raisons."],
    ["3 Concevoir", "2 jobs de vérification + 1 job de mirroring, déclencheurs, Node sans setup-node.",
     "Concevoir avant d'écrire (fiche 2)."],
    ["4-6 Workflow", "Jobs cli, gui, mirror conditionnel, anti-boucle.", "Fiches 3, 4, 5."],
    ["7 Corriger", "Une erreur à la fois, CI observée à chaque push, scénario S2 rejoué.", "Fiches 9 et 11."],
    ["8 Bonnes pratiques", "SHA, known_hosts, permissions, timeout, concurrency, cache, -Werror, audit.", "Fiches 6 et 7."],
    ["9 Doc.", "README autonome, déplacement de l'app dans " + c("infinite_calc/") + ".", "Fiche 10 (git mv)."],
    ["10 Rendu", "Bascule vers le dépôt Epitech, runners self-hosted, cli en conteneur.", "Fiche 8."],
], [26, 80, 68])
BOX("info", "<b>État final</b> : " + c("main") + " local = dépôt Epitech = miroir = " + c("b91ce9d") + ". Tout est vert, tout est documenté.")
NEW()

# ================================================================ FICHE 2 : GITHUB ACTIONS
H1("2", "GitHub Actions : lire et comprendre le workflow")
DEFS(
    [c("on:"), "Les événements qui déclenchent le workflow."],
    [c("workflow_dispatch"), "Ajoute le bouton « Run workflow » dans l'onglet Actions : un <b>nouveau</b> run, sur le <b>dernier</b> commit de la branche choisie."],
    [c("if:"), "Condition d'un job ou d'un step. Si elle est fausse, le job/step est <b>ignoré</b> (⊘ <i>skipped</i>)."],
    [c("!cancelled()"), "Vrai tant que le run n'a pas été annulé, <b>même si un step précédent a échoué</b>."],
    [c("steps.<id>.outcome"), "Le résultat d'un step qui a un " + c("id") + " : " + c("success") + ", " + c("failure") + ", " + c("cancelled") + " ou " + c("skipped") + "."],
    [c("defaults.run"), "Réglages par défaut des steps " + c("run:") + " d'un job : shell et dossier de travail."],
)

H2("Le squelette du fichier, de haut en bas")
CODE('''name: Chocolatine CI
on: [push, workflow_dispatch]        # quand
permissions:                         # droits du GITHUB_TOKEN (fiche 6)
  contents: read
concurrency:                         # un seul run à la fois par branche (fiche 7)
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: ${{ github.ref != 'refs/heads/main' }}
env:                                 # configuration visible en haut du fichier
  MIRROR_URL: git@github.com:Yohan-AVRONSART/chocolatine-mirror.git
jobs:
  cli:    { ... }                    # fiche 3
  gui:    { ... }                    # fiche 4
  mirror: { needs: [cli, gui], ... } # fiche 5''', "chocolatine.yml (vue d'ensemble)")

H2("Pourquoi 2 jobs de vérification, et pas 1 ni 6")
TBL([
    ["Option", "Problème", "Verdict"],
    ["1 seul job", "CLI et web sont indépendants. Si la CLI casse, on veut quand même savoir si le web va bien. Et pas de parallélisme.", "Non"],
    ["6 jobs (un par vérif.)", "Chaque job démarre sur une machine neuve : il faudrait réinstaller les outils 3 fois de chaque côté. Plus lent, plus coûteux.", "Non"],
    ["<b>2 jobs</b> (cli, gui) + mirror", "Parallèles, résultats séparés dans l'onglet Actions, installation faite une seule fois par version.", "<b>Oui</b>"],
], [38, 110, 26])

H2("Les steps indépendants : la condition clé")
P("Par défaut, le premier step en échec <b>arrête</b> le job. Si " + c("make") + " échoue, on ne saurait pas si le lint passe. "
  "On veut au contraire qu'<b>un seul run montre tous les problèmes</b>. D'où cette condition sur chaque vérification :")
CODE('''- name: Lint (make lint)
  if: ${{ !cancelled() && steps.install-cli.outcome == 'success' }}
  run: make lint''')
TBL([
    ["Morceau", "Rôle"],
    [c("!cancelled()"), "Tourner même si un step précédent a échoué. Le job reste rouge quand même : la CI ne « ment » pas."],
    [c("steps.install-cli.outcome == 'success'"), "…sauf si l'<b>installation</b> a échoué : sans compilateur, rien ne peut tourner."],
    ["Couverture", "Condition plus stricte : " + c("steps.tests-cli.outcome == 'success'") + ". Elle lit les fichiers produits par les tests."],
], [62, 112])
BOX("warn", "<b>Pourquoi pas " + c("always()") + "</b> ? " + c("always()") + " tourne <b>même après une annulation</b> : impossible d'arrêter proprement "
            "un run lancé par erreur. " + c("!cancelled()") + " est équivalent à " + c("success() || failure()") + ".")
BOX("warn", "<b>Piège YAML</b> : " + c("if: !cancelled()") + " est une <b>erreur de syntaxe</b>, car " + c("!") + " en début de valeur est un symbole spécial en YAML "
            "(un <i>tag</i>). Il faut écrire " + c("if: ${{ !cancelled() }}") + ".")

GARDER_ENSEMBLE(70)
H2("Lire un résultat : ✔, ✘ et ⊘")
TBL([
    ["Ce que tu vois", "Ce que ça veut dire"],
    ["cli ✔ gui ✔ mirror ✔", "Tout est vérifié, et le miroir est à jour."],
    ["cli ou gui ✘, mirror ⊘", "Code <b>pas prêt</b> : le miroir est <b>protégé</b>, il n'a pas bougé. Ouvre le job rouge pour voir le step en échec."],
    ["cli ✔ gui ✔ mirror ⊘", "Normal hors de " + c("main") + " (condition " + c("refs/heads/main") + ")."],
    ["cli ✔ gui ✔ mirror ✘", "Le code est bon, mais <b>le push vers le miroir a raté</b> (clé, URL…)."],
], [52, 122])
BOX("info", "✘ = le job a <b>tourné</b> et une commande a renvoyé un code ≠ 0. ⊘ = le job n'a <b>pas démarré</b>, sa condition n'était pas remplie. "
            "Pour " + c("mirror") + ", ⊘ veut dire « protégé », jamais « en échec ». " + c("needs") + " contient un " + c("success()") + " implicite.")

H2("Expressions et shell : deux mondes")
TBL([
    ["Dans une expression (" + c("${{ }}") + ", " + c("if:") + ")", "Dans un " + c("run:") + " (bash)", "Note"],
    [c("github.ref") + " → " + c("refs/heads/main"), c("$GITHUB_REF"), "Même valeur, deux syntaxes."],
    [c("github.ref_name") + " → " + c("main"), c("$GITHUB_REF_NAME"), "Ambigu : vaut aussi " + c("main") + " pour un <b>tag</b> nommé main."],
    [c("github.repository"), c("$GITHUB_REPOSITORY"), "Sert à l'anti-boucle du job mirror."],
], [64, 50, 60])
BOX("tip", "<b>Sortie d'un step</b> : " + c('echo "dir=$(npm config get cache)" >> "$GITHUB_OUTPUT"') + " crée " + c("steps.npm-cache-dir.outputs.dir") + ", "
           "lisible par les steps suivants. C'est ainsi qu'on passe une valeur calculée par le shell à une expression.")
BOX("ex", c("workflow_dispatch") + " ≠ « Re-run all jobs ». Le premier crée un <b>nouveau</b> run sur le dernier commit, avec la version actuelle du workflow. "
          "Le second rejoue <b>le même</b> run (même commit, même version du workflow).")
NEW()

# ================================================================ FICHE 3 : JOB CLI
H1("3", "Le job cli : la version C dans un conteneur ubuntu:24.04")
DEFS(
    [c("container:"), "Le job tourne dans un conteneur Docker créé depuis cette image, sur le runner. On y est " + c("root") + "."],
    [c("make") + " / Makefile", "Outil qui lance des « règles » (targets). Une target est par défaut un <b>fichier</b> à produire."],
    [c(".PHONY"), "Déclare des targets qui ne sont <b>pas</b> des fichiers (" + c("lint") + ", " + c("tests_run") + "…) : elles s'exécutent toujours."],
    [c("-Werror"), "Option du compilateur : tout warning devient une erreur, donc fait échouer le build."],
    ["<b>Criterion</b>", "Bibliothèque de tests unitaires en C (" + c("Test(suite, nom)") + ", " + c("cr_expect_str_eq") + ")."],
    ["<b>clang-tidy</b>", "Linter C/C++ de LLVM, configuré par " + c("cli/.clang-tidy") + "."],
    ["<b>gcovr</b>", "Produit un rapport de couverture à partir des fichiers " + c(".gcda") + " / " + c(".gcno") + " générés par " + c("--coverage") + "."],
)

GARDER_ENSEMBLE(200)
H2("Le code du job")
CODE('''cli:
  runs-on: self-hosted
  timeout-minutes: 10
  container: ubuntu:24.04
  env:
    DEBIAN_FRONTEND: noninteractive
  defaults:
    run:
      shell: bash
      working-directory: ./infinite_calc/cli
  steps:
    # AVANT le checkout : l'image n'a pas git. cli/ n'existe pas encore, d'où « . »
    - name: Installer les paquets
      id: install-cli
      working-directory: .
      run: |
        apt-get update
        apt-get install -y --no-install-recommends git ca-certificates clang make libcriterion-dev gcovr llvm libclang-rt-dev clang-tidy
    - name: Récupérer le dépôt
      uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
      with:
        persist-credentials: false
    - name: Build (make)
      if: ${{ !cancelled() && steps.install-cli.outcome == 'success' }}
      run: make
    - name: Tests (make tests_run)
      id: tests-cli
      if: ${{ !cancelled() && steps.install-cli.outcome == 'success' }}
      run: make tests_run
    - name: Couverture (make coverage)
      if: ${{ !cancelled() && steps.tests-cli.outcome == 'success' }}
      run: make coverage
    - name: Lint (make lint)
      if: ${{ !cancelled() && steps.install-cli.outcome == 'success' }}
      run: make lint''', "chocolatine.yml, job cli")

H2("Chaque ligne, et pourquoi")
TBL([
    ["Élément", "Pourquoi"],
    [c("container: ubuntu:24.04"), "Les runners self-hosted ne garantissent pas l'OS. L'image fixe la version de clang (18) : <b>même commit, même résultat</b>. Pas de " + c("sudo") + ", rien ne reste sur la machine partagée."],
    ["Installation <b>avant</b> le checkout", "Sans " + c("git") + ", " + c("actions/checkout") + " télécharge une simple archive, sans dépôt git. " + c("ca-certificates") + " sert au HTTPS."],
    [c("working-directory: .") + " sur ce step", "Le dossier " + c("infinite_calc/cli") + " n'existe pas avant le checkout : le " + c("defaults") + " ferait échouer le step."],
    [c("DEBIAN_FRONTEND: noninteractive"), "Certains paquets (ex. " + c("tzdata") + ") posent une question à l'installation. Sans terminal, le job resterait bloqué jusqu'au timeout."],
    [c("apt-get") + " (pas " + c("apt") + ")", "Interface stable pour les scripts. " + c("apt") + " affiche lui-même « apt does not have a stable CLI interface »."],
    [c("--no-install-recommends"), "N'installe que les dépendances obligatoires : moins de téléchargement."],
    [c("-y"), "Répond « oui » automatiquement (personne pour taper o/n en CI)."],
    [c("llvm") + ", " + c("libclang-rt-dev"), c("llvm-cov gcov") + " pour la couverture ; le runtime de clang pour " + c("--coverage") + "."],
], [54, 120])

GARDER_ENSEMBLE(80)
H2("Le Makefile : ce que compile chaque règle")
CODE('''CFLAGS    = -Wall -Wextra -Werror
SRC       = src/bignum.c src/eval.c
MAIN      = src/main.c
TESTS_SRC = tests/test_bignum.c

# make : bignum.c eval.c main.c
$(NAME): $(SRC) $(MAIN)
        $(CC) $(CPPFLAGS) $(CFLAGS) -o $@ $^
# make tests_run : bignum.c eval.c test_bignum.c (PAS main.c)
tests_run: $(SRC) $(TESTS_SRC)
        $(CC) $(CPPFLAGS) $(CFLAGS) --coverage -o $(TESTS) $^ -lcriterion
        ./$(TESTS)
# make coverage : lit les .gcda produits par tests_run
coverage:
        gcovr --gcov-executable "$(GCOV)" --exclude tests/
# make lint : analyse bignum.c eval.c main.c
lint:
        clang-tidy $(SRC) $(MAIN) -- $(CPPFLAGS)''', "infinite_calc/cli/Makefile (extrait ; dans le vrai fichier, les commandes commencent par une tabulation)")
BOX("info", "Retiens ce tableau : il permet de <b>prédire</b> n'importe quelle casse (fiche 11). "
            + c("main.c") + " n'est compilé que par " + c("make") + " ; les tests ne le voient pas.")
BOX("tip", "« make: Nothing to be done for 'all' » n'est <b>pas</b> une erreur : l'exécutable est déjà à jour, le code de retour est 0. "
           "C'est le principe de make : une target est un fichier, et on ne le refait que si une source est plus récente.")

H2("Le lint C : déjà strict")
CODE('''Checks: >
  bugprone-*, cert-*, clang-analyzer-*, misc-*, readability-*,
  -bugprone-easily-swappable-parameters, -misc-include-cleaner, -misc-no-recursion, ...
WarningsAsErrors: '*'
HeaderFilterRegex: 'include/.*\'''', "infinite_calc/cli/.clang-tidy")
P(c("WarningsAsErrors: '*'") + " était déjà là : tout warning clang-tidy est une erreur. Il n'y avait rien à ajouter côté lint C.")

H2("-Werror : pourquoi dans le Makefile, pas dans le YAML")
L("Si on écrivait " + c('make CFLAGS="... -Werror"') + " dans le workflow, ton " + c("make") + " local et celui de la CI ne feraient <b>plus la même chose</b> : vert chez toi, rouge en CI.",
  "Les options seraient recopiées à deux endroits, qui divergeraient un jour.",
  "Règle : <b>la CI lance exactement les commandes que tu lances en local</b>. C'est ce qui permet de vérifier avant de pousser.")
BOX("vu", "Le warning de comparaison signé / non signé (" + c("int len = strlen(...)") + ") est passé inaperçu au début de l'étape 7 : sans " + c("-Werror") + ", "
          "un warning n'échoue pas. Corrigé à la cause avec " + c("size_t") + ", le type de retour de " + c("strlen") + ". Il déclenchait aussi le lint "
          "(<i>narrowing conversion</i>) : <b>une cause, deux alertes</b>.")
BOX("vu", "Installation dans le conteneur : <b>26 s</b>, contre 13 s directement sur le runner. C'est le prix de la reproductibilité : "
          "l'image est vierge, il faut tout installer, y compris git.")
NEW()

# ================================================================ FICHE 4 : JOB GUI
H1("4", "Le job gui : la version web dans node:24")
DEFS(
    [c("npm ci"), "Installe <b>exactement</b> les versions de " + c("package-lock.json") + ", après avoir supprimé " + c("node_modules") + ". Échoue si le lock ne correspond pas au " + c("package.json") + "."],
    [c("tsc -b"), "Le compilateur TypeScript : <b>vérifie les types</b>. C'est la première moitié de " + c("npm run build") + "."],
    ["<b>Vite</b>", "Outil qui construit le site dans " + c("dist/") + " et sert le mode développement (" + c("npm run dev") + ")."],
    ["<b>Vitest</b>", "Framework de tests JavaScript/TypeScript. Il <b>exécute</b> le code sans vérifier les types."],
    ["<b>ESLint</b>", "Linter JavaScript/TypeScript (règles " + c("eqeqeq") + ", " + c("no-var") + ", " + c("react-hooks/exhaustive-deps") + "…)."],
    [c("npm audit"), "Compare les dépendances installées à une base publique de failles connues."],
    [c("hashFiles()"), "Fonction d'expression : empreinte SHA-256 d'un ou plusieurs fichiers du dépôt."],
)

H2("Le code du job")
CODE('''gui:
  runs-on: self-hosted
  timeout-minutes: 10
  container: node:24
  defaults:
    run:
      shell: bash
      working-directory: ./infinite_calc/gui
  steps:
    - name: Récupérer le dépôt
      uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
      with:
        persist-credentials: false
    - name: Trouver le dossier du cache npm
      id: npm-cache-dir
      run: echo "dir=$(npm config get cache)" >> "$GITHUB_OUTPUT"
    - name: Restaurer le cache npm
      uses: actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 # v6.1.0
      with:
        path: ${{ steps.npm-cache-dir.outputs.dir }}
        key: npm-${{ runner.os }}-node24-${{ hashFiles('infinite_calc/gui/package-lock.json') }}
        restore-keys: npm-${{ runner.os }}-node24-
    - name: Installer les dépendances (npm ci)
      id: install-gui
      run: npm ci
    # Build, Tests (id tests-gui), Couverture, Lint : mêmes conditions qu'en cli
    - name: Audit des dépendances de production (npm audit)
      if: ${{ !cancelled() && steps.install-gui.outcome == 'success' }}
      run: npm audit --omit=dev --audit-level=high''', "chocolatine.yml, job gui (abrégé)")

H2("Les commandes et ce qu'elles vérifient")
TBL([
    ["Step", "Commande réelle", "Ce qui le fait échouer"],
    ["Build", c("tsc -b && vite build"), "Une erreur de <b>type</b> (ex. " + c("useState<string>(0)") + ")."],
    ["Tests", c("vitest run"), "Un test dont l'attendu diffère du résultat."],
    ["Couverture", c("vitest run --coverage"), "Seulement si l'outil plante (pas de seuil)."],
    ["Lint", c("eslint . --max-warnings 0"), "La moindre erreur <b>ou le moindre warning</b>."],
    ["Audit", c("npm audit --omit=dev --audit-level=high"), "Une faille high/critical connue dans une dépendance <b>de production</b>."],
], [24, 64, 86])
BOX("info", "<b>Pourquoi build ET tests ?</b> Vitest retire les types et exécute le code, sans les vérifier. Seul " + c("tsc") + " voit une erreur de type. "
            "Scénario G1 : " + c("const BASE: string = 10;") + " donne build ✘ mais tests ✔, car à l'exécution BASE vaut bien 10.")

H2("Pourquoi node:24, et pas autre chose")
TBL([
    ["Option", "Pour", "Contre"],
    ["Node préinstallé sur le runner", "Zéro config", "Version choisie par d'autres, change sans prévenir. Et les runners Epitech n'ont <b>rien</b>."],
    [c("actions/setup-node"), "La méthode classique", "<b>Interdite</b> par le sujet."],
    ["Installation à la main (nvm)", "Version contrôlée", "Lent, script à maintenir."],
    ["<b>" + c("container: node:24") + "</b>", "Image officielle, version exigée par le README, reproductible", "Notions Docker nécessaires."],
    [c("node:24-alpine") + " / " + c("-slim"), "Plus légères", "Pas de git (checkout = simple archive). Alpine : autre libc (musl)."],
    [c("node:24@sha256:...") + " (digest)", "Reproductibilité maximale", "On perdrait les correctifs de sécurité de Node 24.x."],
], [46, 50, 78])
BOX("tip", c("container:") + " est un <b>mot-clé</b> de GitHub Actions, comme " + c("runs-on") + ", pas une action : il est donc autorisé par le sujet.")

GARDER_ENSEMBLE(80)
H2("Le cache npm, ligne par ligne")
TBL([
    ["Élément", "Explication"],
    ["Ce qu'on cache", "Le dossier des <b>paquets téléchargés</b> (" + c("~/.npm") + "), <b>pas</b> " + c("node_modules") + " : " + c("npm ci") + " le supprime de toute façon."],
    [c("path"), "Demandé à npm (" + c("npm config get cache") + ") plutôt qu'écrit en dur : dans le conteneur, " + c("HOME") + " vaut " + c("/github/home") + ", pas " + c("/root") + "."],
    [c("key"), "Contient l'empreinte de " + c("package-lock.json") + " : si une dépendance change, la clé change, et un nouveau cache est créé."],
    [c("restore-keys"), "Plan B : sans correspondance exacte, on restaure le cache le plus récent qui a ce préfixe. npm ne télécharge que ce qui manque."],
    ["Sauvegarde", "À la <b>fin</b> du job (step « Post »), seulement si le job réussit. Une clé existante n'est jamais réécrite."],
    ["Portée", "Une branche peut lire les caches de " + c("main") + ", mais " + c("main") + " ne voit pas ceux d'une branche."],
], [30, 144])
BOX("vu", "Mesure honnête du cache : " + c("npm ci") + " passe de 4 s à 2 s, soit un <b>gain réel d'environ 5 s</b>. La durée totale est passée de 1 min 0 s à 41 s, "
          "mais surtout à cause de « Initialize containers » (37 s puis 22 s), c'est-à-dire le téléchargement de l'image. "
          "<b>On compare step par step, jamais sur la durée totale.</b>")
BOX("vu", "Premier run sur " + c("main") + " après la fusion de la branche : " + c("Cache not found") + ". C'est normal, le cache créé sur la branche "
          "n'est pas visible depuis " + c("main") + ".")
BOX("warn", "<b>Dégradation silencieuse</b> : quand l'app a été déplacée dans " + c("infinite_calc/") + ", l'ancien chemin " + c("hashFiles('gui/package-lock.json')") + " "
            "aurait renvoyé une chaîne <b>vide</b>, sans erreur. La clé serait restée valide, tout aurait été vert, et le cache n'aurait plus suivi les dépendances. "
            "C'était le « 3ᵉ endroit » à corriger dans le workflow.")

H2("npm audit : le compromis à connaître")
L(c("--omit=dev") + " : on n'audite que " + c("react") + " et " + c("react-dom") + ", livrés à l'utilisateur. ESLint, Vitest, Vite ne tournent que chez toi et en CI.",
  c("--audit-level=high") + " : seules les failles high et critical bloquent.",
  "État : production → 0 vulnérabilité. Dev → 1 critique dans " + c("cross-spawn") + " (concerne Windows uniquement) et 1 faible dans " + c("minimatch") + ".",
  "<b>Pas reproductible</b> : la base de failles change chaque jour. Un même commit peut passer au rouge demain. C'est voulu : on ne livre pas une faille grave <b>connue</b>.")

H2("Le correctif du warning useEffect (App.tsx)")
CODE('''const [resultExpression, setResultExpression] = useState('');

useEffect(() => {
  document.title = result === '' ? 'Infinite Calc' : `${resultExpression} = ${result.slice(0, 20)}`;
}, [result, resultExpression]);   // toutes les dépendances sont déclarées

// dans run() : en cas de succès
setResultExpression(expression);  // l'expression qui a PRODUIT ce résultat''', "infinite_calc/gui/src/App.tsx (extrait)")
L("<b>Le bug</b> : l'effet lisait " + c("expression") + " sans la déclarer. Calculer 2+3 puis 1+4 : le résultat reste 5, l'effet ne se relance pas, le titre reste « 2+3 = 5 » (<i>stale closure</i>).",
  "<b>La fausse bonne idée</b> : ajouter " + c("expression") + " aux dépendances. Le titre changerait à chaque frappe (« 2+3* = 5 », faux).",
  "<b>La vraie correction</b> : mémoriser l'expression au moment du calcul. Le warning disparaît <b>parce que le code est juste</b>.",
  "<b>Écarté</b> : " + c("// eslint-disable-next-line") + ", qui masque sans corriger.")
NEW()

# ================================================================ FICHE 5 : MIRROR + SSH
H1("5", "Le job mirror : conditions, SSH et clé d'hôte")
DEFS(
    [c("yesolutions/mirror-action"), "Action Docker autorisée par le sujet : configure SSH, ajoute un remote et fait " + c("git push --force") + " vers le miroir."],
    [c("fetch-depth: 0"), "Le checkout récupère <b>tout</b> l'historique (par défaut : seulement le dernier commit). Un miroir doit avoir tout l'historique."],
    [c("PUSH_ALL_REFS"), "Option de l'action. " + c('"false"') + " : ne pousse que la branche courante (et les tags), pas toutes les branches."],
    [c("StrictHostKeyChecking=yes"), "Option ssh : refuser tout serveur dont la clé n'est pas dans " + c("known_hosts") + "."],
    [c("GIT_SSH_COMMAND"), "Variable d'environnement : la commande ssh que git doit utiliser. Prioritaire sur " + c("core.sshCommand") + "."],
    ["<b>Anti-boucle</b>", "Condition qui empêche le workflow de tourner pour rien dans le miroir, qui contient lui aussi le fichier."],
)

H2("Le code du job")
CODE('''mirror:
  needs: [cli, gui]
  if: github.repository == 'EpitechMscProPromo2029/T-DOP-502-PAR-5-1-chocolatine-3' && github.ref == 'refs/heads/main'
  runs-on: self-hosted
  timeout-minutes: 5
  steps:
    - name: Récupérer le dépôt avec tout son historique
      uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
      with:
        fetch-depth: 0
        persist-credentials: false
    - name: Pousser vers le miroir
      uses: yesolutions/mirror-action@1708f16cdb28634fd3ba10c5c79abc91f5578a14 # v0.7.0
      env:
        GIT_SSH_COMMAND: 'ssh -i "$HOME/.ssh/id_rsa" -o IdentitiesOnly=yes -o UserKnownHostsFile="$HOME/.ssh/known_hosts" -o StrictHostKeyChecking=yes'
      with:
        REMOTE: ${{ env.MIRROR_URL }}
        GIT_SSH_PRIVATE_KEY: ${{ secrets.GIT_SSH_PRIVATE_KEY }}
        GIT_SSH_KNOWN_HOSTS: github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl
        PUSH_ALL_REFS: "false"''', "chocolatine.yml, job mirror")

H2("Les trois conditions pour que le miroir soit poussé")
TBL([
    ["Condition", "Où", "Ce qu'elle empêche"],
    [c("cli") + " et " + c("gui") + " verts", c("needs: [cli, gui]"), "Que du code cassé parte en « production »."],
    ["Push sur " + c("main"), c("github.ref == 'refs/heads/main'"), "Qu'une branche de travail soit mirrorée."],
    ["Dans le dépôt Epitech", c("github.repository == '...'"), "L'anti-boucle : le miroir ne se repousse pas lui-même. Et une <b>seule</b> source alimente le miroir."],
    ["Une seule branche poussée", c('PUSH_ALL_REFS: "false"'), "Qu'un push sur main emporte aussi toutes les branches."],
], [40, 60, 74])
BOX("warn", c("github.ref") + " plutôt que " + c("github.ref_name") + " : " + c("ref_name") + " vaut " + c("main") + " pour la branche main, mais <b>aussi pour un tag nommé main</b>. "
            + c("refs/heads/main") + " désigne uniquement la branche.")
BOX("warn", "Le nom du dépôt source est écrit en dur dans le " + c("if:") + " : le contexte " + c("env") + " <b>n'est pas disponible</b> dans " + c("jobs.<id>.if") + " "
            "(seulement " + c("github") + ", " + c("needs") + ", " + c("vars") + ", " + c("inputs") + "). Et " + c("vars.X") + " non défini vaudrait une chaîne vide : "
            "le job serait ⊘ <b>en silence</b> à chaque run.")

H2("L'authentification : deux vérifications distinctes")
TBL([
    ["Qui vérifie qui", "Avec quoi", "Dans le projet"],
    ["Le <b>serveur</b> (GitHub) vérifie le <b>client</b> (le runner)", "La clé privée du client, comparée à la clé publique enregistrée",
     "Secret " + c("GIT_SSH_PRIVATE_KEY") + " ↔ deploy key " + c("epitech-chocolatine") + " (write) sur le miroir"],
    ["Le <b>client</b> vérifie le <b>serveur</b>", "Le fichier " + c("known_hosts") + " (clé publique du serveur)",
     c("GIT_SSH_KNOWN_HOSTS") + " = clé ed25519 de github.com"],
], [58, 56, 60])
L("<b>Deploy key plutôt que jeton personnel</b> : elle ne donne accès qu'au dépôt miroir. Si elle fuit, ni ton compte ni tes autres dépôts ne sont exposés.",
  "<b>Une paire par usage</b> : pour le dépôt Epitech, une nouvelle paire (" + c("~/.ssh/epitech_mirror_key") + "), et l'ancienne deploy key du bootstrap a été supprimée. On peut révoquer chaque usage séparément.",
  "<b>La clé d'hôte n'est pas un secret</b> : c'est la clé <b>publique</b> du serveur, publiée par GitHub. La mettre en clair ne viole pas la règle du sujet.")

GARDER_ENSEMBLE(90)
H2("Le bug de mirror-action et son contournement")
P("Pendant le bootstrap, " + c("GIT_SSH_KNOWN_HOSTS") + " donnait " + c("Host key verification failed") + ". On avait contourné avec "
  + c('GIT_SSH_NO_VERIFY_HOST: "true"') + ", qui <b>désactive</b> la vérification du serveur (risque MITM). À l'étape 8, on a trouvé la cause :")
CODE('''# Ce que fait entrypoint.sh de l'action :
echo "${GIT_SSH_KNOWN_HOSTS}" > ~/.ssh/known_hosts
git config --global core.sshCommand "ssh -i ~/.ssh/id_rsa -o IdentitiesOnly=yes -o UserKnownHostsFile=~/.ssh/known_hosts"''', "yesolutions/mirror-action, entrypoint.sh")
TBL([
    ["Où est le ~", "Qui le développe", "Résultat (HOME=/github/home)"],
    [c("> ~/.ssh/known_hosts"), "<b>bash</b>, avec " + c("$HOME"), c("/github/home/.ssh/known_hosts") + " ✔"],
    [c("-i ~/.ssh/id_rsa"), "le shell lancé par git (~ en début de mot)", c("/github/home/.ssh/id_rsa") + " ✔"],
    [c("UserKnownHostsFile=~/...") , "<b>ssh lui-même</b> (le shell ne développe pas un ~ après un =), avec le dossier système de root", c("/root/.ssh/known_hosts") + " ✘"],
], [50, 70, 54])
P("Le fichier est écrit dans " + c("/github/home/.ssh/") + " mais cherché dans " + c("/root/.ssh/") + ". Le correctif : " + c("GIT_SSH_COMMAND") + ", prioritaire sur "
  + c("core.sshCommand") + ", avec des chemins en " + c('"$HOME/..."') + " (développés par le shell) et " + c("StrictHostKeyChecking=yes") + ".")

GARDER_ENSEMBLE(70)
H3("La preuve : 4 tests en local avec Docker (image exacte de l'action v0.7.0)")
TBL([
    ["Test", "Configuration", "Résultat", "Conclusion"],
    ["A", c("GIT_SSH_KNOWN_HOSTS") + " seul", c("Host key verification failed"), "Bug reproduit."],
    ["B", "+ " + c("GIT_SSH_COMMAND") + " (correctif)", c("Permission denied (publickey)"), "github.com <b>reconnu</b> ; seule la clé jetable est refusée, c'est normal."],
    ["C", "Correctif + <b>fausse</b> clé d'hôte", c("Host key verification failed"), "La vérification est <b>réellement</b> active."],
    ["D", c("NO_VERIFY_HOST") + " (ancien)", c("Permanently added") + " puis refus", "L'ancienne config acceptait n'importe quel serveur."],
], [14, 50, 56, 54])
BOX("info", "Le test C est indispensable : sans lui, un test qui « passe » pourrait simplement vouloir dire que la vérification est désactivée. "
            "<b>On teste aussi que ce qui doit échouer échoue.</b>")
BOX("vu", "Sur GitHub (run du 09/12) : le log montre " + c('-e "GIT_SSH_COMMAND"') + " (variable transmise au conteneur), le push " + c("c526d67..87fac32 main -> main") + ", "
          "et <b>aucun</b> " + c("Warning: Permanently added 'github.com'") + " : github.com a été reconnu, pas accepté à l'aveugle.")
BOX("vu", "Le mode debug de l'action est toujours actif (bug : " + c('[[ "${DEBUG}" -eq "true" ]]') + " compare des nombres). Elle a donc tenté d'afficher la clé privée, "
          "et le log montre " + c("GIT_SSH_PRIVATE_KEY='***'") + " : GitHub masque les secrets. <b>Démonstration concrète de l'utilité des secrets.</b>")

H2("Vérifier l'empreinte de la clé d'hôte (deux canaux)")
CODE('''ssh-keyscan -t ed25519 github.com | ssh-keygen -lf -
# 256 SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU github.com (ED25519)
curl -s https://api.github.com/meta | grep ssh-ed25519
# la même clé, obtenue par HTTPS (TLS)''', "Vérification croisée")

H2("Actions désactivé sur le miroir")
P("Le miroir contient aussi " + c("chocolatine.yml"), )
L("Un push fait avec une <b>deploy key</b> déclenche les workflows (contrairement à un push fait avec " + c("GITHUB_TOKEN") + ").",
  "Dans le miroir, " + c("cli") + " et " + c("gui") + " demanderaient un runner " + c("self-hosted") + " qui n'existe pas sur ton compte : ils resteraient en file d'attente.",
  "Le code y arrive <b>déjà validé</b>. Réglage : <i>Settings → Actions → General → Disable actions</i>, documenté dans le README (étape 5 de la mise en place).")
BOX("ex", "Le miroir reçoit un push en " + c("--force") + " : si quelqu'un y commite à la main, son commit est <b>écrasé</b> au prochain push de la source. "
          "Le miroir n'est qu'une copie ; la seule source de vérité est le dépôt Epitech.")
NEW()

# ================================================================ FICHE 6 : SÉCURITÉ
H1("6", "Sécurité : SHA, permissions, jeton, secrets")
DEFS(
    ["<b>Épingler (pin)</b>", "Fixer précisément la version d'une dépendance pour qu'elle ne change pas sans décision."],
    ["<b>Tag annoté / léger</b>", "Un tag léger pointe directement vers un commit. Un tag annoté est un objet à part : " + c("git ls-remote") + " affiche aussi une ligne " + c("^{}") + " = le commit."],
    [c("GITHUB_TOKEN"), "Jeton créé automatiquement pour chaque job, pour parler à l'API GitHub au nom du workflow."],
    [c("persist-credentials"), "Option de " + c("actions/checkout") + " : laisser (true, défaut) ou non le jeton sur le disque après le clonage."],
    ["<b>Supply chain</b>", "Attaque par la chaîne d'approvisionnement : on compromet une dépendance (ici, une action) pour atteindre ses utilisateurs."],
    ["<b>Défense en profondeur</b>", "Plusieurs protections indépendantes, pour qu'une faille n'ouvre pas tout."],
)

H2("1. Les actions épinglées par SHA de commit")
CODE('''# Avant
uses: actions/checkout@v7
uses: yesolutions/mirror-action@master
# Après
uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
uses: actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 # v6.1.0
uses: yesolutions/mirror-action@1708f16cdb28634fd3ba10c5c79abc91f5578a14 # v0.7.0''')
TBL([
    ["Référence", "Exemple", "Peut changer sans toi ?"],
    ["Branche", c("@master"), "<b>Oui</b>, à chaque commit du mainteneur."],
    ["Tag", c("@v7"), "<b>Oui</b> : un tag peut être supprimé et recréé ailleurs ; " + c("v7") + " est même fait pour bouger."],
    ["SHA", c("@3d3c42e..."), "<b>Non</b> : c'est l'empreinte du contenu. Autre contenu = autre SHA."],
], [30, 40, 104])
BOX("ex", "<b>Mars 2025, " + c("tj-actions/changed-files") + "</b> (CVE-2025-30066) : l'attaquant a <b>déplacé les tags existants</b> vers un commit malveillant qui "
          "affichait les secrets des workflows dans les logs. Des milliers de dépôts touchés ; ceux qui avaient épinglé un SHA n'ont rien subi.")
CODE('''# v7.0.1 -> 3d3c42e5...
git ls-remote --tags https://github.com/actions/checkout
# v0.7.0 -> 1708f16c...
git ls-remote --tags https://github.com/yesolutions/mirror-action
# Pour un tag annoté : prendre la ligne refs/tags/vX^{} (le commit), pas refs/tags/vX''', "Trouver les SHA")
L("Le commentaire " + c("# v7.0.1") + " est pour l'humain ; Dependabot sait le mettre à jour en même temps que le SHA.",
  "Passer de " + c("@master") + " à " + c("v0.7.0") + " pour mirror-action ne change rien : " + c("git diff --stat v0.7.0 master") + " ne montre qu'un fichier de config du mainteneur.",
  "<b>Coût assumé</b> : plus de mise à jour automatique. On ne fait entrer du code tiers qu'après l'avoir regardé.")

H2("2. permissions: contents: read")
L("Chaque job reçoit un " + c("GITHUB_TOKEN") + ", parfois en écriture selon les réglages du dépôt ou de l'organisation.",
  "Nos jobs ne font que <b>lire</b> le code. Le miroir n'utilise pas ce jeton : il pousse en SSH.",
  "Écrit dans le fichier, le comportement ne dépend plus d'un réglage invisible de l'organisation Epitech.",
  c("permissions: {}") + " (aucun droit) : impossible, " + c("checkout") + " doit pouvoir lire un dépôt <b>privé</b>.")

H2("3. persist-credentials: false")
P("Par défaut, " + c("actions/checkout") + " garde le jeton sur le disque après le clonage, pour que les steps suivants puissent faire " + c("git push") + ". "
  "Mais <b>n'importe quel step suivant</b> peut alors le lire, y compris une action tierce. Aucun de nos steps n'en a besoin : on le retire.")
BOX("info", "Précision vérifiée pour ces fiches : depuis checkout v6, le jeton n'est plus écrit dans " + c(".git/config") + " mais dans un fichier séparé sous "
            + c("$RUNNER_TEMP") + ". Il reste <b>sur le disque</b> jusqu'à la fin du job : l'argument tient toujours. Preuve dans ton log : la dernière ligne du checkout est "
            + c("Removing auth") + ".", "À retenir (correction)")
BOX("tip", "Défense en profondeur : même lu par une action malveillante, le jeton ne permettrait que la lecture (point 2). Mais sur un dépôt privé, lire = voler le code. On ferme les deux portes.")

H2("4. Les secrets et « aucune valeur sensible dans le dépôt »")
TBL([
    ["Valeur", "Sensible ?", "Où elle est"],
    ["Clé SSH <b>privée</b>", "<b>Oui</b>", "Uniquement dans le secret " + c("GIT_SSH_PRIVATE_KEY") + " du dépôt Epitech."],
    ["Clé SSH publique (deploy key)", "Non", "Dans les réglages du miroir."],
    ["Clé d'hôte de github.com", "Non (publique)", "En clair dans le workflow, avec son empreinte en commentaire."],
    ["URL du miroir, nom du dépôt source", "Non (ne donnent aucun accès)", c("env.MIRROR_URL") + " et le " + c("if:") + "."],
], [52, 40, 82])
L("Les anciens secrets inutiles ont été supprimés : " + c("GIT_SSH_KNOWN_HOSTS") + " (devenu inutile), et les secrets de " + c("chocolatine-source") + " (archive).",
  "Vérifié avant le rendu : aucun fichier sensible suivi par git (" + c("git ls-files") + ").")
BOX("warn", "Ne jamais coller une clé privée dans un chat, un fichier ou un commit. Si une clé privée a été commitée une fois, la supprimer dans un nouveau commit ne suffit pas : "
            "elle reste dans l'historique. Il faut <b>révoquer</b> la clé et en générer une nouvelle.")
NEW()

# ================================================================ FICHE 7 : ROBUSTESSE
H1("7", "Robustesse, reproductibilité, lisibilité")
DEFS(
    [c("timeout-minutes"), "Durée maximale d'un job ; au-delà, GitHub l'annule. Défaut : 360 minutes (6 h)."],
    [c("concurrency"), "Regroupe les runs : un seul run en cours par groupe, les autres attendent (ou annulent le précédent)."],
    [c("cancel-in-progress"), "Si vrai, un nouveau run du groupe <b>annule</b> celui en cours au lieu d'attendre."],
    ["<b>Alias de version</b>", "Nom qui pointe vers une version changeante (" + c("ubuntu-latest") + ", " + c("node:latest") + ")."],
    [c("--force") + " (push)", "Écrase la branche distante, même si elle contient des commits absents en local."],
)

H2("timeout-minutes : 10 / 10 / 5")
L("Un test qui boucle, un " + c("npm ci") + " bloqué sur le réseau, un " + c("ssh") + " qui attend : sans limite, le job tourne jusqu'à 6 heures.",
  "Durées normales : moins d'une minute. 10 minutes laissent une marge d'environ ×10 sans faux échec un jour de lenteur.",
  "Sur un compte perso : 2 000 minutes/mois en privé (sujet p.1). Sur les runners <b>partagés</b> d'Epitech : un job bloqué <b>prive les autres étudiants</b> d'un runner.",
  "Le délai ne compte pas le temps passé en file d'attente.")

H2("concurrency : un run à la fois, et jamais d'annulation sur main")
CODE('''concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: ${{ github.ref != 'refs/heads/main' }}''')
TBL([
    ["Où", "Comportement", "Pourquoi"],
    ["Branche de travail", "Le nouveau run <b>annule</b> l'ancien.", "Seul le résultat du dernier commit t'intéresse : minutes économisées."],
    [c("main"), "Le nouveau run <b>attend</b> la fin de l'ancien.", "L'ancien est peut-être en train de pousser le miroir."],
], [36, 58, 80])
BOX("ex", "Sans " + c("concurrency") + ", deux pushes rapprochés A puis B sur main : les deux runs tournent en parallèle ; B finit d'abord et pousse B ; "
          "A finit ensuite et pousse A <b>en --force</b>. Le miroir <b>recule</b> à un code plus ancien que la source. Avec la file d'attente, l'ordre est garanti.")

H2("Reproductibilité : même commit, même résultat")
TBL([
    ["Élément", "Épinglé par", "Ce qui arriverait sinon"],
    ["L'OS et clang", c("container: ubuntu:24.04"), "Une nouvelle version de clang ajoute des warnings, " + c("-Werror") + " les rend bloquants : rouge sans que ton code ait changé."],
    ["Node", c("container: node:24"), "Changement de version majeure non décidé."],
    ["Dépendances npm", c("npm ci") + " + " + c("package-lock.json"), "Versions différentes d'un run à l'autre."],
    ["Les actions", "SHA de commit", "Code tiers modifié sans que tu le saches (fiche 6)."],
], [32, 50, 92])
BOX("warn", "Ta machine WSL a clang 21, la CI clang 18. Si un résultat diffère entre ton poste et la CI, c'est la première piste. "
            "Pour reproduire exactement : " + c('docker run --rm -it -v "$PWD/infinite_calc/cli:/cli" -w /cli ubuntu:24.04 bash') + ".")
BOX("info", "Exception assumée : " + c("npm audit") + " n'est <b>pas</b> reproductible (la base de failles évolue). C'est voulu, et il faut savoir le dire.")

H2("Lisibilité du workflow")
L("Indentation homogène à 2 espaces : convention de la doc GitHub, et c'est ce que produit Prettier (" + c("formatOnSave") + " dans VS Code).",
  "Commentaires sur le <b>pourquoi</b>, jamais sur le quoi (" + c("# lance make") + " serait du bruit).",
  "Noms de steps « Action (commande) » : dans l'onglet Actions, on voit tout de suite quelle commande a échoué.",
  "Configuration (" + c("MIRROR_URL") + ") en haut, séparée de la logique (les jobs).")

GARDER_ENSEMBLE(80)
H2("Ce qu'on a choisi de NE PAS faire")
P("Le sujet : « beyond deciding what to do, <b>and what not to do</b> ».")
TBL([
    ["Idée", "Décision", "Raison"],
    ["Ancres YAML (" + c("&cond") + " / " + c("*cond") + ")", "Non", "Les conditions diffèrent entre cli et gui ; chaque step reste lisible seul. Clarté avant concision."],
    ["Cache apt", "Non", c("/var/cache/apt") + " appartient à root : contorsions de permissions pour quelques secondes."],
    ["Auditer les dépendances de dev", "Non", "Faille Windows-only, non livrée : CI rouge sans raison."],
    [c("paths-ignore") + " pour la doc", "Non", "Le miroir doit aussi recevoir les changements de documentation."],
    ["Retirer " + c("workflow_dispatch"), "Non", "Utile pour resynchroniser le miroir sans commit vide (ex. après une rotation de clé)."],
    ["Seuil de couverture", "Non", "Information utile, sans pousser à écrire des tests « pour le chiffre »."],
    ["Protection de " + c("main"), "Étape suivante", "Réglage GitHub, pas du code. Aujourd'hui, " + c("needs") + " protège le <b>miroir</b>, mais rien n'empêche un push rouge sur " + c("main") + " de la source."],
], [46, 26, 102])
NEW()

# ================================================================ FICHE 8 : SELF-HOSTED
H1("8", "Les runners self-hosted d'Epitech")
DEFS(
    ["<b>Runner hébergé par GitHub</b>", "Machine virtuelle fournie et facturée par GitHub (" + c("ubuntu-24.04") + ", " + c("ubuntu-latest") + "…), avec beaucoup d'outils préinstallés."],
    ["<b>Runner self-hosted</b>", "Machine fournie par le propriétaire du dépôt ou de l'organisation, qui exécute les jobs " + c("runs-on: self-hosted") + "."],
    ["<b>Runner éphémère</b>", "Runner créé pour <b>un seul</b> job, puis détruit. Rien ne reste d'un job à l'autre."],
    ["<b>Pod Kubernetes</b>", "Unité d'exécution d'un cluster Kubernetes ; ici, probablement un pod par job."],
    ["<b>Job de diagnostic</b>", "Job temporaire qui ne fait qu'afficher l'environnement, pour décider sur des faits."],
)

H2("Le problème")
CODE('''The job was not started because recent account payments have failed
or your spending limit needs to be increased.''', "Annotation sur le premier push vers le dépôt Epitech")
L("C'est la <b>facturation Actions de l'organisation Epitech</b>, sur laquelle tu n'as aucune prise. Rien à voir avec ton code.",
  "Un ami avait pourtant une CI qui tournait : la différence venait du runner utilisé, pas du workflow.",
  "Consigne de l'équipe pédagogique : utiliser " + c("runs-on: self-hosted") + ".")

H2("La méthode : diagnostiquer avant de concevoir")
P("Un job " + c("diag") + " temporaire, poussé sur une branche (pour que " + c("mirror") + " reste ⊘), a mesuré l'environnement :")
TBL([
    ["Mesure", "Résultat", "Conséquence"],
    ["OS", "Ubuntu 24.04.5, x86_64", "Mais rien ne garantit qu'il ne changera pas."],
    ["Utilisateur", c("runner") + ", " + c("sudo") + " sans mot de passe", "On pourrait installer sur l'hôte…"],
    ["Docker", "29.10.1", "…mais les conteneurs sont possibles."],
    ["Outils", "<b>Aucun</b> : ni clang, ni make, ni node", "Tout doit être installé ou fourni par une image."],
    ["Nom du runner", "Différent à chaque job (" + c("gzbb9") + ", " + c("mq5qm") + ", " + c("d6mdt") + ")", "Runners <b>éphémères</b> (pods Kubernetes)."],
    ["Cache", "Serveur interne (" + c(".svc.cluster.local") + ")", c("actions/cache") + " fonctionne."],
], [28, 66, 80])

H2("La décision : cli dans un conteneur (option B)")
TBL([
    ["Option", "Pour", "Contre"],
    ["A. " + c("sudo apt-get") + " sur l'hôte", "Plus rapide (13 s d'installation)", "L'OS est celui d'Epitech, qui peut changer : la version de clang n'est plus fixée par le workflow."],
    ["<b>B. " + c("container: ubuntu:24.04") + "</b>", "Reproductible, pas de sudo, machine partagée intacte, cohérent avec gui", "Installation plus longue (26 s), git à installer."],
], [52, 58, 64])
BOX("info", "La phrase à dire : « " + c("runs-on: self-hosted") + " ne dit rien de l'OS. Le conteneur rétablit ce que donnait " + c("ubuntu-24.04") + " : c'est mon workflow qui "
            "fixe la version de clang, pas la machine d'Epitech. »")

H2("Ce qui a changé dans le dépôt pour la bascule")
CODE('''4d7e18e CI (temporaire) : runners self-hosted Epitech et job de diagnostic
d2d8589 CI : job cli dans un conteneur ubuntu:24.04, suppression du job de diagnostic
865019a CI : le dépôt Epitech devient la source du miroir
2451b2e Documentation : runners self-hosted Epitech et job cli en conteneur
b91ce9d Documentation : désactiver Actions sur le dépôt miroir (pas de runner self-hosted)''', "git log --oneline (bascule du 10/12)")
L("Le " + c("if:") + " du job mirror désigne " + c(EPITECH) + ".",
  "Nouvelle paire de clés dédiée, secret créé dans le dépôt Epitech, nouvelle deploy key " + c("epitech-chocolatine") + " sur le miroir, ancienne supprimée.",
  c("chocolatine-source") + " devient une archive (remote " + c("perso") + ") : Actions désactivé, secret supprimé. <b>Une seule source</b> pousse le miroir.",
  "Sur un compte personnel sans runner self-hosted : remplacer les trois " + c("runs-on: self-hosted") + " par " + c("ubuntu-24.04") + " ; grâce aux conteneurs, le résultat est le même (documenté dans le README).")
BOX("vu", "Le run réel a confirmé l'ordre des steps (installation, puis checkout) et que le checkout fait bien un <b>vrai</b> clone git dans le conteneur.")
NEW()

# ================================================================ FICHE 9 : CORRIGER L'APP
H1("9", "Corriger l'Infinite Calc : ce que la CI a révélé")
DEFS(
    ["<b>Associativité</b>", "Sens de regroupement d'opérateurs de même priorité. Gauche : " + c("1 - 2 - 3 = (1 - 2) - 3") + ". Droite : " + c("2 ^ 3 ^ 2 = 2 ^ (3 ^ 2)") + "."],
    ["<b>Descente récursive</b>", "Parseur écrit comme une fonction par niveau de priorité (" + c("expr → term → unary → power → primary") + ")."],
    ["<b>Nombre magique</b>", "Constante littérale sans nom (" + c("84") + ", " + c("48") + ") : règle " + c("readability-magic-numbers") + "."],
    ["<b>AddressSanitizer</b>", "Option du compilateur (" + c("-fsanitize=address") + ") qui détecte à l'exécution les fuites et accès mémoire invalides."],
    ["<b>Stale closure</b>", "Fonction React qui utilise une ancienne valeur d'une variable parce qu'elle n'a pas été déclarée en dépendance."],
)

H2("Le point de départ (étape 1, tout à la main)")
TBL([
    ["Version", "Commande", "Code", "Cause"],
    ["CLI", c("make") + ", " + c("make tests_run") + ", " + c("make lint"), "2", c("No rule to make target 'src/bignom.c'") + " (faute de frappe dans le Makefile)"],
    ["Web", c("npm ci"), "0", "OK, mais npm signale 2 vulnérabilités (dev)."],
    ["Web", c("npm run build"), "1", "3 erreurs TypeScript dans " + c("App.tsx")],
    ["Web", c("npm test"), "1", "10 tests sur 41 échouent"],
    ["Web", c("npm run lint"), "1", "9 erreurs + 1 warning ESLint"],
], [18, 62, 14, 80])
BOX("info", "Une erreur en <b>cache</b> d'autres : le Makefile cassé empêchait de voir le " + c(";") + " manquant, qui cachait " + c("bignum_eval") + ", qui cachait les tests, qui cachaient le lint. "
            "On corrige <b>une erreur à la fois</b> et on regarde la CI à chaque push.")

H2("Les corrections de la CLI (branche fix/cli)")
TBL([
    ["Vérif.", "Problème", "Correction"],
    ["build", "Makefile : " + c("src/bignom.c"), "Nom du fichier"],
    ["build", c(";") + " manquant, variable " + c("count") + " inutilisée", c(";") + " + suppression"],
    ["build", "Appel à " + c("bignum_eval") + " (n'existe pas)", c("bignum_evaluate") + " (le nom du header)"],
    ["build + lint", c("int len = strlen(...)"), c("size_t len") + " : une cause, deux alertes"],
    ["lint", "Nombres magiques " + c("84") + " et " + c("48"), c("#define EXIT_ERROR 84") + " et " + c("'0'")],
    ["tests", c("mag_add") + " perd la dernière retenue (999 + 1 = 0)", "Allouer " + c("len + 1") + " chiffres"],
    ["tests", "<b>4 tests faux</b> (10-3=6, 12*12=124, 100/7=15, 2^10=2048)", "Attendus corrigés : 7, 144, 14, 1024"],
    ["tests", c("parse") + " garde les zéros de tête", "Corrigé dans " + c("parse") + " (à la source), pas dans " + c("normalize")],
    ["tests", c("op_div") + " oublie le signe (-7 / 2 = 3)", c("with_sign(lhs.neg != rhs.neg, ...)")],
    ["tests", c("-") + " associatif à droite (1 - 2 - 3 = 2)", "Boucle au lieu de récursion"],
    ["tests", c("^") + " associatif à gauche (2 ^ 3 ^ 2 = 64)", "Récursion au lieu de boucle (= la grammaire)"],
    ["lint", c("if") + " sans accolades, paramètres " + c("a") + ", " + c("b"), "Accolades, " + c("lhs") + " / " + c("rhs")],
], [22, 80, 72])

H2("Les corrections du web (branche fix/gui)")
TBL([
    ["Vérif.", "Problème", "Correction"],
    ["build", "Import de " + c("evalute"), c("evaluate")],
    ["build", c("useState<string>(0)"), c("''") + " et pas " + c("'0'") + " (compile, mais affiche « 0 » au démarrage) : <b>compile ≠ correct</b>"],
    ["build", c("add(result || '0', 1)"), c("'1'") + " : les nombres sont des chaînes"],
    ["tests", "<b>4 tests faux</b> (-2+5=-3, -4*-5=-20, 9/3=3.0, -2^2=4)", "3, 20, 3, -4 (README : « -2 ^ 2 is -4 »)"],
    ["tests", c("/") + " avec la priorité de " + c("+"), c("/") + " dans " + c("term") + " (2 + 6 / 2 = 5)"],
    ["tests", "Regex de " + c("isValid") + " non ancrée ('12a' accepté)", c("/^-?[0-9]+$/")],
    ["tests", c("mulMag") + " : 0 * 123 = 000", c("stripZeros")],
    ["tests", "Raccourci de " + c("sub") + " sans signe (3 - 5 = 2)", "Raccourci supprimé : <b>un bug, deux tests</b>"],
    ["tests", c("mod") + " du signe du diviseur", "Signe du <b>dividende</b> (-7 % 2 = -1)"],
    ["lint", c("==") + ", " + c("var") + ", " + c("any") + ", " + c("tmp") + " inutilisée", c("===") + ", " + c("const") + ", " + c("unknown") + ", suppression"],
], [22, 80, 72])

H2("Les leçons à ressortir au jury")
L("On ne modifie un test <b>que</b> si son attendu est <b>prouvé</b> faux (calcul à la main, Python, README) — jamais pour faire passer la CI.",
  "Corriger la <b>cause</b>, pas le symptôme (" + c("size_t") + ", " + c("parse") + ", " + c("useEffect") + ").",
  "<b>Ça compile ≠ c'est correct</b> (" + c("'0'") + " compile mais affiche un 0).",
  "<b>CI verte ≠ code sans bug</b> : la fuite de " + c("result") + " dans " + c("main.c") + " n'était vue ni par le compilateur, ni par le linter, ni par les tests.")
CODE('''cd infinite_calc/cli
clang -Iinclude -fsanitize=address -g src/*.c -o calc_asan
./calc_asan "1 + 2"
# ERROR: LeakSanitizer: detected memory leaks   (avant le free(result))''', "Exemple : détecter une fuite avec AddressSanitizer")
BOX("vu", "La fuite a été trouvée avec AddressSanitizer et corrigée par " + c("free(result);") + " (commit " + c("ea802ee") + "). "
          "Codes de retour vérifiés ensuite : 0 en cas de succès, 84 en cas d'erreur.")
NEW()

# ================================================================ FICHE 10 : GIT
H1("10", "Travailler avec git : branches, revert, remotes")
DEFS(
    ["<b>Fast-forward</b>", "Fusion où " + c("main") + " avance simplement jusqu'au dernier commit de la branche, sans commit de fusion."],
    [c("git ls-remote"), "Lit les références (branches, tags) d'un dépôt <b>distant</b> sans le cloner."],
    [c("git revert"), "Crée un commit qui fait l'inverse d'un commit donné. L'historique est conservé."],
    [c("git reset"), "Déplace la branche vers un autre commit : <b>réécrit</b> l'historique. Interdit sur une branche partagée."],
    ["<b>Upstream</b>", "La branche distante suivie par une branche locale (" + c("git push -u") + " la définit)."],
    [c("git mv"), "Déplace un fichier en gardant son historique (git détecte le renommage)."],
)

H2("Le cycle de travail utilisé tout le projet")
CODE('''git switch -c ci/bonnes-pratiques          # 1. une branche par sujet
# ... modifications, puis vérification EN LOCAL (make / npm) avant de pousser
git add -p                                 # 2. une idée = un commit
git commit -m "CI : ..."
git push -u origin ci/bonnes-pratiques     # 3. cli + gui tournent, mirror est ⊘
git switch main
git merge ci/bonnes-pratiques              # 4. fast-forward
git push                                   # 5. mirror ✔ seulement maintenant
git branch -d ci/bonnes-pratiques          # 6. ménage local...
git push origin --delete ci/bonnes-pratiques   # ...et distant''', "Branche → vérifier → fusionner → ménage")
TBL([
    ["Règle", "Pourquoi"],
    ["Une idée = un commit", "On peut relire, annuler ou comprendre chaque changement séparément."],
    ["Chaque commit laisse la CI verte", "Sinon " + c("git bisect") + " et les reverts deviennent impossibles. Ex. : déplacement de l'app <b>et</b> chemins CI dans <b>un seul</b> commit."],
    ["L'ordre des commits compte", c("--max-warnings 0") + " après la correction du warning " + c("useEffect") + ", sinon le commit du lint strict serait rouge à lui seul."],
    ["Message qui dit <b>quoi et pourquoi</b>", "« refacto et correction path » ne dit rien. Mieux : « Déplacement de l'app dans infinite_calc/ et chemins de la CI »."],
], [56, 118])

H2("Revenir en arrière proprement : revert, pas reset")
CODE('''git revert HEAD        # ouvre l'éditeur avec « Revert "..." », on enregistre
git push               # le miroir reçoit la casse ET l'annulation''')
BOX("vu", "Démo S2 du 09/12 : casse " + c("17c2f15") + " poussée sur main, miroir resté à " + c("3dcd022") + ", puis " + c("git revert HEAD") + " → " + c("c526d67") + ". "
          "Après le push, " + c("git ls-remote") + " du miroir donnait " + c("c526d67") + ".")
BOX("vu", "Un commit a été fait sur " + c("main") + " au lieu d'une branche (non poussé). Réparé sans rien perdre : " + c("git switch -c ci/bonnes-pratiques") + " "
          "(la branche garde le commit), puis " + c("git branch -f main c526d67") + " (main revient où il était).")

H2("Les remotes : source Epitech et archive")
CODE('''git remote rename origin perso       # l'ancien dépôt devient l'archive
git remote add origin git@github.com:EpitechMscProPromo2029/T-DOP-502-PAR-5-1-chocolatine-3.git
git push -u origin main              # main suit désormais le dépôt Epitech
git remote -v                        # vérifier''', "Bascule vers le dépôt Epitech")
CODE('''git ls-remote git@github.com:Yohan-AVRONSART/chocolatine-mirror.git main
# b91ce9d...   refs/heads/main      <- doit être égal à : git rev-parse main''', "Vérifier le miroir sans le cloner")
BOX("tip", c("git mv gui infinite_calc/gui") + " plutôt que supprimer et recréer : git voit un renommage, et " + c("git log --follow") + " retrouve l'historique du fichier.")
NEW()

# ================================================================ FICHE 11 : SCÉNARIOS
H1("11", "Les scénarios de démonstration (à avoir ouverte en soutenance)")
DEFS(
    ["<b>Scénario</b>", "Une modification volontaire, poussée en direct, dont tu <b>prédis</b> le résultat avant de pousser."],
    ["<b>Prédiction</b>", "Dire à voix haute quels steps seront ✔, ✘ ou ⊘, et pourquoi."],
    ["<b>Référence du miroir</b>", "Le SHA de " + c("main") + " du miroir avant la démo, relevé avec " + c("git ls-remote") + "."],
)

H2("La procédure, la même pour chaque casse")
CODE('''# 0. Référence du miroir
git ls-remote git@github.com:Yohan-AVRONSART/chocolatine-mirror.git main
# 1. Casser (tableaux ci-dessous), vérifier en local
# 2. Pousser sur main
git commit -am "Démo soutenance : <ce qui est cassé>, sera revert"
git push
# 3. Montrer : graphe des jobs, step rouge, mirror ⊘, miroir INCHANGÉ (même ls-remote)
# 4. Revenir au vert sans réécrire l'historique
git revert HEAD
git push
# 5. Montrer : tout ✔, mirror ✔, ls-remote du miroir = ton nouveau main''', "Démo sur main")
BOX("warn", "La preuve de protection du miroir se fait <b>sur main</b> : sur une autre branche, mirror est ⊘ de toute façon. "
            "Et <b>avant la deadline, main ne doit jamais rester sur une démo cassée</b> : toujours " + c("git revert") + ".")

H2("Scénarios CLI (tous rejoués le 10/12)")
TBL([
    ["#", "Casse", "Build", "Tests", "Couv.", "Lint"],
    ["C1", c("src/eval.c") + " l.52 : retirer le " + c(";") + " de " + c("return res;") + " (exemple du sujet)", "✘", "✘", "⊘", "✘"],
    ["C2", c("main.c") + ", dans " + c("main") + " : ajouter " + c("int unused = 0;"), "✘", "✔", "✔", "✔"],
    ["C2b", c("bignum.c") + " l.129 : ajouter " + c("int unused = 0;"), "✘", "✘", "⊘", "✔"],
    ["C3", "Test " + c("add::mixed_signs") + " : " + c('"3"') + " → " + c('"6"'), "✔", "✘", "⊘", "✔"],
    ["C4", c("bignum.c") + " l.129 : " + c("sum % BASE") + " → " + c("sum % BASE + 1"), "✔", "✘", "⊘", "✔"],
    ["C5", c("bignum.c") + " l.41 : " + c("'0' + digit") + " → " + c("48 + digit"), "✔", "✔", "✔", "✘"],
], [12, 102, 15, 15, 15, 15])
P("Dans tous les cas : " + c("cli") + " ✘, " + c("gui") + " ✔, " + c("mirror") + " ⊘.")
L("<b>C2, la surprise</b> : " + c("tests_run") + " ne compile pas " + c("main.c") + ". Sans " + c("-Werror") + ", C2 passerait <b>au vert</b>.",
  "<b>C5</b> : un seul step rouge, le dernier. Preuve que les steps sont indépendants.",
  "<b>C3 / C4</b> : la CI ne sait pas si c'est le test ou le code qui a tort ; c'est au développeur de trancher.")

H2("Scénarios web (tous rejoués le 10/12)")
TBL([
    ["#", "Casse", "Build", "Tests", "Couv.", "Lint"],
    ["G1", c("bignum.ts") + " l.4 : " + c("const BASE: string = 10;"), "✘", "✔", "✔", "✔"],
    ["G2", c("bignum.test.ts") + " l.25 : " + c("toBe('3')") + " → " + c("toBe('6')") + " (exemple du sujet)", "✔", "✘", "⊘", "✔"],
    ["G3", c("bignum.ts") + " l.125 : " + c("===") + " → " + c("==") + " (" + c("eqeqeq") + ")", "✔", "✔", "✔", "✘"],
    ["G4", c("App.tsx") + " : " + c("[result, resultExpression]") + " → " + c("[result]") + " (warning)", "✔", "✔", "✔", "✘"],
    ["G5", c("bignum.ts") + " l.54 : " + c("stripZeros(res)") + " → " + c('stripZeros(res) + "0"'), "✔", "✘", "⊘", "✔"],
], [12, 102, 15, 15, 15, 15])
P("Dans tous les cas : " + c("gui") + " ✘, " + c("cli") + " ✔, " + c("mirror") + " ⊘ ; l'audit reste ✔.")
L("<b>G1, la surprise</b> : seul " + c("tsc") + " vérifie les types ; Vitest exécute sans vérifier.",
  "<b>G4</b> : sans " + c("--max-warnings 0") + ", ESLint renverrait 0 et le step serait vert avec un warning ignoré.")
BOX("tip", "Les numéros de ligne sont valables pour " + c("2451b2e") + " (le code n'a pas changé depuis). S'ils ont bougé, cherche le texte.")

GARDER_ENSEMBLE(80)
H2("Scénarios sans casse de code")
TBL([
    ["#", "Action", "Résultat", "Ce que ça montre"],
    ["S0", "Push valide sur main (exemple du sujet)", "✔ ✔ ✔, ls-remote = ton SHA", "Le chemin nominal."],
    ["S1", "Push valide sur une autre branche", "✔ ✔ ⊘", "Seul main part en production."],
    ["S2", "Actions → Run workflow → main", "✔ ✔ ✔ (déduit)", c("workflow_dispatch") + " : resynchroniser sans commit."],
    ["S3", "Deux pushes rapprochés sur main", "Le 2ᵉ attend (déduit)", c("concurrency") + " : ordre garanti."],
    ["S3b", "Deux pushes rapprochés sur une branche", "Le 1ᵉʳ est annulé (déduit)", c("cancel-in-progress") + "."],
    ["S4", c("MIRROR_URL") + " vers un dépôt inexistant", "✔ ✔ ✘ (déduit)", "✘ = push raté ≠ ⊘ = code pas prêt."],
    ["S5", c("clang-tidyy") + " dans l'install", "Install ✘, tout le reste du job ⊘ (déduit)", "Sans outils, rien ne tourne."],
    ["S6", "Commit direct sur le miroir", "Écrasé au prochain push (déduit)", "Le miroir n'est qu'une copie."],
], [12, 56, 52, 54])

H2("Prédire n'importe quelle casse en 4 questions")
TBL([
    ["Question", "Réponse"],
    ["1. Quel fichier ?", c("main.c") + " : build + lint. " + c("bignum.c") + "/" + c("eval.c") + " : build + tests + lint. " + c("tests/") + " : tests. " + c("gui/src") + " : tsc, ESLint, Vitest."],
    ["2. Quel type d'erreur ?", "Syntaxe : tout ce qui lit le fichier. Warning C : ce qui compile le fichier (" + c("-Werror") + "). Type TS : build seul. Logique : tests seuls. Style : lint seul."],
    ["3. La couverture ?", "⊘ dès que les tests sont ✘, sinon ✔."],
    ["4. Le miroir ?", "Un job ✘ → mirror ⊘. Hors de main → mirror ⊘ toujours."],
], [40, 134])
NEW()

# ================================================================ FICHE 12 : DÉFENDRE SES CHOIX
H1("12", "Défendre ses choix : une phrase par choix, questions du jury")
DEFS(
    ["<b>Bonne pratique</b>", "Choix qui ne change pas le « ça marche », mais rend le pipeline plus sûr, plus fiable ou plus facile à maintenir."],
    ["<b>Alternative écartée</b>", "L'option qu'on aurait pu prendre : la citer montre que le choix est conscient."],
)

H2("Une phrase par choix")
TBL([
    ["Choix", "En une phrase"],
    ["SHA épinglés", "Un tag peut être déplacé (tj-actions, 2025), un SHA non : le code qui touche ma clé est celui que j'ai vérifié."],
    [c("known_hosts"), "Je vérifie l'identité de github.com au lieu de faire confiance à n'importe quel serveur ; bug de l'action contourné par " + c("GIT_SSH_COMMAND") + " et testé (dont une fausse clé)."],
    [c("permissions"), "Moindre privilège : le jeton ne fait que lire, le miroir passe par SSH."],
    [c("persist-credentials"), "Le jeton ne reste pas sur le disque, où une action tierce pourrait le lire."],
    ["Deploy key", "Elle n'ouvre que le miroir : une fuite n'expose ni mon compte ni mes autres dépôts."],
    [c("timeout-minutes"), "Un job bloqué libère son runner en 10 minutes au lieu de 6 heures ; sur des runners partagés, il en prive les autres."],
    [c("concurrency"), "Pas de runs inutiles sur les branches ; sur main, les pushes vers le miroir restent dans l'ordre."],
    ["Self-hosted + conteneurs", "Imposé par Epitech ; le conteneur fixe l'OS et clang, donc même commit = même résultat."],
    [c("node:24"), "Version exigée par le README ; " + c("setup-node") + " est interdit ; alpine et slim n'ont pas git."],
    ["Cache npm", "Clé = empreinte du lock ; on cache les téléchargements, pas " + c("node_modules") + " que " + c("npm ci") + " recrée. Gain mesuré : ~5 s."],
    [c("-Werror") + " / " + c("--max-warnings 0"), "Le sujet dit « no linting problems » ; dans le Makefile et " + c("package.json") + " pour que local = CI."],
    [c("useEffect"), "Corrigé à la cause (expression mémorisée), pas masqué par un " + c("eslint-disable") + "."],
    [c("npm audit"), "Production seulement, high et critical seulement ; pas reproductible, et c'est voulu."],
    ["Steps indépendants", "Un seul run montre tous les problèmes ; seul un échec d'installation arrête le job."],
    ["Couverture sans seuil", "Information, pas objectif : pas de tests écrits « pour le chiffre »."],
    ["Pas d'ancres YAML", "Chaque step reste lisible seul : la clarté avant la concision."],
], [40, 134])

H2("Questions probables et réponses courtes")
TBL([
    ["Question", "Réponse"],
    ["Différence entre ⊘ et ✘ ?", "✘ : le job a tourné et une commande a renvoyé ≠ 0. ⊘ : il n'a pas démarré, sa condition n'était pas remplie. Pour mirror, ⊘ = protégé."],
    ["Comment la CI sait qu'un step a échoué ?", "Par le <b>code de retour</b> de la commande, pas par ce qu'elle affiche."],
    ["Pourquoi le lint tourne si les tests ont échoué ?", c("!cancelled() && install == success") + " : on veut tous les problèmes en un run."],
    ["Pourquoi " + c("revert") + " et pas " + c("reset") + " ?", "L'historique de main est partagé : on n'efface rien, on ajoute un commit qui annule."],
    ["Où est la clé privée ?", "Dans le secret " + c("GIT_SSH_PRIVATE_KEY") + " du dépôt Epitech, nulle part ailleurs. Les logs l'affichent " + c("***") + "."],
    ["La clé de github.com en clair, ce n'est pas une fuite ?", "Non : c'est la clé <b>publique</b> du serveur, publiée par GitHub ; je l'ai vérifiée par deux canaux."],
    ["Pourquoi Actions est désactivé sur le miroir ?", "Le push par deploy key y déclencherait le workflow, qui attendrait un runner self-hosted inexistant. Le code y arrive déjà validé."],
    ["Qu'est-ce qui empêche de pousser du code cassé sur main ?", "Dans la source, rien : la protection de branche serait l'étape suivante. Le <b>miroir</b>, lui, est protégé par " + c("needs") + "."],
    ["Pourquoi le dépôt Epitech est la source ?", "Consigne de l'équipe pédagogique, malgré la phrase de la page 2 du sujet ; mon dépôt perso est le miroir."],
    ["Pourquoi deux « Vitest Test Report » dans le résumé ?", "Cosmétique : la couverture relance les tests, et chaque exécution publie un rapport."],
    ["Pourquoi le miroir reçoit aussi le commit cassé ?", "Il copie l'historique de main : après le revert, il reçoit la casse <b>et</b> son annulation. Son état final est vert."],
], [62, 112])
NEW()

# ================================================================ FICHE 13 : VALIDATION + A-Z
H1("13", "Validation, pièges du projet, refaire de A à Z")
DEFS(
    ["<b>actionlint</b>", "Linter des workflows GitHub Actions (contextes, expressions, " + c("steps.<id>") + "), lancé ici dans Docker."],
    ["<b>Dégradation silencieuse</b>", "Un problème qui ne fait rien échouer : tout reste vert, mais quelque chose ne marche plus (clé de cache vide, " + c("vars") + " non défini…)."],
)

H2("Ce qui a été validé")
TBL([
    ["Vérification", "Outil", "Résultat"],
    ["Syntaxe et sémantique du workflow", "actionlint (Docker)", "0 erreur ; une copie volontairement cassée est bien détectée."],
    ["CLI avec -Werror (clang 21 et clang 18)", c("make") + ", " + c("tests_run") + ", " + c("lint"), "0 / 41 sur 41 / 0"],
    ["Web (Node 24)", c("build") + ", " + c("test") + ", " + c("lint"), "0 / 41 sur 41 / 0"],
    ["Correctif SSH", "Image mirror-action en Docker", "Tests A, B, C, D (fiche 5)"],
    ["11 scénarios de casse", "Rejoués en local (conteneur CI pour le CLI)", "Tous conformes aux prédictions (fiche 11)"],
    ["Démo S2 sur GitHub", "Run réel + " + c("ls-remote"), "Miroir inchangé pendant la casse, à jour après le revert."],
    ["État final", c("git ls-remote") + " des deux dépôts", "main = Epitech = miroir = " + c("b91ce9d")],
], [58, 52, 64])
BOX("warn", "<b>Non vérifié en réel</b> (déduit de la doc et du workflow) : S2 (Run workflow), S3/S3b (concurrency), S4 (mauvaise URL), S5 (install cassée), S6. "
            "Si on te demande de les jouer, <b>prédis</b> à voix haute et explique le raisonnement.", "Honnêteté")

H2("Les erreurs rencontrées pendant le projet")
TBL([
    ["Symptôme", "Cause", "Solution"],
    [c("Host key verification failed") + " (bootstrap)", "mirror-action : ssh cherche " + c("known_hosts") + " dans " + c("/root") + " au lieu de " + c("$HOME"), c("GIT_SSH_COMMAND") + " avec " + c('"$HOME/..."')],
    [c("No rule to make target 'src/bignom.c'"), "Faute de frappe dans le Makefile", "Corriger le nom (une erreur en cachait d'autres)"],
    ["Jobs jamais démarrés sur le dépôt Epitech", "Facturation Actions de l'organisation", c("runs-on: self-hosted") + " (consigne)"],
    ["Rien d'installé sur le runner", "Runners Epitech vierges et éphémères", "Conteneurs " + c("ubuntu:24.04") + " / " + c("node:24")],
    [c("Cache not found") + " sur main après fusion", "Caches rangés par branche", "Normal ; le run suivant restaure"],
    [c("mirror") + " ⊘ alors que tout est vert sur main", "Le " + c("if:") + " désignait encore l'ancien dépôt source", "Mettre à jour le nom exact dans le " + c("if:")],
    ["Commit fait sur main au lieu d'une branche", "Oubli du " + c("git switch -c"), c("git switch -c <branche>") + " puis " + c("git branch -f main <sha>")],
    ["CI sur le miroir bloquée en file d'attente", "Le push par deploy key déclenche le workflow ; aucun runner", "Désactiver Actions sur le miroir"],
    ["Chemin de " + c("hashFiles") + " obsolète après le déplacement", "Fichier absent → chaîne vide, sans erreur", "Corriger le 3ᵉ chemin dans le même commit"],
], [56, 60, 58])

H2("Refaire tout le projet (antisèche)")
CODE('''# --- 1. Clés et dépôts (une paire dédiée, jamais commitée)
ssh-keygen -t ed25519 -N "" -C "chocolatine-mirror" -f ~/.ssh/chocolatine_mirror
# Miroir  : Settings > Deploy keys > Add (clé .pub, Allow write access)
# Source  : Settings > Secrets and variables > Actions
#           secret GIT_SSH_PRIVATE_KEY = la clé privée complète
# Miroir  : Settings > Actions > General > Disable actions

# --- 2. Vérifier l'app en local AVANT d'écrire la CI (noter les codes de retour)
cd infinite_calc/cli && make; echo $?; make tests_run; echo $?; make lint; echo $?
cd ../gui && npm ci && npm run build; echo $?; npm test; echo $?; npm run lint; echo $?

# --- 3. Workflow .github/workflows/chocolatine.yml
#  en haut  : on [push, workflow_dispatch], permissions, concurrency, MIRROR_URL
#  cli      : self-hosted, container ubuntu:24.04, apt-get AVANT checkout,
#             puis make, tests_run, coverage, lint
#  gui      : self-hosted, container node:24, cache npm, npm ci,
#             puis build, test, coverage, lint, audit
#  mirror   : needs [cli, gui], if dépôt source && refs/heads/main,
#             checkout fetch-depth 0, mirror-action + GIT_SSH_COMMAND
#             + GIT_SSH_KNOWN_HOSTS + PUSH_ALL_REFS "false"
#  partout  : actions par SHA, persist-credentials: false, timeout-minutes

# --- 4. Pousser sur une branche, puis sur main, et vérifier le miroir
git push -u origin ma-branche          # cli + gui, mirror ⊘
git switch main && git merge ma-branche && git push
git ls-remote git@github.com:<compte>/<miroir>.git main   # = git rev-parse main''', "De zéro au pipeline complet")

GARDER_ENSEMBLE(100)
H2("Testez-vous")
TBL([
    ["Question", "Réponse"],
    ["Quelles sont les 3 seules actions externes autorisées ?", c("actions/checkout") + ", " + c("actions/cache") + ", " + c("yesolutions/mirror-action") + "."],
    ["Pourquoi " + c("if: ${{ !cancelled() }}") + " et pas " + c("if: !cancelled()") + " ?", c("!") + " en début de valeur est un tag YAML : erreur de syntaxe."],
    ["Pourquoi " + c("!cancelled()") + " plutôt que " + c("always()") + " ?", c("always()") + " tourne même après une annulation."],
    ["Quels contextes sont permis dans " + c("jobs.<id>.if") + " ?", c("github") + ", " + c("needs") + ", " + c("vars") + ", " + c("inputs") + " (pas " + c("env") + ")."],
    ["Pourquoi l'installation avant le checkout dans cli ?", c("ubuntu:24.04") + " n'a pas git : sans lui, checkout ne fait qu'une archive."],
    ["Pourquoi C2 (warning dans main.c) laisse les tests verts ?", c("tests_run") + " ne compile pas " + c("main.c") + "."],
    ["Pourquoi G1 (erreur de type) laisse les tests verts ?", "Vitest retire les types sans les vérifier ; seul " + c("tsc") + " les vérifie."],
    ["Que cache-t-on avec actions/cache, et pourquoi pas node_modules ?", "Le cache des téléchargements npm ; " + c("npm ci") + " supprime " + c("node_modules") + "."],
    ["Où ssh cherchait-il known_hosts, et pourquoi ?", "Dans " + c("/root/.ssh") + " : ssh développe ~ avec le dossier système de root, pas " + c("$HOME") + "."],
    ["Qu'a prouvé le test C (fausse clé d'hôte) ?", "Que la vérification est réellement active : un mauvais serveur est refusé."],
    ["Pourquoi pas " + c("cancel-in-progress") + " sur main ?", "On pourrait couper un push du miroir ; et le " + c("--force") + " ferait reculer le miroir si l'ordre n'est pas garanti."],
    ["Pourquoi un SHA et pas " + c("@v7") + " ?", "Un tag peut être déplacé (tj-actions, mars 2025) ; un SHA identifie le contenu."],
    ["Pourquoi le dépôt Epitech utilise des runners self-hosted ?", "Les runners GitHub n'y démarrent pas (facturation de l'organisation) ; consigne pédagogique."],
    ["Pourquoi désactiver Actions sur le miroir ?", "Le push par deploy key y lancerait la CI, bloquée faute de runner ; le code est déjà validé."],
    ["Que faire avant la deadline après une démo ?", c("git revert HEAD") + " + push : main ne doit jamais rester cassé."],
], [84, 90])

sources([
    "Sujet : chocolatine-project.pdf (Epitech, T-DOP-502, v5)",
    "GitHub Docs — Contexts reference (disponibilité des contextes par clé, dont jobs.<job_id>.if) — https://docs.github.com/en/actions/reference/workflows-and-actions/contexts",
    "GitHub Docs — Dependency caching reference (restrictions d'accès aux caches par branche) — https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching",
    "GitHub Docs — Control workflow concurrency — https://docs.github.com/en/enterprise-server@3.20/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency",
    "GitHub Docs — Actions limits (72 h par run, 24 h de file pour self-hosted) — https://docs.github.com/en/actions/reference/limits",
    "GitHub Docs — GitHub's SSH key fingerprints — https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints",
    "GitHub Changelog — GitHub's SSH host keys are now published in the API — https://github.blog/changelog/2022-01-18-githubs-ssh-host-keys-are-now-published-in-the-api/",
    "CISA — Supply Chain Compromise of Third-Party GitHub Action, CVE-2025-30066 — https://www.cisa.gov/news-events/alerts/2025/03/18/supply-chain-compromise-third-party-github-action-cve-2025-30066",
    "NVD — CVE-2025-30066 — https://nvd.nist.gov/vuln/detail/CVE-2025-30066",
    "actions/checkout — README (persist-credentials, stockage sous $RUNNER_TEMP depuis v6) — https://raw.githubusercontent.com/actions/checkout/HEAD/README.md",
    "Git — Documentation/config/ssh (core.sshCommand, remplacé par GIT_SSH_COMMAND) — https://code.googlesource.com/git/+/HEAD/Documentation/config/ssh.adoc",
    "Vitest — Testing Types (le typage n'est vérifié que dans le mode typecheck) — https://main.vitest.dev/guide/testing-types",
    "GitHub Community — timeout-minutes par défaut et runners self-hosted — https://github.com/orgs/community/discussions/25700",
    "Documents du projet : README.md, notes.md, explications_tache8.md, antiseche_scenarios.md",
])

build(OUT, pied="Projet Chocolatine · Soutenance · Fiches de révision",
      titre_pdf="Projet Chocolatine — Soutenance — Fiches de révision",
      sujet="CI GitHub Actions, mirroring SSH, bonnes pratiques, scénarios de démonstration")
