# Suivi de Belhorizon

Mis à jour : 27 décembre 2026. Tenu par la commande `/producteur`.

« Validé » veut dire : Arthur l'a dit. Une chose finie mais pas essayée par lui reste dans « À valider ».

## Le cap

**La démo (V1)** : l'appartement et l'agence Altéa, complets, à faire tester par de vrais joueurs.
Le reste du jeu (galerie marchande, sous-sols, tour Altéa, Cœur) vient après.

| Partie de la démo | État |
|---|---|
| Salle de test | Validée |
| Appartement | Validé, quelques restes (voir « Plus tard ») |
| Rez-de-chaussée et palier | Validés, sauf chaîne, ascenseur et sons |
| Agence : plan C, garde, caméra, difficulté | Validés |
| Agence : objets et décoration | Validés, dans Unity. Reste la façade |
| Agence : textes et histoire du chef | Pas commencé |
| Apparence du garde | Pas commencé |
| Musique et sons d'ambiance | Pas commencé |
| Test par de vrais joueurs | Pas commencé |

## En cours (repris le 26 décembre)

Objets et décoration de l'agence, pièce par pièce, deux dessins A et B.

| Pièce | État |
|---|---|
| 1. Accueil | Choisi : panneau A, banquette B, plante B, décor A |
| 2. Bureaux | Choisi : cloisons A, bureau A avec bacs « À LIRE » et « LU », armoire réseau A, murs B |
| 3. Archives et pause | Choisi : étagère A, machine à café A sans « CAF-01 », murs de la pause A, murs des archives A, meuble de la pause A (comptoir) |
| 4. Chef et serveur | Choisi : bureau du chef A, placard du chef A, serveur A. murs du chef A, murs du serveur B |
| 5. Façade, sols, murs et lumière | En cours : sol B et habillage des murs B choisis (fresque de Belhorizon la nuit). Lumière B choisie. Tout est dans Unity et validé. Reste la façade |
| Mise dans Unity | Objets des pièces 1 à 4 validés par Arthur dans Unity. Murs du chef et du serveur, sol, fresque et lumière ajoutés et validés le 27 décembre |

Petites corrections faites pour la pièce 3 et relues en photo : petits mots plus épais, affiche orange moins tachetée.

## À valider par Arthur (déjà dans Unity)

- Chaîne de la grille du palier
- Grand ascenseur, avec des feuilles différentes par étage
- Nouveaux sons (vrais bruits)
- À confirmer : hotte, four et début du jeu par le hall. Ils sont dans le jeu, mais sa validation n'est pas notée.

## Décisions qui attendent Arthur

| Décision | Bloque quoi |
|---|---|
| Nom et histoire du chef d'agence | Ses textes, et une partie du décor de son bureau |
| Compte Mixamo, à créer par Arthur | Les animations du garde |
| Refermer la porte d'Hélène | La fin de l'appartement |
| Histoire du chef de la sécurité (mission 2) : A le registre, B le numéro d'Hélène, C l'ordre | Les textes de la galerie, après la démo |

Les petits réglages pas encore décidés sont dans `CLAUDE.md`, « Pas encore décidé ».

## Risques

- **Taille du jeu** : trois missions et le Cœur restent à faire. Finir la démo avant d'ajouter des idées.

## Plus tard

- Corrections de l'histoire, remises à plus tard par Arthur le 26 décembre (pistes de `/scenariste`, rien de décidé) :
  1. La cassette d'Hélène contredit la fin : elle dit aller au Cœur, alors qu'elle n'y est jamais allée. Texte proposé : « Elias. Si tu écoutes ça, je ne suis pas rentrée. / Le réseau ferme le quartier, et personne ne m'écoute. / Ce que je dois te dire est au Cœur. Pas ici : Altéa pourrait l'entendre. / Il te faut quatre clés. Altéa en garde une dans chaque zone. / Commence par l'agence. »
  2. L'agence n'apprend rien de nouveau. Piste : les plaintes arrivent toujours avant les fermetures.
  3. Le départ d'Elias à 17 ans n'est pas expliqué. Piste : une dispute avec Hélène, protéger les gens ou les laisser libres.
