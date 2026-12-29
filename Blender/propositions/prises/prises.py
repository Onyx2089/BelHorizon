"""Prises de courant et fils de l'appartement, en A et B. Repère du plan : X, Y du plan, Z la hauteur.
Une prise est dessinée contre un mur en y = 0, tournée vers -Y, centrée en z = 0."""
from outils import *
from perlin import *
from formes import *
from helene_objets import sur
def TR(x, y, z, t=0): return Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(t), 4, "Z")
CREME = ("CremeEmail", "MokaSale", "ToucheClaire"); BRUN = ("PlastiqueNoir", "MetalFonce", "PlastiqueNoir"); GRIS = ("MokaTache", "MokaOmbre", "MokaSale")
VERS_MUR = Matrix.Rotation(math.pi / 2, 4, "X")  # Z du profil vers -Y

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

def bloc(o, x, fiche):
    """B : boîtier double posé sur le mur, bords arrondis, fiche plate coudée vers le bas."""
    for s in (-1, 1):
        cx = x + s * 0.037; o.rond(cx, 0, -0.0375, -0.034, 0.0265, 0.0275, "MokaTache", 12, "Y"); o.rond(cx, 0, -0.0385, -0.034, 0.0225, 0.0225, "MokaOmbre", 12, "Y"); trous(o, cx, -0.0385)
        if s in fiche: mou(o, cx - 0.018, -0.066, -0.026, cx + 0.018, -0.0385, 0.021, 0.007, GRIS, 4 + s, bosse=0.0007, pas=0.02); o.rond(cx, -0.052, -0.042, -0.022, 0.0055, 0.008, "MokaOmbre", 7)
def boitier_b(o, x, fiche):
    mou(o, x - 0.08, -0.036, -0.044, x + 0.08, 0, 0.044, 0.009, lambda p: ton(p, CREME, 15, 2, 0.2), 2, bosse=0.0008, pas=0.035); bloc(o, x, fiche)
    o.boite(x - 0.0015, -0.0368, -0.034, x + 0.0015, -0.034, 0.034, "MokaTache", 0)

def attache(o, p, M):  # petit cavalier cloué au-dessus de la plinthe
    d = Objet("t"); d.boite(-0.006, -0.0135, -0.0065, 0.006, 0.001, 0.0065, "MokaCreme", 0.0015); d.rond(0, 0.0105, -0.004, 0.001, 0.003, 0.003, "Laiton", 6, "Y"); d.boite(-0.004, -0.004, 0.004, 0.004, 0.001, 0.014, "MokaCreme", 0.001); sur(o, lambda q: fusion(q, d), Matrix.Translation(p) @ M)

RA, RB = 0.0048, 0.0042
def pose_prise(o, b, mur, x, fiches, t):
    """mur : (x, y) du point du mur derrière la prise. Rend la position des bouts de fil, à gauche et à droite vues de face."""
    z = 0.168 if b else 0.27; M = TR(mur[0], mur[1], z, t)
    if b: sur(o, lambda q: boitier_b(q, 0, fiches), M)
    else:
        for s in (-1, 1): sur(o, lambda q: ronde(q, s * 0.056, s in fiches), M)
    P = lambda s, *v: M @ Vector(v)
    if b: return {s: [M @ Vector((s * 0.037, -0.052, -0.04)), M @ Vector((s * 0.037, -0.05, -0.055))] for s in (-1, 1)}
    return {s: [M @ Vector((s * 0.056, -0.064, 0)), M @ Vector((s * 0.058, -0.085, -0.014)), M @ Vector((s * 0.062, -0.096, -0.07))] for s in (-1, 1)}
SOL = 0.0135  # hauteur d'un fil posé sur le parquet

def longe(o, a, b, z=0.0965):
    """Fil tendu sur la plinthe entre deux points du mur, avec ses cavaliers. a et b : (x, y), déjà décalés du mur."""
    A, B = Vector((*a, z)), Vector((*b, z)); d = B - A; n = max(1, round(d.length / 0.32)); ang = math.degrees(math.atan2(d.y, d.x))
    return [A + d * (i / n) + Vector((0, 0, -0.0012 if 0 < i < n else 0)) for i in range(n + 1)]

def salon_lampe(o, b):
    f = pose_prise(o, b, (4.86, 5.508), 0, (1,), 180); e = f[1]
    if b:
        L = longe(o, (4.5, 5.5225), (4.79, 5.5225)); fil(o, [(4.47, 5.755, 0.02), (4.482, 5.7, SOL), (4.485, 5.6, SOL), (4.486, 5.55, 0.02), (4.488, 5.538, 0.07)] + L + [e[1] + Vector((-0.012, -0.012, -0.012)), e[1], e[0]], RB, GRIS)
        for x in (4.55, 4.72): attache(o, (x, 5.508, 0.0965), TR(0, 0, 0, 180))
    else: fil(o, [(4.47, 5.755, 0.02), (4.53, 5.7, SOL), (4.66, 5.69, SOL), (4.78, 5.79, SOL), (4.9, 5.76, SOL), (4.88, 5.66, SOL), (4.8, 5.62, 0.03)] + e[::-1], RA, BRUN)

