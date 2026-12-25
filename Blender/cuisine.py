"""Crée les objets : la cuisine.
Lancer : blender -b --factory-startup -P Blender/cuisine.py"""
import math, os, random, sys
from mathutils import Matrix, Vector, noise
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from outils import *

random.seed(21)

X1, X2, Y1, Y2 = 0.1, 3.9, 7.7, 11.9
s = Objet("Cuisine")
carrelage(s, X1, X2, Y1, Y2, 0.4, "CarreauClair", "CarreauBleu", "JointClair")
pan(s, True, X1, 1, Y1, Y2, []); pan(s, False, Y1, 1, X1, X2, []); pan(s, False, Y2, -1, X1, X2, [])
pan(s, True, X2, -1, Y1, Y2, [(9.2, 10.6, 0, 2.2)])
faience(s, False, Y2, -1, X1, 3.25, 0.9, 1.45, "Email", "JointClair", 0.18); faience(s, True, X1, 1, 9.55, Y2, 0.9, 1.45, "Email", "JointClair", 0.18)
s.fini()

def porte(o, vertical, face, vers, a1, z1, a2, z2, mat="MeubleCuisine"):
    """Façade de meuble avec sa poignée."""
    def p(b1, d1, h1, b2, d2, h2, m, bi):
        f1, f2 = sorted((face + vers * d1, face + vers * d2))
        if vertical: o.boite(f1, b1, h1, f2, b2, h2, m, bi)
        else: o.boite(b1, f1, h1, b2, f2, h2, m, bi)
    p(a1 + 0.004, -0.002, z1 + 0.004, a2 - 0.004, 0.012, z2 - 0.004, mat, 0.004)
    if z2 - z1 > 0.3: p(a2 - 0.05, 0.012, z2 - 0.2, a2 - 0.035, 0.024, z2 - 0.06, "Cuivre", 0.002)
    else: p((a1 + a2) / 2 - 0.06, 0.012, z2 - 0.06, (a1 + a2) / 2 + 0.06, 0.024, z2 - 0.045, "Cuivre", 0.002)

# Plan de travail du haut : tiroirs, évier, plaque et four
o = Objet("PlanTravailHaut", (1.66, 11.565, 0))
o.boite(-1.5, -0.24, 0, 1.5, 0.3, 0.09, "MetalFonce", 0)
# Le corps du meuble laisse un creux derrière la vitre du four.
for a, b, c, d in ((-1.52, 0.09, 0.64, 0.86), (1.12, 0.09, 1.52, 0.86), (0.64, 0.09, 1.12, 0.22), (0.64, 0.62, 1.12, 0.86)): o.boite(a, -0.285, b, c, 0.31, d, "MeubleCuisine", 0.003 if c - a > 1 else 0)
# Au fond : une niche ronde pour l'hélice, et sa grille devant.
o.boite(0.64, 0.19, 0.22, 1.12, 0.31, 0.62, "MetalFonce", 0)
FX, FZ, FR = 0.88, 0.42, 0.14
def cercle(r, y, angles): return [(FX + math.cos(a) * r, y, FZ + math.sin(a) * r) for a in angles]
tours = sorted([k * math.pi / 12 for k in range(24)] + [math.atan2(s * 0.2, c * 0.24) % (2 * math.pi) for s in (-1, 1) for c in (-1, 1)])
bord = [(FX + math.cos(a) * t, 0.13, FZ + math.sin(a) * t) for a in tours for t in [min(0.24 / max(abs(math.cos(a)), 1e-9), 0.2 / max(abs(math.sin(a)), 1e-9))]]
n = len(tours); suite = [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)]
o.faces(bord + cercle(FR, 0.13, tours), suite, "MetalFonce", True)
o.faces(cercle(FR, 0.13, tours) + cercle(FR, 0.19, tours), suite, "PlastiqueNoir", True)
for r in (0.035, 0.07, 0.105, 0.14): o.tube(cercle(r, 0.126, [k * math.pi / 12 for k in range(25)]), 0.0028, "MetalClair", 4)
for k in range(8): o.tube(cercle(0.02, 0.126, [k * math.pi / 4]) + cercle(0.14, 0.126, [k * math.pi / 4]), 0.0028, "MetalClair", 4)
o.rond(FX, FZ, 0.12, 0.13, 0.022, 0.022, "MetalClair", 10, "Y")
for x in (0.64, 1.115): o.boite(x, -0.28, 0.22, x + 0.005, 0.13, 0.62, "MetalFonce", 0)
for z in (0.22, 0.615): o.boite(0.64, -0.28, z, 1.12, 0.13, z + 0.005, "MetalFonce", 0)
for k in range(9): o.tube([(0.665 + k * 0.054, -0.25, 0.33), (0.665 + k * 0.054, 0.09, 0.33)], 0.0035, "MetalClair", 4)
for y in (-0.25, 0.09): o.tube([(0.645, y, 0.33), (1.115, y, 0.33)], 0.005, "MetalClair", 4)
o.boite(-1.54, -0.315, 0.86, 1.54, 0.31, 0.9, "BoisClair", 0.006)
f = -0.285
for a, b in ((-0.9, -0.42), (-0.42, 0.06)): porte(o, False, f, -1, a, 0.1, b, 0.85)
for z in (0.1, 0.35, 0.6): porte(o, False, f, -1, 0.06, z, 0.56, z + 0.25)
porte(o, False, f, -1, 1.2, 0.1, 1.51, 0.85)
for a, b, c, d in ((0.58, 0.12, 0.64, 0.84), (1.12, 0.12, 1.18, 0.84), (0.64, 0.12, 1.12, 0.22), (0.64, 0.62, 1.12, 0.84)): o.boite(a, f - 0.014, b, c, f, d, "MetalFonce", 0)
for a, b, c, d in ((0.625, 0.205, 0.655, 0.635), (1.105, 0.205, 1.135, 0.635), (0.655, 0.205, 1.105, 0.235), (0.655, 0.605, 1.105, 0.635)): o.boite(a, f - 0.018, b, c, f, d, "PlastiqueNoir", 0)
o.boite(0.66, f - 0.022, 0.67, 1.1, f - 0.01, 0.685, "MetalClair", 0.003)
for i in range(4): o.rond(0.7 + i * 0.12, 0.76, f - 0.03, f - 0.01, 0.016, 0.018, "MetalClair", 8, "Y")
o.boite(0.6, -0.24, 0.899, 1.16, 0.24, 0.905, "PlastiqueNoir", 0)
o.boite(-0.72, -0.2, 0.892, -0.12, 0.2, 0.903, "MetalClair", 0.003); o.boite(-0.68, -0.165, 0.896, -0.16, 0.13, 0.9045, "MetalFonce", 0)
o.fini()

