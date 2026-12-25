"""Crée les objets du salon et les exporte pour Unity.
Lancer : blender -b --factory-startup -P Blender/salon.py
Repère : comme sur le plan. X à droite, Y vers le haut du plan, Z = hauteur, en mètres.
Chaque objet est centré sur sa place au sol. « Salon », « Cable » et « Ville » gardent l'origine du plan."""
import math, os, random, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from outils import *

random.seed(7)

# ---------- La pièce : parquet, murs, plafond, cadres, fenêtre ----------
X1, X2, Y1, Y2 = 4.1, 8.9, 5.5, 11.9
s = Objet("Salon")
parquet(s, X1, X2, Y1, Y2)
pan(s, True, X1, 1, Y1, Y2, [(6, 7, 0, 2.2), (9.2, 10.6, 0, 2.2)])
pan(s, True, X2, -1, Y1, Y2, [(9.4, 10.4, 0, 2.2)])
pan(s, False, Y1, 1, X1, X2, [(5.4, 7.6, 0, 2.2)])
pan(s, False, Y2, -1, X1, X2, [(5.15, 7.85, 0.9, 2.2)])

cadre(s, True, 4, 6, 7); cadre(s, True, 4, 9.2, 10.6); cadre(s, True, 9, 9.4, 10.4); cadre(s, False, 5.4, 5.4, 7.6)

# Fenêtre : cadre, montants, appui, rideaux
F = "CadreFenetre"
s.boite(5.15, 11.93, 0.9, 5.21, 12.05, 2.2, F); s.boite(7.79, 11.93, 0.9, 7.85, 12.05, 2.2, F)
s.boite(5.15, 11.93, 2.14, 7.85, 12.05, 2.2, F); s.boite(5.15, 11.93, 0.9, 7.85, 12.05, 0.95, F)
for x in (6.05, 6.95): s.boite(x - 0.022, 11.95, 0.93, x + 0.022, 12.04, 2.17, F)
s.boite(5.08, 11.8, 0.87, 7.92, 12.02, 0.9, "BoisClair")
s.tube([(4.85, 11.83, 2.36), (8.15, 11.83, 2.36)], 0.012, "BoisFonce")
for x1, x2 in ((4.92, 5.3), (7.7, 8.08)):
    plis = 9
    haut = [(x1 + (x2 - x1) * i / plis, 11.8 + (0.05 if i % 2 else 0), 2.35) for i in range(plis + 1)]
    bas = [(x, y, 0.93) for x, y, z in haut]
    s.faces(haut + bas, [(i, i + 1, i + plis + 2, i + plis + 1) for i in range(plis)], "Rideau", True)
# Goulotte du réseau, du coffret au plafond
s.boite(8.8, 11.84, 0.4, 8.86, 11.892, H - 0.006, "MetalClair")
s.fini()

# ---------- Meubles ----------
o = Objet("Tapis", (6.3, 8.2, 0))
o.boite(-1.35, -1.05, 0.006, 1.35, 1.05, 0.014, "TapisBord", 0); o.boite(-1.24, -0.94, 0.01, 1.24, 0.94, 0.017, "TapisFond", 0)
for y in (-0.8, 0.8): o.boite(-1.24, y - 0.02, 0.012, 1.24, y + 0.02, 0.0185, "TapisBord", 0)
o.fini()

o = Objet("Canape", (5.05, 8.35, 0))
for x in (-0.38, 0.38):
    for y in (-0.56, 0.56): o.rond(x, y, 0, 0.1, 0.02, 0.03, "BoisFonce", 6)
o.boite(-0.45, -0.65, 0.09, 0.43, 0.65, 0.27, "Tissu", 0.025)
o.boite(-0.45, -0.65, 0.2, -0.2, 0.65, 0.85, "Tissu", 0.05)
for y in (-1, 1): o.boite(-0.43, min(y * 0.65, y * 0.51), 0.2, 0.42, max(y * 0.65, y * 0.51), 0.56, "Tissu", 0.04)
for y in (-0.51, 0.005): o.boite(-0.22, y, 0.26, 0.45, y + 0.505, 0.43, "TissuClair", 0.035)
for y in (-0.5, 0.005): o.boite(-0.27, y, 0.42, -0.1, y + 0.495, 0.79, "TissuClair", 0.045, -8, "Y")
o.boite(-0.12, -0.46, 0.44, 0.0, -0.12, 0.76, "Coussin", 0.04, -18, "Y")
o.boite(-0.1, 0.495, 0.555, 0.3, 0.65, 0.572, "Plaid", 0.004); o.boite(-0.1, 0.495, 0.42, 0.3, 0.512, 0.57, "Plaid", 0.004)
o.fini()

