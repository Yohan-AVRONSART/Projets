# J6 — Complément pour Yohan : SIREN des entreprises

## Task05 — Empêcher les doublons d’entreprises

**Delivery :** `backend/schema.sql`, `backend/routes/admin.py`, `backend/seed.sql`, `backend/seed_data.py`, `backend/curl_tests.md`, `docs/contrat_api.md`, et un nouveau script de migration dans `backend/`.

Cette tâche complète tes tâches du J6. Elle ne les remplace pas. Axel prépare le formulaire et le fichier de données ; tu prends la partie back-end.

Le nom et le site web ne suffisent pas à identifier une entreprise. On ajoute son **SIREN**, un identifiant de neuf chiffres attribué à chaque unité légale en France. Source : [INSEE — Numéro Siren](https://www.insee.fr/fr/metadonnees/definition/c2047).

Le contrôle demandé vérifie le format et l’unicité dans notre base. Il ne vérifie pas que le numéro correspond réellement à l’entreprise auprès de l’INSEE.

## Répartition des fichiers

| Yohan | Axel, avec Codex |
| --- | --- |
| Schéma, routes admin et migration | `frontend/src/pages/AdminPage.jsx` |
| `backend/seed.sql` et `backend/seed_data.py` | `backend/data/annonces.json` |
| Contrat API et tests curl | Libellés et messages français du formulaire |

Ne modifie pas le front ni le fichier JSON. Si leur contenu manque pour terminer le remplissage, signale-le à Axel.

## 1. Le champ dans la base

- Ajouter `siren` dans `companies`.
- Le stocker comme **texte**, jamais comme entier : les zéros au début doivent être conservés.
- Un SIREN renseigné contient exactement neuf chiffres de `0` à `9`.
- Ajouter une contrainte d’unicité dans la base, pour empêcher deux insertions simultanées du même SIREN. Une vérification Python seule ne suffit pas.
- Ne pas rendre le nom ou le site web uniques à la place du SIREN.

## 2. Le contrat des routes admin

Ajouter `siren` aux colonnes retournées et aux champs autorisés de `companies`. Le front l’envoie sous forme de chaîne de caractères.

| Cas | Réponse attendue |
| --- | --- |
| `GET /api/admin/companies` ou `GET /api/admin/companies/<id>` | Inclure `siren`, avec `null` pour une ancienne fiche non renseignée |
| `POST /api/admin/companies` avec SIREN valide et disponible | 201, avec la fiche créée et son SIREN |
| SIREN absent, vide ou composé uniquement d’espaces à la création | 400 `{"error": "Missing field: siren"}` |
| SIREN fourni avec un type incorrect, des lettres ou une longueur différente de neuf chiffres | 400 `{"error": "Invalid value"}` |
| SIREN déjà attribué à une autre fiche | 409 `{"error": "Already exists"}` |
| `PATCH /api/admin/companies/<id>` avec nouveau SIREN valide et disponible | 200, avec la fiche mise à jour |
| `PATCH` qui conserve le SIREN de cette même fiche | Ne pas le traiter comme un doublon |

Retirer les espaces au début et à la fin avant la validation. Ne pas convertir un nombre JSON en chaîne : le client doit envoyer une chaîne pour préserver les zéros initiaux.

Un `PATCH` sans champ `siren` conserve sa valeur actuelle. Si le champ est fourni, il doit être valide ; il ne doit pas permettre d’effacer un SIREN déjà renseigné. Les contrôles admin 401/403 restent en place. Les autres tables gardent leurs contrats actuels.

## 3. Préserver la base existante

Préparer un script de migration : un programme qui adapte une base existante sans la réinitialiser.

- Ne pas lancer `init_db.py` sur la base à conserver : le schéma actuel supprime les tables avant de les recréer.
- Conserver les entreprises, leurs identifiants et les relations avec les annonces.
- Ne pas inventer de SIREN pour les anciennes fiches. Elles restent avec `siren = null`, **provisoire**. Les nouvelles créations exigent un SIREN.
- Permettre un deuxième lancement sans ajouter une deuxième colonne, perdre des données ou provoquer une erreur.
- Vérifier la migration sur une copie de la base avant toute utilisation sur la base de travail.

La possibilité de garder `null` concerne les anciennes fiches à compléter. La contrainte d’unicité doit s’appliquer à tous les SIREN renseignés.

## 4. Adapter le remplissage

- Adapter `seed.sql` et `seed_data.py` pour insérer le SIREN des entreprises.
- Les entreprises du jeu de données sont fictives : utiliser uniquement des numéros explicitement présentés comme données de test, sans prétendre qu’ils sont leurs vrais SIREN.
- Axel complète `backend/data/annonces.json`. Tu adaptes sa lecture dans le script, sans modifier le JSON.
- Quand le SIREN est présent, l’utiliser pour retrouver une entreprise déjà enregistrée et éviter les doublons. Garder la correspondance nécessaire aux annonces du JSON, qui référencent encore les entreprises par leur nom.
- Conserver le comportement attendu au J6 : le deuxième lancement ne doit pas insérer les mêmes données une nouvelle fois. Un arrêt explicite et sans nouvelles insertions reste acceptable.
- Conserver les requêtes paramétrées et la transaction de remplissage prévues dans ta Task01.

## 5. Vérifications du soir

Ajouter les cas correspondants dans `backend/curl_tests.md` et documenter `siren` dans `docs/contrat_api.md`.

- [ ] Une création correcte renvoie 201 et le SIREN dans la fiche.
- [ ] Un SIREN absent ou vide renvoie 400 `Missing field: siren`.
- [ ] Un numéro JSON, des lettres, huit chiffres et dix chiffres sont refusés.
- [ ] Une chaîne de neuf chiffres commençant par zéro conserve ce zéro à l’enregistrement et à la lecture.
- [ ] Deux créations avec le même SIREN : la deuxième renvoie 409, sans nouvelle fiche.
- [ ] Une modification vers le SIREN d’une autre entreprise renvoie 409, sans altérer la fiche.
- [ ] Une modification qui conserve son propre SIREN fonctionne.
- [ ] Une modification sans `siren` conserve sa valeur ; une tentative d’effacement est refusée.
- [ ] Les anciennes fiches sans SIREN restent lisibles et peuvent recevoir un SIREN valide.
- [ ] La migration conserve les comptes de lignes, les identifiants et les liens des annonces ; son deuxième lancement ne casse rien.
- [ ] Le remplissage utilise les SIREN fournis et ne crée aucun doublon au deuxième lancement.
- [ ] Les protections 401/403 et les autres tables fonctionnent toujours.

Axel et Codex reliront ces ajouts ce soir. Les tests de la migration et du remplissage doivent se faire sur des copies ou des bases de test, pas en effaçant la base de travail.