def helice(o, r):
    """Cinq pales autour d'un moyeu, au fond du four."""
    def p(a, d, h): return (math.cos(a) * d, h, math.sin(a) * d)
    for k in range(5):
        a = k * 2 * math.pi / 5
        o.faces([p(a, 0.02, -0.006), p(a - 0.18, r, -0.012), p(a + 0.42, r, 0.012), p(a + 0.5, 0.02, 0.006)], [(0, 1, 2, 3)], "MetalClair", True)
    o.rond(0, 0, -0.018, 0.012, 0.028, 0.028, "MetalFonce", 10, "Y")
o = Objet("FourVentilateur", (2.54, 11.727, 0.42)); helice(o, 0.125); o.fini()
o = Objet("FourLampe", (2.54, 11.565, 0.6)); o.rond(0, 0, -0.012, 0.012, 0.03, 0.036, "LampePapier", 10); o.fini()

o = Objet("PlanTravailGauche", (0.435, 10.425, 0))
o.boite(-0.3, -0.8, 0, 0.23, 0.82, 0.09, "MetalFonce", 0); o.boite(-0.31, -0.81, 0.09, 0.285, 0.82, 0.86, "MeubleCuisine", 0.003); o.boite(-0.315, -0.825, 0.86, 0.315, 0.825, 0.9, "BoisClair", 0.006)
f = 0.285
o.boite(f, -0.8, 0.1, f + 0.014, -0.25, 0.85, "Email", 0.008); o.boite(f + 0.012, -0.31, 0.45, f + 0.026, -0.285, 0.75, "MetalClair", 0.003)  # petit réfrigérateur
porte(o, True, f, 1, -0.24, 0.1, 0.22, 0.85)
for z in (0.1, 0.35, 0.6): porte(o, True, f, 1, 0.22, z, 0.6, z + 0.25)
o.fini()