def salon_moka(o, b):
    f = pose_prise(o, b, (8.08, 11.892), 0, (-1, 1), 0); g, d = f[-1], f[1]
    if b:
        L = longe(o, (6.42, 11.8775), (7.98, 11.8775))
        fil(o, [(6.3, 11.69, 0.85), (6.32, 11.74, 0.83), (6.37, 11.8, 0.77), (6.4, 11.845, 0.7), (6.405, 11.87, 0.3), (6.405, 11.872, 0.14)] + L + [g[1] + Vector((-0.014, 0.012, -0.012)), g[1], g[0]], RB, GRIS)
        for x in (6.6, 6.95, 7.3, 7.65, 7.92): attache(o, (x, 11.892, 0.0965), TR(0, 0, 0))
        fil(o, [(8.36, 11.66, 0.07), (8.31, 11.67, 0.05), (8.24, 11.74, SOL), (8.17, 11.83, 0.02), (8.13, 11.845, 0.06), d[1], d[0]], RB, GRIS, 3)
    else:
        fil(o, [(6.3, 11.69, 0.85), (6.34, 11.75, 0.82), (6.42, 11.815, 0.755), (6.5, 11.845, 0.6), (6.62, 11.84, 0.2), (6.8, 11.8, 0.03), (7.0, 11.72, SOL), (7.3, 11.62, SOL), (7.6, 11.7, SOL), (7.86, 11.62, SOL), (7.98, 11.7, SOL), (8.0, 11.77, 0.05)] + g[::-1], RA, BRUN)
        fil(o, [(8.36, 11.66, 0.07), (8.31, 11.65, 0.045), (8.24, 11.6, SOL), (8.15, 11.62, SOL), (8.13, 11.72, SOL), (8.14, 11.78, 0.06)] + d[::-1], RA, BRUN, 3)

def elias(o, b):
    f = pose_prise(o, b, (2.1, 3.108), 0, (-1,), 180); e = f[-1]
    if b:
        L = longe(o, (2.37, 3.1225), (2.24, 3.1225)); fil(o, [(2.555, 3.285, 0.757), (2.5, 3.24, 0.756), (2.43, 3.19, 0.757), (2.392, 3.155, 0.75), (2.378, 3.13, 0.7), (2.376, 3.124, 0.4), (2.375, 3.124, 0.14)] + L + [e[1] + Vector((0.03, -0.02, -0.012)), e[1], e[0]], RB, GRIS)
        for z in (0.55, 0.3): attache(o, (2.376, 3.108, z), TR(0, 0, 0, 180) @ Matrix.Rotation(math.pi / 2, 4, "Y"))
        attache(o, (2.29, 3.108, 0.0965), TR(0, 0, 0, 180))
    else: fil(o, [(2.555, 3.285, 0.757), (2.5, 3.25, 0.756), (2.43, 3.23, 0.757), (2.388, 3.225, 0.742), (2.37, 3.23, 0.6), (2.36, 3.26, 0.2), (2.34, 3.3, 0.03), (2.26, 3.36, SOL), (2.16, 3.33, SOL), (2.15, 3.25, 0.03)] + e[::-1], RA, BRUN)

def helene(o, b):
    f = pose_prise(o, b, (12.892, 8.6), 0, (-1,), -90); e = f[-1]  # -1 : du côté du chevet
    if b:
        L = longe(o, (12.8775, 8.84), (12.8775, 8.71)); fil(o, [(12.665, 9.448, 0.607), (12.71, 9.4, 0.606), (12.78, 9.2, 0.606), (12.84, 8.96, 0.607), (12.866, 8.89, 0.6), (12.876, 8.865, 0.55), (12.876, 8.86, 0.3), (12.876, 8.858, 0.14)] + L + [e[1] + Vector((0.02, 0.03, -0.012)), e[1], e[0]], RB, GRIS)
        for z in (0.45, 0.25): attache(o, (12.892, 8.86, z), TR(0, 0, 0, -90) @ Matrix.Rotation(math.pi / 2, 4, "Y"))
        attache(o, (12.892, 8.77, 0.0965), TR(0, 0, 0, -90))
    else: fil(o, [(12.665, 9.448, 0.607), (12.71, 9.38, 0.606), (12.72, 9.15, 0.606), (12.76, 8.95, 0.607), (12.77, 8.885, 0.59), (12.77, 8.86, 0.45), (12.75, 8.84, 0.12), (12.72, 8.8, SOL), (12.66, 8.7, SOL), (12.7, 8.62, SOL), (12.77, 8.64, 0.05)] + e[::-1], RA, BRUN)

def atelier(o, b):
    f = pose_prise(o, b, (9.75, 2.892), 0, (-1,), 0); e = f[-1]
    if b:
        L = longe(o, (9.5, 2.8775), (9.64, 2.8775)); fil(o, [(9.37, 2.168, 0.79), (9.38, 2.205, 0.797), (9.39, 2.245, 0.783), (9.395, 2.268, 0.74), (9.4, 2.275, 0.4), (9.41, 2.3, 0.04), (9.43, 2.4, SOL), (9.46, 2.75, SOL), (9.47, 2.85, 0.025), (9.475, 2.868, 0.075)] + L + [e[1] + Vector((-0.02, 0.012, -0.012)), e[1], e[0]], RB, GRIS)
        attache(o, (9.57, 2.892, 0.0965), TR(0, 0, 0))
    else: fil(o, [(9.37, 2.168, 0.79), (9.39, 2.205, 0.798), (9.42, 2.245, 0.783), (9.435, 2.272, 0.735), (9.45, 2.29, 0.4), (9.46, 2.34, 0.05), (9.5, 2.45, SOL), (9.64, 2.56, SOL), (9.78, 2.5, SOL), (9.82, 2.62, SOL), (9.73, 2.73, SOL), (9.695, 2.78, 0.05)] + e[::-1], RA, BRUN)
