# Suivi de Belhorizon

Mis à jour : 30 décembre 2026. Tenu par la commande `/producteur`.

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
| Agence : objets et décoration | Validés, dans Unity |
| Agence : rue et façade | Façade, objets et effets de nuit posés dans Unity, à valider par Arthur. Sol extérieur à refaire, en A et B |
| Histoire et textes de la démo | Choisis (`docs/histoire.md`). Les sept textes de l'appartement sont dans le jeu, à valider. Le reste (Moka, dessins, agence) attend |
| Apparence du garde | Validé dans Unity. Garde B (gilet clair, casquette souple) : marche, tourne la tête, court et tend la main quand il attrape |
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
| 5. Façade, sols, murs et lumière | En cours : sol B et habillage des murs B choisis (fresque de Belhorizon la nuit). Lumière B choisie. Tout est dans Unity et validé. Façade A, « Altéa neuve », choisie, à mettre dans Unity |
| 6. Dehors | Objets et effets de nuit dans Unity, à valider. À faire : le sol extérieur (trottoir, cour, route), en A et B. Encore en cubes gris : bâtiment de droite, immeubles au loin, clôture du jardin |
| Mise dans Unity | Objets des pièces 1 à 4 validés par Arthur dans Unity. Murs du chef et du serveur, sol, fresque et lumière ajoutés et validés le 27 décembre |

Petites corrections faites pour la pièce 3 et relues en photo : petits mots plus épais, affiche orange moins tachetée.

## Après la rue : l'histoire dans le jeu

Tout est choisi par Arthur et écrit dans `docs/histoire.md`. Ordre prévu :

1. Fait le 29 décembre : sept textes changés dans `fr.txt` (début, règle 7, cartes, cassette, deux phrases du tableau).
2. Journal de Moka : petit changement de code, pour qu'il montre deux fichiers.
3. À dessiner en A et B : traits de taille d'Elias, petit papier du chef, boîte 12 et ses lettres.

Règle 7 : « Dernière ouverture au matin », confirmé par Arthur le 29 décembre 2026.

## À valider par Arthur (déjà dans Unity)

- Chaîne de la grille du palier
- Nouveaux sons (vrais bruits)
- À confirmer : hotte, four et début du jeu par le hall. Ils sont dans le jeu, mais sa validation n'est pas notée.

## Décisions qui attendent Arthur

| Décision | Bloque quoi |
|---|---|
| Refermer la porte d'Hélène | La fin de l'appartement |
| Nom du chef de la sécurité et mots exacts de son registre (mission 2) | Les textes de la galerie, après la démo |

Les petits réglages pas encore décidés sont dans `CLAUDE.md`, « Pas encore décidé ».

## Risques

- **Taille du jeu** : trois missions et le Cœur restent à faire. Finir la démo avant d'ajouter des idées.

## Plus tard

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

Histoire choisie le même jour : « Le kiosque » (`docs/histoire.md`). Le kiosque est un peu penché, et le registre des alarmes est dans le bureau du chef.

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

Hall, 30 décembre 2026 : A et B dessinés dans Blender (`Blender/propositions/hall/`, planches `docs/propositions/galerie/hall.jpg` et `hall-a.jpg`). Arthur a répondu « A » (le vestibule : pierre, voûte, porte bleue à deux battants) avant l'envoi des planches. Validé le même jour sur la planche au propre. Décision d'Arthur : dessiner d'abord tous les magasins (café, jouets, librairie), et envoyer le tout dans Unity à la fin. Textes ajoutés : panneau « FLEURS, CAFÉ, JOUETS, LIVRES, 9 H - 19 H » (l'ouverture à 9 h est inventée). La porte de la boutique y est ouverte, comme sur le plan ; elle est encore fermée dans Unity.

Café, 30 décembre 2026 : A (le bistrot) et B (la brûlerie) dessinés dans Blender (`Blender/propositions/cafe/`, planche `docs/propositions/galerie/cafe.jpg`). **B, la brûlerie, choisi par Arthur.** Comptoir du plan = cachette (dessus à 1,05 m du sol côté cachette), distributeur du plan branché à une prise. Textes ajoutés : « À BOIRE : CAFÉ, CRÈME, CHOCOLAT, THÉ », « CAFÉ RENVERSÉ, CAFÉ OFFERT », « BOISSONS ». Trait noir au pied des encadrements de la place corrigé dans `place.py` (à réexporter avec le reste).

Jouets, 30 décembre 2026 : A (le coffre à jouets) et B (le ciel de papier) dessinés dans Blender (`Blender/propositions/jouets/`, planche `docs/propositions/galerie/jouets.jpg`). **B, le ciel de papier, choisi par Arthur, confirmé sur photo.** Comptoir du plan = cachette, radio du plan piratable et branchée à une prise. Billes et ballons roulés au bas de la pente. Texte ajouté : « TENEZ BIEN VOS BILLES ».

Librairie de la galerie (30 décembre 2026) : deux propositions, planche `docs/propositions/galerie/librairie.jpg`, dessin `Blender/propositions/librairie/`. A, le cabinet de lecture : hauts rayons de bois, échelle, fauteuil rouge, mappemonde roulée en bas de la pente. B, les quais : boîtes vertes de bouquinistes sur un parapet, pavés, Paris peint au mur. Dans les deux : comptoir cachette, armoire réseau branchée, table calée avec des livres. Texte inventé : « LIVRES TOMBÉS : MOITIÉ PRIX ». **A, le cabinet de lecture, choisi par Arthur, confirmé sur photo.** Rien dans Unity. Corrigé au passage : la plaque de la prise de la radio, aux jouets, était cachée dans le bas du mur.