o = Objet("CuisineObjets")
# Robinet, casserole, bouilloire, pots
o.tube([(1.24, 11.8, 0.9), (1.24, 11.8, 1.13), (1.24, 11.74, 1.18), (1.24, 11.64, 1.16), (1.24, 11.63, 1.11)], 0.012, "MetalClair", 8)
creux(o, 2.4, 11.68, 0.91, 1.03, 0.1, 0.103, "Cuivre", "MetalClair", 14); o.tube([(2.4, 11.58, 1.0), (2.4, 11.4, 1.01)], 0.009, "BoisFonce")
for x, y in ((2.4, 11.45), (2.68, 11.45), (2.68, 11.68)): o.rond(x, y, 0.904, 0.91, 0.075, 0.075, "MetalFonce", 12)
o.rond(0.45, 10.75, 0.9, 1.06, 0.075, 0.05, "Pomme", 10); o.rond(0.45, 10.75, 1.06, 1.08, 0.03, 0.02, "PlastiqueNoir", 8); o.tube([(0.45, 10.68, 1.05), (0.45, 10.68, 1.13), (0.45, 10.82, 1.13), (0.45, 10.82, 1.05)], 0.008, "PlastiqueNoir"); o.tube([(0.52, 10.75, 0.98), (0.58, 10.75, 1.05)], 0.012, "Pomme")
for i, (h, m) in enumerate(((0.2, "ManteauOcre"), (0.17, "TerreCuite"), (0.14, "CarreauBleu"))): o.rond(0.24, 11.0 + i * 0.13, 0.9, 0.9 + h, 0.05, 0.05, m, 10); o.rond(0.24, 11.0 + i * 0.13, 0.9 + h, 0.92 + h, 0.053, 0.053, "BoisClair", 10)
o.boite(0.25, 9.85, 0.9, 0.6, 10.1, 0.925, "BoisFonce", 0.005, 8); o.boite(0.35, 9.92, 0.925, 0.55, 10.02, 1.0, "Paillasson", 0.03, 12)  # planche et pain
creux(o, 3.02, 11.7, 0.9, 1.05, 0.05, 0.06, "Email", n=10)
for a in range(4): o.tube([(3.02, 11.7, 0.95), (3.02 + 0.05 * math.cos(a * 1.7), 11.7 + 0.04 * math.sin(a * 1.7), 1.2)], 0.007, "BoisClair", 5)
# Placards hauts et hotte
o.boite(0.12, 11.57, 1.48, 1.95, 11.89, 2.15, "MeubleCuisine", 0.004)
for i in range(4): porte(o, False, 11.57, -1, 0.13 + i * 0.4525, 1.485, 0.13 + (i + 1) * 0.4525, 2.145)
o.boite(2.2, 11.5, 1.62, 2.85, 11.89, 1.7, "MetalClair", 0.006); o.faces([(2.2, 11.5, 1.7), (2.85, 11.5, 1.7), (2.85, 11.89, 1.7), (2.2, 11.89, 1.7), (2.4, 11.66, 1.95), (2.65, 11.66, 1.95), (2.65, 11.89, 1.95), (2.4, 11.89, 1.95)], [(0, 1, 5, 4), (1, 2, 6, 5), (3, 0, 4, 7)], "MetalClair"); o.boite(2.4, 11.66, 1.94, 2.65, 11.89, H - 0.007, "MetalClair", 0)
# Torchon et étagère du mur du bas
o.boite(1.2, 7.71, 1.5, 2.6, 7.9, 1.53, "BoisClair", 0.004)
for i, m in enumerate(("CarreauVert", "ManteauOcre", "Email", "TerreCuite", "Email")): creux(o, 1.35 + i * 0.27, 7.81, 1.53, 1.61 + 0.03 * (i % 2), 0.045, 0.062, m)
o.boite(1.55, 7.71, 1.75, 2.25, 7.728, 2.2, "BoisFonce", 0.004); o.boite(1.58, 7.722, 1.78, 2.22, 7.732, 2.17, "Papier", 0); o.boite(1.66, 7.73, 1.86, 2.14, 7.735, 2.09, "AfficheOrange", 0)
o.fini()

o = Objet("TableCuisine", (2.2, 9.1, 0))
o.boite(-0.7, -0.5, 0.71, 0.7, 0.5, 0.75, "BoisClair", 0.01); o.boite(-0.62, -0.42, 0.64, 0.62, 0.42, 0.71, "BoisFonce", 0.004)
for x in (-0.6, 0.6):
    for y in (-0.4, 0.4): o.boite(x - 0.035, y - 0.035, 0, x + 0.035, y + 0.035, 0.66, "BoisFonce")
