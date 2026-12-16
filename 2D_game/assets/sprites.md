# Sprites du jeu

Quelle image sert à chaque élément du jeu, à chaque état ou stade. La liste des éléments et des stades suit [`regles_du_jeu.md`](../docs/01_cadrage/regles_du_jeu.md) (§6 à §9).

- **Une image par état.** Toutes les images de `assets/`, sauf les planches de la carte, sont des fichiers séparés : la colonne « Zone » vaut donc `—`.
- **La direction utilisée en jeu.** Chaque image existe en plusieurs directions dans son dossier (`east-`, `west-`, `north-`, `south-`, et parfois les diagonales). La table donne celle que le jeu affiche :
  - les ennemis arrivent par la droite et avancent vers la ferme : `west-` ;
  - le fermier, la ferme et l'épouvantail font face aux ennemis : `east-` ;
  - les plantes, le chat et Melda sont vus de face : `south-`.
- **Pack « Équipe » :** image générée par l'équipe avec Pixel Lab, dans `assets/`. Les autres viennent d'un pack listé dans [`licences.md`](licences.md).
- Les assets évoluent encore cette semaine : la table suit.

## Plantes

| Élément | État ou stade | Fichier | Zone (x, y, largeur, hauteur) | Pack |
| --- | --- | --- | --- | --- |
| Carotte | pousse | `assets/vegetables/carrots/south-carrots-seeds.png` | — | Équipe |
| Carotte | mûre | `assets/vegetables/carrots/south-carrots-final.png` | — | Équipe |
| Citrouille | graine | `assets/vegetables/pumpkin/south-pumpkin-seeds.png` | — | Équipe |
| Citrouille | pousse | `assets/vegetables/pumpkin/south-pumpkin-stage1.png` | — | Équipe |
| Citrouille | grande pousse | `assets/vegetables/pumpkin/south-pumpkin-stage2.png` | — | Équipe |
| Citrouille | mûre | `assets/vegetables/pumpkin/south-pumpkin-final.png` | — | Équipe |
| Navet | graine | `assets/vegetables/turnip/south-turnip-seeds.png` | — | Équipe |
| Navet | pousse | `assets/vegetables/turnip/south-turnip-stage1.png` | — | Équipe |
| Navet | mûre | `assets/vegetables/turnip/south-turnip-final.png` | — | Équipe |
| Ail | graine | `assets/vegetables/garlic/south-garlic-seeds.png` | — | Équipe |
| Ail | pousse | `assets/vegetables/garlic/south-garlic-stage1.png` | — | Équipe |
| Ail | mûre | `assets/vegetables/garlic/south-garlic-final.png` | — | Équipe |
| Ronce | graine | `assets/vegetables/brambles/south-brambles-seeds.png` | — | Équipe |
| Ronce | mûre (pique) | `assets/vegetables/brambles/south-brambles-final.png` | — | Équipe |

## Défenses

Une seule image par état, quel que soit le niveau (1 à 3) : aucune image ne distingue les niveaux.

| Élément | État ou stade | Fichier | Zone (x, y, largeur, hauteur) | Pack |
| --- | --- | --- | --- | --- |
| Catapatate | au repos, le jour | `assets/defenses/shooting_potatoes/south-shooting-potatoes-sleep.png` | — | Équipe |
| Catapatate | en garde, la nuit | `assets/defenses/shooting_potatoes/south-shooting-potatoes.png` | — | Équipe |
| Catapatate | tir | `assets/defenses/shooting_potatoes/south-throws-potatoes.png` | — | Équipe |
| Épouvantail boxeur | en garde | `assets/defenses/scarecrow/east-scarecrow.png` | — | Équipe |
| Épouvantail boxeur | bras levé (préparation) | `assets/defenses/scarecrow/east-scarecrow-arm-up.png` | — | Équipe |
| Épouvantail boxeur | coup | `assets/defenses/scarecrow/east-scarecrow-attack.png` | — | Équipe |
| Ronce | — | voir « Plantes » | — | Équipe |

Les catapatates du haut tirent vers le bas (`south-`), celles du bas vers le haut (`north-`, mêmes noms de fichiers).

## Ennemis