o = Objet("TableBasse", (6.6, 8.2, 0))
for i in range(5): o.boite(-0.6 + i * 0.24 + 0.002, -0.6, 0.405, -0.6 + (i + 1) * 0.24 - 0.002, 0.6, 0.45, "BoisClair", 0.006)
for x in (-0.52, 0.52):
    for y in (-0.52, 0.52): o.boite(x - 0.035, y - 0.035, 0, x + 0.035, y + 0.035, 0.41, "BoisFonce")
o.boite(-0.5, -0.5, 0.13, 0.5, 0.5, 0.155, "BoisFonce", 0.004)
z = 0.155
for l, m, t in ((0.3, "LivreBleu", 4), (0.27, "LivreRouge", -9), (0.24, "Papier", 6)): o.boite(0.05, -0.36, z, 0.05 + l, -0.36 + l * 0.72, z + 0.032, m, 0.004, t); z += 0.033
o.fini()

o = Objet("TableObjets", (6.6, 8.2, 0.45))
o.rond(0.34, 0.25, 0, 0.09, 0.036, 0.042, "Papier", 10); o.rond(0.34, 0.25, 0.088, 0.0915, 0.034, 0.034, "Terreau", 10)
o.tube([(0.378, 0.25, 0.07), (0.41, 0.25, 0.065), (0.412, 0.25, 0.035), (0.376, 0.25, 0.022)], 0.006, "Papier")
o.boite(0.02, 0.22, 0, 0.23, 0.5, 0.004, "Papier", 0, 14); o.boite(0.05, 0.2, 0.004, 0.26, 0.48, 0.008, "Papier", 0, 4)
o.tube([(0.1, 0.3, 0.014), (0.2, 0.41, 0.014)], 0.005, "LivreBleu")
o.fini()

o = Objet("BureauMoka", (6.5, 11.35, 0))
o.boite(-1.3, -0.45, 0.705, 1.3, 0.45, 0.75, "BoisClair", 0.01)
o.boite(-1.24, -0.38, 0.03, -0.7, 0.4, 0.705, "BoisFonce"); 
for i in range(3):
    z = 0.06 + i * 0.212
    o.boite(-1.215, -0.4, z, -0.725, -0.37, z + 0.2, "BoisClair", 0.006); o.boite(-1.03, -0.415, z + 0.09, -0.91, -0.398, z + 0.108, "MetalFonce", 0.003)
for y in (-0.38, 0.38): o.boite(1.17, y - 0.035, 0, 1.24, y + 0.035, 0.705, "BoisFonce")
o.boite(-0.7, 0.34, 0.3, 1.2, 0.365, 0.66, "BoisFonce", 0.004); o.boite(1.185, -0.35, 0.12, 1.225, 0.35, 0.16, "BoisFonce", 0.004)
o.fini()

o = Objet("BureauObjets", (6.5, 11.35, 0.75))
o.boite(-0.55, -0.4, 0, 0.02, -0.2, 0.028, "MokaCreme", 0.008)  # clavier
for l in range(4):
    for k in range(11):
        if l == 0 and 2 < k < 8: continue
        o.boite(-0.53 + k * 0.049, -0.385 + l * 0.043, 0.026, -0.53 + k * 0.049 + 0.04, -0.385 + l * 0.043 + 0.035, 0.036, "MokaOmbre" if k in (0, 10) else "Papier", 0.003)