Livraisons de la galerie (30 décembre 2026) : deux propositions, planche `docs/propositions/galerie/livraisons.jpg`, dessin `Blender/propositions/livraisons/`. A, les messageries : brique, plancher, casiers à colis par magasin, tonneaux roulés en bas, chariot attaché au mur par une corde. B, le quai aux rouleaux : fer vert, béton, convoyeur sans moteur où tous les colis ont glissé en bas, transpalette calé, allée jaune au sol. Dans les deux : comptoir cachette, porte de service fermée, balance. Textes inventés : « RIEN DE ROND ICI », « FLEURS », « CAFÉ », « JOUETS », « LIVRES ». **B, le quai aux rouleaux, choisi par Arthur sur photo.** Rien dans Unity. Pour Unity : dessiner la librairie avec `noir=False`, sinon son noir provisoire entre dans les livraisons.

Local technique de la galerie (30 décembre 2026) : deux propositions, planche `docs/propositions/galerie/technique.jpg`, dessin `Blender/propositions/technique/`. A, la chaufferie : brique, chaudière de fonte allumée, tuyaux de cuivre, bac à charbon comme cachette, charbon qui a roulé au bas de la pente. B, l'atelier du technicien : établi, outils, étagère de lanternes, bobines de câble roulées en bas. Dans les deux : armoire électrique jaune, éclair, lecteur de badge. Textes inventés : « CALER LA BROUETTE », « CALER LES BOBINES », « DANGER », « BADGE ». **Choix d'Arthur : le style de A, sans charbon et moins vieux. Chaudière à gaz en tôle émaillée, établi bleu comme cachette, tubes de cuivre roulés en bas, « CALER LES TUBES ». Validé, planche `docs/propositions/galerie/technique-gaz.jpg`. Dans le dessin : `le_local(o, None)`.** Rien dans Unity.

