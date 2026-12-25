"""Crée les objets : la chambre d'Elias.
Lancer : blender -b --factory-startup -P Blender/chambre_elias.py"""
import math, os, random, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from outils import *

random.seed(22)

X1, X2, Y1, Y2 = 0.1, 3.9, 3.1, 7.5
s = Objet("ChambreElias")
parquet(s, X1, X2, Y1, Y2)
pan(s, True, X1, 1, Y1, Y2, [(4.55, 6.05, 0.9, 2.2)]); pan(s, True, X2, -1, Y1, Y2, [(6, 7, 0, 2.2)])
pan(s, False, Y1, 1, X1, X2, []); pan(s, False, Y2, -1, X1, X2, [])
fenetre(s, True, 0, -1, 4.55, 6.05, 1, "RideauBleu")
s.fini()

o = Objet("ArmoireElias", (0.775, 7.05, 0))
o.boite(-0.6, -0.32, 0, 0.6, 0.33, 0.07, "BoisFonce", 0); o.boite(-0.61, -0.325, 0.06, 0.61, 0.345, 1.96, "BoisFonce"); o.boite(-0.625, -0.345, 1.95, 0.625, 0.35, 2.0, "BoisClair", 0.006)
for a, b, p in ((-0.6, -0.005, -0.05), (0.005, 0.6, 0.05)): o.boite(a, -0.343, 0.09, b, -0.32, 1.93, "BoisClair", 0.005); o.boite(p - 0.008, -0.35, 0.95, p + 0.008, -0.34, 1.12, "MetalFonce", 0.002)
o.fini()

# Lit : tête vers le haut du plan, couette bleue repliée
o = Objet("LitElias", (0.775, 4.225, 0))
o.boite(-0.625, -1.075, 0.06, 0.625, 1.075, 0.26, "BoisClair"); 
for x in (-0.56, 0.56):
    for y in (-1.0, 1.0): o.boite(x - 0.03, y - 0.03, 0, x + 0.03, y + 0.03, 0.08, "BoisFonce", 0)
o.boite(-0.6, -1.05, 0.24, 0.6, 1.05, 0.44, "DrapBlanc", 0.03); o.boite(-0.62, -1.06, 0.3, 0.62, 0.36, 0.5, "CouetteBleue", 0.035); o.boite(-0.622, 0.24, 0.31, 0.622, 0.48, 0.508, "CouetteBleueClair", 0.03)
o.boite(-0.48, 0.58, 0.43, 0.48, 0.97, 0.575, "DrapBlanc", 0.045)
o.boite(-0.4, -0.75, 0.498, 0.1, -0.35, 0.53, "ManteauVert", 0.012, 14)
o.fini()

# Bureau d'Elias, tabouret rangé dessous
o = Objet("BureauElias", (3.125, 3.525, 0))
o.boite(-0.725, -0.375, 0.71, 0.725, 0.375, 0.75, "BoisClair"); o.boite(0.3, -0.34, 0.02, 0.7, 0.33, 0.71, "BoisFonce")
for i in range(3): o.boite(0.315, 0.322, 0.05 + i * 0.22, 0.685, 0.345, 0.255 + i * 0.22, "BoisClair", 0.004); o.boite(0.45, 0.343, 0.15 + i * 0.22, 0.55, 0.352, 0.165 + i * 0.22, "MetalFonce", 0.002)
for y in (-0.33, 0.33): o.boite(-0.7, y - 0.03, 0, -0.64, y + 0.03, 0.71, "BoisFonce")
o.rond(-0.2, 0.1, 0.42, 0.45, 0.17, 0.17, "CouetteBleue", 12)
for a in range(4): o.tube([(-0.2 + 0.1 * math.cos(a * 1.571 + 0.78), 0.1 + 0.1 * math.sin(a * 1.571 + 0.78), 0.43), (-0.2 + 0.15 * math.cos(a * 1.571 + 0.78), 0.1 + 0.15 * math.sin(a * 1.571 + 0.78), 0)], 0.013, "BoisFonce", 5)
o.fini()

