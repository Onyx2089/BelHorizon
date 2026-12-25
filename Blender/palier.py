"""Crée les objets : le palier et l'escalier.
Lancer : blender -b --factory-startup -P Blender/palier.py"""
import math, os, random, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from outils import *

random.seed(25)

X1, X2, Y1, Y2 = 0.3, 7.1, 0.2, 2.9
MUR = ("BetonSombre", "BetonSombreJoint", "MetalFonce")
s = Objet("Palier")
carrelage(s, 3.4, X2, Y1, Y2, 0.6, "BetonSombre", "Marche", "BetonSombreJoint")
s.boite(X1, Y1, H - 0.006, 3.4, Y2, H - 0.001, "Plafond", 0)
pan(s, True, X2, -1, Y1, Y2, [], *MUR); pan(s, True, X1, 1, Y1, Y2, [], *MUR); pan(s, False, Y1, 1, X1, X2, [], *MUR); pan(s, False, Y2, -1, X1, X2, [(5, 6, 0, 2.2)], *MUR)
# Bande peinte à mi-hauteur
def bande(vertical, fixe, vers, a, b, z1=0.09, z2=1.1):
    f1, f2 = sorted((fixe, fixe + vers * (E + 0.003))); g1, g2 = sorted((fixe, fixe + vers * (E + 0.006)))
    if vertical: s.boite(f1, a, z1, f2, b, z2, "PeintureBleue", 0); s.boite(g1, a, z2, g2, b, z2 + 0.03, "Papier", 0)
    else: s.boite(a, f1, z1, b, f2, z2, "PeintureBleue", 0); s.boite(a, g1, z2, b, g2, z2 + 0.03, "Papier", 0)
bande(True, X2, -1, Y1, Y2); bande(False, Y1, 1, 3.4, X2); bande(False, Y2, -1, 3.4, 4.94); bande(False, Y2, -1, 6.06, X2)
# Cage d'escalier, sous le palier
s.boite(X1, Y1, -3, X1 + E, Y2, 0, "BetonSombre", 0); s.boite(X1, Y1, -3, 4.4, Y1 + E, 0, "BetonSombre", 0); s.boite(X1, Y2 - E, -3, 4.4, Y2, 0, "BetonSombre", 0)
s.boite(4.4 - E, Y1, -3, 4.4, Y2, -0.1, "BetonSombre", 0); s.boite(3.39, Y1, -0.1, 3.4, Y2, 0.004, "BetonSombreJoint", 0); s.boite(3.39, Y1, -0.108, 4.4, Y2, -0.1, "Plafond", 0)
s.fini()

o = Objet("EscalierBeton")
M, Z, BORD, MI = 0.275, 1.5 / 8, 3.4, 1.6
for i in range(1, 9):
    x, z = BORD - i * M, -i * Z
    o.boite(x, MI, -3, x + M, 2.9, z, "Marche", 0); o.boite(x + M - 0.04, MI + 0.02, z - 0.01, x + M - 0.005, 2.88, z + 0.003, "NezMarche", 0) if i > 1 else None
    x2, z2 = 1.2 + (i - 1) * M, -1.5 - i * Z
    if z2 > -2.99: o.boite(x2, 0.2, -3, x2 + M, MI, z2, "Marche", 0); o.boite(x2 + M - 0.04, 0.22, z2 - 0.01, x2 + M - 0.005, MI - 0.02, z2 + 0.003, "NezMarche", 0)
o.boite(BORD - 0.005, MI + 0.05, -0.01, BORD + 0.05, 2.88, 0.0085, "NezMarche", 0)
o.boite(0.3, 0.2, -3, 1.2, 2.9, -1.5, "Marche", 0); o.boite(0.3, 0.2, -3.1, 4.6, 2.9, -3, "BetonSombre", 0)
# Garde-corps en métal : barreaux et main courante en bois
PENTE = Z / M
def rampe(a, b, n):
    """Main courante, lisse basse et n barreaux entre deux poteaux."""
    a, b = Vector(a), Vector(b)
    for i in range(1, n + 1):
        p = a + (b - a) * i / (n + 1); o.tube([p + Vector((0, 0, 0.12)), p + Vector((0, 0, 0.94))], 0.009, "MetalFonce", 6)
    for h, r, m in ((0.95, 0.028, "BoisFonce"), (0.12, 0.011, "MetalFonce")): o.tube([a + Vector((0, 0, h)), b + Vector((0, 0, h))], r, m, 8)
