"""Crée les objets : la chambre d'Hélène.
Lancer : blender -b --factory-startup -P Blender/chambre_helene.py"""
import math, os, random, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from outils import *

random.seed(23)

X1, X2, Y1, Y2 = 9.1, 12.9, 7.1, 11.9
s = Objet("ChambreHelene")
parquet(s, X1, X2, Y1, Y2)
pan(s, True, X1, 1, Y1, Y2, [(9.4, 10.4, 0, 2.2)]); pan(s, True, X2, -1, Y1, Y2, [])
pan(s, False, Y1, 1, X1, X2, []); pan(s, False, Y2, -1, X1, X2, [(10.35, 11.85, 0.9, 2.2)])
fenetre(s, False, 12, 1, 10.35, 11.85, 1, "RideauRose")
s.fini()

o = Objet("Bibliotheque", (9.31, 11.3, 0))
o.boite(-0.19, -0.5, 0, -0.17, 0.5, 1.9, "BoisFonce", 0)
for y in (-0.5, 0.47): o.boite(-0.19, y, 0, 0.19, y + 0.03, 1.9, "BoisClair", 0.004)
for i in range(6):
    z = 0.02 + i * 0.37; o.boite(-0.185, -0.48, z, 0.185, 0.48, min(z + 0.03, 1.9), "BoisClair", 0.003)
    if i < 5: livres(o, True, -0.165, -0.46, 0.46 if i % 2 else 0.2, z + 0.03, 0.27, 0.24)
o.boite(-0.1, 0.24, 0.42, 0.1, 0.42, 0.56, "Paillasson", 0.006); o.rond(0, 0.33, 0.79 + 0.0, 0.93, 0.05, 0.065, "TerreCuite", 8); o.boite(-0.08, 0.25, 1.53, 0.12, 0.42, 1.66, "MokaOmbre", 0.008)
o.fini()

# Lit : tête à droite
o = Objet("LitHelene", (11.925, 10.75, 0))
o.boite(-0.925, -0.75, 0.06, 0.925, 0.75, 0.26, "BoisFonce"); 
for x in (-0.85, 0.85):
    for y in (-0.68, 0.68): o.boite(x - 0.03, y - 0.03, 0, x + 0.03, y + 0.03, 0.08, "BoisFonce", 0)
o.boite(-0.9, -0.725, 0.24, 0.9, 0.725, 0.44, "DrapBlanc", 0.03); o.boite(-0.91, -0.74, 0.3, 0.2, 0.74, 0.5, "CouetteRose", 0.035); o.boite(0.08, -0.742, 0.31, 0.34, 0.742, 0.508, "CouetteRoseClair", 0.03)
for y in (-0.62, 0.04): o.boite(0.43, y, 0.43, 0.82, y + 0.58, 0.575, "DrapBlanc", 0.045)
o.boite(-0.85, -0.746, 0.36, -0.4, 0.746, 0.512, "Plaid", 0.02)
o.fini()

o = Objet("Chevet", (12.475, 9.3, 0))
o.boite(-0.36, -0.38, 0.05, 0.37, 0.38, 0.57, "BoisFonce"); o.boite(-0.375, -0.4, 0.565, 0.375, 0.4, 0.6, "BoisClair", 0.006)
for x in (-0.32, 0.32):
    for y in (-0.34, 0.34): o.boite(x - 0.02, y - 0.02, 0, x + 0.02, y + 0.02, 0.06, "BoisFonce", 0)
for z in (0.09, 0.33): o.boite(-0.372, -0.35, z, -0.355, 0.35, z + 0.22, "BoisClair", 0.004); o.boite(-0.375, -0.06, z + 0.1, -0.37, 0.06, z + 0.115, "Cuivre", 0)
o.fini()

