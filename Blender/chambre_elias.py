"""Crée les objets : la chambre d'Elias.
Lancer : blender -b --factory-startup -P Blender/chambre_elias.py"""
import math, os, random, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from outils import *
from elias_objets import *

random.seed(22)

X1, X2, Y1, Y2 = 0.1, 3.9, 3.1, 7.5
s = Objet("ChambreElias")
parquet(s, X1, X2, Y1, Y2)
pan(s, True, X1, 1, Y1, Y2, [(4.55, 6.05, 0.9, 2.2)]); pan(s, True, X2, -1, Y1, Y2, [(6, 7, 0, 2.2)])
pan(s, False, Y1, 1, X1, X2, []); pan(s, False, Y2, -1, X1, X2, [])
def pose(o, f, x, y, z, tour=0):
    d = Objet("t"); f(d); pose_(o, d, TR(x, y, z, tour))
fenetre(s, True, 0, -1, 4.55, 6.05, 1, None); pose(s, rideaux_, 0, 5.3, 0, 90)
s.fini()

o = Objet("ArmoireElias", (0.775, 7.05, 0))
armoire(o)
o.fini()

# Lit : tête vers le haut du plan, couette bleue repliée
o = Objet("LitElias", (0.775, 4.225, 0))
lit(o)
o.fini()

# Bureau d'Elias, tabouret rangé dessous
o = Objet("BureauElias", (3.125, 3.525, 0))
bureau(o); pose(o, tabouretelias, -0.2, 0.1, 0)
o.fini()

o = Objet("EliasObjets")
# Sur le bureau : la lampe, la radio démontée et le cahier
pose(o, lampebureau, 2.62, 3.32, 0.75); pose(o, objetsbureau, 3.3, 3.42, 0.75)
# Étagère au-dessus du bureau
pose(o, etagereelias, 3.125, 3.1, 1.48); pose(o, planteelias, 3.66, 3.205, 1.48, 25)
# Affiches : deux à gauche en entrant, une à droite
pose(o, affichegrande, 3.891, 5.05, 1.55, -90); pose(o, affichepetite, 3.891, 4.4, 1.5, -90); pose(o, affichedroite, 2.3, 7.491, 1.6)
# Tapis rond
o.rond(2.45, 5.35, 0.006, 0.016, 0.85, 0.85, "CouetteBleueClair", 20); o.rond(2.45, 5.35, 0.01, 0.0185, 0.74, 0.74, "CouetteBleue", 20)
o.fini()

# Quinze cartes d'anniversaire sur le lit, huit encore dans leur enveloppe : une par an, jamais envoyées
o = Objet("CartesElias", (0.95, 4.2, 0.5))
lettres(o)
o.fini()
# Dessin d'enfant : le quartier vu d'en haut
o = Objet("DessinElias", (2.92, 3.71, 0.75))
pose(o, dessinelias, 0, 0, 0.0005, 184)
o.fini()
enregistre("chambre_elias")