def poteau(x, y, bas, haut):
    o.boite(x - 0.035, y - 0.035, bas, x + 0.035, y + 0.035, haut, "MetalFonce", 0.004); o.boite(x - 0.045, y - 0.045, haut, x + 0.045, y + 0.045, haut + 0.03, "BoisFonce", 0.008)
X, BAS = 3.45, 1.235
rampe((X, 0.21, 0), (X, MI, 0), 11)
rampe((X, MI, 0), (BAS, MI, (BAS - X) * PENTE), 17)
poteau(X, MI, -0.1, 1.02); poteau(BAS, MI, -1.5, (BAS - X) * PENTE + 1.02)
o.fini()

o = Objet("Ascenseur", (6.69, 1.0, 0))
o.boite(-0.36, -0.7, 0, 0.39, 0.7, 2.4, "MetalFonce", 0.01); o.boite(-0.385, -0.56, 0, -0.35, 0.56, 2.16, "MetalClair", 0.006)
for a, b in ((-0.5, -0.004), (0.004, 0.5)): o.boite(-0.39, a, 0.03, -0.38, b, 2.1, "Marche", 0.003); o.boite(-0.3925, a + 0.06, 0.2, -0.385, b - 0.06, 1.95, "MetalClair", 0)
o.boite(-0.375, -0.2, 2.21, -0.355, 0.2, 2.32, "PlastiqueNoir", 0.003)
o.fini()

o = Objet("PalierObjets")
# Bouton d'appel, feuille scotchée sur la porte de l'ascenseur
o.boite(6.31, 1.6, 1.0, 6.333, 1.68, 1.22, "MetalClair", 0.003)
for z in (1.07, 1.15): o.rond(0, 0, 0, 0.001, 0.0005, 0.0005, "PlastiqueNoir", 6); o.boite(6.302, 1.625, z - 0.015, 6.312, 1.655, z + 0.015, "PlastiqueNoir", 0.002)
o.boite(6.293, 0.62, 1.38, 6.297, 0.86, 1.7, "Papier", 0, 3, "X")
for i in range(6): o.boite(6.2905, 0.655, 1.62 - i * 0.035, 6.2945, 0.825 if i < 5 else 0.73, 1.626 - i * 0.035, "Encre", 0, 3, "X")
for y, z in ((0.63, 1.69), (0.86, 1.68)): o.boite(6.289, y - 0.03, z - 0.012, 6.2935, y + 0.03, z + 0.012, "Plaid", 0, 20, "X")
# Sonnette, compteur et tuyaux de l'immeuble
o.boite(4.78, 2.865, 1.2, 4.86, 2.893, 1.32, "Papier", 0.004); o.boite(4.8, 2.86, 1.225, 4.84, 2.867, 1.255, "MetalFonce", 0.002)
for y in (0.3, 0.38): o.tube([(7.02, y - 0.05, 0), (7.02, y - 0.05, H - 0.006)], 0.022, "MetalClair" if y > 0.35 else "Cuivre", 8)
o.boite(4.2, 0.21, 1.35, 4.75, 0.3, 1.95, "MetalClair", 0.008); o.boite(4.24, 0.297, 1.39, 4.71, 0.306, 1.91, "MetalFonce", 0.003); o.boite(4.66, 0.303, 1.6, 4.685, 0.316, 1.7, "PlastiqueNoir", 0.002)
# Hublot au plafond
o.rond(5.0, 1.55, H - 0.05, H - 0.006, 0.15, 0.17, "MetalFonce", 14); abat_jour(o, 5.0, 1.55, H - 0.09, [(0, 0.09), (0.03, 0.125), (0.045, 0.13)], "LampeFroide", 14)
o.fini()
enregistre("palier")
