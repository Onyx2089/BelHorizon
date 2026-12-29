"""Crée les objets : l'atelier secret.
Lancer : blender -b --factory-startup -P Blender/atelier.py"""
import math, os, random, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from outils import *
from perlin import *

random.seed(26)

X1, X2, Y1, Y2 = 7.3, 11.1, 0.2, 2.9
MUR = ("BetonSombre", "BetonSombreJoint", "MetalFonce")
s = Objet("Atelier")
carrelage(s, X1, X2, Y1, Y2, 1.2, "BetonSombre", "BetonSombre", "BetonSombreJoint", "BetonSombre")
pan(s, True, X1, 1, Y1, Y2, [], *MUR); pan(s, True, X2, -1, Y1, Y2, [], *MUR); pan(s, False, Y1, 1, X1, X2, [], *MUR); pan(s, False, Y2, -1, X1, X2, [(7.6, 8.6, 0, 2.2)], *MUR)
# Tour du passage secret, caché par la penderie
s.boite(7.6, 2.9, 0, 7.61, 3.1, 2.2, "BetonSombre", 0); s.boite(8.59, 2.9, 0, 8.6, 3.1, 2.2, "BetonSombre", 0); s.boite(7.6, 2.9, 2.19, 8.6, 3.1, 2.2, "BetonSombre", 0); s.boite(7.6, 2.88, 0.0005, 8.6, 3.12, 0.0085, "MetalFonce", 0)
for x in (7.95, 9.15, 10.35):  # trous de coffrage
    for z in (0.65, 1.95): s.rond(x, z, Y1 + E, Y1 + E + 0.0015, 0.018, 0.018, "BetonSombreJoint", 8, "Y")
s.fini()

o = Objet("BureauAtelier", (10.125, 1.9, 0))
o.boite(-0.925, -0.35, 0.7, 0.925, 0.35, 0.75, "BoisClair", 0.006)
for x in (-0.86, 0.86):
    for y in (-0.29, 0.29): o.boite(x - 0.025, y - 0.025, 0, x + 0.025, y + 0.025, 0.7, "MetalFonce", 0.003)
for y in (-0.29, 0.29): o.boite(-0.86, y - 0.015, 0.14, 0.86, y + 0.015, 0.17, "MetalFonce", 0.003)
o.boite(-0.86, -0.3, 0.17, 0.86, 0.3, 0.185, "BoisFonce", 0.003)
o.boite(-0.75, -0.22, 0.187, -0.3, 0.2, 0.46, "Paillasson", 0.006, 4); o.boite(-0.1, -0.2, 0.187, 0.35, 0.22, 0.42, "MokaCreme", 0.01, -3); o.boite(-0.06, -0.215, 0.25, 0.3, -0.198, 0.28, "MokaOmbre", 0, -3)
o.boite(0.42, -0.2, 0.187, 0.8, 0.18, 0.5, "MetalFonce", 0.01)
o.fini()

# Ordinateur portable, écran relevé, tourné vers le bas du plan
o = Objet("Ordinateur", (10.05, 1.9, 0.75))
o.boite(-0.2, -0.16, 0, 0.2, 0.12, 0.022, "PlastiqueNoir", 0.005)
for l in range(4): o.boite(-0.17, -0.04 + l * 0.033, 0.021, 0.17, -0.013 + l * 0.033, 0.0245, "MetalFonce", 0.001)
o.boite(-0.05, -0.135, 0.021, 0.05, -0.06, 0.0235, "MetalFonce", 0)
h, inc = 0.27, 0.08
def ecran(x1, z1, x2, z2, d, mat):
    p = lambda x, z, e: (x, 0.115 + inc * z / h + e, 0.02 + z)
    o.faces([p(x1, z1, -d), p(x2, z1, -d), p(x2, z2, -d), p(x1, z2, -d), p(x1, z1, 0.008), p(x2, z1, 0.008), p(x2, z2, 0.008), p(x1, z2, 0.008)], [(0, 1, 2, 3), (5, 4, 7, 6), (1, 5, 6, 2), (4, 0, 3, 7), (3, 2, 6, 7), (4, 5, 1, 0)], mat)