o.boite(-0.383, -0.385, 0.026, -0.142, -0.35, 0.036, "Papier", 0.003)
z = 0
for l, m, t in ((0.3, "LivreVert", 3), (0.28, "LivreRouge", -6), (0.29, "LivreBleu", 8)): o.boite(-1.15, 0.02, z, -1.15 + l, 0.02 + l * 0.72, z + 0.04, m, 0.005, t); z += 0.041
o.rond(1.05, 0.15, 0, 0.1, 0.04, 0.045, "TerreCuite", 8)
for dx, dy, m in ((0.02, 0.01, "NoteJaune"), (-0.015, 0.015, "LivreBleu"), (0, -0.02, "FilRouge")): o.tube([(1.05 + dx * 0.4, 0.15 + dy * 0.4, 0.03), (1.05 + dx * 2, 0.15 + dy * 2, 0.17)], 0.004, m, 5)
o.boite(0.72, -0.35, 0, 0.93, -0.06, 0.004, "Papier", 0, -7)
o.boite(-0.95, -0.3, 0, -0.87, -0.22, 0.003, "NoteJaune", 0, 9)
o.fini()

o = Objet("Moka", (6.25, 11.4, 0.75))
for x in (-0.28, 0.28):
    for y in (-0.22, 0.22): o.rond(x, y, 0, 0.02, 0.025, 0.025, "PlastiqueNoir", 8)
o.boite(-0.35, -0.28, 0.015, 0.35, 0.3, 0.65, "MokaCreme", 0.025)
o.boite(-0.335, -0.3, 0.03, 0.335, -0.26, 0.635, "MokaCreme", 0.012)
for x1, z1, x2, z2 in ((-0.29, 0.255, 0.15, 0.28), (-0.29, 0.58, 0.15, 0.605), (-0.29, 0.28, -0.265, 0.58), (0.125, 0.28, 0.15, 0.58)): o.boite(x1, -0.309, z1, x2, -0.29, z2, "MokaCadre", 0.003)  # tour de l'écran
f = -0.3005
o.boite(-0.265, f - 0.002, 0.28, 0.125, f + 0.004, 0.58, "PlastiqueNoir", 0)  # écran éteint : Unity affiche l'image juste devant
for i in range(2):  # lecteurs de disquettes
    z = 0.52 - i * 0.075
    o.boite(0.175, f - 0.001, z, 0.32, f + 0.004, z + 0.055, "MokaOmbre", 0); o.boite(0.19, f - 0.003, z + 0.024, 0.305, f, z + 0.032, "PlastiqueNoir", 0)
o.rond(0.215, 0.375, -0.309, -0.29, 0.024, 0.026, "MokaOmbre", 12, "Y"); o.rond(0.29, 0.375, -0.304, -0.29, 0.016, 0.017, "MokaCadre", 10, "Y")
for i in range(6): o.boite(-0.29, f - 0.001, 0.07 + i * 0.025, -0.05, f + 0.004, 0.081 + i * 0.025, "MokaCadre", 0)
for i in range(7):
    for x in (-0.351, 0.349): o.boite(x, -0.05 + i * 0.04, 0.32, x + 0.002, -0.03 + i * 0.04, 0.54, "MokaOmbre", 0)
o.faces([(0.0, f - 0.0015, 0.085), (0.31, f - 0.0015, 0.072), (0.314, f - 0.0015, 0.2), (0.004, f - 0.0015, 0.213)], [(0, 1, 2, 3)], "Papier")  # étiquette écrite à la main
lettres = [[(0, 0), (0.05, 1), (0.42, 0.25), (0.85, 1.05), (0.95, 0)],
           [(1.5, 0.55), (1.25, 0.4), (1.25, 0.1), (1.5, 0), (1.72, 0.2), (1.68, 0.5), (1.48, 0.56)],
           [(2.0, 1.08), (2.05, 0)], [(2.45, 0.62), (2.06, 0.28), (2.5, -0.03)],
           [(3.2, 0.5), (2.95, 0.58), (2.75, 0.3), (2.88, 0.03), (3.15, 0.2), (3.22, 0.52), (3.22, 0.1), (3.36, 0.0)]]
for l in lettres: o.tube([(0.035 + a * 0.072, f - 0.003, 0.108 + b * 0.068 - a * 0.003) for a, b in l], 0.0042, "Encre", 4)
o.fini()

# Voyant à part, pour qu'il puisse clignoter.
o = Objet("MokaVoyant", (6.54, 11.4, 1.125)); o.rond(0, 0, -0.309, -0.295, 0.011, 0.012, "MokaEcran", 10, "Y"); o.fini()

