"""Crée les objets : la salle de bain.
Lancer : blender -b --factory-startup -P Blender/salle_de_bain.py"""
import math, os, random, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from outils import *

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

# Porte ouverte à plat contre le mur
o = Objet("PorteBain", (9.155, 5.46, 0))
o.boite(-0.02, -0.47, 0.012, 0.02, 0.47, 2.16, "MeubleCuisine", 0.006)
for z1, z2 in ((0.16, 0.92), (1.1, 2.0)): o.boite(0.016, -0.35, z1, 0.026, 0.35, z2, "BoisClair", 0.004); o.boite(0.02, -0.31, z1 + 0.04, 0.032, 0.31, z2 - 0.04, "MeubleCuisine", 0.006)
o.boite(0.018, 0.37, 0.93, 0.03, 0.43, 1.12, "MetalClair", 0.004); o.tube([(0.028, 0.4, 1.05), (0.07, 0.4, 1.05), (0.07, 0.29, 1.05)], 0.01, "MetalClair")
o.fini()

o = Objet("Lavabo", (12.5, 5.65, 0))
o.boite(-0.28, -0.42, 0.06, 0.34, 0.42, 0.7, "MeubleCuisine"); o.boite(-0.24, -0.38, 0, 0.33, 0.38, 0.06, "MetalFonce", 0)
for a, b, p in ((-0.41, -0.005, -0.05), (0.005, 0.41, 0.05)): o.boite(-0.295, a, 0.08, -0.275, b, 0.68, "MeubleCuisine", 0.004); o.boite(-0.307, p - 0.007, 0.5, -0.294, p + 0.007, 0.62, "Cuivre", 0.002)
for x1, y1, x2, y2 in ((-0.35, -0.45, -0.24, 0.45), (0.17, -0.45, 0.35, 0.45), (-0.24, -0.45, 0.17, -0.32), (-0.24, 0.32, 0.17, 0.45)): o.boite(x1, y1, 0.7, x2, y2, 0.82, "Email", 0.006)
o.boite(-0.26, -0.34, 0.7, 0.19, 0.34, 0.725, "Email", 0); o.rond(-0.03, 0, 0.724, 0.729, 0.025, 0.025, "MetalClair", 10)
o.tube([(0.24, 0, 0.82), (0.24, 0, 0.84), (0.13, 0, 0.84), (0.06, 0, 0.825)], 0.011, "MetalClair", 8)
o.fini()

o = Objet("Baignoire", (11.925, 3.625, 0))
for x1, y1, x2, y2 in ((-0.925, -0.475, 0.925, -0.38), (-0.925, 0.37, 0.925, 0.475), (-0.925, -0.4, -0.82, 0.4), (0.8, -0.4, 0.925, 0.4)): o.boite(x1, y1, 0.02, x2, y2, 0.6, "Email", 0.02)
o.boite(-0.84, -0.4, 0.02, 0.82, 0.39, 0.16, "Email", 0); o.rond(0.6, 0, 0.159, 0.164, 0.03, 0.03, "MetalClair", 10)
o.boite(-0.9, -0.46, 0, 0.9, 0.46, 0.04, "MetalFonce", 0)
o.fini()

o = Objet("BainObjets")
# Robinet et douche
o.tube([(12.89, 3.55, 0.78), (12.78, 3.55, 0.78), (12.72, 3.55, 0.74)], 0.014, "MetalClair", 8)
for y in (3.45, 3.65): o.rond(12.86, y, 0.75, 0.81, 0.02, 0.02, "MetalClair", 8)
o.tube([(12.88, 3.55, 0.8), (12.88, 3.55, 2.0), (12.75, 3.55, 2.05), (12.62, 3.55, 2.03)], 0.01, "MetalClair", 6); o.rond(12.62, 3.55, 1.985, 2.02, 0.07, 0.03, "MetalClair", 12)
# Rideau de douche, tiré vers la tête
o.tube([(11.0, 4.08, 2.05), (12.89, 4.08, 2.05)], 0.011, "MetalClair")
n = 11; haut = [(11.02 + 0.55 * i / n, 4.06 + (0.05 if i % 2 else 0), 2.04) for i in range(n + 1)]; bas = [(x, y, 0.62) for x, y, z in haut]
o.faces(haut + bas, [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)], "CarreauVert", True)
# Armoire à miroir et rampe lumineuse
o.boite(12.76, 5.28, 1.4, 12.89, 6.02, 2.0, "MeubleCuisine", 0.005); o.boite(12.752, 5.3, 1.42, 12.762, 5.645, 1.98, "Miroir", 0.002); o.boite(12.752, 5.655, 1.42, 12.762, 6.0, 1.98, "Miroir", 0.002)
o.boite(12.8, 5.35, 2.06, 12.89, 5.95, 2.12, "MetalClair", 0.006); o.boite(12.77, 5.38, 2.065, 12.803, 5.92, 2.115, "LampePapier", 0.006)
# Savon, gobelet et brosses
o.boite(12.68, 5.3, 0.82, 12.78, 5.37, 0.845, "CouetteRoseClair", 0.008); creux(o, 12.74, 5.98, 0.82, 0.91, 0.03, 0.034, "CarreauBleu", ep=0.004)
for d, m in ((-0.01, "LivreRouge"), (0.012, "Coussin")): o.tube([(12.74 + d, 5.98, 0.85), (12.74 + d * 3, 5.98 + d, 1.0)], 0.005, m, 5)
# Serviettes au mur du haut, tapis de bain
o.tube([(10.4, 6.84, 1.45), (11.5, 6.84, 1.45)], 0.01, "MetalClair")
for x in (10.4, 11.5): o.tube([(x, 6.84, 1.45), (x, 6.892, 1.45)], 0.01, "MetalClair")
o.boite(10.5, 6.822, 0.85, 10.92, 6.858, 1.468, "Serviette", 0.012); o.boite(11.02, 6.822, 0.98, 11.4, 6.858, 1.468, "CouetteBleueClair", 0.012)
o.boite(11.35, 4.25, 0.007, 12.3, 4.8, 0.022, "Serviette", 0.004)
for i in range(4): o.boite(11.42, 4.32 + i * 0.13, 0.015, 12.23, 4.35 + i * 0.13, 0.0235, "DrapBlanc", 0)
o.fini()
enregistre("salle_de_bain")