ecran(-0.2, 0, 0.2, h, 0.004, "PlastiqueNoir"); ecran(-0.185, 0.018, 0.185, h - 0.015, 0.006, "EcranBleu")
for i, l in enumerate((0.16, 0.24, 0.1, 0.2)): ecran(-0.165, h - 0.06 - i * 0.035, -0.165 + l, h - 0.05 - i * 0.035, 0.0075, "TapisFond")
o.fini()

o = Objet("MeubleAtelier", (7.6, 1.6, 0))
o.boite(-0.19, -0.19, 0.06, 0.19, 0.19, 0.72, "LivreRouge", 0.008); o.boite(-0.2, -0.2, 0.72, 0.2, 0.2, 0.75, "MetalFonce", 0.005)
for x in (-0.15, 0.15):
    for y in (-0.15, 0.15): o.rond(x, y, 0, 0.06, 0.022, 0.022, "PlastiqueNoir", 8)
for i in range(4): z = 0.08 + i * 0.16; o.boite(0.186, -0.175, z, 0.196, 0.175, z + 0.145, "LivreRouge", 0.003); o.boite(0.193, -0.08, z + 0.1, 0.1995, 0.08, z + 0.115, "MetalClair", 0)
o.fini()

o = Objet("AtelierObjets")
# Établi : fer à souder, bobines, carte électronique, lampe
o.boite(9.35, 1.7, 0.75, 9.62, 1.95, 0.757, "Feuille1", 0, 8)
for x, y, m in ((9.42, 1.78, "PlastiqueNoir"), (9.5, 1.85, "PlastiqueNoir"), (9.55, 1.76, "MetalClair"), (9.42, 1.88, "Cuivre")): o.boite(x, y, 0.756, x + 0.045, y + 0.035, 0.768, m, 0.001, 8)
o.boite(9.3, 2.05, 0.75, 9.42, 2.17, 0.81, "MetalFonce", 0.005); o.tube([(9.36, 2.1, 0.8), (9.42, 2.0, 0.86), (9.47, 1.92, 0.9)], 0.009, "LivreRouge"); 
for i, m in enumerate(("CableOrange", "LivreBleu", "LivreVert")): o.rond(10.5 + i * 0.13, 2.13, 0.75, 0.81, 0.05, 0.05, m, 10); o.rond(10.5 + i * 0.13, 2.13, 0.808, 0.813, 0.02, 0.02, "BoisClair", 8)
o.boite(10.5, 1.65, 0.75, 10.72, 1.92, 0.754, "Papier", 0, -6)
# Le carnet d'Hélène, ouvert, est à part (LuCarnet) : Elias le prend en main pour le lire.
# Panneau d'outils sur le mur du bas
o.boite(8.6, 0.209, 1.0, 10.6, 0.226, 1.75, "BoisClair", 0.004)
for i in range(12):
    for j in range(4): o.boite(8.7 + i * 0.16, 0.225, 1.09 + j * 0.18, 8.71 + i * 0.16, 0.2275, 1.1 + j * 0.18, "BoisFonce", 0)