o = Objet("Telephone", (7.125, 11.375, 0.75))
o.boite(-0.055, -0.11, 0, 0.055, 0.11, 0.014, "PlastiqueNoir", 0.005, -12); o.boite(-0.047, -0.098, 0.012, 0.047, 0.098, 0.0155, "MetalFonce", 0, -12)
o.fini()

# Porte de la chambre d'Elias : serrure électronique côté salon, avec deux voyants, cadenas rouge fermé ou vert ouvert
def battant(o):
    o.boite(-0.02, -0.468, 0.012, 0.02, 0.468, 2.165, "PorteEntree", 0.004)
    for c in (-1, 1):
        for z1, z2 in ((0.16, 0.86), (1.32, 2.0)):
            a, b = sorted((c * 0.016, c * 0.026)); o.boite(a, -0.35, z1, b, 0.35, z2, "BoisFonce", 0.003)
            a, b = sorted((c * 0.02, c * 0.029)); o.boite(a, -0.31, z1 + 0.04, b, 0.31, z2 - 0.04, "PorteEntree", 0.004)
        o.tube([(c * 0.02, 0.4, 0.98), (c * 0.065, 0.4, 0.98), (c * 0.065, 0.29, 0.98)], 0.01, "MetalClair")

# Porte de la chambre d'Hélène : une serrure ordinaire, rien à pirater
o = Objet("PorteHelene", (9, 9.9, 0)); battant(o)
for c in (-1, 1):
    a, b = sorted((c * 0.018, c * 0.024)); o.boite(a, 0.375, 0.86, b, 0.425, 1.02, "MetalClair", 0.002)
    a, b = sorted((c * 0.02, c * 0.0255)); o.boite(a, 0.393, 0.9, b, 0.407, 0.916, "PlastiqueNoir", 0); o.boite(a, 0.397, 0.878, b, 0.403, 0.905, "PlastiqueNoir", 0)
o.fini()

o = Objet("PorteElias", (4, 6.5, 0)); battant(o)
o.boite(0.018, 0.33, 1.04, 0.045, 0.45, 1.27, "PlastiqueNoir", 0.006)
for i in range(6): y, z = 0.355 + i % 3 * 0.028, 1.085 - i // 3 * 0.028; o.boite(0.044, y, z, 0.049, y + 0.02, z + 0.02, "MetalClair", 0)
o.fini()
for nom, mat, leve, bout in (("CadenasFerme", "VoyantRouge", 0, 1.188), ("CadenasOuvert", "VoyantVert", 0.014, 1.214)):
    o = Objet(nom, (4, 6.5, 0))
    o.boite(0.044, 0.365, 1.15, 0.05, 0.415, 1.19, mat, 0.002)
    o.tube([(0.047, 0.374, 1.188), (0.047, 0.374, 1.213 + leve), (0.047, 0.381, 1.223 + leve), (0.047, 0.399, 1.223 + leve), (0.047, 0.406, 1.213 + leve), (0.047, 0.406, bout)], 0.0038, mat, 5)
    o.fini()

o = Objet("PriseReseau", (8.615, 11.55, 0))
o.boite(-0.265, -0.23, 0.03, 0.265, 0.25, 0.5, "MetalClair", 0.015); o.boite(-0.24, -0.2, 0, 0.24, 0.22, 0.03, "MetalFonce", 0)
o.boite(-0.225, -0.245, 0.07, 0.225, -0.225, 0.46, "MetalClair", 0.008)
o.boite(-0.17, -0.25, 0.25, 0.09, -0.24, 0.38, "PlastiqueNoir", 0.004)
for i in range(3): o.boite(-0.15 + i * 0.08, -0.2505, 0.28, -0.095 + i * 0.08, -0.248, 0.33, "MetalClair", 0); o.boite(-0.142 + i * 0.08, -0.252, 0.286, -0.103 + i * 0.08, -0.25, 0.318, "PlastiqueNoir", 0)
for i in range(3): o.boite(-0.133 + i * 0.08, -0.2525, 0.342, -0.112 + i * 0.08, -0.249, 0.356, "VoyantVert", 0)
o.boite(0.14, -0.262, 0.3, 0.165, -0.24, 0.38, "MetalFonce", 0.004)
for i in range(4): o.boite(-0.17, -0.247, 0.11 + i * 0.03, 0.17, -0.243, 0.122 + i * 0.03, "MetalFonce", 0)
o.fini()