- Lampe visible pour le tableau d'enquête (A et B)
- Anciens objets de l'appartement : tapis d'Elias et d'Hélène, paillasson, torchon, meuble miroir
- Plus de décoration murale, murs et croquis de l'atelier
- Crédits : spookymodem (obligatoire), Joseph Sardin / LaSonothèque (apprécié)
- Vérifier que le titre « Belhorizon » est libre : Steam, itch.io, INPI
- Nouvelles commandes demandées : tests, sons. Contenu à décider avec Arthur avant de créer quoi que ce soit
- Relecteur d'images séparé : prochain agent possible (`/artiste-3d` relit déjà ses propres photos)
- Niveau bonus procédural : seulement si Arthur le demande

## Images des niveaux

Dernière version de chaque niveau, en 2D et en 3D : `docs/niveaux/`. À refaire dès qu'un niveau change.

| Niveau | Images à jour du |
|---|---|
| Salle de test | 27 décembre 2026 |
| Appartement, palier et atelier | 27 décembre 2026 |
| Rez-de-chaussée | 27 décembre 2026 |
| Agence | 27 décembre 2026 |

## Dessins de l'agence

Code : `Blender/propositions/` (age1 accueil, age2 bureaux, age3 archives et pause, age4 chef et serveur, age5 sol, murs et lumière). Export pour Unity : `Blender/agence.py`. Planches A et B : `docs/propositions/agence/`.

## Galerie marchande (mission 2) : plan B choisi

Choix d'Arthur le 27 décembre 2026 : plan B, « La place » (`docs/propositions/galerie-plan-B.png`). Pas de construction en cubes gris pour l'instant, à sa demande. Toutes les mesures exactes : `Blender/propositions/galerie/plans.py`, fonction `B_`.

Mètres, origine en bas à gauche, X à droite, Z vers le haut. Niveau de 24 × 17, une mezzanine tout autour du vide de la place (X 6 à 18, Z 5 à 12).

| Élément | Étage | Place X ; Z |
|---|---|---|
| Entrée, puis entrée de service | Rez-de-chaussée | (11,5 ; 0) et (24 ; 14,5) |
| Kiosque, 3 × 2,2 | Rez-de-chaussée | (12 ; 8,5) |
| Badge, chez le fleuriste | Rez-de-chaussée | (1 ; 3,6) |
| Armoire électrique, local technique | Rez-de-chaussée | (23,6 ; 8,2) |
| Armoire réseau, librairie | Rez-de-chaussée | (12,5 ; 16,5) |
| Distributeur, puis radio | Rez-de-chaussée | (18,6 ; 0,6) et (0,5 ; 10,8) |
| Escaliers 1 et 2 | Les deux | coin en haut à gauche, coin en bas à droite |
| Code et PC, bureau du chef | Mezzanine | (23,3 ; 9,6) |
| Porte P-02 du poste de sécurité | Mezzanine | (12 ; 14) |
| Clé à copier | Mezzanine | (16 ; 16,3) |
| Caméra CAM-01, directions 262° et 235° | Mezzanine | (16,7 ; 13,8) |

- Garde 1, rez-de-chaussée : boucle (8 ; 6,4), (8 ; 10,4), (16 ; 10,4), (16 ; 6,4). Arrêts de 7 s en (8 ; 10,4) et (16 ; 6,4). Tour de 30 s.
- Garde 2, mezzanine : aller-retour (19 ; 5,6), (19 ; 13), (10 ; 13). Arrêts de 7 s aux deux bouts. Tour de 36 s.
- Chemin du courant : 122 m. Chemin du réseau : 92 m. Coupure : 10 s de route sur 30.
- Calculé, pas joué. À surveiller à l'essai : les allers-retours, et le passage devant le garde 2 jusqu'à P-02 (possible 30 % du temps debout, attente de 9 s au plus).

## Journal