def outil(x, z, l, manche, mat="MetalClair"): o.boite(x - 0.018, 0.227, z - 0.12, x + 0.018, 0.255, z, manche, 0.006); o.boite(x - 0.007, 0.232, z, x + 0.007, 0.246, z + l, mat, 0.002)
for i, (l, m) in enumerate(((0.2, "LivreRouge"), (0.16, "LivreRouge"), (0.22, "Coussin"), (0.13, "Coussin"), (0.18, "LivreBleu"))): outil(8.75 + i * 0.12, 1.4, l, m)
o.boite(9.5, 0.228, 1.25, 9.53, 0.255, 1.6, "BoisFonce", 0.005); o.boite(9.44, 0.228, 1.58, 9.6, 0.265, 1.63, "MetalFonce", 0.005)  # marteau
o.tube([(9.78, 0.242, 1.25), (9.8, 0.242, 1.42), (9.84, 0.242, 1.55)], 0.012, "FilRouge"); o.tube([(9.88, 0.242, 1.25), (9.84, 0.242, 1.42), (9.8, 0.242, 1.55)], 0.012, "FilRouge")
def anneau(cx, cz, r, m, ep): o.tube([(cx + r * math.cos(a * math.pi / 8), 0.245, cz + r * math.sin(a * math.pi / 8)) for a in range(17)], ep, m, 6)
anneau(10.12, 1.45, 0.1, "CableOrange", 0.014); anneau(10.12, 1.45, 0.075, "CableOrange", 0.012); anneau(10.4, 1.42, 0.085, "LivreBleu", 0.012)
# Étagère haute : vieilles machines et boîtes
o.boite(7.5, 0.21, 1.98, 10.9, 0.5, 2.01, "BoisFonce", 0.004)
for x, l, h, m in ((7.6, 0.42, 0.28, "MokaCreme"), (8.1, 0.36, 0.22, "Paillasson"), (8.55, 0.4, 0.3, "Paillasson"), (9.05, 0.34, 0.2, "MetalFonce"), (9.5, 0.45, 0.3, "MokaCreme"), (10.05, 0.34, 0.24, "Paillasson"), (10.45, 0.38, 0.28, "LivreBleu")): o.boite(x, 0.23, 2.01, x + l, 0.47, 2.01 + h, m, 0.008)
for x in (7.6, 9.5): o.boite(x + 0.05, 0.467, 2.08, x + 0.25, 0.474, 2.23, "MokaCadre", 0.002)
# Croquis au mur, au-dessus du bureau
for y, z, m, t in ((1.65, 1.5, "Papier", 3), (1.98, 1.42, "CartePlan", -4), (2.25, 1.55, "Papier", 2)):
    o.boite(11.086, y - 0.12, z - 0.15, 11.091, y + 0.12, z + 0.15, m, 0, t, "X")
    for i in range(4): o.boite(11.0835, y - 0.09, z + 0.08 - i * 0.05, 11.0875, y + (0.09 if i % 2 else 0.03), z + 0.088 - i * 0.05, "Encre", 0, t, "X")
o.fini()

# Carnet d'Hélène, ouvert : un cercle, et quatre clés autour
o = Objet("LuCarnet")
o.boite(10.735, 1.695, 0.75, 11.005, 1.885, 0.757, "LivreRouge", 0.002, 5)
for x in (10.805, 10.935): o.boite(x - 0.061, 1.7, 0.757, x + 0.061, 1.88, 0.764, "Papier", 0.001, 5)
o.tube([(10.935 + 0.022 * math.cos(k * math.pi / 8), 1.8 + 0.022 * math.sin(k * math.pi / 8), 0.7645) for k in range(17)], 0.0016, "FilRouge", 4)
for k in range(4): a = k * math.pi / 2 + 0.8; o.boite(10.935 + 0.043 * math.cos(a) - 0.006, 1.8 + 0.043 * math.sin(a) - 0.006, 0.764, 10.935 + 0.043 * math.cos(a) + 0.006, 1.8 + 0.043 * math.sin(a) + 0.006, 0.7655, "Encre", 0)
for k in range(6): o.boite(10.76, 1.735 + k * 0.022, 0.764, 10.85 - (k % 3) * 0.012, 1.739 + k * 0.022, 0.765, "Encre", 0, 5)
o.fini()

# Fin du câble de Moka : de la penderie à l'établi. Il passe droit dans l'encoche, puis serpente un peu.
o = Objet("CableAtelier")
cable(o, [(8.3, 3.58, 0.02), (8.3, 3.0, 0.024), (8.32, 2.65, 0.02), (8.5, 2.48, 0.02), (8.95, 2.45, 0.02), (9.2, 2.38, 0.03), (9.26, 2.29, 0.2), (9.28, 2.27, 0.68), (9.32, 2.22, 0.775), (9.55, 2.13, 0.765), (9.8, 2.08, 0.765), (9.87, 2.0, 0.767)],
    lambda p: lisse((2.85 - p.y) / 0.25) * lisse((9.15 - p.x) / 0.2), (0.38,))
o.fini()
suspension("SuspensionAtelier", 9.7, 1.75, 1.95)
enregistre("atelier")