for x in (-0.3, 0.3):  # tabourets rangés dessous
    o.rond(x, -0.28, 0.42, 0.45, 0.16, 0.16, "BoisClair", 12)
    for a in range(4): o.tube([(x + 0.1 * math.cos(a * 1.571 + 0.78), -0.28 + 0.1 * math.sin(a * 1.571 + 0.78), 0.43), (x + 0.14 * math.cos(a * 1.571 + 0.78), -0.28 + 0.14 * math.sin(a * 1.571 + 0.78), 0)], 0.013, "BoisFonce", 5)
o.fini()

# Photo d'anniversaire : Elias enfant derrière son gâteau, et la date écrite à la main dessous. C'est le code de sa chambre.
o = Objet("PhotoAnniversaire", (2.2, 9.0, 0.75))
o.boite(-0.15, -0.18, 0, 0.15, 0.18, 0.004, "Papier", 0); o.boite(-0.13, -0.075, 0.003, 0.13, 0.16, 0.0055, "PhotoBleue", 0)
o.boite(-0.13, -0.075, 0.004, 0.13, -0.035, 0.007, "BoisClair", 0)
o.boite(-0.055, -0.036, 0.004, 0.055, 0.04, 0.0065, "AfficheOrange", 0); o.boite(-0.016, 0.035, 0.004, 0.016, 0.055, 0.0068, "Peau", 0)
o.rond(0, 0.095, 0.004, 0.0072, 0.046, 0.046, "Cheveux", 10); o.rond(0, 0.084, 0.004, 0.0082, 0.037, 0.037, "Peau", 10)
for x in (-0.014, 0.014): o.boite(x - 0.004, 0.084, 0.008, x + 0.004, 0.092, 0.0092, "Oeil", 0)
o.boite(-0.013, 0.064, 0.008, 0.013, 0.069, 0.0092, "Foulard", 0)
o.boite(-0.07, -0.058, 0.004, 0.07, -0.012, 0.009, "CouetteRoseClair", 0); o.boite(-0.07, -0.02, 0.005, 0.07, -0.008, 0.0102, "DrapBlanc", 0)
for i in range(7): x = -0.054 + i * 0.018; o.boite(x - 0.0025, -0.008, 0.004, x + 0.0025, 0.012, 0.0102, "DrapBlanc", 0); o.boite(x - 0.003, 0.012, 0.004, x + 0.003, 0.02, 0.0105, "NoteJaune", 0)
# Chaque signe : des traits, dans une case de 1 de haut.
main = {"1": [[(0.08, 0.72), (0.32, 1), (0.29, 0)]], "4": [[(0.4, 1), (0.03, 0.36), (0.62, 0.4)], [(0.46, 0.66), (0.42, -0.04)]], "/": [[(0.04, -0.1), (0.42, 1.08)]],
        "0": [[(0.34, 1), (0.1, 0.8), (0.04, 0.4), (0.18, 0.03), (0.42, 0.06), (0.58, 0.45), (0.5, 0.86), (0.3, 0.99)]],
        "6": [[(0.48, 1), (0.18, 0.68), (0.05, 0.3), (0.2, 0.02), (0.46, 0.06), (0.54, 0.32), (0.34, 0.5), (0.09, 0.36)]]}
x, h = -0.105, 0.062
for signe, pas in (("1", 0.55), ("4", 0.82), ("/", 0.62), ("0", 0.8), ("6", 0.6)):
    for trait in main[signe]: o.tube([(x + a * h, -0.155 + b * h, 0.0042) for a, b in trait], 0.0032, "Encre", 6)
    x += pas * h
o.fini()