| Élément | État ou stade | Fichier | Zone (x, y, largeur, hauteur) | Pack |
| --- | --- | --- | --- | --- |
| Taupe | sous terre | aucune : la taupe est invisible | — | — |
| Taupe | mange une plante (visible) | `assets/hostiles/mole/west-mole-attack.png` | — | Équipe |
| Taupe | sort de terre | `assets/hostiles/mole/west-mole.png` | — | Équipe |
| Chauve-souris | vol, image 1 | `assets/hostiles/bat/west-bat.png` | — | Équipe |
| Chauve-souris | vol, image 2 (ailes baissées) | `assets/hostiles/bat/west-bat-wings-down.png` | — | Équipe |
| Chauve-souris | frappe la ferme | `assets/hostiles/bat/west-bat-attack.png` | — | Équipe |
| Sorcière | marche | `assets/hostiles/witch/west-witch.png` | — | Équipe |
| Sorcière | frappe la ferme | `assets/hostiles/witch/west-witch-attack.png` | — | Équipe |

## Personnages

| Élément | État ou stade | Fichier | Zone (x, y, largeur, hauteur) | Pack |
| --- | --- | --- | --- | --- |
| Fermier (le vieux Garry) | somnole dans son fauteuil | `assets/farmer/east-farmer-rocking-chair.png` | — | Équipe |
| Fermier (le vieux Garry) | respiration, images 1 à 3 | `assets/farmer/farmer_respiration_0.png`, `farmer_respiration_1.png`, `farmer_respiration_2.png` | — | Équipe |
| Fermier (le vieux Garry) | debout | `assets/farmer/east-farmer.png` | — | Équipe |
| Fermier (le vieux Garry) | coup de fourche | `assets/farmer/east-farmer-attack.png` | — | Équipe |
| Chat | assis | `assets/npc/cat/south-cat.png` | — | Équipe |
| Chat | s'enfuit | `assets/npc/cat/west-cat.png` | — | Équipe |
| Chat | bulle « miaou » | à trouver | — | — |
| Melda | parle | `assets/melda/south-melda.png` | — | Équipe |
| Melda | bulle de texte | à trouver | — | — |
| M. Chmunks (cinématiques) | — | `assets/npc/ms-chmunks/south-chmunks.png` | — | Équipe |
| Alexis (cinématiques) | — | `assets/npc/alexis/south-alexis.png` | — | Équipe |
| Hugo (cinématiques) | — | `assets/npc/hugo/south-hugo.png` | — | Équipe |
| Femme du fermier (cinématiques) | fantôme | `assets/npc/wife/south-ghost.png` | — | Équipe |

## Ferme, pièce et urne

| Élément | État ou stade | Fichier | Zone (x, y, largeur, hauteur) | Pack |
| --- | --- | --- | --- | --- |
| Ferme | — | `assets/farm/east-farm.png` | — | Équipe |
| Pièce | — | `assets/interactions/coin.png` | — | Tiny Farm Pack (Vryell) |
| Urne | dans la boutique | `assets/objects/urn/south-urn.png` | — | Équipe |

## Décor

| Élément | État ou stade | Fichier | Zone (x, y, largeur, hauteur) | Pack |
| --- | --- | --- | --- | --- |
| Arbre | — | `assets/trees/cherry-south.png` | — | Équipe |
| Rang de patates | — | `assets/potato_rows/potato-row-south-small.png` | — | Équipe |

## Carte

La carte `assets/maps/map_v1.tmx` dessine ses calques avec 4 planches de tuiles de 16 x 16, rangées dans `assets/maps/assets/`. Chaque planche a son fichier `.tsx` dans `assets/maps/`, et la place de chaque tuile est écrite dans la carte.

| Élément | État ou stade | Fichier | Zone (x, y, largeur, hauteur) | Pack |
| --- | --- | --- | --- | --- |
| Herbe | calque `floor` | `assets/maps/assets/tileset_grass_spring.png` | planche de 48 tuiles (192 x 64) | Farm RPG (Maeve Devs) |
| Terre du champ | calque `farmland` | `assets/maps/assets/farmland_tile.png` | planche de 9 tuiles (48 x 48) | Cute Fantasy RPG (Kenmi) |
| Clôtures | calque `fences` | `assets/maps/assets/fences_copiar.png` | planche de 15 tuiles (48 x 80) | Farm RPG (Maeve Devs) |
| Fleurs et décor | calque `flowers` | `assets/maps/assets/outdoor_decor_free.png` | planche de 84 tuiles (112 x 192) | Cute Fantasy RPG (Kenmi) |

## À trouver

- **Les bulles** : « miaou » du chat et texte de Melda.
- **Facultatif** : une image par niveau de défense, et une image de la ferme abîmée selon ses PV.