o = Objet("EliasObjets")
# Lampe de bureau articulée
x, y, z = 2.62, 3.32, 0.75
o.rond(x, y, z, z + 0.02, 0.07, 0.065, "LivreRouge", 12); o.tube([(x, y, z + 0.02), (x - 0.06, y + 0.02, z + 0.22), (x + 0.06, y + 0.1, z + 0.4)], 0.009, "MetalClair")
abat_jour(o, x + 0.08, y + 0.12, z + 0.31, [(0, 0.075), (0.06, 0.05), (0.11, 0.025)], "LivreRouge"); o.rond(x + 0.08, y + 0.12, z + 0.303, z + 0.312, 0.065, 0.065, "LampePapier", 10)
# Cahiers, tournevis, vieille manette
o.boite(2.95, 3.35, 0.75, 3.2, 3.53, 0.765, "LivreBleu", 0.003, -8); o.boite(2.97, 3.37, 0.765, 3.2, 3.53, 0.775, "Papier", 0, 5); o.tube([(3.02, 3.42, 0.781), (3.15, 3.49, 0.781)], 0.005, "FilRouge", 5)
o.boite(3.42, 3.3, 0.75, 3.7, 3.5, 0.83, "MokaCreme", 0.01, 6); o.boite(3.46, 3.492, 0.77, 3.62, 3.505, 0.785, "PlastiqueNoir", 0, 6)
# Étagère au-dessus du bureau
o.boite(2.45, 3.11, 1.45, 3.8, 3.32, 1.48, "BoisClair", 0.004); livres(o, False, 3.12, 2.5, 3.15, 1.48, 0.24, 0.17); o.boite(3.3, 3.14, 1.48, 3.52, 3.3, 1.62, "MokaOmbre", 0.01); o.rond(3.66, 3.21, 1.48, 1.55, 0.035, 0.05, "TerreCuite", 8)
for a in range(6): c = Vector((3.66, 3.21, 1.55)); d = Vector((math.cos(a * 1.05), math.sin(a * 1.05) * 0.8, 0)); o.faces([c, c + d * 0.05 + Vector((-d.y * 0.02, d.x * 0.02, 0.07)), c + d * 0.09 + Vector((0, 0, 0.12)), c + d * 0.05 + Vector((d.y * 0.02, -d.x * 0.02, 0.07))], [(0, 1, 2, 3)], "Feuille2", True)
# Affiches
for y, z, l, h, m, m2 in ((5.05, 1.55, 0.5, 0.7, "AfficheOrange", "TapisFond"), (4.4, 1.5, 0.38, 0.5, "PhotoBleue", "Papier")):
    o.boite(3.885, y - l / 2, z - h / 2, 3.8915, y + l / 2, z + h / 2, "Papier", 0); o.boite(3.883, y - l / 2 + 0.03, z - h / 2 + 0.03, 3.887, y + l / 2 - 0.03, z + h / 2 - 0.03, m, 0); o.boite(3.881, y - l * 0.18, z - h * 0.18, 3.885, y + l * 0.18, z + h * 0.18, m2, 0, 45, "X")
o.boite(1.9, 7.485, 1.35, 2.7, 7.4915, 1.85, "CartePlan", 0)
for i in range(5): o.boite(1.95 + i * 0.15, 7.482, 1.38, 1.965 + i * 0.15, 7.487, 1.82, "Papier", 0)
for i in range(3): o.boite(1.92, 7.482, 1.45 + i * 0.13, 2.68, 7.487, 1.463 + i * 0.13, "Papier", 0)
# Tapis rond et sac
o.rond(2.45, 5.35, 0.006, 0.016, 0.85, 0.85, "CouetteBleueClair", 20); o.rond(2.45, 5.35, 0.01, 0.0185, 0.74, 0.74, "CouetteBleue", 20)
o.fini()

# Quinze cartes d'anniversaire dans une boîte, sur le lit : une par an, jamais envoyées
o = Objet("CartesElias", (0.95, 4.2, 0.5))
o.boite(-0.17, -0.1, 0.002, 0.17, 0.1, 0.012, "ManteauBleu", 0.002)
for a, b, c, d in ((-0.17, -0.1, 0.17, -0.093), (-0.17, 0.093, 0.17, 0.1), (-0.17, -0.1, -0.163, 0.1), (0.163, -0.1, 0.17, 0.1)): o.boite(a, b, 0.002, c, d, 0.09, "ManteauBleu", 0)
teintes = ("Papier", "DrapBlanc", "Plaid", "Papier", "CouetteRoseClair")
for i in range(12): x = -0.145 + i * 0.026; o.boite(x, -0.085, 0.012, x + 0.004, 0.085, 0.125 + 0.012 * (i % 3), teintes[i % 5], 0, 7, "Y")
for i, (x, y, t) in enumerate(((0.27, 0.06, 20), (0.24, -0.09, -14), (-0.02, -0.21, 8))):
    o.boite(x - 0.08, y - 0.055, 0.003 + i * 0.002, x + 0.08, y + 0.055, 0.006 + i * 0.002, teintes[i], 0, t)
    o.boite(x - 0.02, y - 0.012, 0.0055 + i * 0.002, x + 0.02, y + 0.012, 0.0068 + i * 0.002, ("AfficheOrange", "CouetteBleue", "LivreRouge")[i], 0, t + 45)
o.fini()
# Dessin d'enfant : le quartier vu d'en haut
o = Objet("DessinElias", (2.92, 3.71, 0.75))
o.boite(-0.17, -0.12, 0.001, 0.17, 0.12, 0.003, "DrapBlanc", 0, 4)
for x, y, l, h, m in ((-0.1, 0.05, 0.05, 0.05, "CouetteBleue"), (-0.02, 0.06, 0.04, 0.07, "AfficheOrange"), (0.07, 0.04, 0.06, 0.04, "CouetteBleue"), (-0.09, -0.05, 0.07, 0.04, "AfficheOrange"), (0.04, -0.06, 0.04, 0.05, "LivreVert"), (0.12, -0.04, 0.03, 0.06, "CouetteBleue")): o.boite(x - l / 2, y - h / 2, 0.003, x + l / 2, y + h / 2, 0.004, m, 0, 4)
o.tube([(-0.15, 0, 0.004), (-0.05, 0.005, 0.004), (0.02, -0.005, 0.004), (0.15, 0.01, 0.004)], 0.0022, "FilRouge", 4)
o.tube([(0.0, 0.1, 0.004), (0.015, 0, 0.004), (-0.01, -0.1, 0.004)], 0.0022, "FilRouge", 4)
o.fini()
enregistre("chambre_elias")