- 26 décembre 2026 : création du suivi. Agence en pause au milieu de la pièce 3.
- 26 décembre 2026 : dessins de l'agence copiés dans le projet, tout envoyé sur GitHub.
- 26 décembre 2026 : images 2D et 3D de tous les niveaux dans `docs/niveaux`. Sculta examiné : conseil de garder Blender. Arthur veut l'essayer plus tard sur un objet.
- 26 décembre 2026 : plans des niveaux, outil photo et règles envoyés sur GitHub.
- 26 décembre 2026 : essai de Sculta sur la machine à café A, à côté de Blender (`docs/propositions/agence/essai-sculta.jpg`). Machine Blender corrigée : sans « CAF-01 », gobelet entier. Décision d'Arthur : on garde Blender.
- 26 décembre 2026 : commande `/artiste-3d` créée, choix A (elle travaille dans la discussion). Pièce 3 de l'agence reprise avec elle.
- 26 décembre 2026 : murs des archives A et meuble de la pause A choisis. Pièce 3 finie.
- 26 décembre 2026 : commande `/scenariste` créée, pour toute l'histoire du jeu et ses textes. L'histoire validée ira dans `docs/histoire.md`. Pièce 4 de l'agence acceptée par Arthur, pas commencée.
- 26 décembre 2026 : relecture de toute l'histoire. Trois points faibles : la cassette d'Hélène contredit la fin, l'agence n'apprend rien de nouveau, le départ d'Elias n'est jamais expliqué. Corrections remises à plus tard.
- 26 décembre 2026 : bureau et placard du chef choisis par Arthur, tout en A.
- 26 décembre 2026 : serveur de l'agence choisi par Arthur, en A.
- 26 décembre 2026 : à la demande d'Arthur, objets choisis de l'agence mis dans Unity avant de dessiner les derniers murs. Positions, collisions, garde et caméra inchangés.
- 26 décembre 2026 : règle d'Arthur, pour chaque nouvelle commande : proposer le contenu et attendre son accord avant de créer.
- 26 décembre 2026 : agence avec ses objets essayée et validée par Arthur dans Unity. Suite : murs du chef et du serveur.
- 26 décembre 2026 : murs du chef et du serveur dessinés en A et B. Ordre d'Arthur pour la suite : sol, lumière, puis images des niveaux refaites à la fin.
- 26 décembre 2026 : murs du chef A et murs du serveur B choisis par Arthur. Pièce 4 dessinée en entier. Suite : le sol.
- 26 décembre 2026 : sol B choisi par Arthur pour toute l'agence (même granito partout, frise bleu nuit, logo rond à l'accueil). Il demande aussi de refaire la décoration générale des murs, pour une ambiance Altéa partout.
- 26 décembre 2026 : habillage des murs B choisi par Arthur pour toute l'agence : fresque de Belhorizon la nuit tout autour, nom des salles au-dessus des portes. Suite : la lumière.
- 26 décembre 2026 : commande `/level-design` créée, choix C d'Arthur : trois plans A, B et C pour un nouveau niveau, et contrôle d'un niveau déjà fait.
- 26 décembre 2026 : lumière B choisie par Arthur : agence la nuit, tubes suspendus, ligne bleue en haut des murs, lampes de bureau chaudes.
- 27 décembre 2026 : trois plans de la galerie marchande dessinés (`docs/propositions/galerie-plan-A.png`, B et C), en attente du choix d'Arthur. Code et vérification des chemins : `Blender/propositions/galerie/plans.py`. Rien de construit.
- 27 décembre 2026 : murs, sol et lumière de l'agence mis dans Unity, avec les murs du chef et du serveur. Positions, collisions, garde et caméra inchangés. Images 2D et 3D de tous les niveaux refaites.
- 27 décembre 2026 : plan B, « La place », choisi par Arthur pour la galerie marchande. Il ne veut pas de version en cubes gris pour l'instant. Histoire du chef de la sécurité pas encore choisie.
- 27 décembre 2026 : agence de nuit (murs, sol, lumière) validée par Arthur dans Unity. Suite : la façade.