o = Objet("CommodeHelene", (10.2, 7.425, 0))
o.boite(-0.78, -0.26, 0.06, 0.78, 0.25, 0.86, "BoisFonce"); o.boite(-0.8, -0.275, 0.86, 0.8, 0.275, 0.9, "BoisClair", 0.006)
for x in (-0.72, 0.72):
    for y in (-0.21, 0.21): o.boite(x - 0.025, y - 0.025, 0, x + 0.025, y + 0.025, 0.07, "BoisFonce", 0)
for i in range(3):
    for a, b in ((-0.76, -0.01), (0.01, 0.76)): z = 0.08 + i * 0.26; o.boite(a, 0.242, z, b, 0.262, z + 0.245, "BoisClair", 0.004); o.boite((a + b) / 2 - 0.05, 0.26, z + 0.12, (a + b) / 2 + 0.05, 0.272, z + 0.135, "Cuivre", 0.002)
o.fini()

o = Objet("HeleneObjets")
# Carnets et lampe sur le chevet
z = 0.6
for l, m, t in ((0.24, "LivreRouge", 4), (0.22, "ManteauOcre", -7), (0.2, "LivreVert", 10)): o.boite(12.2, 9.05, z, 12.2 + l, 9.05 + l * 0.72, z + 0.024, m, 0.004, t); z += 0.0245
o.tube([(12.24, 9.1, z + 0.006), (12.38, 9.17, z + 0.006)], 0.005, "PlastiqueNoir", 5)
o.rond(12.62, 9.5, 0.6, 0.62, 0.07, 0.065, "BoisFonce", 10); o.rond(12.62, 9.5, 0.62, 0.74, 0.02, 0.02, "BoisFonce", 8); abat_jour(o, 12.62, 9.5, 0.72, [(0, 0.12), (0.2, 0.085)])
# Miroir, photo de famille, vase et boîte sur la commode
o.boite(9.85, 7.11, 1.1, 10.55, 7.135, 2.0, "BoisClair", 0.006); o.boite(9.89, 7.13, 1.14, 10.51, 7.139, 1.96, "Miroir", 0)
o.boite(9.55, 7.35, 0.9, 9.75, 7.365, 1.08, "BoisFonce", 0.003, -10, "X"); o.boite(9.57, 7.36, 0.92, 9.73, 7.371, 1.06, "PhotoGrise", 0, -10, "X")
creux(o, 10.8, 7.4, 0.9, 1.08, 0.04, 0.06, "CarreauVert", n=10)
for a in range(5): c = Vector((10.8, 7.4, 1.05)); d = Vector((math.cos(a * 1.26), math.sin(a * 1.26), 0)); o.tube([c, c + d * 0.07 + Vector((0, 0, 0.2))], 0.004, "Feuille1", 4); abat_jour(o, *(c + d * 0.07 + Vector((0, 0, 0.19))), [(0, 0.01), (0.02, 0.028), (0.045, 0.012)], "Coussin" if a % 2 else "CouetteRoseClair", 6)
o.boite(10.2, 7.3, 0.9, 10.45, 7.48, 0.98, "ManteauOcre", 0.008, 6)
# Tableau et tapis
o.boite(12.87, 10.3, 1.35, 12.8915, 11.2, 1.95, "BoisFonce", 0.004); o.boite(12.866, 10.34, 1.39, 12.873, 11.16, 1.91, "CartePlan", 0); o.boite(12.863, 10.34, 1.39, 12.868, 11.16, 1.6, "TapisFond", 0); o.boite(12.861, 10.85, 1.7, 12.867, 10.97, 1.82, "Coussin", 0, 45, "X")
o.boite(9.75, 8.1, 0.006, 11.75, 9.6, 0.014, "Plaid", 0); o.boite(9.85, 8.2, 0.01, 11.65, 9.5, 0.017, "CouetteRose", 0)
for y in (8.45, 9.25): o.boite(9.85, y - 0.02, 0.012, 11.65, y + 0.02, 0.0185, "Plaid", 0)
o.fini()
enregistre("chambre_helene")