o = Objet("Radio", (6.35, 8.05, 0.45))
o.boite(-0.25, -0.17, 0.01, 0.25, 0.17, 0.205, "BoisFonce", 0.025)
for x in (-0.2, 0.2): o.boite(x - 0.03, -0.12, 0, x + 0.03, 0.12, 0.012, "PlastiqueNoir", 0)
o.boite(-0.225, -0.178, 0.035, 0.03, -0.165, 0.18, "Plaid", 0.004)
for i in range(6): o.boite(-0.21 + i * 0.04, -0.181, 0.045, -0.2 + i * 0.04, -0.176, 0.17, "BoisClair", 0)
o.boite(0.05, -0.178, 0.12, 0.225, -0.165, 0.18, "RadioCadran", 0.004); o.boite(0.12, -0.181, 0.125, 0.124, -0.176, 0.175, "FilRouge", 0)
for x in (0.09, 0.185): o.rond(x, 0.07, -0.192, -0.168, 0.026, 0.03, "Papier", 10, "Y")
o.tube([(-0.16, 0, 0.2), (-0.15, 0, 0.24), (0.15, 0, 0.24), (0.16, 0, 0.2)], 0.008, "MetalClair")
o.fini()

o = Objet("Lampe", (4.425, 5.825, 0))
o.rond(0, 0, 0, 0.03, 0.12, 0.11, "BoisFonce", 12); o.rond(0, 0, 0.03, 0.13, 0.014, 0.014, "BoisFonce", 6)
profil = [(0.12, 0.06), (0.17, 0.115), (0.24, 0.155), (0.32, 0.17), (0.41, 0.16), (0.49, 0.125), (0.55, 0.06)]
N = 12
som = [(r * math.cos(2 * math.pi * k / N), r * math.sin(2 * math.pi * k / N), z) for z, r in profil for k in range(N)]
o.faces(som, [(a * N + k, a * N + (k + 1) % N, (a + 1) * N + (k + 1) % N, (a + 1) * N + k) for a in range(len(profil) - 1) for k in range(N)]
        + [tuple(range(N))[::-1], tuple((len(profil) - 1) * N + k for k in range(N))], "LampePapier")
o.rond(0, 0, 0.55, 0.57, 0.062, 0.062, "BoisFonce", 12); o.tube([(0, 0, 0.57), (0, 0, 0.6)], 0.012, "BoisFonce")
o.fini()

o = Objet("Plante", (4.5, 11.5, 0))
o.rond(0, 0, 0, 0.27, 0.12, 0.17, "TerreCuite", 10); o.rond(0, 0, 0.25, 0.3, 0.185, 0.185, "TerreCuite", 10); o.rond(0, 0, 0.295, 0.303, 0.165, 0.165, "Terreau", 10)
for i in range(15):
    a = i * 2.4; ouvre = 0.07 + 0.17 * ((i * 7) % 15) / 15; h = 0.55 + 0.38 * (1 - ouvre / 0.24) + 0.1 * (i % 3) / 2
    d = Vector((math.cos(a), math.sin(a), 0)); cote = Vector((-d.y, d.x, 0))
    p0, p1 = d * 0.04 + Vector((0, 0, 0.29)), d * ouvre * 0.7 + Vector((0, 0, h))
    o.tube([p0, (p0 + p1) / 2 + Vector((0, 0, 0.03)), p1], 0.007, "Feuille1", 4)
    l = 0.095; pt = d * min(ouvre + 0.09, 0.29) + Vector((0, 0, h + 0.09)); mi = (p1 + pt) / 2 + Vector((0, 0, 0.045))
    o.faces([p1, mi + cote * l * 0.6 - Vector((0, 0, 0.03)), pt, mi - cote * l * 0.6 - Vector((0, 0, 0.03)), mi], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], "Feuille2" if i % 2 else "Feuille1", True)
o.fini()

