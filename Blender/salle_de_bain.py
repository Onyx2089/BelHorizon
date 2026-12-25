"""Crée les objets : la salle de bain.
Lancer : blender -b --factory-startup -P Blender/salle_de_bain.py"""
import math, os, random, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from outils import *
from bain_objets import *

random.seed(24)

X1, X2, Y1, Y2 = 9.1, 12.9, 3.1, 6.9
s = Objet("SalleDeBain")
carrelage(s, X1, X2, Y1, Y2, 0.3, "CarreauVert", "Email", "JointClair")
pan(s, True, X1, 1, Y1, Y2, [(3.9, 4.9, 0, 2.2)]); pan(s, True, X2, -1, Y1, Y2, []); pan(s, False, Y1, 1, X1, X2, []); pan(s, False, Y2, -1, X1, X2, [])
for a, b in ((Y1, 3.84), (4.96, Y2)): faience(s, True, X1, 1, a, b, 0.09, 1.3, "Email", "JointClair")
faience(s, True, X2, -1, Y1, Y2, 0.09, 1.3, "Email", "JointClair"); faience(s, False, Y2, -1, X1, X2, 0.09, 1.3, "Email", "JointClair"); faience(s, False, Y1, 1, X1, X2, 0.09, 1.3, "Email", "JointClair")
for a, b in ((Y1, 3.84), (4.96, Y2)): s.boite(X1, a, 1.3, X1 + 0.018, b, 1.34, "CarreauVert", 0.003)
s.boite(X2 - 0.018, Y1, 1.3, X2, Y2, 1.34, "CarreauVert", 0.003); s.boite(X1, Y2 - 0.018, 1.3, X2, Y2, 1.34, "CarreauVert", 0.003); s.boite(X1, Y1, 1.3, X2, Y1 + 0.018, 1.34, "CarreauVert", 0.003)
s.fini()

def pose(o, f, x, y, z, tour=0): sur(o, f, TR(x, y, z, tour))

# Porte ouverte à plat contre le mur
o = Objet("PorteBain", (9.155, 5.46, 0))
o.boite(-0.02, -0.47, 0.012, 0.02, 0.47, 2.16, "MeubleCuisine", 0.006)
for z1, z2 in ((0.16, 0.92), (1.1, 2.0)): o.boite(0.016, -0.35, z1, 0.026, 0.35, z2, "BoisClair", 0.004); o.boite(0.02, -0.31, z1 + 0.04, 0.032, 0.31, z2 - 0.04, "MeubleCuisine", 0.006)
o.boite(0.018, 0.37, 0.93, 0.03, 0.43, 1.12, "MetalClair", 0.004); o.tube([(0.028, 0.4, 1.05), (0.07, 0.4, 1.05), (0.07, 0.29, 1.05)], 0.01, "MetalClair")
o.fini()

o = Objet("Lavabo", (12.5, 5.65, 0))
pose(o, meublebain, 0, 0, 0, -90); pose(o, lavabo_, 0, 0, 0, -90)
o.fini()

o = Objet("Baignoire", (11.925, 3.625, 0))
baignoire(o)
o.fini()

o = Objet("BainObjets")
# Robinet de la baignoire, douche et rideau
pose(o, robinetbain, 12.885, 3.625, 0.8, -90); pose(o, pomme, 12.885, 3.625, 0.8, -90); pose(o, rideaudouche, 11.0, 4.08, 0)
# Armoire à miroir et rampe lumineuse
o.boite(12.76, 5.28, 1.4, 12.89, 6.02, 2.0, "MeubleCuisine", 0.005); o.boite(12.752, 5.3, 1.42, 12.762, 5.645, 1.98, "Miroir", 0.002); o.boite(12.752, 5.655, 1.42, 12.762, 6.0, 1.98, "Miroir", 0.002)
pose(o, lampebain, 12.885, 5.65, 2.07, -90)
# Robinet du lavabo, savon à droite, gobelet et brosses à gauche
pose(o, robinetlav, 12.76, 5.65, 0.82, -90); pose(o, savonh, 12.73, 5.335, 0.82, -100); pose(o, potdents, 12.74, 5.98, 0.82, -90)
# Serviettes au mur du haut, tapis de bain
pose(o, serviettes, 10.95, 6.885, 1.45); pose(o, tapisbain, 11.825, 4.53, 0.007)
o.fini()
enregistre("salle_de_bain")
