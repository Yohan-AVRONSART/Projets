# -*- coding: utf-8 -*-
"""Fiches de révision : bootstrap Docker Popeye (Epitech), 30/11/2026.

Usage : python build_fiches_bootstrap_docker.py ../fiches_revision_bootstrap_docker.pdf
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fiches_lib import *  # noqa: F401,F403

OUT = sys.argv[1]


def DEFS(*lignes):
    """Tableau « Définitions » en tête de fiche : les notions nouvelles de la fiche (3 à 8 termes)."""
    H2("Définitions")
    TBL([["Terme", "Définition"]] + [list(l) for l in lignes], [42, 132])


# ---------------------------------------------------------------- couverture + sommaire
page_titre(
    "POPEYE",
    "Bootstrap — Docker · Dockerfile · Docker Compose",
    intro="Tout ce qu'il faut pour comprendre et <b>refaire seul</b> le bootstrap Popeye : les notions "
          "(image, conteneur, VM, isolation), l'installation de Docker dans WSL, les 10 commandes de base "
          "avec Nginx, l'écriture d'un Dockerfile pour l'appli Node.js Jigglypuff, et un "
          + c("compose.yaml") + " qui lance deux services.<br/><br/>"
          "Chaque fiche contient les notions, les commandes et fichiers exacts, des exemples, "
          "et les erreurs réellement rencontrées pendant la séance.",
    techno="Docker 29.10.1 · Docker Compose v5.8.1 · WSL2 Ubuntu · debian:13-slim · Node.js · nginx",
)
sommaire(
    ("info", "Une <b>image</b> est un modèle figé (la classe), un <b>conteneur</b> est une instance qui tourne "
             "(l'objet). " + c("stop") + ", " + c("rm") + ", " + c("exec") + " et " + c("logs")
             + " visent un <b>conteneur</b> : son nom ou son ID, jamais le nom de l'image.",
     "Le réflexe n°1"),
    ("tip", "Dans " + c("docker run") + ", les options se mettent <b>avant</b> l'image, et les ports s'écrivent "
            + c("HÔTE:CONTENEUR") + ".", "Le réflexe n°2"),
)

# ================================================================ FICHE 0 : DÉFINITIONS
H1("0", "Définitions : les grandes notions du jour")
P("Les termes de cette page reviennent dans toutes les fiches. Chaque fiche commence ensuite par ses propres définitions.")
H2("Les concepts")
TBL([
    ["Terme", "Définition", "Dans ta journée"],
    ["<b>Conteneurisation</b>", "Faire tourner une appli avec tout ce dont elle a besoin (OS minimal, dépendances) "
     "dans un environnement isolé, identique sur toutes les machines.", "Ton appli Node tourne pareil chez toi et chez un autre."],
    ["<b>Docker</b>", "L'outil le plus répandu pour construire, partager et lancer des conteneurs (build, ship, run).",
     c("docker --version") + " → 29.10.1"],
    ["<b>Machine virtuelle (VM)</b>", "Une machine complète simulée par un hyperviseur, avec son propre OS et <b>son propre noyau</b>. Lourde, lente à démarrer.",
     "WSL2 est lui-même une petite VM Linux."],
    ["<b>Noyau (kernel)</b>", "Le cœur de l'OS, qui gère processus, mémoire, réseau. Les conteneurs <b>partagent</b> celui de l'hôte.",
     "Les logs nginx affichent " + c("6.18.33.2-microsoft-standard-WSL2") + "."],
    ["<b>Hôte (host)</b>", "La machine sur laquelle tourne Docker. Par opposition à l'intérieur du conteneur.",
     "Ton Ubuntu WSL."],
    ["<b>DevOps</b>", "Rapprocher le développement (Dev) et l'exploitation (Ops) : build, test, déploiement, supervision.",
     "Le schéma en ∞ de la couverture du sujet."],
], [36, 84, 54])
H2("Les objets Docker")
TBL([
    ["Terme", "Définition", "Dans ta journée"],
    ["<b>Image</b>", "Modèle <b>figé, en lecture seule</b> : un système de fichiers complet + des réglages (dossier de travail, commande de démarrage, ports).",
     c("nginx:1.28") + ", " + c("jigglypuff")],
    ["<b>Conteneur</b>", "Une <b>instance qui tourne</b> d'une image, avec une couche modifiable par-dessus. Une image → plusieurs conteneurs possibles.",
     c("loving_sammet") + ", " + c("nifty_name")],
    ["<b>Tag</b>", "L'étiquette de version d'une image, après les " + c(":") + ". Par défaut : " + c("latest") + ".",
     c("1.28") + ", " + c("1.31-alpine")],
    ["<b>Couche (layer)</b>", "Chaque instruction d'un Dockerfile produit une couche. Une image = un empilement de couches, réutilisées en cache.",
     c("[1/6]") + " … " + c("CACHED") + " au build."],
    ["<b>Dockerfile</b>", "La recette texte qui décrit comment construire une image.", c("bootstrap/Dockerfile")],
    ["<b>Docker Hub</b>", "Le registre public d'images utilisé par défaut par " + c("pull") + " et " + c("run") + ".",
     "hub.docker.com/_/nginx"],
    ["<b>Image officielle</b>", "Image maintenue par Docker ou l'éditeur, nommée sans préfixe " + c("utilisateur/") + ".",
     c("nginx") + ", " + c("debian") + ", " + c("hello-world")],
    ["<b>Démon (dockerd)</b>", "Le service en arrière-plan qui fait le vrai travail (images, conteneurs, réseau).",
     "Contacté via " + c("/var/run/docker.sock") + "."],
    ["<b>Client</b>", "La commande " + c("docker") + " que tu tapes : elle envoie des ordres au démon.", "Étapes 1 à 4 du message hello-world."],
], [36, 84, 54])
H2("Le réseau et l'isolation")
TBL([
    ["Terme", "Définition", "Dans ta journée"],
    ["<b>Port</b>", "Numéro qui identifie un service réseau sur une machine. Un port ne sert qu'à un seul programme à la fois.",
     "nginx écoute sur 80, ton appli sur 3000."],
    ["<b>Publier un port</b>", "Relier un port de l'hôte à un port du conteneur (" + c("-p HÔTE:CONTENEUR") + ").",
     c("-p 8080:80") + " → localhost:8080"],
    ["<b>localhost</b>", "« Ma propre machine » (adresse 127.0.0.1).", "http://localhost:8080 dans le navigateur."],
    ["<b>Namespaces</b>", "Mécanisme du noyau Linux qui donne à chaque conteneur sa propre vue des processus, du réseau, des fichiers, des utilisateurs.",
     "Le conteneur ne voit pas ton " + c("/home/yohan") + "."],
    ["<b>cgroups</b>", "Mécanisme du noyau qui limite les ressources (CPU, RAM) d'un groupe de processus.", "Pas utilisé directement aujourd'hui."],
    ["<b>Variable d'environnement</b>", "Une valeur nommée transmise à un programme au lancement, lue par lui pendant son exécution.",
     c("JIGGLYPUFF=shiny") + " → " + c("process.env.JIGGLYPUFF")],
], [36, 84, 54])
H2("Les outils")
TBL([
    ["Terme", "Définition", "Dans ta journée"],
    ["<b>Docker Compose</b>", "Outil qui décrit plusieurs conteneurs dans un seul fichier YAML et les gère ensemble.",
     c("docker compose up")],
    ["<b>Service (Compose)</b>", "Un conteneur décrit dans " + c("compose.yaml") + ". 1 service = 1 conteneur (par défaut).",
     c("jigglypuff-server") + ", " + c("nginx")],
    ["<b>YAML</b>", "Format de fichier texte fait de paires " + c("clé: valeur") + ", où l'indentation indique l'imbrication.",
     c("compose.yaml")],
    ["<b>Node.js / npm</b>", "Node exécute du JavaScript hors du navigateur. npm installe ses bibliothèques (dépendances).",
     c("node app.js") + ", " + c("npm ci")],
    ["<b>Express</b>", "Bibliothèque Node.js qui sert des pages web. Seule dépendance de l'appli.", c('"express": "^5.2.1"')],
    ["<b>Nginx</b>", "Serveur web très répandu, utilisé comme image d'exemple.", "Page « Welcome to nginx! »"],
    ["<b>WSL2</b>", "Le sous-système Linux de Windows : une vraie VM Linux légère.", "Ubuntu, où tu as installé Docker."],
    ["<b>apt / apt-get</b>", "Le gestionnaire de paquets de Debian et Ubuntu.", c("apt-get install -y nodejs npm")],
], [36, 84, 54])
NEW()

# ================================================================ FICHE 1 : NOTIONS
H1("1", "Docker : image, conteneur, VM et isolation (le quiz)")
DEFS(
    ["<b>Hyperviseur</b>", "Logiciel qui simule du matériel pour faire tourner des VM (Hyper-V, VirtualBox, KVM)."],
    ["<b>Processus isolé</b>", "Ce qu'est vraiment un conteneur : un programme normal de l'hôte, enfermé par les namespaces et limité par les cgroups."],
    ["<b>Couche modifiable</b>", "Fine couche en écriture ajoutée par-dessus l'image quand on crée un conteneur. Supprimée avec le conteneur."],
    ["<b>Build / Ship / Run</b>", "Les 3 rôles de Docker : construire une image, la partager (registre), la lancer (conteneur)."],
)
H2("Ce que demande le sujet")
P("La Step 0 commence par un quiz à faire « avec tes amis ». Voici tes réponses, corrigées et complétées.")
H2("1. Qu'est-ce que Docker ?")
P("<b>Ta réponse :</b> « Docker permet de créer des conteneurs pour isoler des applications avec leurs dépendances, "
  "et ainsi les applis peuvent se lancer sur n'importe quel environnement. » <b>Correct.</b>")
P("À compléter : Docker sert à <b>construire</b> des images (" + c("docker build") + "), à les <b>partager</b> "
  "(" + c("docker push") + " / " + c("pull") + " via Docker Hub) et à les <b>lancer</b> (" + c("docker run") + ").")
H2("2. VM ou conteneur ?")
TBL([
    ["", "Machine virtuelle", "Conteneur Docker"],
    ["Ce qui est simulé", "Une machine entière (CPU, disque, réseau) par un hyperviseur", "Rien : c'est un processus de l'hôte"],
    ["Noyau", "<b>Son propre noyau</b>, dans un OS invité complet", "<b>Celui de l'hôte</b>, partagé"],
    ["Taille", "Plusieurs Go", "Quelques Mo à quelques centaines de Mo"],
    ["Démarrage", "Dizaines de secondes, voire minutes", "Moins d'une seconde"],
    ["Isolation", "Forte", "Plus faible (noyau partagé)"],
], [40, 67, 67])
P("<b>Ta réponse :</b> « une VM crée son propre OS alors qu'un conteneur dépend de l'OS hôte ». C'est l'idée. "
  "Le mot précis est <b>noyau</b> : le conteneur partage le noyau de l'hôte.")
BOX("ex", "Sous Windows, Docker ne peut pas tourner directement : il lui faut un noyau Linux. C'est pour ça qu'on l'a "
          "installé <b>dans WSL2</b>, qui est une petite VM Linux. Les logs de nginx l'ont confirmé : "
          + c("OS: Linux 6.18.33.2-microsoft-standard-WSL2") + ".")
H2("3. Image ou conteneur ?")
P("<b>Ta réponse :</b> « une image est ce qu'il y a à l'intérieur du conteneur et cela permet de lancer l'appli ». "
  "<b>À moitié juste.</b> La bonne formulation :")
L("Une <b>image</b> est un <b>modèle figé, en lecture seule</b> : le système de fichiers (OS minimal, dépendances, code) "
  "et des réglages (commande de démarrage, dossier de travail, ports exposés).",
  "Un <b>conteneur</b> est une <b>instance en cours d'exécution</b> d'une image, avec une couche modifiable par-dessus.",
  "Avec une seule image, on peut lancer autant de conteneurs qu'on veut.")
BOX("info", "Comme en Java : l'image est la <b>classe</b>, le conteneur est l'<b>objet</b>. "
            + c("docker run") + " fait l'équivalent d'un " + c("new") + ".", "Analogie")
H2("4. Deux conteneurs sont-ils totalement isolés ?")
P("<b>Ta réponse :</b> « non, pas complètement, car ils partagent le même noyau de l'OS hôte ». <b>Correct.</b>")
L("<b>Namespaces</b> : chaque conteneur a sa propre vue des processus (" + c("ps") + "), du réseau, du système de fichiers, des utilisateurs.",
  "<b>cgroups</b> : on peut limiter la CPU et la RAM de chaque conteneur.",
  "Mais le <b>noyau est commun</b> : une faille du noyau ou un conteneur lancé avec des privilèges peut toucher l'hôte.",
  "Par défaut, deux conteneurs sur le même réseau Docker <b>peuvent communiquer</b> entre eux.")
H2("Le schéma à retenir")
CODE('''Dockerfile ──docker build──► image ──docker run──► conteneur
 (recette)                   (plat congelé)       (plat servi, plusieurs possibles)

        client "docker"  ──ordres──►  démon dockerd  ──►  images, conteneurs, réseaux
        (ce que tu tapes)  /var/run/docker.sock''')
NEW()

# ================================================================ FICHE 2 : INSTALLATION
H1("2", "Installer Docker Engine dans WSL (Ubuntu)")
DEFS(
    ["<b>Docker Engine</b>", "Docker « nu » pour Linux : le démon, le client " + c("docker") + " et les plugins. Sans interface graphique."],
    ["<b>Docker Desktop</b>", "Application Windows/Mac avec interface graphique, qui fait tourner Docker dans une VM. L'autre option, non choisie."],
    ["<b>Dépôt apt</b>", "Une source de paquets pour " + c("apt") + ". On ajoute celle de Docker pour avoir une version à jour."],
    ["<b>Clé GPG</b>", "Clé qui permet à apt de vérifier que les paquets viennent bien de Docker."],
    ["<b>systemd</b>", "Le programme qui démarre et surveille les services Linux, dont le démon Docker."],
    ["<b>Groupe docker</b>", "Groupe Unix dont les membres ont le droit d'utiliser " + c("/var/run/docker.sock") + " sans " + c("sudo") + "."],
)
H2("Ce que demande le sujet")
P("Vérifier avec " + c("docker --version") + ". Si Docker est absent, l'installer <b>depuis les instructions officielles</b>, "
  "et <b>pas</b> avec les paquets de la distribution, souvent périmés (" + c("docker.io") + " sous Ubuntu).")
BOX("vu", "Au départ : " + c("Command 'docker' not found") + ". On a choisi Docker Engine directement dans WSL : "
          "plus léger que Docker Desktop, et tu apprends les vraies commandes Linux.")
H2("1. Vérifications préalables")
CODE('''# Quelle distribution ? (les commandes ci-dessous sont pour Ubuntu)
cat /etc/os-release | head -3
# Doit afficher "systemd" : sinon le service Docker ne démarrera pas tout seul
ps -p 1 -o comm=''')
H2("2. Installation depuis le dépôt officiel")
CODE('''# Outils pour télécharger la clé du dépôt
sudo apt-get update
sudo apt-get install -y ca-certificates curl

# Clé GPG de Docker
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg \\
    -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

# Ajout du dépôt de Docker aux sources d'apt
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Signed-By: /etc/apt/keyrings/docker.asc
EOF

# Installation (le plugin compose sert à la Step 2)
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io \\
    docker-buildx-plugin docker-compose-plugin''', "Terminal WSL")
TBL([
    ["Paquet", "Rôle"],
    [c("docker-ce"), "Le démon (Community Edition)."],
    [c("docker-ce-cli"), "Le client : la commande " + c("docker") + "."],
    [c("containerd.io"), "Le moteur bas niveau qui exécute réellement les conteneurs."],
    [c("docker-buildx-plugin"), "Le constructeur d'images utilisé par " + c("docker build") + "."],
    [c("docker-compose-plugin"), "Ajoute la sous-commande " + c("docker compose") + " (avec un espace)."],
], [52, 122])
BOX("info", "La doc officielle conseille aussi de désinstaller d'abord les paquets non officiels qui pourraient entrer en conflit "
            "(" + c("docker.io") + ", " + c("docker-compose") + ", " + c("podman-docker") + "…). Chez toi, il n'y en avait pas.")
GARDER_ENSEMBLE(90)
H2("3. Utiliser Docker sans sudo")
CODE('''sudo usermod -aG docker $USER
# puis, dans PowerShell côté Windows, pour recharger la session :
wsl --shutdown''')
TBL([
    ["Option de usermod", "Signification"],
    [c("-a"), "<b>append</b> : ajouter au groupe sans retirer des autres groupes."],
    [c("-G docker"), "le(s) groupe(s) secondaire(s) à ajouter."],
], [52, 122])
BOX("warn", "Être dans le groupe " + c("docker") + " revient à avoir les droits root sur la machine (on peut lancer un conteneur "
            "qui monte " + c("/") + "). C'est acceptable sur ta machine de dev, pas sur un serveur partagé.")
H2("4. Vérifier")
CODE('''docker --version          # Docker version 29.10.1, build c48360f
docker compose version    # Docker Compose version v5.8.1
docker run hello-world''', "Tes sorties")
BOX("vu", "<b>Symptôme :</b> " + c("permission denied while trying to connect to the docker API at unix:///var/run/docker.sock") + ".<br/>"
          "<b>Cause :</b> les groupes d'un utilisateur sont lus <b>à l'ouverture de la session</b>. VS Code garde sa connexion WSL "
          "ouverte : ton terminal avait encore tes anciens groupes, sans " + c("docker") + ".<br/>"
          "<b>Solution :</b> " + c("newgrp docker") + " (pour ce terminal seulement) ou fermer VS Code + " + c("wsl --shutdown") + ". "
          "Après ça, « Hello from Docker! ».")
CODE('''getent group docker    # doit finir par ":yohan"  → l'ajout a bien eu lieu
groups                 # groupes du terminal ACTUEL → "docker" doit y être''', "Diagnostiquer")
H2("Ce que raconte hello-world")
L("1. Le <b>client</b> " + c("docker") + " a contacté le <b>démon</b>.",
  "2. Le démon n'avait pas l'image : il l'a <b>téléchargée</b> depuis Docker Hub (" + c("Unable to find image 'hello-world:latest' locally") + ").",
  "3. Il a <b>créé un conteneur</b> à partir de l'image, qui a exécuté son programme.",
  "4. La sortie du programme a été renvoyée au client, donc à ton terminal.")
NEW()

# ================================================================ FICHE 3 : COMMANDES 1-6
H1("3", "Hands on the rudder (1/2) : pull, images, run, ps, stop, rm")
DEFS(
    ["<b>Commande de gestion</b>", "Forme moderne rangée par objet : " + c("docker image …") + ", " + c("docker container …") + ". Seule, elle n'affiche que son aide."],
    ["<b>Raccourci historique</b>", "Forme courte plus ancienne, qui fait la même chose : " + c("docker images") + ", " + c("docker ps") + "."],
    ["<b>Container ID</b>", "Identifiant hexadécimal unique d'un conteneur. Les 3-4 premiers caractères suffisent pour le désigner."],
    ["<b>Nom de conteneur</b>", "Nom aléatoire « adjectif_scientifique » (" + c("loving_sammet") + ") ou choisi avec " + c("--name") + "."],
    [c("latest"), "Le tag utilisé quand on n'en précise pas. Ce n'est pas forcément « la plus récente » : juste l'étiquette par défaut."],
)
H2("Ce que demande le sujet")
P("Chaque situation se résout avec <b>une seule commande Docker</b>. Le sujet interdit l'interface graphique de Docker Desktop. "
  "Tes meilleurs amis : " + c("docker --help") + " (section « Common Commands ») et " + c("docker <commande> --help") + ".")
H2("Les 6 commandes")
TBL([
    ["#", "Situation", "Commande", "Forme longue équivalente"],
    ["1", "Télécharger l'image officielle Nginx", c("docker pull nginx"), c("docker image pull nginx")],
    ["2", "Lister les images", c("docker images"), c("docker image ls")],
    ["3", "Lancer un conteneur Nginx", c("docker run nginx"), c("docker container run nginx")],
    ["4", "Lister les conteneurs qui tournent", c("docker ps"), c("docker container ls")],
    ["5", "Arrêter le conteneur", c("docker stop loving_sammet"), c("docker container stop …")],
    ["6", "Supprimer le conteneur", c("docker rm loving_sammet"), c("docker container rm …")],
    ["+", "Voir aussi les conteneurs arrêtés", c("docker ps -a"), c("docker container ls -a")],
    ["+", "Suppression auto à l'arrêt", c("docker run --rm nginx"), "—"],
], [8, 56, 56, 54])
H2("Lire la sortie de docker ps")
CODE('''CONTAINER ID   IMAGE   CREATED         STATUS         PORTS    NAMES
5edb76d7ed9a   nginx   5 minutes ago   Up 5 minutes   80/tcp   loving_sammet''', "Ta sortie (colonne COMMAND retirée pour la largeur)")
TBL([
    ["Colonne", "Ce qu'elle dit"],
    [c("CONTAINER ID") + " / " + c("NAMES"), "<b>Qui</b> est le conteneur. C'est ce qu'on donne à " + c("stop") + ", " + c("rm") + ", " + c("exec") + ", " + c("logs") + "."],
    [c("IMAGE"), "<b>À partir de quoi</b> il a été créé. Ce n'est pas son nom."],
    [c("STATUS"), c("Up …") + " (tourne) ou " + c("Exited (0) …") + " (arrêté, visible seulement avec " + c("-a") + ")."],
    [c("PORTS"), c("80/tcp") + " = le port écoute <b>dans</b> le conteneur mais n'est <b>pas publié</b>. Publié : " + c("0.0.0.0:8080->80/tcp") + "."],
], [52, 122])
BOX("vu", "<b>Tu as proposé :</b> " + c("docker stop nginx") + " puis " + c("docker rm nginx") + ".<br/>"
          "<b>Problème :</b> " + c("nginx") + " est le nom de l'<b>image</b>. Le conteneur s'appelait " + c("loving_sammet") + ". "
          "Docker aurait répondu " + c("No such container: nginx") + ".<br/>"
          "<b>Correction :</b> " + c("docker stop loving_sammet") + " et " + c("docker rm loving_sammet") + " (ou les premiers caractères de l'ID, " + c("5edb") + ").")
BOX("vu", "<b>Tu as proposé :</b> " + c("docker image") + " pour lister les images. Seul, il affiche l'aide du groupe de commandes "
          "au lieu de la liste. La bonne réponse : " + c("docker image ls") + " ou " + c("docker images") + ", que tu as ensuite trouvées.")
H2("Pourquoi le run bloque le terminal")
P("Sans option, " + c("docker run nginx") + " reste <b>au premier plan</b> : tu vois les logs défiler et ton terminal est occupé. "
  "D'où l'étape 4 « dans un autre terminal ». La solution est l'option " + c("-d") + " (fiche 4). " + c("Ctrl+C") + " arrête le conteneur.")
H2("stop, rm, et --rm")
L(c("docker stop") + " arrête le conteneur, mais il <b>existe encore</b> (" + c("docker ps -a") + " le montre en " + c("Exited") + ") "
  "et il garde toute sa configuration (ports, nom…). On peut le relancer avec " + c("docker start") + ".",
  c("docker rm") + " le supprime définitivement. Un conteneur doit être arrêté avant d'être supprimé (ou forcer avec " + c("rm -f") + ").",
  c("docker run --rm …") + " supprime le conteneur dès qu'il s'arrête. Idéal pour les essais : pas de conteneurs morts qui s'accumulent.")
BOX("tip", "Avec " + c("--name") + " tu choisis le nom : " + c("docker run --name web nginx") + ", puis " + c("docker stop web") + ". "
           "Plus besoin de recopier un nom aléatoire.")
BOX("tip", "Pour supprimer une <b>image</b> (et non un conteneur) : " + c("docker rmi nginx") + " ou " + c("docker image rm nginx") + ". "
           "Impossible tant qu'un conteneur (même arrêté) l'utilise.")
NEW()

# ================================================================ FICHE 4 : COMMANDES 7-10
H1("4", "Hands on the rudder (2/2) : version, ports, exec, logs")
DEFS(
    ["<b>Mode détaché</b>", c("-d") + " / " + c("--detach") + " : le conteneur tourne en arrière-plan, Docker affiche son ID et te rend le terminal."],
    ["<b>Port conteneur</b>", "Le port où l'appli écoute <b>dans</b> le conteneur. Fixé par l'appli : 80 pour nginx, 3000 pour Jigglypuff."],
    ["<b>Port hôte</b>", "Le port de ta machine où l'appli devient accessible. Tu le choisis, il doit être libre."],
    [c("docker exec"), "Lance une commande supplémentaire <b>dans</b> un conteneur qui tourne déjà."],
    [c("docker logs"), "Affiche ce que le programme principal du conteneur a écrit sur sa sortie standard et d'erreur."],
    ["<b>UTC</b>", "Le temps universel. Un conteneur n'hérite pas du fuseau horaire de l'hôte : il est souvent en UTC."],
)
H2("Les 4 commandes")
TBL([
    ["#", "Situation", "Commande"],
    ["7", "Lancer Nginx en version 1.28", c("docker run nginx:1.28")],
    ["8", "Publier le port 80 du conteneur sur 8080", c("docker run -d -p 8080:80 nginx:1.28")],
    ["9", "Exécuter " + c("date") + " dans le conteneur", c("docker exec nifty_name date")],
    ["10", "Voir les logs (en temps réel avec " + c("-f") + ")", c("docker logs -f nifty_name")],
], [10, 78, 86])
H2("7. Choisir une version : le tag")
P("Le tag se met après les " + c(":") + " : " + c("nginx:1.28") + ". La liste des tags existe sur Docker Hub, onglet <b>Tags</b>. "
  "Si l'image n'est pas sur ta machine, " + c("run") + " la télécharge tout seul : pas besoin de " + c("pull") + " avant.")
BOX("vu", "Tu as d'abord proposé " + c("docker pull nginx:1.28") + ". Le tag était bon, mais " + c("pull") + " ne fait que <b>télécharger</b>. "
          "Le sujet dit <b>run</b> : il faut lancer un conteneur.")
H2("8. Publier un port")
CODE('''docker run -d -p 8080:80 nginx:1.28
#              │    │  └── port du CONTENEUR (là où nginx écoute)
#              │    └───── port de l'HÔTE (ce que tu tapes dans le navigateur)
#              └────────── -p = --publish''')
TBL([
    ["Option", "Signification", "Mnémo"],
    [c("-d"), "en arrière-plan", "<b>d</b>etach"],
    [c("-p H:C"), "publie le port C du conteneur sur le port H de l'hôte", "<b>p</b>ublish, « Hôte d'abord »"],
    [c("-p 127.0.0.1:H:C"), "publie seulement pour ta machine (pas pour le réseau)", "plus sûr"],
    [c("--name web"), "donne un nom au conteneur", ""],
    [c("--rm"), "supprime le conteneur à l'arrêt", "<b>r</b>e<b>m</b>ove"],
], [42, 92, 40])
P("Vérifie avec " + c("docker ps") + " : la colonne PORTS passe de " + c("80/tcp") + " à " + c("0.0.0.0:8080->80/tcp") + ". "
  "Puis ouvre http://localhost:8080 : « Welcome to nginx! ».")
BOX("vu", "<b>Tu as proposé :</b> " + c("docker run nginx -p 127.0.0.1:80:8080") + ". Deux erreurs :<br/>"
          "1. <b>Ordre</b> : l'usage est " + c("docker run [OPTIONS] IMAGE [COMMAND] [ARG...]") + ". Tout ce qui suit l'image est "
          "envoyé <b>au conteneur</b> comme commande. Docker n'a jamais vu ton " + c("-p") + ".<br/>"
          "2. <b>Sens des ports</b> : " + c("80:8080") + " = hôte 80 → conteneur 8080, où personne n'écoute.<br/>"
          "<b>Correction (la tienne) :</b> " + c("docker run -d -p 8080:80 nginx:1.28") + ". Le " + c("127.0.0.1:") + " était valide, mais facultatif.")
BOX("warn", "Ne confonds pas les deux ports. <b>Côté conteneur</b>, c'est l'appli qui décide (80, 3000). <b>Côté hôte</b>, tu choisis "
            "librement, à condition que le port soit libre. " + c("-p 8080:3000") + " est donc parfaitement valide.")
H2("9. Exécuter une commande dans le conteneur")
CODE('''docker exec nifty_name date
# exemple de sortie (heure en UTC, pas l'heure de Paris) :
# Mon Nov 30 15:12:04 UTC 2026''', "Exemple")
L("Le conteneur doit <b>tourner</b> (d'où l'intérêt de " + c("-d") + ").",
  "Syntaxe : " + c("docker exec [OPTIONS] CONTENEUR COMMANDE [ARG...]") + ".",
  "Pour ouvrir un shell interactif dedans : " + c("docker exec -it nifty_name /bin/bash") + " (" + c("-i") + " garde l'entrée ouverte, "
  + c("-t") + " alloue un terminal). Sur une image Alpine, c'est " + c("/bin/sh") + ".")
H2("10. Les logs")
L(c("docker logs nifty_name") + " : tout ce que nginx a écrit depuis le démarrage.",
  c("docker logs -f nifty_name") + " : <b>f</b>ollow, suit en temps réel comme " + c("tail -f") + ". Quitter avec " + c("Ctrl+C") + " (le conteneur continue de tourner).",
  "Bonus utile : " + c("--tail 20") + " (les 20 dernières lignes), " + c("-t") + " (horodatage).")
BOX("tip", "Pour voir apparaître une ligne " + c('"GET / HTTP/1.1" 200') + ", recharge http://localhost:8080 pendant que tu suis les logs.")
NEW()

# ================================================================ FICHE 5 : DOCKERFILE
H1("5", "Step 1 : écrire le Dockerfile de l'appli Jigglypuff")
DEFS(
    ["<b>Instruction</b>", "Mot-clé en MAJUSCULES qui commence chaque ligne d'un Dockerfile (" + c("FROM") + ", " + c("RUN") + "…)."],
    ["<b>Image de base</b>", "L'image de départ, sur laquelle on empile nos couches (" + c("debian:13-slim") + ")."],
    ["<b>slim</b>", "Variante allégée d'une image : moins de paquets préinstallés, donc plus petite."],
    ["<b>Code source</b>", "Les fichiers de l'appli : " + c("app.js") + ", " + c("package.json") + ", " + c("package-lock.json") + "."],
    [c("package-lock.json"), "Fichier qui fige la version <b>exacte</b> de chaque dépendance installée."],
    ["<b>Forme exec</b>", "Écriture de " + c("CMD") + " en tableau JSON " + c('["node", "app.js"]') + " : lancé directement, sans shell."],
)
H2("Ce que demande le sujet")
P("Un fichier " + c("Dockerfile") + " (sans extension, D majuscule) à la racine du dépôt, avec chaque point en <b>une instruction</b> :")
TBL([
    ["Exigence du sujet", "Instruction", "Ta ligne"],
    ["Basé sur " + c("debian:13-slim"), c("FROM"), c("FROM debian:13-slim")],
    ["Installe Node.js et npm avec " + c("apt-get"), c("RUN"), c("RUN apt-get update && apt-get install -y nodejs npm")],
    ["(dossier de travail, conseillé)", c("WORKDIR"), c("WORKDIR /app")],
    ["Copie le code source dans l'image", c("COPY"), c("COPY . /app")],
    ["Installe les dépendances avec npm", c("RUN"), c("RUN npm ci")],
    ["Expose le port 3000", c("EXPOSE"), c("EXPOSE 3000")],
    ["Commande de démarrage (CMD, pas ENTRYPOINT)", c("CMD"), c('CMD ["node", "app.js"]')],
], [58, 26, 90])
CODE('''FROM debian:13-slim
RUN apt-get update && apt-get install -y nodejs npm
WORKDIR /app
COPY . /app
RUN npm ci
EXPOSE 3000
CMD ["node", "app.js"]''', "bootstrap/Dockerfile (ton fichier final)")
H2("La notion clé : deux mondes séparés")
CODE(''' TA MACHINE (WSL)                           L'IMAGE (une Debian à part)
 /home/yohan/Projet_popeye/.../bootstrap/   /
   ├── Dockerfile                             ├── bin/ etc/ usr/ ...
   ├── app.js           ── COPY ──────►       └── app/      ← choisi par WORKDIR
   ├── package.json                               ├── app.js
   └── package-lock.json                          ├── package.json
                                                  └── package-lock.json''')
L("L'image <b>ne connaît pas ta machine</b> : pas de " + c("/home/yohan") + " dedans.",
  c("WORKDIR") + " choisit un dossier <b>dans l'image</b> (et le crée). C'est un " + c("mkdir -p /app && cd /app") + " dans l'image.",
  c("COPY <source> <destination>") + " est le seul pont : source = sur ta machine, relative au <b>contexte de build</b> ; destination = dans l'image.")
CODE('''docker run -it --rm debian:13-slim bash
ls /          # une Debian vide
ls /home      # pas de yohan
which node    # rien : Node.js n'est pas installé
exit''', "Pour le constater")
GARDER_ENSEMBLE(80)
H2("Instruction par instruction")
H3("FROM debian:13-slim")
P("Toujours la première instruction : la base de l'image. Ici une Debian 13 minimale.")
H3("RUN apt-get update && apt-get install -y nodejs npm")
L(c("RUN") + " exécute une commande <b>pendant la construction</b> de l'image. Le résultat est enregistré dans une couche.",
  c("apt-get update") + " télécharge la liste des paquets : elle est vide dans une image neuve.",
  c("&&") + " : n'exécute la suite que si la commande précédente a réussi.",
  c("-y") + " : répond « oui » automatiquement. Personne ne peut répondre à « Do you want to continue? [Y/n] » pendant un build.",
  "Les paquets Debian s'appellent " + c("nodejs") + " et " + c("npm") + ".")
BOX("tip", "Mettre " + c("update") + " et " + c("install") + " dans le <b>même</b> " + c("RUN") + " évite un piège de cache : avec deux "
           + c("RUN") + " séparés, Docker pourrait réutiliser une vieille liste de paquets en cache.")
H3("WORKDIR /app puis COPY . /app")
P("Le " + c(".") + " de gauche = tout le contexte de build (" + c("bootstrap/") + "). " + c("/app") + " = la destination dans l'image. "
  "Comme le WORKDIR est déjà " + c("/app") + ", " + c("COPY . .") + " ferait exactement la même chose.")
H3("RUN npm ci")
TBL([
    ["", c("npm install"), c("npm ci")],
    ["Lit", c("package.json") + " : versions compatibles (" + c("^5.2.1") + " peut donner 5.3.0)", c("package-lock.json") + " : versions <b>exactes</b>"],
    ["Lockfile", "Peut le modifier", "Ne le modifie jamais ; échoue s'il ne correspond pas à " + c("package.json")],
    ["node_modules", "Complète l'existant", "Le supprime puis réinstalle tout"],
    ["Usage", "En développement", "En CI et dans Docker : chaque build donne le même résultat"],
], [28, 73, 73])
P("Sans argument, les deux installent ce qui est listé dans " + c("package.json") + ". On n'écrit jamais " + c("npm install express") + " "
  "dans le Dockerfile : la liste est déjà dans le fichier. (Et npm note les versions avec " + c("@") + " : " + c("express@5.2.1") + ".)")
H3("EXPOSE 3000")
BOX("warn", c("EXPOSE") + " est de la <b>documentation</b> : il indique sur quel port l'appli écoute, mais <b>ne publie rien</b>. "
            "Il faut toujours " + c("-p") + " au " + c("docker run") + " (ou " + c("ports:") + " dans Compose).")
H3('CMD ["node", "app.js"]')
L("La commande lancée <b>au démarrage du conteneur</b> (pas pendant le build, contrairement à " + c("RUN") + ").",
  c("package.json") + " n'a pas de section " + c("scripts") + ", donc pas de " + c("npm start") + " : son champ " + c('"main": "app.js"') + " indique le fichier d'entrée.",
  "<b>Forme exec</b> (tableau JSON) : un élément par mot, chaque élément entre <b>guillemets doubles</b>, pas de virgule finale.",
  "En forme exec, " + c("node") + " devient le processus n°1 du conteneur et reçoit directement les signaux (" + c("docker stop") + ").")
TBL([
    ["", c("CMD"), c("ENTRYPOINT")],
    ["Rôle", "Commande <b>par défaut</b>", "Programme <b>fixe</b> du conteneur"],
    [c("docker run img /bin/bash"), "Remplace le CMD → tu obtiens un shell", "Est ajouté comme <b>argument</b> de l'entrypoint"],
    ["Pourquoi le sujet veut CMD", "Pour pouvoir déboguer avec " + c("docker run -it img /bin/bash"), ""],
], [52, 61, 61])
H2("Tes essais successifs (ce qui a bloqué)")
TBL([
    ["Ta ligne", "Problème", "Correction"],
    [c("apt-get install node.js npm"), "Le paquet s'appelle " + c("nodejs") + " ; et sans " + c("-y") + " le build s'arrête sur la question [Y/n]", c("apt-get install -y nodejs npm")],
    [c("COPY app.js"), "Pas de destination ; et " + c("npm ci") + " a besoin de " + c("package.json"), c("COPY . /app")],
    [c("WORKDIR ~/Projet_popeye/…"), "Chemin de <b>ta machine</b> ; " + c("~") + " n'est pas compris", c("WORKDIR /app")],
    [c("/app COPY app.js /app"), "Chaque ligne doit commencer par une instruction", "Deux lignes : WORKDIR puis COPY"],
    [c("WORKDIR ."), "Reste à " + c("/") + " : ne sert à rien", c("WORKDIR /app")],
    [c("CMD [node app.js, ]"), "JSON invalide : pas de guillemets, virgule en trop", c('CMD ["node", "app.js"]')],
], [52, 70, 52])
BOX("warn", "Un " + c("CMD") + " au JSON invalide ne donne <b>aucune erreur au build</b> : Docker le traite comme une commande shell, "
            "et l'erreur arrive au lancement (" + c("/bin/sh: [node: not found") + ").")
NEW()

# ================================================================ FICHE 6 : BUILD & RUN
H1("6", "Construire l'image et lancer l'appli")
DEFS(
    ["<b>Contexte de build</b>", "Le dossier envoyé au démon pour construire. Le " + c(".") + " final de " + c("docker build") + ". Le " + c("COPY") + " ne peut rien prendre en dehors."],
    [c("-t") + " (tag)", "Le nom (et la version) donné à l'image construite. Sans lui, l'image n'a qu'un ID illisible."],
    ["<b>Cache de build</b>", "Docker réutilise les couches déjà construites si l'instruction et ses fichiers n'ont pas changé (" + c("CACHED") + ")."],
    [c("app.js"), "L'appli : un serveur Express qui affiche un Jigglypuff « regular » ou « shiny » selon " + c("JIGGLYPUFF") + "."],
)
H2("Construire")
CODE('''cd ~/Projet_popeye/T-DOP-501-PAR-5-1-popeye-4/bootstrap
docker build -t jigglypuff .''')
TBL([
    ["Morceau", "Signification"],
    [c("docker build"), "Construis une image à partir d'un Dockerfile."],
    [c("-t jigglypuff"), "Nomme l'image " + c("jigglypuff") + " (tag implicite " + c(":latest") + "). Avec version : " + c("-t jigglypuff:1.0") + "."],
    [c("."), "Le contexte de build = le dossier courant. Docker y cherche aussi le fichier " + c("Dockerfile") + "."],
], [40, 134])
P("Pendant le build, chaque instruction s'affiche (" + c("[1/6]") + ", " + c("[2/6]") + "…) et crée une couche. "
  "Relance le build sans rien changer : tout est " + c("CACHED") + " et c'est presque instantané. "
  "Modifie " + c("app.js") + " : les couches à partir du " + c("COPY") + " sont reconstruites, mais pas l'installation de Node.")
H2("Lancer")
CODE('''docker run -d -p 3000:3000 jigglypuff
# puis http://localhost:3000''')
TBL([
    ["Morceau", "Signification"],
    [c("-d"), "En arrière-plan."],
    [c("-p 3000:3000"), "Port 3000 de l'hôte → port 3000 du conteneur (où " + c("node") + " écoute). Les deux nombres n'ont pas à être égaux."],
    [c("jigglypuff"), "L'image, après les options. Au démarrage, Docker exécute son " + c("CMD") + " : " + c("node app.js") + " dans " + c("/app") + "."],
], [40, 134])
BOX("vu", "Résultat : « Here is a <b>regular</b> Jigglypuff » sur http://localhost:3000. Regular, parce que la variable "
          + c("JIGGLYPUFF") + " n'était pas définie. Ce sera le rôle de la Step 2.")
H2("Ce que fait app.js (extraits)")
CODE('''function isJigglypuffShiny() {
  return process.env.JIGGLYPUFF === 'shiny';
}
// ...
var port = process.env.PORT || 3000;
app.listen(port, () => console.log('Listening on port '+ port));''', "bootstrap/app.js")
L("L'appli lit la variable d'environnement " + c("JIGGLYPUFF") + " : si elle vaut " + c("shiny") + ", elle affiche la version shiny.",
  "Elle écoute sur " + c("PORT") + " s'il existe, sinon sur 3000 : d'où le " + c("EXPOSE 3000") + ".")
H2("Déboguer (et seulement déboguer)")
CODE('''# un shell dans une NOUVELLE instance de l'image (remplace le CMD)
docker run -it --rm jigglypuff /bin/bash
# un shell dans un conteneur QUI TOURNE déjà
docker exec -it <nom-du-conteneur> /bin/bash
# ce que l'appli a écrit
docker logs <nom-du-conteneur>''')
BOX("warn", "Le sujet insiste : ces commandes servent au <b>débogage</b>, pas à lancer l'appli. La vraie façon de la lancer est "
            + c("docker run -p … jigglypuff") + ", qui utilise le " + c("CMD") + ".")
NEW()

# ================================================================ FICHE 7 : YAML
H1("7", "YAML en 5 minutes (pour lire et écrire compose.yaml)")
DEFS(
    ["<b>Clé</b>", "Le nom à gauche des " + c(":") + ". Dans Compose, les noms de clés sont imposés (" + c("build") + ", " + c("ports") + "…), sauf les noms de services."],
    ["<b>Valeur</b>", "Ce qu'il y a à droite des " + c(":") + ", ou bien le bloc indenté en dessous."],
    ["<b>Mapping</b>", "Un ensemble de paires " + c("clé: valeur") + ". L'équivalent d'un objet JSON ou d'un tableau associatif PHP."],
    ["<b>Liste</b>", "Une suite d'éléments, chacun sur une ligne qui commence par " + c("- ") + "."],
    ["<b>Indentation</b>", "Les espaces en début de ligne. En YAML, elle <b>fait partie de la syntaxe</b> : elle dit ce qui est rangé dans quoi."],
)
H2("Les 3 règles")
CODE('''prenom: Yohan          # clé: valeur
voiture:               # la clé "voiture" CONTIENT...
  marque: Renault      # ...un mapping (indenté de 2 espaces)
  couleurs:            # ...et une clé qui contient une LISTE
    - rouge
    - noir''')
CODE('''{ "prenom": "Yohan",
  "voiture": { "marque": "Renault", "couleurs": ["rouge", "noir"] } }''', "Le même contenu en JSON")
L("Des <b>espaces</b>, jamais de tabulations, et toujours le même pas (2 espaces, c'est l'usage).",
  "Après " + c("clé:") + ", soit une valeur sur la même ligne, soit un bloc indenté en dessous — pas les deux.",
  "Un espace <b>après</b> les " + c(":") + " (" + c("clé: valeur") + "). Pas d'espace avant, par convention.")
H2("Traduire un docker run en Compose")
CODE('docker run -d -p 8080:80 nginx:1.28', "Commande")
CODE('''services:            # clé imposée : la liste de tes conteneurs
  web:               # nom du service : choisi librement
    image: nginx:1.28
    ports:           # = -p, c'est une liste
      - "8080:80"''', "compose.yaml équivalent")
TBL([
    ["Clé Compose", "Remplace", "Attend"],
    [c("image"), "l'image de " + c("docker run"), c("nom:tag")],
    [c("build"), c("docker build"), "le dossier du Dockerfile (le contexte)"],
    [c("ports"), c("-p"), "une liste de " + c('"HÔTE:CONTENEUR"')],
    [c("environment"), c("-e VAR=valeur"), "un mapping " + c("VAR: valeur") + " ou une liste " + c("- VAR=valeur")],
    [c("env_file"), c("--env-file"), "le chemin d'un fichier " + c(".env") + " (lignes " + c("VAR=valeur") + ")"],
], [34, 50, 90])
BOX("vu", "<b>1ᵉʳ essai :</b> tu as recopié le squelette tel quel : " + c("nom-du-service-1: jigglypuff-server") + ". Le nom du service "
          "<b>est</b> la clé : " + c("jigglypuff-server:") + ", rien après les " + c(":") + ", contenu indenté en dessous. "
          "Les noms d'exemple (" + c("nom-du-service-1") + ", " + c("web") + ") étaient des emplacements à remplacer.")
BOX("vu", "<b>2ᵉ essai :</b> " + c("- JIGGLYPUFF : shiny") + " mélange les deux syntaxes de " + c("environment") + ". Valides :<br/>"
          "liste → " + c("- JIGGLYPUFF=shiny") + " ; mapping → " + c("JIGGLYPUFF: shiny") + ". Choisis-en une.")
BOX("warn", "Mets les ports entre guillemets. En YAML 1.1, un nombre " + c("xx:yy") + " avec des valeurs inférieures à 60 "
            "(" + c("22:22") + ") peut être lu comme un nombre en base 60. La doc Compose recommande toujours la forme chaîne.")
NEW()

# ================================================================ FICHE 8 : COMPOSE
H1("8", "Step 2 : Docker Compose et le compose.yaml")
DEFS(
    ["<b>Projet Compose</b>", "L'ensemble des services d'un fichier. Son nom par défaut est celui du dossier : " + c("bootstrap") + "."],
    [c("build") + " vs " + c("image"), "Les deux façons d'obtenir l'image d'un service : la <b>fabriquer</b> (Dockerfile) ou la <b>télécharger</b> (registre)."],
    ["<b>Alpine</b>", "Distribution Linux minuscule (quelques Mo). " + c("nginx:1.31-alpine") + " = nginx 1.31 construit sur Alpine."],
    ["<b>Réseau par défaut</b>", "Réseau créé par Compose (" + c("bootstrap_default") + ") où chaque service est joignable par son nom."],
    [c("docker compose up"), "Construit les images si besoin, crée et démarre tous les conteneurs du fichier."],
    [c("docker compose down"), "Arrête et <b>supprime</b> les conteneurs et le réseau du projet."],
)
H2("Ce que demande le sujet")
L("Un fichier " + c("compose.yaml") + " à la racine du dépôt.",
  "Service " + c("jigglypuff-server") + " : construit avec le Dockerfile de la Step 1, port 3000 du conteneur → 8080 de l'hôte, "
  + c("JIGGLYPUFF=shiny") + " (variable d'environnement <b>ou</b> fichier d'environnement, à déclarer explicitement).",
  "Service " + c("nginx") + " : image officielle nginx <b>1.31 Alpine</b>, port 80 du conteneur → 5000 de l'hôte.")
CODE('''services:
  jigglypuff-server:
    build: .
    ports:
      - "8080:3000"
    environment:
      JIGGLYPUFF: shiny

  nginx:
    image: nginx:1.31-alpine
    ports:
      - "5000:80"''', "bootstrap/compose.yaml")
BOX("info", "Dans ton fichier, il reste " + c("JIGGLYPUFF : shiny") + " (espace avant " + c(":") + "). YAML l'accepte et ça a marché, "
            "mais la convention est " + c("JIGGLYPUFF: shiny") + ".")
H2("Deux services = deux conteneurs = deux images")
CODE('''jigglypuff-server
   ton Dockerfile ──build──► image  bootstrap-jigglypuff-server
                         ──run────► conteneur  bootstrap-jigglypuff-server-1
nginx
   Docker Hub     ──pull───► image  nginx:1.31-alpine
                         ──run────► conteneur  bootstrap-nginx-1''')
L(c("jigglypuff-server") + " a " + c("build: .") + " : Compose fait l'équivalent de " + c("docker build") + " avec le Dockerfile du dossier.",
  c("nginx") + " a " + c("image:") + " : Compose <b>ne regarde pas</b> ton Dockerfile, il télécharge l'image toute faite "
  "(elle aussi construite avec un Dockerfile, écrit par l'équipe nginx).",
  "Nom des conteneurs = <b>projet-service-numéro</b>. Le " + c("-1") + " existe parce qu'un service peut avoir plusieurs copies.",
  c("docker images") + " montre bien deux images distinctes, chacune avec son IMAGE ID.")
BOX("vu", "<b>Tu as écrit</b> " + c("image: nginx:1.31 Alpine") + " <b>dans</b> " + c("jigglypuff-server") + ", à côté de " + c("build") + ".<br/>"
          "1. Mauvais service : nginx est un <b>autre</b> conteneur, il lui faut son propre bloc.<br/>"
          "2. Avec " + c("build") + " + " + c("image") + " dans un même service, Compose construit ton appli et lui donne le nom " + c("image") + ".<br/>"
          "3. Un tag n'a jamais d'espace : " + c("1.31-alpine") + ", comme sur Docker Hub.")
H2("environment ou env_file ?")
CODE('''# Option A (choisie) : directement dans compose.yaml
    environment:
      JIGGLYPUFF: shiny

# Option B : un fichier .env à côté, DÉCLARÉ explicitement
    env_file:
      - .env
# contenu du fichier .env :
# JIGGLYPUFF=shiny''')
BOX("warn", "Option B : le sujet exige de déclarer le fichier avec " + c("env_file") + ". Un " + c(".env") + " seul sert à remplacer "
            "des " + c("${VARIABLES}") + " dans le compose.yaml, mais n'est pas transmis automatiquement aux conteneurs.")
GARDER_ENSEMBLE(80)
H2("Les commandes Compose")
TBL([
    ["Commande", "Effet"],
    [c("docker compose up"), "Build si besoin, crée et démarre tout. Logs des services mélangés, préfixés par leur nom."],
    [c("docker compose up -d"), "Pareil, en arrière-plan."],
    [c("docker compose up --build"), "Force la reconstruction des images (après une modif du Dockerfile ou du code)."],
    [c("docker compose ps"), "Les conteneurs <b>de ce projet</b> seulement."],
    [c("docker compose logs -f"), "Suit les logs de tous les services."],
    [c("docker compose down"), "Arrête et supprime conteneurs + réseau. Les images restent."],
    [c("Ctrl+C"), "Arrête les conteneurs lancés par un " + c("up") + " au premier plan (sans les supprimer)."],
], [56, 118])
H2("Le réseau entre services")
P("Compose met les deux services sur un réseau commun. Depuis le conteneur nginx, " + c("http://jigglypuff-server:3000") + " répondrait : "
  "le nom du service sert de nom de machine. Ici ils sont indépendants, mais c'est le mécanisme du vrai projet Popeye "
  "(une appli qui parle à sa base de données, par exemple).")
H2("Ce qui s'est passé au premier up")
CODE('''Error response from daemon: failed to set up container networking:
driver failed programming external connectivity on endpoint
bootstrap-jigglypuff-server-1 (37096d337edb...):
Bind for 0.0.0.0:8080 failed: port is already allocated''', "Ta sortie (coupée sur plusieurs lignes)")
BOX("vu", "<b>Cause :</b> le conteneur " + c("nginx:1.28") + " de la Step 0 (" + c("-p 8080:80") + ") tournait encore et occupait le port 8080. "
          "nginx-1 avait démarré, jigglypuff-server-1 non.<br/>"
          "<b>Solution :</b> " + c("docker ps") + " → repérer " + c("0.0.0.0:8080->…") + " → " + c("docker stop") + " (+ " + c("rm") + ") → "
          + c("docker compose down") + " → " + c("docker compose up") + ". Résultat : Jigglypuff <b>shiny</b> sur http://localhost:8080.")
TBL([
    ["Question que tu as posée", "Réponse"],
    ["Un conteneur arrêté occupe-t-il encore le port ?", "<b>Non.</b> Le port n'est pris que pendant que le conteneur tourne. " + c("stop") + " suffit à le libérer."],
    ["Faut-il le supprimer ?", "Pas obligatoire, mais il garde son " + c("-p 8080:80") + " : un " + c("docker start") + " futur reprendrait le 8080. " + c("rm") + " = ménage."],
    ["Aurait-il fallu changer le port de jigglypuff ?", "En général c'est une vraie solution (côté <b>hôte</b> seulement : " + c('"8081:3000"') + "). Ici non : le sujet impose 8080."],
], [62, 112])
NEW()

# ================================================================ FICHE 9 : VALIDATION
H1("9", "Validation, pièges de la journée, refaire de A à Z")
DEFS(
    ["<b>Validation</b>", "Pas d'autograder pour ce bootstrap : la validation est le résultat visible dans le navigateur."],
    [c("docker system prune"), "Nettoie conteneurs arrêtés, réseaux inutilisés et cache. À utiliser avec prudence."],
)
H2("Ce qui a été validé")
TBL([
    ["Étape", "Vérification", "Résultat"],
    ["Installation", c("docker run hello-world"), "« Hello from Docker! »"],
    ["Step 0 (1 à 10)", "Les 10 commandes trouvées", "Toutes trouvées (avec corrections)"],
    ["Step 1", "http://localhost:3000", "Jigglypuff regular affiché"],
    ["Step 2", "http://localhost:8080", "Jigglypuff <b>shiny</b> affiché"],
    ["Step 2", "http://localhost:5000", "nginx démarré (logs " + c("nginx/1.31.10") + ") ; page non confirmée explicitement"],
    ["Git", c("git status"), "Fichiers de " + c("bootstrap/") + " pas encore commités (aucun commit sur " + c("main") + ")"],
], [34, 58, 82])
H2("Les erreurs rencontrées aujourd'hui")
TBL([
    ["Symptôme", "Cause", "Solution"],
    [c("Command 'docker' not found"), "Docker pas installé", "Dépôt officiel + " + c("docker-ce") + " (fiche 2)"],
    [c("permission denied … docker.sock"), "Groupe " + c("docker") + " pas pris en compte dans la session", c("newgrp docker") + " ou " + c("wsl --shutdown")],
    [c("docker image") + " affiche l'aide", "Commande de gestion sans sous-commande", c("docker image ls") + " / " + c("docker images")],
    [c("No such container: nginx"), "Nom d'<b>image</b> donné au lieu du nom de <b>conteneur</b>", "Nom ou ID depuis " + c("docker ps")],
    [c("-p") + " ignoré", "Options placées <b>après</b> l'image", c("docker run [OPTIONS] IMAGE")],
    ["Page inaccessible", "Ports inversés (" + c("80:8080") + ")", c("HÔTE:CONTENEUR") + " → " + c("8080:80")],
    ["Aucun conteneur lancé", c("pull") + " au lieu de " + c("run"), c("docker run nginx:1.28")],
    [c("Unable to locate package node.js"), "Mauvais nom de paquet", c("nodejs")],
    ["Build bloqué / annulé sur [Y/n]", c("-y") + " manquant", c("apt-get install -y")],
    [c("COPY") + " invalide, " + c("npm ci") + " sans package.json", "Pas de destination, un seul fichier copié", c("COPY . /app")],
    ["WORKDIR absurde", "Chemin de l'hôte dans l'image", c("WORKDIR /app")],
    [c("/bin/sh: [node: not found"), "CMD en JSON invalide", c('CMD ["node", "app.js"]')],
    ["Erreur YAML / service mal nommé", "Squelette recopié avec ses noms d'exemple", "Le nom du service est la clé"],
    ["Mauvaise image pour l'appli", c("image") + " nginx dans le service jigglypuff", "Un bloc par service"],
    [c("invalid reference format"), "Espace dans le tag", c("nginx:1.31-alpine")],
    [c("port is already allocated"), "Ancien conteneur sur 8080", c("docker stop") + " / " + c("rm") + " puis " + c("compose up")],
], [56, 62, 56])
P("Seuls trois messages ont réellement été vus pendant la séance : " + c("Command 'docker' not found") + ", "
  + c("permission denied … docker.sock") + " et " + c("port is already allocated") + ". Les autres erreurs ont été corrigées "
  "avant d'être lancées : leurs messages sont ceux que Docker, apt ou YAML affichent habituellement.")
H2("Refaire toute la journée (antisèche)")
CODE('''# --- Installation (une fois) : voir fiche 2, puis ---
sudo usermod -aG docker $USER        # puis wsl --shutdown (PowerShell)
docker run hello-world

# --- Step 0 : Hands on the rudder ---
docker pull nginx                    # 1
docker images                        # 2  (docker image ls)
docker run nginx                     # 3  (bloque le terminal)
docker ps                            # 4  (autre terminal)
docker stop <nom>                    # 5  nom du CONTENEUR
docker ps -a && docker rm <nom>      # 6  (bonus : docker run --rm nginx)
docker run nginx:1.28                # 7
docker run -d -p 8080:80 nginx:1.28  # 8  → http://localhost:8080
docker exec <nom> date               # 9
docker logs -f <nom>                 # 10
docker stop <nom> && docker rm <nom> # ménage : libère le 8080 !

# --- Step 1 : Dockerfile (voir fiche 5) ---
cd ~/Projet_popeye/T-DOP-501-PAR-5-1-popeye-4/bootstrap
docker build -t jigglypuff .
docker run -d -p 3000:3000 jigglypuff        # → http://localhost:3000 (regular)

# --- Step 2 : compose.yaml (voir fiche 8) ---
docker compose up                    # → :8080 shiny, :5000 nginx
docker compose down''')
GARDER_ENSEMBLE(120)
H2("Testez-vous")
TBL([
    ["Question", "Réponse"],
    ["Quelle différence fondamentale entre une VM et un conteneur ?", "La VM a son propre noyau ; le conteneur partage celui de l'hôte."],
    ["Image ou conteneur : lequel tourne ?", "Le conteneur. L'image est le modèle figé (classe / objet)."],
    ["Pourquoi " + c("docker stop nginx") + " échoue après " + c("docker run nginx") + " ?", c("nginx") + " est l'image ; le conteneur a un nom aléatoire (" + c("docker ps") + ")."],
    ["Comment voir les conteneurs arrêtés ?", c("docker ps -a")],
    ["Que fait " + c("--rm") + " ?", "Supprime le conteneur automatiquement quand il s'arrête."],
    ["Dans " + c("-p 8080:3000") + ", lequel est le port de l'hôte ?", "8080 (toujours HÔTE:CONTENEUR)."],
    ["Pourquoi " + c("docker run nginx -p 8080:80") + " ne publie rien ?", "Ce qui suit l'image est passé au conteneur comme commande."],
    [c("EXPOSE 3000") + " suffit-il pour accéder à l'appli ?", "Non, c'est de la documentation : il faut " + c("-p") + " ou " + c("ports:") + "."],
    [c("WORKDIR") + " désigne un dossier de quelle machine ?", "De l'image. L'image ne connaît pas " + c("/home/yohan") + "."],
    ["Différence " + c("RUN") + " / " + c("CMD") + " ?", c("RUN") + " s'exécute au build ; " + c("CMD") + " au démarrage du conteneur."],
    ["Pourquoi " + c("CMD") + " et pas " + c("ENTRYPOINT") + " ici ?", "Le CMD se remplace : " + c("docker run -it img /bin/bash") + " pour déboguer."],
    [c("npm ci") + " ou " + c("npm install") + " dans un Dockerfile ?", c("npm ci") + " : versions exactes du lockfile, builds reproductibles."],
    ["Que veut dire le " + c(".") + " de " + c("docker build -t x .") + " ?", "Le contexte de build : le dossier dont COPY peut lire les fichiers."],
    [c("build") + " ou " + c("image") + " dans un service Compose ?", c("build") + " = fabriquer avec un Dockerfile ; " + c("image") + " = télécharger une image toute faite."],
    ["Un conteneur arrêté bloque-t-il son port ?", "Non. Mais il le reprendra s'il est relancé avec " + c("docker start") + "."],
], [86, 88])
sources([
    "Sujet : popeye-bootstrap.pdf (Epitech, v2.3)",
    "Install Docker Engine on Ubuntu — https://docs.docker.com/engine/install/ubuntu/",
    "Dockerfile reference (CMD, ENTRYPOINT, EXPOSE, WORKDIR, COPY) — https://docs.docker.com/reference/dockerfile/",
    "Docker Blog, Choosing Between RUN, CMD, and ENTRYPOINT — https://www.docker.com/blog/docker-best-practices-choosing-between-run-cmd-and-entrypoint/",
    "docker container run (-d, -p, --rm, --name) — https://docs.docker.com/reference/cli/docker/container/run/",
    "Compose file reference, services — https://docs.docker.com/reference/compose-file/services/",
    "JetBrains Inspectopedia, Unquoted port mappings (base 60) — https://jetbrains.com/help/inspectopedia/ComposeUnquotedPorts.html",
    "npm ci (documentation npm) — https://docs.npmjs.com/cli/v11/commands/npm-ci",
    "Docker Hub, image officielle nginx — https://hub.docker.com/_/nginx",
])

build(OUT, pied="Popeye · Bootstrap Docker · Fiches de révision",
      titre_pdf="Popeye — Bootstrap Docker — Fiches de révision", sujet="Docker, Dockerfile, Docker Compose")
