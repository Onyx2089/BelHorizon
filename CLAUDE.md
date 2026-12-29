# Belhorizon : consignes pour Claude Code

Jeu d'infiltration et de hacking à la première personne, low poly, solo, PC. Unity avec URP, C#. Tout le texte visible est en français et rangé à part du code.

## Comment travailler avec Arthur

- Réponses en français, courtes, avec le résultat en premier.
- Toujours utiliser le skill `caveman:caveman` dans ce projet : le lancer au début de chaque conversation, et parler ainsi jusqu'à ce qu'Arthur demande d'arrêter. Le code, les documents et les textes du jeu restent écrits normalement.
- Toute création ou correction 3D (objet, meuble, décor, affiche) passe par le skill `artiste-3d`, même si Arthur ne le nomme pas.
- Toute création ou modification dans le jeu (objet, décor, niveau, code, interface, texte, son, réglage) passe par le skill `maxime` avant d'être montrée à Arthur : contrôle rapide, sur ce qui a changé seulement.
- Une étape à la fois. Ne pas passer à la suivante tant qu'il ne l'a pas validée.
- S'il manque une décision : proposer 2 ou 3 choix (A, B, C), en recommander un, poser une seule question.
- Ne pas inventer de règle de jeu. Ne rien ajouter de ce qui est écrit dans « À ne pas faire ».

## Fichiers

- `docs/Belhorizon - Document de conception.pdf` : histoire, règles, niveaux. Référence pour tout le jeu.
- `docs/Belhorizon - Plans des niveaux.pdf` : salle de test, appartement, rez-de-chaussée, agence.
- `docs/images/` : les mêmes plans en images, 2D et 3D.
- `docs/niveaux/` : chaque niveau tel qu'il est aujourd'hui, en 2D et en 3D. À refaire dès qu'un niveau change, avant de l'envoyer sur GitHub : menu Unity « Belhorizon > Photographier les niveaux », puis `python Blender/plans-niveaux.py`.
- `docs/interface/interface-salle-de-test.html` : maquette jouable du téléphone et de l'ordinateur, à ouvrir dans un navigateur. Référence pour l'apparence et les réponses aux commandes. Ne pas porter son code tel quel.

En cas de désaccord, ce fichier passe avant les PDF, et les PDF avant la maquette.

## Travail en cours

Faire **la salle de test**, puis **l'appartement**. Les autres niveaux sont en pause.

Version prévue : Unity 6.7 LTS, modèle Universal 3D. Vérifier la version réelle dans `ProjectSettings/ProjectVersion.txt`.

Ordre pour la salle de test, chaque étape étant testée puis validée :