# Fruits, tasse.
def fruit(o, place, graine, r, tons, poire=False, penche=(0, 0), feuille=False, seg=14, tours=11):
    """Pomme ou poire à facettes. Le bruit de Perlin la bosselle un peu et choisit la couleur de chaque facette."""
    g = Vector((graine * 7.3, graine * 3.1, graine * 5.7)); som, faces = [], {}
    def perlin(v): return noise.noise(v, noise_basis="PERLIN_ORIGINAL")
    def lisse(t): return t * t * (3 - 2 * t)
    def point(t, a):
        s, z = math.sin(math.pi * t), math.cos(math.pi * t)
        if poire: d, z = s * (0.98 - 0.42 * lisse(max(0, min(1, (0.62 - t) / 0.5)))), z * 1.18
        else:
            # Creuse en haut et en bas, cinq bosses dessous.
            d, z = s ** 0.8 * (1 + 0.07 * z), z * 0.9
            z -= 0.36 * math.exp(-(d / 0.3) ** 2) * (1 if t < 0.5 else -0.75)
            d *= 1 + 0.045 * math.cos(5 * a) * lisse(max(0, t - 0.35) / 0.65)
        v = Vector((math.cos(a) * d, math.sin(a) * d, z))
        return v * (1 + perlin(v * 0.9 + g) * 0.2 + perlin(v * 2.3 + g * 2) * 0.055) * r
    def ajoute(points): som.extend(points); return list(range(len(som) - len(points), len(som)))
    def face(mat, *f): faces.setdefault(mat, []).append(f)
    def peau(*f):
        c = sum((som[i] for i in f), Vector()) / 3 / r; b = perlin(c * 1.5 + g * 3)
        face(tons[3] if not poire and c.z > 0 and math.hypot(c.x, c.y) < 0.3 + 0.08 * b else tons[2] if b > 0.16 else tons[1] if b < -0.18 else tons[0], *f)
    haut, bas = ajoute([point(0, 0), point(1, 0)])
    A = [ajoute([point(i / tours, 2 * math.pi * (k + i % 2 * 0.5) / seg) for k in range(seg)]) for i in range(1, tours)]
    for k in range(seg):
        n = (k + 1) % seg; peau(haut, A[0][k], A[0][n]); peau(bas, A[-1][n], A[-1][k])
        for i, (P, Q) in enumerate(zip(A, A[1:])):
            if i % 2: peau(P[k], Q[k], P[n]); peau(P[n], Q[k], Q[n])
            else: peau(P[k], Q[k], Q[n]); peau(P[k], Q[n], P[n])
    z = 1.1 if poire else 0.45; axe = [Vector((0, 0, z)), Vector((0.03, 0.02, z + 0.35)), Vector((0.16, 0.07, z + 0.72))]
    an = [ajoute([(p + Vector((math.cos(q * math.pi * 0.4), math.sin(q * math.pi * 0.4), 0)) * e) * r for q in range(5)]) for p, e in zip(axe, (0.05, 0.045, 0.075))]
    for P, Q in zip(an, an[1:]):
        for k in range(5): face("BoisFonce", P[k], P[(k + 1) % 5], Q[(k + 1) % 5], Q[k])
    face("BoisFonce", *an[-1])
    if feuille:
        L = ajoute([(axe[1] + Vector(p)) * r for p in ((0, 0, 0), (-0.28, 0.2, 0.2), (-0.75, 0.22, 0.12), (-0.5, -0.12, 0.18), (-0.4, 0.06, 0.06))])
        for k in range(4): face("Feuille2", L[k], L[(k + 1) % 4], L[4]); face("Feuille2", L[4], L[(k + 1) % 4], L[k])
    m = Matrix.Translation(place) @ Matrix.Rotation(math.radians(penche[0]), 4, "X") @ Matrix.Rotation(math.radians(penche[1]), 4, "Y") @ Matrix.Rotation(graine, 4, "Z")
    pose = [m @ p for p in som]
    for mat, liste in faces.items():
        # Une face garde ses points à elle : facettes nettes.
        o.faces([pose[i] for f in liste for i in f], [tuple(range(d, d + len(f))) for f, d in zip(liste, debuts(liste))], mat)

def debuts(liste):
    d = 0
    for f in liste: yield d; d += len(f)

o = Objet("TableCuisineObjets", (2.2, 9.1, 0.75))
creux(o, 0.42, 0.18, 0, 0.07, 0.08, 0.15, "Email", n=14)
fruit(o, (0.368, 0.15, 0.043), 1, 0.043, ("Pomme", "PommeSombre", "PommeClaire", "PommeJaune"), penche=(12, -14), feuille=True)
fruit(o, (0.426, 0.234, 0.042), 4, 0.041, ("Pomme", "PommeSombre", "PommeClaire", "PommeJaune"), penche=(-20, 10))
fruit(o, (0.47, 0.154, 0.05), 3, 0.0395, ("Poire", "PoireSombre", "PoireClaire", "Poire"), poire=True, penche=(14, 24))
creux(o, -0.45, -0.2, 0, 0.085, 0.034, 0.04, "CarreauBleu", "Email"); o.rond(-0.45, -0.2, 0.055, 0.065, 0.032, 0.033, "Terreau", 12); o.tube([(-0.415, -0.2, 0.065), (-0.385, -0.2, 0.06), (-0.385, -0.2, 0.03), (-0.417, -0.2, 0.02)], 0.006, "CarreauBleu")
o.fini()
suspension("SuspensionCuisine", 2.2, 9.1, 1.72)
enregistre("cuisine")
