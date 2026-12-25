"""Crée les objets : la cuisine.
Lancer : blender -b --factory-startup -P Blender/cuisine.py"""
import math, os, random, sys
from mathutils import Matrix, Vector, noise
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from outils import *
from cuisine_objets import *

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
for a, b, c, d in ((-1.52, 0.09, -0.7, 0.86), (-0.7, 0.09, -0.36, 0.74), (-0.36, 0.09, 0.64, 0.86), (1.12, 0.09, 1.52, 0.86), (0.64, 0.09, 1.12, 0.22), (0.64, 0.62, 1.12, 0.86)): o.boite(a, -0.285, b, c, 0.31, d, "MeubleCuisine", 0)
# Et un trou sous l'évier.
for y1, y2 in ((-0.285, -0.175), (0.165, 0.31)): o.boite(-0.7, y1, 0.74, -0.36, y2, 0.86, "MeubleCuisine", 0)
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
for a, b, c, d in ((-1.54, -0.315, -0.7, 0.31), (-0.36, -0.315, 1.54, 0.31), (-0.7, -0.315, -0.36, -0.175), (-0.7, 0.165, -0.36, 0.31)): o.boite(a, b, 0.86, c, d, 0.9, "BoisClair", 0)
f = -0.285
for a, b in ((-0.9, -0.42), (-0.42, 0.06)): porte(o, False, f, -1, a, 0.1, b, 0.85)
for z in (0.1, 0.35, 0.6): porte(o, False, f, -1, 0.06, z, 0.56, z + 0.25)
porte(o, False, f, -1, 1.2, 0.1, 1.51, 0.85)
four(o); lavabo(o)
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
def pose(f, x, y, z, tour=0):
    d = Objet("t"); f(d); pose_(o, d, Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(tour), 4, "Z"))
pose(robinet, 1.13, 11.8, 0.9); pose(casserole, 2.4, 11.68, 0.938); pose(ustensiles, 3.02, 11.7, 0.9)
pose(theiere, 0.45, 10.75, 0.9); pose(pots, 0.24, 11.0, 0.9)
pose(planchette, 0.425, 9.975, 0.9, 8); pose(pain, 0.425, 9.975, 0.9275, 8)
# Placards hauts et hotte
o.boite(0.12, 11.57, 1.48, 1.95, 11.89, 2.15, "MeubleCuisine", 0.004)
for i in range(4): porte(o, False, 11.57, -1, 0.13 + i * 0.4525, 1.485, 0.13 + (i + 1) * 0.4525, 2.145)
o.boite(2.2, 11.5, 1.62, 2.85, 11.89, 1.7, "MetalClair", 0.006); o.faces([(2.2, 11.5, 1.7), (2.85, 11.5, 1.7), (2.85, 11.89, 1.7), (2.2, 11.89, 1.7), (2.4, 11.66, 1.95), (2.65, 11.66, 1.95), (2.65, 11.89, 1.95), (2.4, 11.89, 1.95)], [(0, 1, 5, 4), (1, 2, 6, 5), (3, 0, 4, 7)], "MetalClair"); o.boite(2.4, 11.66, 1.94, 2.65, 11.89, H - 0.007, "MetalClair", 0)
# Étagère et tableau du mur du bas, tournés vers la pièce
pose(bols, 1.9, 7.81, 1.53, 180); pose(tableau_, 1.9, 7.71, 1.975, 180)
o.fini()

o = Objet("TableCuisine", (2.2, 9.1, 0))
o.boite(-0.7, -0.5, 0.71, 0.7, 0.5, 0.75, "BoisClair", 0.01); o.boite(-0.62, -0.42, 0.64, 0.62, 0.42, 0.71, "BoisFonce", 0.004)
for x in (-0.6, 0.6):
    for y in (-0.4, 0.4): o.boite(x - 0.035, y - 0.035, 0, x + 0.035, y + 0.035, 0.66, "BoisFonce")
for x, a in ((-0.3, 0), (0.3, 40)): d = Objet("t"); tabouret(d); pose_(o, d, Matrix.Translation((x, -0.28, 0)) @ Matrix.Rotation(math.radians(a), 4, "Z"))  # rangés dessous
o.fini()

# Photo d'anniversaire : Elias enfant derrière son gâteau, et la date écrite à la main dessous. C'est le code de sa chambre.
o = Objet("PhotoAnniversaire", (2.2, 9.0, 0.75))
photoelias(o)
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
d = Objet("t"); tassetable(d); fusion(o, d, -0.45, -0.2)
o.fini()
o = Objet("SuspensionCuisine", (2.2, 9.1, 0)); plafonnier(o); o.fini()
enregistre("cuisine")
