"""Crée les prises de courant et les fils de l'appartement, dans le repère de son plan. Choix A d'Arthur : prises rondes en porcelaine.
Une prise est dessinée contre un mur en y = 0, tournée vers -Y, centrée en z = 0.
Lancer : blender -b --factory-startup -P Blender/prises.py"""
import math, os, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Matrix, Vector
from outils import *
from perlin import *
from formes import *
from helene_objets import sur

def TR(x, y, z, t=0): return Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(t), 4, "Z")
CREME = ("CremeEmail", "MokaSale", "ToucheClaire"); BRUN = ("PlastiqueNoir", "MetalFonce", "PlastiqueNoir")
VERS_MUR = Matrix.Rotation(math.pi / 2, 4, "X")  # Z du profil vers -Y
RA = 0.0048   # rayon du fil
SOL = 0.0135  # hauteur d'un fil posé sur le parquet

def fil(o, pts, r, tons, g=0, pas=0.03):
    """Fil souple à six pans, bosselé au bruit de Perlin. Les points donnés sont exacts."""
    L = courbe(pts, pas); n = 6; som, F, c = [], [], None
    for i, p in enumerate(L):
        s = (L[min(i + 1, len(L) - 1)] - L[max(i - 1, 0)]).normalized(); c = s.orthogonal().normalized() if c is None else (c - s * c.dot(s)).normalized(); d = s.cross(c); e = r * (1 + 0.12 * perlin(p * 23))
        som += [p + (c * math.cos(k * math.pi / 3) + d * math.sin(k * math.pi / 3)) * e for k in range(n)]
    for i in range(len(L) - 1): m = ton(L[i], tons, 9, g); F += [(m, (i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k)) for k in range(n)]
    maille(o, som, F + [(tons[0], tuple(range(n))[::-1]), (tons[0], tuple(range(len(som) - n, len(som))))])

def trous(o, x, y, k=1):
    for s in (-1, 1): o.rond(x + s * 0.0095 * k, 0, y - 0.0012, y + 0.002, 0.0032 * k, 0.0032 * k, "PlastiqueNoir", 7, "Y")
    o.rond(x, 0.0125 * k, y - 0.011, y + 0.002, 0.0026, 0.0026, "Laiton", 6, "Y")  # broche de terre

def ronde(o, x, fiche):
    """A : prise ronde en porcelaine, vis de laiton, fiche brune en forme de cloche."""
    d = Objet("t"); tourne(d, [(0, 0.05), (0.008, 0.052), (0.016, 0.047), (0.021, 0.038), (0.021, 0.026), (0.011, 0.0235), (0.011, 0.0005)], lambda p: ton(p, CREME, 24, x * 9, 0.2), 3, 0.02, 14); sur(o, lambda q: fusion(q, d), Matrix.Translation((x, 0, 0)) @ VERS_MUR)
    trous(o, x, -0.011)
    if fiche: f = Objet("t"); tourne(f, [(0.011, 0.0005), (0.011, 0.0215), (0.027, 0.0225), (0.034, 0.018), (0.05, 0.0125), (0.062, 0.008), (0.066, 0.0005)], BRUN, 5, 0.03, 11); sur(o, lambda q: fusion(q, f), Matrix.Translation((x, 0, 0)) @ VERS_MUR)

def pose_prise(o, mur, fiches, t):
    """mur : point du mur derrière la prise. Rend les bouts de fil, à gauche et à droite vues de face."""
    M = TR(mur[0], mur[1], 0.27, t)
    for s in (-1, 1): sur(o, lambda q: ronde(q, s * 0.056, s in fiches), M)
    return {s: [M @ Vector((s * 0.056, -0.064, 0)), M @ Vector((s * 0.058, -0.085, -0.014)), M @ Vector((s * 0.062, -0.096, -0.07))] for s in (-1, 1)}

def salon_lampe(o):
    f = pose_prise(o, (4.86, 5.508), (1,), 180); e = f[1]
    fil(o, [(4.47, 5.755, 0.02), (4.53, 5.7, SOL), (4.66, 5.69, SOL), (4.78, 5.79, SOL), (4.9, 5.76, SOL), (4.88, 5.66, SOL), (4.8, 5.62, 0.03)] + e[::-1], RA, BRUN)

def salon_moka(o):
    f = pose_prise(o, (8.08, 11.892), (-1, 1), 0); g, d = f[-1], f[1]
    fil(o, [(6.3, 11.69, 0.85), (6.34, 11.75, 0.82), (6.42, 11.815, 0.755), (6.5, 11.845, 0.6), (6.62, 11.84, 0.2), (6.8, 11.8, 0.03), (7.0, 11.72, SOL), (7.3, 11.62, SOL), (7.6, 11.7, SOL), (7.86, 11.62, SOL), (7.98, 11.7, SOL), (8.0, 11.77, 0.05)] + g[::-1], RA, BRUN)
    fil(o, [(8.36, 11.66, 0.07), (8.31, 11.65, 0.045), (8.24, 11.6, SOL), (8.15, 11.62, SOL), (8.13, 11.72, SOL), (8.14, 11.78, 0.06)] + d[::-1], RA, BRUN, 3)

def elias(o):
    f = pose_prise(o, (2.1, 3.108), (-1,), 180); e = f[-1]
    fil(o, [(2.555, 3.285, 0.757), (2.5, 3.25, 0.756), (2.43, 3.23, 0.757), (2.388, 3.225, 0.742), (2.37, 3.23, 0.6), (2.36, 3.26, 0.2), (2.34, 3.3, 0.03), (2.26, 3.36, SOL), (2.16, 3.33, SOL), (2.15, 3.25, 0.03)] + e[::-1], RA, BRUN)

def helene(o):
    f = pose_prise(o, (12.892, 8.6), (-1,), -90); e = f[-1]  # -1 : du côté du chevet
    fil(o, [(12.665, 9.448, 0.607), (12.71, 9.38, 0.606), (12.72, 9.15, 0.606), (12.76, 8.95, 0.607), (12.77, 8.885, 0.59), (12.77, 8.86, 0.45), (12.75, 8.84, 0.12), (12.72, 8.8, SOL), (12.66, 8.7, SOL), (12.7, 8.62, SOL), (12.77, 8.64, 0.05)] + e[::-1], RA, BRUN)

def atelier(o):
    f = pose_prise(o, (9.75, 2.892), (-1,), 0); e = f[-1]
    fil(o, [(9.37, 2.168, 0.79), (9.39, 2.205, 0.798), (9.42, 2.245, 0.783), (9.435, 2.272, 0.735), (9.45, 2.29, 0.4), (9.46, 2.34, 0.05), (9.5, 2.45, SOL), (9.64, 2.56, SOL), (9.78, 2.5, SOL), (9.82, 2.62, SOL), (9.73, 2.73, SOL), (9.695, 2.78, 0.05)] + e[::-1], RA, BRUN)

for nom, dessins in (("PrisesSalon", (salon_lampe, salon_moka)), ("PrisesElias", (elias,)), ("PrisesHelene", (helene,)), ("PrisesAtelier", (atelier,))):
    o = Objet(nom)
    for dessin in dessins: dessin(o)
    o.fini()
enregistre("prises")