# Mur d'enquête : tableau de liège et meuble bas. La face regarde vers -X.
o = Objet("MurEnquete", (8.775, 7.1, 0))
o.boite(0.045, -1.17, 0.78, 0.09, 1.17, 1.97, "Liege", 0)
for y1, z1, y2, z2 in ((-1.2, 0.75, 1.2, 0.79), (-1.2, 1.96, 1.2, 2.0), (-1.2, 0.75, -1.16, 2.0), (1.16, 0.75, 1.2, 2.0)): o.boite(0.03, y1, z1, 0.1, y2, z2, "BoisFonce", 0.005)
fx = 0.044
def fiche(y, z, l, h, mat, t=0, dedans=None):
    o.boite(fx - 0.003, y - l / 2, z - h / 2, fx, y + l / 2, z + h / 2, mat, 0, t, "X")
    if dedans: o.boite(fx - 0.0045, y - l * 0.42, z - h * 0.3, fx - 0.001, y + l * 0.42, z + h * 0.42, dedans, 0, t, "X")
    epingle = (fx - 0.012, y, z + h * 0.43)
    o.boite(fx - 0.016, y - 0.008, epingle[2] - 0.008, fx - 0.002, y + 0.008, epingle[2] + 0.008, "FilRouge", 0.002)
    return epingle
fiche(0.05, 1.42, 0.72, 0.56, "CartePlan", 1)
for i in range(4): o.boite(fx - 0.005, -0.24 + i * 0.17, 1.2, fx - 0.002, -0.23 + i * 0.17, 1.62, "Papier", 0); 
for i in range(3): o.boite(fx - 0.005, -0.25, 1.27 + i * 0.13, fx - 0.002, 0.35, 1.28 + i * 0.13, "Papier", 0)
e = [fiche(-0.92, 1.72, 0.2, 0.25, "Papier", 5, "PhotoBleue"), fiche(-0.6, 1.5, 0.2, 0.25, "Papier", -4, "PhotoGrise"), fiche(-0.93, 1.12, 0.17, 0.17, "NoteJaune", -6),
     fiche(0.62, 1.74, 0.2, 0.25, "Papier", -3, "PhotoGrise"), fiche(0.96, 1.58, 0.2, 0.25, "Papier", 6, "PhotoBleue"), fiche(0.68, 1.2, 0.17, 0.17, "NoteJaune", 4),
     fiche(1.0, 1.05, 0.24, 0.32, "Papier", -3), fiche(-0.55, 1.02, 0.24, 0.3, "Papier", 3), fiche(0.02, 0.96, 0.17, 0.17, "NoteJaune", -3)]
c = [(fx - 0.012, -0.12, 1.5), (fx - 0.012, 0.2, 1.38)]
for a, b in ((e[0], e[1]), (e[1], c[0]), (e[2], c[0]), (c[0], c[1]), (c[1], e[3]), (e[3], e[4]), (c[1], e[5]), (e[8], c[1])): o.tube([a, b], 0.0032, "FilRouge", 4)
for y, z, l in ((1.0, 1.05, 0.24), (-0.55, 1.02, 0.24)):
    for i in range(5): o.boite(fx - 0.0045, y - l * 0.38, z + 0.06 - i * 0.035, fx - 0.002, y + l * (0.38 if i < 4 else 0.05), z + 0.066 - i * 0.035, "Encre", 0)
o.boite(-0.105, -1.2, 0.56, 0.1, 1.2, 0.6, "BoisClair", 0.006); o.boite(-0.09, -1.18, 0, 0.1, 1.18, 0.04, "BoisClair", 0.004); o.boite(0.08, -1.18, 0.04, 0.1, 1.18, 0.56, "BoisFonce", 0)
for y in (-1.2, -0.41, 0.38, 1.17): o.boite(-0.095, y, 0, 0.1, y + 0.03, 0.57, "BoisClair", 0.004)
for debut, nb in ((-1.16, 9), (-0.37, 6), (0.42, 8)):
    y = debut
    for i in range(nb):
        l = random.uniform(0.045, 0.075); o.boite(-0.07 + random.uniform(0, 0.02), y, 0.04, 0.08, y + l, random.uniform(0.33, 0.46), random.choice(["LivreBleu", "LivreVert", "LivreRouge", "Papier", "Plaid", "MokaOmbre"]), 0.004); y += l + 0.003
o.fini()