Escaliers 1 et 2 de la galerie (30 décembre 2026) : deux propositions, dessin `Blender/propositions/escaliers/`, planche `docs/propositions/galerie/escaliers.jpg`. Même dessin en miroir dans les deux coins. A, l'escalier de pierre : deux volées droites, palier, rampe de fer. B, le colimaçon de fonte verte. **Choix d'Arthur : le colimaçon de B dans la cage de A (murs de pierre, carreaux clairs à bord bleu, plaque bleue), à confirmer sur photo.** Texte ajouté : « ÉTAGE ». Rien dans Unity. Pour Unity : `les_escaliers(o, None, noir=False)`, `la_place(..., tremie=tremie(None))` pour percer le plancher de l'étage, et une rampe de collision en hélice, avec le dessous bas fermé.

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
- 27 décembre 2026 : histoire de la galerie choisie par Arthur, « Le kiosque ». `docs/histoire.md` créé.
- 27 décembre 2026 : façade remise après le garde, à la demande d'Arthur. Garde dessiné en A et B sur le squelette d'Elias : B choisi, avec le fil de l'écouteur à revoir. Fils corrigés (`docs/propositions/garde/garde-B.jpg`), à valider. Compte Mixamo pas indispensable : la marche peut être faite par le code, comme pour Elias.
- 27 décembre 2026 : histoire de l'agence choisie par Arthur, « La boîte 12 ». Notée dans `docs/histoire.md`, rien dans le jeu.
- 27 décembre 2026 : textes de la boîte 12 choisis par Arthur, version B. Notés dans `docs/histoire.md`. Rien dans Unity pour l'instant, à sa demande.
- 27 décembre 2026 : le chef d'agence reste sans nom, choix d'Arthur. Son histoire et ses textes sont complets sur le papier.
- 27 décembre 2026 : garde B mis dans Unity, dans l'agence et la salle de test, à la place du cube. Bougé par le code (`CorpsGarde.cs`), sans Mixamo. Vision, vitesse, ronde et collisions inchangées. Images des niveaux refaites. À valider par Arthur.
- 27 décembre 2026 : garde validé par Arthur dans Unity. Suite : la façade de l'agence, en A et B.
- 27 décembre 2026 : nouveau texte de la cassette d'Hélène choisi par Arthur, version B, avec deux phrases du tableau d'enquête. Noté dans `docs/histoire.md`, pas encore dans le jeu.
- 27 décembre 2026 : à la demande d'Arthur, l'extérieur de l'agence devient une rue : bâtiment collé à droite, murs invisibles autour de la zone utile, Elias se déplace en voiture. Trois plans dessinés (`docs/propositions/rue-plan-A.png`, B et C), en attente de son choix. Façade remise après. Rien dans Unity.
- 27 décembre 2026 : plan C, « La cour de service », choisi par Arthur pour la rue de l'agence. Mesures (repère de l'agence, façade sur Z = 0) : zone de marche X -0,4 à 17, Z -5 à 0 ; mur de la cour X 8,1 à 8,5, Z -3 à 0 ; portail fermé X 8,5 à 11,4 et mur X 11,4 à 17 sur Z = -5 ; bâtiment de droite X 17 et plus, à partir de Z = -5 ; camionnette X 12,6 à 16,8, Z -4,5 à -2,6 ; poubelles X 14,9 à 16,8, Z -1,1 à -0,2 ; voiture d'Elias X 2,8 à 7, Z -6,9 à -5,1 ; départ (5,6 ; -4,4). Murs invisibles : Z = -5 de X -0,4 à 8,5, et X = -0,4. Rien dans Unity.
- 27 décembre 2026 : départ et retour d'Elias choisis par Arthur, « La porte fermée ». Notés dans `docs/histoire.md`, rien dans le jeu.
- 27 décembre 2026 : trois textes sur le passé d'Elias choisis par Arthur, version B (début, règle 7, cartes). Notés dans `docs/histoire.md`, pas encore dans le jeu.
- 27 décembre 2026 : rue de l'agence construite dans Unity en cubes gris, selon le plan C (`Editor/ConstructeurRue.cs`). Demande d'Arthur : chaque voiture doit être différente. Celle d'Elias est orange, petite et haute ; les autres sont un break, une berline et une voiture à benne. Plus tard, un modèle low poly par voiture, en A et B. L'objectif « Fais le tour » devient « Regarde autour », car on ne peut plus faire le tour. Rien ne change dans l'agence. À valider par Arthur, puis façade en A et B.
- 27 décembre 2026 : trois réponses ajoutées à l'histoire par Arthur : le silence d'Hélène, les quatre clés d'Altéa, la règle 7. Notées dans `docs/histoire.md`. Restent deux textes à écrire pour la démo : la clé du chef de l'agence, et `message.regle`.
- 27 décembre 2026 : textes de la règle 7 (version B) et de la clé du chef (version A) choisis par Arthur. Tous les textes d'histoire de la démo sont dans `docs/histoire.md`, pas encore dans le jeu. À dessiner en A et B : le petit papier du chef et la boîte 12.
- 27 décembre 2026 : Arthur veut attendre la fin de la rue de l'agence avant de mettre les sept textes d'histoire dans `fr.txt`.
- 27 décembre 2026 : rue de l'agence validée par Arthur, avec deux corrections faites : le muret de gauche devient un mur invisible, et le mur entre l'entrée et la porte de service est enlevé, pour voir les deux entrées dès le départ. Départ déplacé à (6,2 ; -4,6). Six tests touchés réussis. Façade en cours, en A et B. Demandes suivantes d'Arthur : objets et décoration du dehors en A et B, puis effets visuels pour l'ambiance de nuit.
- 27 décembre 2026 : ajout à l'histoire, le silence voulu d'Hélène. Pensée du début corrigée : quatorze appels, et non quinze. Notés dans `docs/histoire.md`.
- 27 décembre 2026 : deux ajouts à l'appartement choisis par Arthur, le journal de Moka et les traits de taille d'Elias. Notés dans `docs/histoire.md`. Restent un petit changement de code (deux fichiers sur Moka) et un dessin A et B.
- 27 décembre 2026 : le dessin des traits de taille et le journal de Moka attendent aussi la fin de la rue, à la demande d'Arthur.
- 27 décembre 2026 : façade A, « Altéa neuve », choisie par Arthur, porte de service comprise (`docs/propositions/agence/6-facade.jpg` et `6-service.jpg`, code `Blender/propositions/age6/`). Pas encore dans Unity. Les objets du dehors doivent aller avec ce style.
- 27 décembre 2026 : point du producteur. Tableau de la démo remis à jour, ligne Mixamo enlevée (le garde bouge par le code), histoire rangée dans « Après la rue ». Images des niveaux à jour.
- 27 décembre 2026 : objets de la rue choisis par Arthur : voiture d'Elias B, camionnette A, réverbère A, poubelles B, coin de trottoir A (`docs/propositions/rue-objets/`, code `Blender/propositions/age7/`). Pas encore dans Unity.
- 27 décembre 2026 : trois voitures garées A, portail et mur de la cour A, choisis par Arthur ; poubelles B confirmées. Tous les objets de la rue sont choisis, rien n'est encore dans Unity. Reste à choisir : les effets de nuit.
- 27 décembre 2026 : effets de nuit A et C choisis ensemble par Arthur : brume basse, halo des lampes, papillons, étoiles, feuilles au vent, fenêtres au loin qui s'allument et s'éteignent. Façade, objets et effets en cours d'import dans Unity.
- 27 décembre 2026 : façade, objets et effets de nuit de la rue posés dans Unity, pas encore essayés par Arthur. Images de `docs/niveaux/` à refaire. Demande d'Arthur pour la prochaine fois : refaire aussi le sol de l'extérieur. Arrêt pour ce soir.
- 29 décembre 2026 : commande `/maxime` créée, 16 règles validées par Arthur. Contrôle rapide obligatoire après chaque création ou modification dans le jeu (ajouté dans `CLAUDE.md`), contrôle complet sur demande. Pas encore essayée.
- 29 décembre 2026 : fin de l'appartement débloquée : la porte de l'immeuble dit « Verrouillée par le réseau » et l'indice de Moka envoie au local technique. Le bandeau de Moka passe sous l'objectif quand ils se touchent. Validé par Arthur. Règle ajoutée à `/maxime` à sa demande : chaque appareil électrique est branché à une prise ; objets existants pas encore contrôlés.
- 29 décembre 2026 : contrôle des prises électriques par Maxime, appartement et rez-de-chaussée. Aucune prise de courant dans l'appartement. À brancher : Moka, lampe du salon, lampe de bureau d'Elias, lampe de chevet d'Hélène, boîtier réseau, fer à souder de l'atelier. Radio : à brancher ou à dire sur piles. Rez-de-chaussée : rien à dire. Rien corrigé, Arthur choisit.
- 29 décembre 2026 : radio sur piles, choix d'Arthur, écrit dans sa fiche (`fr.txt`). Prises et fils des six appareils dessinés en A et B (`docs/propositions/prises/`, code `Blender/propositions/prises/`), en attente de son choix. Rien dans Unity.
- 29 décembre 2026 : prises et fils A, « À l'ancienne » (prises rondes en porcelaine, fil noir souple), choisis par Arthur pour les six appareils. Pas encore dans Unity.
- 29 décembre 2026 : prises A à poser dans Unity plus tard. La porte d'Hélène reste ouverte pour l'instant, Arthur la fera refermer quand ce sera finalisé (`heleneFermee = true` dans `ConstructeurReveil.cs`, puis test `La_Chambre_D_Helene_Reste_Verrouillee`, qui échoue d'ici là).
- 29 décembre 2026 : contrôle complet de l'appartement par Maxime, « pas encore prêt ». Points 1, 2, 3, 4, 5 et 10 corrigés à la demande d'Arthur : un but par étape (Moka, téléphone, ordinateur, chambre, puis trois pour la sortie), Elias refuse de sortir avant la fin de l'enquête, sept textes d'histoire dans le jeu, pensée devant la penderie sans téléphone, vibration devant le dressing enlevée, indice de Moka sans commande à taper. Aussi corrigé : la touche « reposer » cachait la fin des longs papiers. Dix tests touchés réussis. À valider par Arthur.
- 29 décembre 2026 : nouvelle lecture des objets, demandée par Arthur : les douze papiers et objets viennent devant la caméra, fond légèrement flou, texte et touche sur une bande bleu nuit en bas. Aucune main pendant la lecture, et main droite immobile sur l'ordinateur, à sa demande. Badge corrigé. Six corrections de Maxime faites : lettres disparues (cause jamais reproduite, police maintenant fixe et surveillée par un test), cadres superposés, indice de Moka dans le local technique, bandeau de Moka sur l'onglet, « P-02 » sur « Chambre d'Elias », phrase sur « Quatre zones ». Textes raccourcis ou écrits pour l'occasion, à relire par Arthur : `indice.brancheRez`, `piece.carnet`, `mot.ascenseur`, `mot.colis`, `mot.lettres`, `mot.cartes`, `mot.carnet`, `mot.dessin`. Scène reconstruite, tests touchés réussis. À valider par Arthur. Images de `docs/niveaux/` pas refaites.
- 29 décembre 2026 : nouveau contrôle complet de Maxime, aucun bloquant. Les trois points gênants corrigés à la demande d'Arthur : l'annonce ne passe plus sur une pensée, une pensée attend la fin d'une lecture, et l'indice de Moka parle de l'ordinateur au deuxième appui tant que la lampe n'est pas essayée. Quatre tests touchés réussis, scène reconstruite. À valider par Arthur. Détails restants, pas corrigés : « E lire » sur le mot de l'ascenseur, titre de la lettre d'Altéa au bord du bandeau, « quatre clés » barré par une ligne, « regarder » et « lire » pour le même geste.
- 29 décembre 2026 : Arthur a essayé et validé l'appartement : lecture des objets devant la caméra, main droite immobile, corrections de Maxime et textes. Restent les quatre détails, les prises A et la porte d'Hélène.
- 29 décembre 2026 : images des quatre niveaux refaites (`docs/niveaux/`), tout le travail sauvegardé sur GitHub à la demande d'Arthur. Décisions : un seul mot pour « regarder » et « lire », les trois autres détails de Maxime sont oubliés, prises A à mettre dans Unity maintenant, puis ascenseur un peu plus gros avec le bouton d'appel dessus.
- 29 décembre 2026 : nouvel ascenseur validé par Arthur sur photo Blender : plus large aux deux étages, bouton d'appel sur sa façade, à droite des portes (`docs/propositions/ascenseur/ascenseur.jpg`). Il est dans Unity avec les prises et les fils A, scène reconstruite : à essayer par Arthur, pas encore sur GitHub. Défaut ancien, sans effet en jeu : la prise réseau et le plan de travail du haut de la cuisine dépassent d'environ 5 cm de leur boîte de collision, donc `Les_Objets_Gardent_Les_Proportions` échoue encore. Images de `docs/niveaux/` à refaire avant le prochain envoi. Le jeu dit maintenant « regarder » partout, plus « lire ».
- Idée d'Arthur (29 décembre 2026) : quelques plantes de plus dans l'appartement, car Hélène les aime (papier peint à feuilles, plantes mortes). Arthur a choisi : une seule encore verte, dans la salle de bain, sous un robinet qui goutte (personne n'est passé pour arroser, la fuite la garde en vie). À dessiner avec les toilettes. Nombre choisi par Arthur : 6 au total, avec celle du salon qui existe déjà. 3 dans la cuisine, 1 dans la chambre d'Hélène (fanées), 1 verte dans la salle de bain. Aucune dans l'entrée. Choix d'Arthur : fuite B, plante verte posée dans le lavabo sous le robinet (il avait d'abord pris A, la baignoire). Hélène : B, pot pendu au plafond. Cuisine : Arthur en veut plus de trois, avec une fenêtre en face du passage (mur X = 0, Z 9,15 à 10,65) ; choix d'Arthur : fenêtre B avec ses cinq plantes, plus les deux plantes des côtés de A (placards, coin au sol), soit sept. Photo réunie validée. Les deux petites plantes vertes déjà en jeu (bibliothèque d'Hélène, étagère à bols de la cuisine) restent vertes, décision d'Arthur. Tout est dans Unity, validé par Arthur le 29 décembre 2026 ; les gouttes sont fixes et sans bruit. Pas encore sur GitHub, images de `docs/niveaux/` à refaire avant.
- Demande d'Arthur (29 décembre 2026) : ajouter des toilettes dans la salle de bain. Choix d'Arthur : B, chasse haute bleue à chaîne. Pas encore dans Unity.
- Demande d'Arthur (29 décembre 2026), pour après, pas commencée : refaire la pièce secrète (l'atelier) au bruit de Perlin et à facettes, comme les autres pièces. D'abord A et B en photos Blender.
- Ordre voulu par Arthur (29 décembre 2026), après l'import des plantes et des toilettes : 1. la pièce secrète ; 2. les immeubles dehors ; 3. une icône de fleur sur les papiers écrits par Hélène, pour que le joueur reconnaisse de qui ils viennent. Précision dictée, à confirmer avec lui (dictée brouillée) : la fleur serait un tampon, et la mission 2 révélerait d'où elle vient. Chaque étape en A et B avant Unity.
- Pièce secrète : choix d'Arthur, tout en A, « l'atelier de réparation » (29 décembre 2026). Dessinée au bruit de Perlin et à facettes (`Blender/atelier.py`, `Blender/atelier_objets.py`) et mise dans Unity, validée par Arthur le 29 décembre 2026. Ordinateur, carnet, page arrachée, câble orange, fer à souder et prise à la même place. Planches et vue Unity dans `docs/propositions/atelier/`.
- Immeubles dehors : choix d'Arthur, B, « les terrasses », surtout pour la grande tour d'Altéa (29 décembre 2026). Dessinés par `Blender/ville.py` et `Blender/ville_objets.py`, mis dans Unity, validés par Arthur le 29 décembre 2026. Retours de Maxime corrigés : plus de vide à gauche depuis le bureau du salon, vue depuis la sortie contrôlée, façades éclaircies car presque noires dans Unity. Planches et vues Unity dans `docs/propositions/ville/`. Suite : le tampon fleur d'Hélène.
- Tampon fleur d'Hélène, deux propositions en photos Blender (29 décembre 2026), encre violette, sur quatre papiers : lettres à Altéa, page arrachée, cartes d'anniversaire, carnet de l'atelier. A : fleur ouverte à cinq pétales. B : cachet rond avec une tulipe. Planches dans `docs/propositions/fleur/`, dessins dans `Blender/propositions/fleur/`. Choix d'Arthur : B, à garder petit. Il veut aussi le vrai tampon, l'objet, à trouver dans la chambre d'Hélène : dessiné en A (poignée de bois, boîte d'encre ronde, papier d'essai) et B (bouchon de liège couché, boîte bleue), posé sur la commode entre le coffret et la photo, planche `docs/propositions/fleur/objet.jpg`. Choix d'Arthur pour l'objet : B. Dessins définitifs dans `Blender/tampon_helene.py` (encre) et `Blender/tampon_objets.py` (objet), encre à une seule taille (2,9 cm) sur tous les papiers. Tout est dans Unity : le tampon se regarde de près avec E, sans texte. Vue : `docs/propositions/fleur/dans-unity.jpg`. Validé par Arthur le 29 décembre 2026. Images de `docs/niveaux/` refaites ce jour-là, avec les prises, l'ascenseur, les plantes, les toilettes et l'atelier.
- Réglé le 30 décembre 2026, choix A « Sa nouvelle vie » (`docs/histoire.md`). Idée d'Arthur du 29 décembre 2026 : Hélène travaille maintenant comme fleuriste, et son lieu de travail est dans la mission 2. Cela expliquerait les plantes, la tulipe du tampon et les fleurs sur les papiers. À voir avec lui : comment cela va avec « Le kiosque », avec Hélène conceptrice du réseau (avant d'être fleuriste ?) et avec son départ hors du quartier.
- 29 décembre 2026 : nouveau contrôle complet de l'appartement par Maxime, après les plantes, l'atelier, la ville et le tampon. Aucun bloquant, « prêt à montrer ». Trois gênants : Hélène n'a pas le même visage sur le badge (cheveux raides) et sur la cassette (cheveux bouclés) ; pommes, poire et pain encore frais après 41 jours ; petite plante verte sur l'étagère de la cuisine, alors qu'une seule plante doit être verte. Trois détails : la tour Altéa a trois formes (fenêtre, affiche, tableau) ; le miroir d'Hélène ressemble à un panneau de bois ; l'heure du téléphone reste à 21:47. Rien n'est corrigé, Arthur choisit. Technique : `Les_Objets_Gardent_Les_Proportions` échoue, avec deux meubles de l'atelier qui dépassent de 2 à 4 cm, en plus de deux anciens.
- 29 décembre 2026 : à la demande d'Arthur, places de stationnement dans la rue de l'agence. Les voitures touchaient déjà le trottoir : c'est la route qui était trop étroite. Elle passe de 6 à 8,2 m : places de 5,5 × 2,2 m contre le trottoir (deux à gauche du portail, deux à droite), puis deux voies de 3 m. Voitures, zone de marche et collisions inchangées. Un test touché réussi. À valider par Arthur (`docs/propositions/rue-objets/places-de-stationnement.jpg`). Sa consigne : la prochaine fois, photos Blender avant Unity. Suite : le sol extérieur, en A et B.
- 29 décembre 2026 : Arthur veut des places « comme à Paris », en photos Blender d'abord. Deux propositions (`Blender/propositions/age8`, planche `docs/propositions/rue-objets/places.jpg`) : A, pointillés blancs et T entre les places ; B, places en pavés, avancées de trottoir en granit et potelets. En attente de son choix. Dans Unity, la route est déjà élargie, avec un cadre blanc simple qui sera remplacé.
- 29 décembre 2026 : places de stationnement B (pavés) choisies par Arthur et posées dans Unity (`RuePlaces.fbx`, `Blender/rue.py`). Il demande ensuite d'enlever le portail de la cour, de mettre le fourgon à l'opposé du muret, donc contre l'agence, et de texturer le reste de l'extérieur. Il choisit B, le vieux Paris : immeubles en pierre à toits de zinc, trottoir usé, cour en pavés, mur de briques et lierre au jardin (`Blender/propositions/age9`, photos dans `docs/propositions/rue-objets/reste-de-la-rue-choix-b.jpg`). La benne passe contre le muret pour laisser la place au fourgon. Pas encore dans Unity.
- 29 décembre 2026 : règle d'Arthur pour l'extérieur : tout ce qui est à Altéa reste un peu high tech, comme l'agence ; tout le reste est en vieux Paris. La cour passe donc des pavés au bitume neuf avec marquage bleu et blanc, et l'agence reçoit un toit (blocs d'air, panneaux solaires) et un côté gauche. Photos : `docs/propositions/rue-objets/rue-altea-et-paris.jpg`. En attente de son accord pour Unity.
- 29 décembre 2026 : rue de l'agence mise dans Unity avec l'accord d'Arthur : sol, jardin, toit, bâtiment de droite et immeubles (`Blender/rue.py`). Portail retiré, un mur invisible ferme l'entrée de la cour ; fourgon contre l'agence, benne contre le muret. Les fenêtres au loin s'allument et s'éteignent toujours (`Modeles/rue-fenetres.txt`). Tests des passages et de la porte automatique réussis. À essayer par Arthur. Avant GitHub : refaire `docs/niveaux/` et `Blender/rue.blend` (lancer `rue.py` en entier).
- 29 décembre 2026 : porte du serveur A (blindée bleu nuit, serrure et cadenas sur le côté) et caméra de l'accueil B (œil rond) choisies par Arthur. Code : `Blender/propositions/age10/age10.py`, planches `docs/propositions/agence/porte-serveur.jpg` et `camera-accueil.jpg`. Pas encore dans Unity : Arthur veut tout envoyer à la fin, avec les étages au-dessus de l'agence, le vide de gauche, la salle du serveur plus remplie, la chaise face au bureau du chef et la brume enlevée au sol.
- 29 décembre 2026 : étages au-dessus de l'agence A (Altéa high tech) choisis par Arthur (`docs/propositions/rue/etages.jpg`). Il demande aussi une porte à l'intérieur de l'agence qui mène en haut, fermée et jamais utilisable, pour la cohérence. À dessiner en A et B.
- 29 décembre 2026 : porte vers l'étage B choisie par Arthur, dans les bureaux, mur du fond, à gauche du bureau des employés. Sur sa demande : sans planches ni papier jaune, et aucun accès par la cour. C'est du décor, le joueur ne peut pas l'utiliser (`docs/propositions/agence/porte-etage-finale.jpg`). Photo finale validée le même jour.
- 29 décembre 2026 : demandes d'Arthur pour l'agence. Salle du serveur : une vraie salle serveur, remplie au milieu et sur les côtés (les choix A et B montrés d'abord étaient trop vides). Bureau du chef : un espace café privé, à dessiner en A et B.
- 29 décembre 2026 : chaise du visiteur B (orange, fixe, à quatre pieds) choisie par Arthur, en face du bureau du chef (`docs/propositions/agence/chaise-chef.jpg`).
- 29 décembre 2026 : salle serveur bien remplie validée par Arthur : 14 baies au milieu et sur les côtés, trois armoires de batteries, chemins de câbles au plafond (`docs/propositions/agence/salle-serveur-pleine.jpg`, dessin `salle_pleine` dans `Blender/propositions/age10/age10.py`). À l'import : vérifier les passages, la vue et le garde.
- 29 décembre 2026 : café privé du chef A choisi par Arthur : buffet, machine, frigo, deux fauteuils, table ronde, affiche « LA PAUSE : sans limite. » (`docs/propositions/agence/cafe-chef.jpg`). Tous les choix sont faits : envoi dans Unity.
- 30 décembre 2026 : tous les derniers choix de l'agence et de la rue sont dans Unity (porte du serveur, caméra, étages, immeubles de gauche, porte « ÉTAGES », salle serveur pleine, chaise du visiteur, café du chef ; brume enlevée). Dix tests de l'agence réussis sur dix. Pas encore essayé par Arthur, pas encore sur GitHub, images de `docs/niveaux/` à refaire.
- 30 décembre 2026 : contrôle complet de l'agence par Maxime, « pas encore prêt », aucun bloquant. Gênants : 1. la boîte 12 est annoncée au mur mais absente, et la fin n'apprend rien sur Hélène ; 2. aucun son pour les pas du garde, les portes et l'alerte, et la machine à café sonne comme un interphone ; 3. seule la machine à café du chef est branchée à une prise ; 4. la porte « ÉTAGES » ne montre pas qu'elle est fermée. Détails : 5. phares allumés sur les voitures garées ; 6. horloges à 10 h 10, téléphone à 21:47 ; 7. sur le serveur, le grand bouton propose `link` au lieu de guider vers la copie ; 8. plafond, téléphone et ordinateur encore lisses. Rien n'est corrigé, Arthur choisit.
- 30 décembre 2026 : réponses d'Arthur au contrôle de Maxime. 1. boîte 12 : oui, lue comme dans l'appartement, l'objet vient devant la caméra et on passe d'une lettre à l'autre ; 2. sons : plus tard ; 3. prises et câbles : oui ; 4. cadenas rouge sur « ÉTAGES », la porte reste du décor ; 5. phares éteints ; 6. horloges à 21 h 47 ; 7. bouton du serveur vers la copie ; 8. plafond, téléphone et ordinateur refaits à facettes. En plus : la mission commence et finit à la voiture d'Elias. Objets d'abord en photos Blender, puis Unity après son choix.
- 30 décembre 2026 : outils d'Elias, choix d'Arthur : téléphone A (coque orange usée, scotch) et ordinateur A (sombre, coins orange). Plafond de l'agence : A aussi (dalles claires, joints fins, bouches d'air). Demande : le tampon fleur d'Hélène sur sa lettre de la boîte 12. Boîte 12 : B, le coffret bleu nuit sur le marchepied orange, à l'entrée des archives, à droite de l'étagère. Nouveaux textes du jeu validés. Pas encore dans Unity.
- 30 décembre 2026 : planches de la suite, dans `docs/propositions/agence/` : `boite12.jpg` (coffret choisi), `lettres.jpg` (cinq papiers, tulipe sur la lettre d'Hélène), `horloges-cadenas.jpg` (21 h 47, cadenas rouge sur « ÉTAGES »). Dessins dans `Blender/propositions/age11/` et `age12/`, import dans `Blender/agence_suite.py`.
- 30 décembre 2026 : tout est dans Unity (agence, appartement et salle de test reconstruits) : boîte 12 et ses cinq papiers lus l'un après l'autre, prises et câbles, cadenas, phares éteints, horloges, plafond, téléphone et ordinateur à facettes, départ et fin à la voiture d'Elias. Défaut trouvé par les tests et corrigé : le mur invisible du trottoir empêchait de monter dans la voiture, donc de finir la mission. Les onze tests touchés passent. Pas encore essayé par Arthur, pas encore sur GitHub, images de `docs/niveaux/` à refaire.
- 30 décembre 2026 : idée d'Arthur, à faire ensuite : quand Elias remonte dans sa voiture avec la clé, écran de chargement, retour à l'appartement, et il donne la clé à Moka. La suite de la scène est à proposer en A, B, C. Rien dans le jeu avant son choix.
- 30 décembre 2026 : retour à l'appartement après la mission 1, choix d'Arthur : A, « La fenêtre » (détails dans `docs/histoire.md`). Restent les textes à choisir, puis la vue de la fenêtre qui s'éteint en photos Blender A et B. Rien dans le jeu.
- 30 décembre 2026 : agence validée par Arthur après les corrections de Maxime (boîte 12, prises, voiture d'Elias). Restent les sons, les images de `docs/niveaux/`, et GitHub avec son accord.
- 30 décembre 2026 : agence envoyée sur GitHub (`d363b2f`), avec les images des niveaux recadrées. Textes du retour à l'appartement : version B.
- 30 décembre 2026 : vue de la fenêtre, choix d'Arthur : galerie B, les arcades (`docs/propositions/ville/galerie-fenetre.jpg`). Il la trouve trop en face : version reculée à 20 m et décalée à gauche, à la place de la petite résidence de brique (`galerie-recul.jpg`), validée par Arthur. À régler : les horloges de l'agence disent 21 h 47, et Moka dit que la galerie ferme d'habitude à 19 h.
- 30 décembre 2026 : pause demandée par Arthur. Retour à l'appartement, à reprendre : rien n'est encore écrit dans le jeu. Ordre prévu : 1. exporter la galerie allumée et éteinte (`Blender/propositions/galerie-fenetre/recul.py`), en gardant la résidence de brique pour la vue de la chambre d'Elias et de la cuisine ; 2. voiture, chargement, arrivée à l'appartement ; 3. clé donnée à Moka, `cam off`, fenêtre, tableau, « à suivre » ; 4. reconstruire les scènes ; 5. tests touchés et contrôle Maxime.
- 30 décembre 2026 : retour à l'appartement après la mission 1 mis dans Unity, essayé et validé par Arthur. Portière, écran de chargement, appartement tel qu'Elias l'a laissé, câble sur Moka, `cam` appris, galerie qui s'éteint, tableau (galerie en orange), « À suivre ». Code : `RetourAppartement.cs`. Textes B, plus quelques textes courts ajoutés, validés avec le reste : « L’appartement », « Range l’ordinateur. », « Regarde par la fenêtre du salon. », « Épingle la galerie sur le tableau du salon. », « Mission 2 : la galerie marchande. », « recommencer depuis le début ». Heure habituelle de fermeture de la galerie : 19 h, gardée par Arthur (horloges de l'agence à 21 h 47 : signalé, choix fait). 
- 30 décembre 2026 : images de `docs/niveaux` refaites. Envoi sur GitHub avec l'accord d'Arthur. Mission 2 commencée.
- 30 décembre 2026 : mission 2, histoire d'Hélène fleuriste, choix A « Sa nouvelle vie ». Arthur veut que la pente du sol se voie vraiment.
- 30 décembre 2026 : mission 2, pente du sol, choix B « La cuvette » : la place et la boutique descendent vers le kiosque. Boutique d'Hélène, choix B : briques, planches de bois, tomettes, meubles qui penchent avec le sol, lampes et pots pendus bien d'aplomb. Photos : `docs/propositions/galerie/boutique.jpg`. Dessin : `Blender/propositions/fleuriste`. Rien dans Unity. La place et le kiosque des photos sont de simples volumes, pas encore dessinés ; le badge du comptoir n'est pas dessiné non plus.
- 30 décembre 2026 : boutique d'Hélène, demande d'Arthur : sept vases et seaux calés avec du carton plié (trois sur le banc, trois sur les caisses, un sur le comptoir). Ils tiennent droit sur des meubles qui penchent, comme dans l'histoire. Photos seulement, à valider.
- 30 décembre 2026 : boutique d'Hélène dans Unity, à la demande d'Arthur : nouvelle scène `Galerie`, une simple visite pour sentir la pente (menu « Belhorizon > Visiter la boutique d'Hélène »). Ni garde, ni mission, ni téléphone. La place et le kiosque sont des volumes simples. La porte du hall est fermée, alors que le plan « La place » montre un passage : à décider avec le reste de la galerie. La scène n'est pas reliée au reste du jeu. Validée par Arthur le 30 décembre 2026. Il la veut dans le niveau 2 : la scène `Galerie` devient ce niveau, la boutique y est déjà à la place du fleuriste du plan B (X 0 à 9, Z 0 à 5). Reste à choisir comment construire le reste.
- 30 décembre 2026 : boutique d'Hélène validée par Arthur, il la veut dans le niveau 2 : la scène `Galerie` devient ce niveau. Il choisit de dessiner la place d'abord. Place et kiosque dessinés en A (passage de pierre, verrière, pavés en cercles, kiosque à journaux vert) et B (halle de brique et de bois, damier, kiosque à confiseries rayé) : `Blender/propositions/place`. « A » reçu pendant les essais, avant l'envoi de la planche : compris comme la place A, à confirmer sur les photos finies. Textes ajoutés pour le décor : JOURNAUX, FLEURS, CAFÉ, LIVRES, JOUETS. Rien dans Unity.
- 30 décembre 2026 : place A confirmée par Arthur sur les photos (`docs/propositions/galerie/place-a.jpg`) et mise dans Unity, scène `Galerie`, autour de la boutique. Validée en jeu par Arthur le même jour. Les pièces pas encore dessinées (hall, café, jouets, librairie, livraisons, local technique) sont fermées par une grille à cadenas, ajoutée en attendant (`GalerieGrilles`), à retirer une par une. Deux tests de marche réussis : descente et retour, tour complet de la place ; le kiosque cache bien. À voir avec le hall : la lumière sous la porte de la boutique alors que le hall est noir. Pas encore vérifié : la ronde et la vue d'un garde sur la pente. Suite : le hall.
- 30 décembre 2026 : tout le rez-de-chaussée de la galerie dans Unity (scène `Galerie`, menu « Belhorizon > Visiter la galerie ») : hall, café, jouets, librairie, livraisons, local technique et les deux colimaçons, en plus de la boutique et de la place. À essayer par Arthur. Ni garde, ni mission. L'étage n'est qu'une esquisse grise, mais on y monte et on en fait le tour. Ce qui arrête Elias est une forme invisible calculée par `Blender/galerie.py` (`GalerieMarche`). Fluidité à regarder en jeu : une lampe à ombre ou plus par pièce. Suite : dessiner l'étage.
- 30 décembre 2026 : rez-de-chaussée de la galerie validé en jeu par Arthur. Il trouve que le niveau rame beaucoup : fluidité à régler, idées proposées.
- 30 décembre 2026 : galerie allégée, à tester par Arthur. Les ombres prenaient presque tout le temps. Trois changements :
  formes d'ombre sans couleurs et découpées (`OmbresDesModeles`), chaque lampe limitée à sa pièce, ombres seulement dans
  la pièce d'Elias et celles à moins de 1,5 m (`OmbresParPiece`). Une image passe de 64–134 ms à 11–28 ms. Les pièces ne sont pas cachées :
  elles coûtent peu. Porte d'Hélène côté hall rangée avec le hall, pour rester éclairée.