1. La pièce, les obstacles et le déplacement (marcher, s'accroupir, regarder).
2. La ronde du garde et sa vision.
3. La caméra et ses deux directions.
4. Le téléphone et `scan`, puis l'ordinateur, le câble et `link`.
5. Le code, la porte et la copie de la clé.
6. L'échec : retour à la sauvegarde en gardant tout.
7. Le distributeur, l'éclairage, puis l'armoire électrique et le badge.

Tout est en cubes gris : aucun asset à acheter pour cette salle.

## Règles du hacking

**Téléphone** : réseau public, sans fil, portée 12 m, utilisable en marchant, une action à la fois. Tenu en main dans le décor. Plan en haut et fiche en dessous, toujours visibles ensemble. Le béton armé bloque son signal.

**Ordinateur** : réseau privé, câble obligatoire (armoire réseau, PC, prise murale). Posé devant Elias, son écran remplit presque toute la vue. Chaque prise ne montre que sa partie du réseau. Plan à gauche, caméra en haut à droite, commandes dessous, fiche en bas.

**`link`** : tapé sur l'ordinateur branché, garde la connexion après débranchement. Le téléphone pilote alors ces appareils sans limite de distance. Icône de maillon. 3 connexions maximum.

**`copy`** : seulement sur l'ordinateur, câble branché sur l'appareil. Une connexion gardée par `link` ne suffit pas.

**Couleurs du plan** : gris = visible mais trop loin, inutilisable. Vert = utilisable. Orange = sélectionné. Appareil secret = invisible. Zone inconnue = pointillés et « zone non cartographiée ». Jamais le garde sur le plan.

**Relations** : `info` donne une liste dans la fiche et un halo autour des appareils reliés. Aucun trait sur le plan.

**Codes** : 3 erreurs bloquent l'appareil un moment, sans alarme.

**Temps** : ralenti à 30 % quand le téléphone ou l'ordinateur est ouvert. Une touche met tout en pause à tout moment. Une option permet la pause automatique à l'ouverture. À prévoir dès le début du code, comme les touches modifiables.

**Échec** : retour à la dernière sauvegarde (entrée du lieu, et chaque branchement par câble). On garde infos, codes, badges, fichiers et connexions. Seuls les gardes et les alertes sont remis à zéro.

**Alerte** : le garde voit Elias et doute, puis le poursuit. L'échec arrive quand il l'attrape, pas quand il le voit. S'il perd Elias avant d'en être sûr, il va vérifier l'endroit. Pendant la poursuite, une porte à code fermée refuse de s'ouvrir, mais une porte ouverte peut être refermée. Le garde entre par une porte ouverte, une porte fermée l'arrête, et il peut toujours ressortir. S'il perd Elias de vue, il cherche autour de lui puis reprend sa ronde. La caméra ne fait pas échouer : elle envoie le garde vérifier. Toujours une indication à l'écran : vu, poursuivi, attrapé.

**Armoire électrique** : sur place seulement, avec un badge de technicien, puis `power off`. Jamais à distance. Coupe lumières et caméras 30 s, un garde vient toujours vérifier, même après une poursuite. Le badge se prend avec une touche (E) et se garde après un échec. La porte à code reste verrouillée pendant la coupure, sur batterie : le réseau ne la commande plus, même avec `link`. Elle s'ouvre et se referme avec son clavier (touche E, code connu), qui ne sert que pendant une coupure. Couleur et icône différentes de l'armoire réseau.

Les commandes se tapent avec autocomplétion ou se choisissent au clic :
`scan`, `light [zone] on/off`, `info [appareil]`, `read [fichier]`, `login [appareil] [code]`, `door [n°] open/close`, `link`, `ring [appareil]`, `copy [fichier]`, `power off`, `cam [n°] off`, `cam [n°] loop`, `alert [zone]`.

Dans le jeu complet, elles se débloquent peu à peu (tableau dans le document de conception). Exception : `ring` s'apprend dans l'appartement, avec l'interphone et la radio, et non à la mission 1. Dans la salle de test, `scan`, `light`, `info`, `login`, `door`, `link`, `ring`, `copy` et `power off` sont disponibles. `cam off` y est une option de test.

## Salle de test : données

Mètres. Origine au coin en bas à gauche du plan 2D, X vers la droite, Z vers le haut, Y = hauteur. Pièce en L dans un rectangle de 16 × 14, murs de 3 m. Le bloc X 9 à 16, Z 7 à 14 est hors du niveau.

Murs intérieurs, de (X ; Z) à (X ; Z) :

- (9 ; 7) à (16 ; 7)
- (9 ; 7) à (9 ; 14)
- (5 ; 10,5) à (9 ; 10,5)
- (5 ; 10,5) à (5 ; 11,6), puis (5 ; 12,8) à (5 ; 14)
- cloison du départ : (13,6 ; 0) à (13,6 ; 2,6)

Entrée dans le mur du bas : X 14,3 à 15,3.

| Élément | Centre X ; Z | Taille X × Z × hauteur |
|---|---|---|
| Bureau, en bas à droite | 10,7 ; 2,0 | 2,2 × 1,4 × 0,85 |
| Bureau, en bas au milieu | 7,1 ; 2,0 | 2,2 × 1,4 × 0,85 |
| Bureau du code | 6,9 ; 5,6 | 2,2 × 1,4 × 0,85 |
| Bureau du badge | 1,95 ; 7,4 | 1,7 × 2,0 × 0,85 |
| Bureau devant l'attente | 6,6 ; 8,6 | 2,0 × 1,2 × 0,85 |
| Cachette, armoire électrique | 13,95 ; 5,45 | 0,7 × 1,7 × 1,1 |
| Cachette, armoire réseau | 2,05 ; 2,6 | 0,7 × 1,6 × 1,1 |
| Armoire réseau ARM-01 | 0,3 ; 2,5 | 0,6 × 1,0 × 1,6 |
| Armoire électrique | 15,7 ; 5,5 | 0,6 × 1,0 × 1,6 |
| Distributeur DIS-01 | 3,9 ; 0,3 | 1,0 × 0,6 × 1,6 |
| Serveur SRV-01 | 8,7 ; 12,2 | 0,6 × 1,2 × 1,6 |
| Éclairage LUM-01 | 8,85 ; 7,7 | 0,3 × 0,6 × 0,95 |
| Placard | 0,35 ; 9,7 | 0,7 × 1,0 × 1,6 |
| Porte P-01 | 5,0 ; 12,2 | 0,2 × 1,2 × 2,2 |
| Caméra CAM-01 | 0,3 ; 13,7 | à 2,6 m de haut |

Départ : (14,8 ; 1,0). Post-it du code **4719** : vers (6,8 ; 5,2). Badge : vers (1,6 ; 7,0), sur le bureau. Meilleure place d'attente, accroupi : (7,6 ; 9,85). Fichier à copier : `cle-01.key`.

Zones d'ombre (X min ; Z min à X max ; Z max) : (5 ; 6,6 à 9 ; 10,5) et (9,4 ; 0 à 13,6 ; 1,2).

Réseaux : public = DIS-01, LUM-01. Privé par ARM-01 = CAM-01, P-01. Privé par SRV-01 = la clé.

| Réglage | Valeur de départ |
|---|---|
| Garde : ronde aller-retour | (12,6 ; 3,8), (4,2 ; 3,8), (4,2 ; 10) |
| Garde : vitesse, pause | 1,5 m/s, 5 s à chaque bout, en regardant à gauche puis à droite (45°) |
| Garde : vision | 7 m, 70° |
| Garde : sûr d'avoir vu Elias | 1,5 s de loin, 0,5 s à 2 m |
| Garde : vérification | 2 m/s, puis 3 s à regarder autour |
| Caméra : appelle le garde | Elias vu 1 s |
| Garde : poursuite | 3,5 m/s, attrape à 1 m |
| Garde : abandon | 5 s sans voir Elias, puis 3 s à regarder autour |
| Elias : debout, accroupi | 3 m/s, 1,5 m/s |
| Caméra : vision | 9 m, 40° |
| Caméra : directions (rotation Y dans Unity) | 110° vers la porte, 158° vers le bas |
| Caméra : cycle | 4 s porte, 2 s rotation, 4 s bas, 2 s rotation |
| Porte ouverte par commande | 10 s |
| Lumière éteinte | 15 s |
| Coupure de courant | 30 s |

Ces valeurs doivent être modifiables dans l'Inspector.

À garder vrai : la place d'attente n'est vue ni par la caméra ni par le garde quand Elias est accroupi. Trois réussites possibles : le bon moment, la diversion avec `ring`, la coupure avec `power off`.

## Appartement : données

Repère du **plan complet** (`docs/images/appartement-plan-complet.png`), en mètres. Appartement : X 0 à 13, Z 3 à 12. Plafond à 2,6 m.

| Pièce | X | Z |
|---|---|---|
| Salon | 4 à 9 | 5,4 à 12 |
| Entrée | 4 à 9 | 3 à 5,4 |
| Cuisine | 0 à 4 | 7,6 à 12 |
| Chambre d'Elias | 0 à 4 | 3 à 7,6 |
| Chambre d'Hélène | 9 à 13 | 7 à 12 |
| Salle de bain | 9 à 13 | 3 à 7 |
| Palier et escalier (dehors) | 0,2 à 7,2 | 0,1 à 3 |
| Atelier secret (dehors) | 7,2 à 11,2 | 0,1 à 3 |

| Passage | Position |
|---|---|
| Porte d'entrée | Z = 3, X 5 à 6 |
| Entrée vers salon, ouvert | Z = 5,4, X 5,4 à 7,6 |
| Salon vers cuisine, ouvert | X = 4, Z 9,2 à 10,6 |
| Salle de bain | X = 9, Z 3,9 à 4,9 |
| Chambre d'Elias, verrouillée | X = 4, Z 6 à 7 |
| Chambre d'Hélène, verrouillée jusqu'à la fin de la mission 2 | X = 9, Z 9,4 à 10,4 |
| Fond de la penderie, secret | Z = 3, X 7,6 à 8,6 |

Repères, centres approximatifs : Moka (6,2 ; 11,4), lampe (4,4 ; 5,8), radio (6,35 ; 8,05), interphone (4,4 ; 3,3), téléphone (7,1 ; 11,4), prise réseau (8,6 ; 11,5), mur d'enquête (8,8 ; 7,1), penderie (8,1 ; 3,4), ordinateur dans l'atelier (10,05 ; 1,9), photo avec le code sur la table de la cuisine (2,2 ; 9,1). Le mobilier exact se lit sur l'image.

- L'atelier est en béton armé : rien n'y est détectable, et le plan du joueur ne doit jamais laisser deviner qu'il existe.
- Indices : le câble orange qui va de Moka à la penderie, et le signal du téléphone qui tombe à zéro à côté.
- Aucun garde, aucune caméra, aucune limite de temps.
- Le parcours en 10 étapes est dans le PDF des plans.
- Alignement avec le rez-de-chaussée : l'origine de ce plan se place à X = 2,3, Z = 4,9, Y = 3 dans le repère du rez-de-chaussée. Une seule scène pour les deux.

## Style

- Low poly : nuit bleutée, béton clair, lumières chaudes. Orange = habitants, blanc froid = Altéa, vert = piratable, rouge = verrouillé. Toujours doubler la couleur d'une icône ou d'une forme.
- **Objets : toujours au bruit de Perlin et à facettes**, jamais lisses. Le bruit sert aux bosses et aux nuances de couleur de chaque facette (outils communs : `Blender/perlin.py`).
- **Toujours 2 propositions, A et B**, pour chaque nouvel objet ou objet refait. Les montrer en photos Blender, et attendre le choix d'Arthur avant d'importer dans Unity.
- Interface : nuit `#07112a`, plan `#0b1a3e`, fiche `#11244f`, traits `#a9c3f2`, texte `#eef3ff`, vert `#5fe39a`, orange `#ff9a45`, rouge `#ff6f61`, gris `#7484a8`.
- Moka est au masculin : une vieille tour crème jaunie, écran orange, étiquette manuscrite, textes courts.

## À ne pas faire

- Pas de système de « rustines » : l'usure est seulement dans le décor.
- Pas de dialogues avec des habitants, pas de combat, pas de boutique, pas d'arbre de compétences.
- Pas d'armoire électrique à distance.
- Pas d'achat ni d'import d'asset sans l'accord d'Arthur.

## Pas encore décidé

La touche de pause, la durée de blocage après 3 erreurs (la maquette utilise 15 s), la durée de `cam off` (10 s dans la maquette), les sons, les textes, le mobilier exact de l'appartement, l'entrée de la galerie marchande.