# Câble orange de Moka, jusqu'à la penderie.
brut = [(6.62, 11.42, 0.87), (6.76, 11.42, 0.85), (6.8, 11.3, 0.765), (6.78, 10.95, 0.765), (6.76, 10.87, 0.74), (6.74, 10.86, 0.3), (6.7, 10.82, 0.03), (6.5, 10.35, 0.02), (6.8, 10.25, 0.02),
        (7.6, 10.27, 0.02), (8.35, 10.25, 0.02), (8.47, 10.12, 0.02), (8.43, 9, 0.02), (8.46, 7.6, 0.02), (8.44, 6.4, 0.02), (8.42, 5.85, 0.02), (8.25, 5.75, 0.02), (7.55, 5.76, 0.02), (7.42, 5.65, 0.02),
        (7.4, 5.2, 0.02), (7.5, 5.02, 0.02), (8.15, 4.94, 0.02), (8.3, 4.8, 0.02), (8.3, 4.2, 0.02), (8.3, 3.6, 0.02)]
brut = [Vector(p) for p in brut]
doux = []
for i in range(len(brut) - 1):  # courbe passant par tous les points
    p0, p1, p2, p3 = brut[max(i - 1, 0)], brut[i], brut[i + 1], brut[min(i + 2, len(brut) - 1)]
    k = (p2 - p1).length * 0.5
    t1 = (p2 - p0).normalized() * k * 1.2; t2 = (p3 - p1).normalized() * k * 1.2
    for j in range(5):
        t = j / 5
        doux.append(p1 * (2 * t**3 - 3 * t**2 + 1) + t1 * (t**3 - 2 * t**2 + t) + p2 * (-2 * t**3 + 3 * t**2) + t2 * (t**3 - t**2))
doux.append(brut[-1])
for p in doux: p.z = max(p.z, 0.02)
o = Objet("Cable"); o.tube(doux, 0.013, "CableOrange", 6); o.fini()

# La ville par la fenêtre : lumières chaudes chez les habitants, blanc froid chez Altéa.
o = Objet("Ville")
for i in range(26):
    altea = i in (9, 17)
    rang = i % 3
    l = random.uniform(5, 9); x = -34 + i * 3.2 + random.uniform(-1, 1); y = 30 + rang * 11 + random.uniform(0, 4)
    h = 20 if altea else random.uniform(1.5, 5) + rang * 2.2
    o.boite(x - l / 2, y, -3, x + l / 2, y + 6, h, "Immeuble2" if rang else "Immeuble1", 0)
    som, fa = [], []
    for a in range(int(l / 1.3)):
        for b in range(int((h + 2) / 1.6)):
            if random.random() > (0.6 if altea else 0.3): continue
            wx, wz = x - l / 2 + 0.45 + a * 1.3, -2 + b * 1.6
            k = len(som); som += [(wx, y - 0.03, wz), (wx + 0.6, y - 0.03, wz), (wx + 0.6, y - 0.03, wz + 0.8), (wx, y - 0.03, wz + 0.8)]; fa.append((k, k + 1, k + 2, k + 3))
    if fa: o.faces(som, fa, "FenetreAltea" if altea else "FenetreHabitant")
o.fini()

# Chaise de Moka, un peu tirée du bureau. L'assise est à 45 cm, le dossier côté salon.
o = Objet("Chaise", (6.18, 10.44, 0))
for x in (-0.18, 0.18):
    o.boite(x - 0.018, 0.165, 0, x + 0.018, 0.201, 0.43, "BoisFonce", 0.005)
    o.boite(x - 0.018, -0.21, 0, x + 0.018, -0.174, 0.9, "BoisFonce", 0.005)
    o.boite(x - 0.01, -0.18, 0.2, x + 0.01, 0.17, 0.225, "BoisFonce", 0.003)
o.boite(-0.165, 0.172, 0.27, 0.165, 0.194, 0.295, "BoisFonce", 0.003)
o.boite(-0.21, -0.215, 0.425, 0.21, 0.215, 0.45, "BoisClair", 0.01)
o.boite(-0.18, -0.165, 0.448, 0.18, 0.19, 0.478, "Coussin", 0.012)
for z in (0.62, 0.77): o.boite(-0.165, -0.203, z, 0.165, -0.181, z + 0.085, "BoisClair", 0.006)
o.fini()

enregistre("salon")
