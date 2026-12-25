"""Crée les objets du salon et les exporte pour Unity.
Lancer : blender -b --factory-startup -P Blender/salon.py
Repère : comme sur le plan. X à droite, Y vers le haut du plan, Z = hauteur, en mètres.
Chaque objet est centré sur sa place au sol. « Salon », « Cable » et « Ville » gardent l'origine du plan."""
import math, os, random, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from outils import *
from perlin import *
from main import ecrit, plan, traits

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
def rideaux(o):
    nu, nv = 28, 14; T = ("Rideau", "RideauSombre", "RideauClair")
    for cote, ext in ((1, 4.92), (-1, 8.08)):
        g = 3 if cote > 0 else 11
        def largeur(z): return 0.37 + 0.025 * lisse((1.9 - z) / 0.9)
        def P(i, j):
            u, t = i / nu, j / nv; z = 2.345 - 1.41 * t; l = largeur(z); ph = (u * 4.5 + 0.55 * perlin(Vector((u * 3, z * 0.8, g))) * lisse(t * 3)) * 2 * math.pi
            amp = 0.026 + 0.014 * perlin(Vector((u * 2, z * 1.3, g + 5))) - 0.008 * math.exp(-((z - 1.32) / 0.12) ** 2)
            x = u * l + 0.012 * perlin(Vector((z * 2, u * 2, g + 2))); y = 11.828 + math.cos(ph) * amp + 0.012 * perlin(Vector((u * 4, z * 3.5, g + 8)))
            return Vector((ext + cote * x, min(y, 11.875), z + (0.012 * perlin(Vector((u * 5, 1, g))) if j == nv else 0)))
        # Le creux des plis est plus sombre, l'ourlet aussi.
        def couleur(i, j, m):
            c = (m.y - 11.828) / 0.026 + 0.7 * perlin(m * 6)
            if j in (nv - 2, nv - 4): return "Coussin" if c < 0.3 else "CoussinSombre"
            return "RideauSombre" if c > 0.55 or j == nv - 1 else "RideauClair" if c < -0.75 else "Rideau"
        grille(o, P, nu, nv, couleur)
        # Anneaux
        for k in range(7): x = ext + cote * (0.02 + 0.36 * k / 6); boucle(o, [Vector((x, 11.83 + 0.021 * math.cos(a), 2.352 + 0.021 * math.sin(a))) for a in (2 * math.pi * q / (8) for q in range(8))], 0.0035, "BoisClair", 5)
rideaux(s)
# Goulotte du réseau, du coffret au plafond
s.boite(8.8, 11.84, 0.4, 8.86, 11.892, H - 0.006, "MetalClair")
s.fini()

# ---------- Meubles ----------
def tapis(o):
    # Cases carrées : les losanges tombent juste sur les diagonales.
    c = 0.0925; NX, NY = 24, 18; bx, by = NX * c / 2, NY * c / 2
    X = [-1.33, -1.27] + [-bx - 0.05] + [-bx + c * i for i in range(NX + 1)] + [bx + 0.05, 1.27, 1.33]; Y = [-1.03, -0.97] + [-by - 0.05] + [-by + c * i for i in range(NY + 1)] + [by + 0.05, 0.97, 1.03]
    def P(x, y, z=0):
        bord = max(abs(x) / 1.33, abs(y) / 1.03); v = Vector((x, y, 0)); w = lisse((bord - 0.55) / 0.45)
        return Vector((x + 0.03 * perlin(v * 1.7 + Vector((0, 0, 3))) * w, y + 0.03 * perlin(v * 1.7 + Vector((0, 0, 8))) * w, 0.0145 + z + 0.013 * max(0, perlin(v * 1.9 + Vector((4, 0, 0)))) + 0.012 * w * max(0, perlin(v * 2.4 + Vector((0, 7, 1)))) + 0.0025 * perlin(v * 11)))
    n, m = len(X), len(Y); som = [P(x, y) for x in X for y in Y]; F = []
    def couleur(q):
        x, y = q.x, q.y; u = perlin(Vector((x * 1.8, y * 1.8, 5))) + 0.5 * perlin(Vector((x * 6, y * 6, 2)))
        if abs(x) > 1.27 or abs(y) > 0.97: return "TapisBord" if u < 0.3 else "TapisUse"
        if abs(x) > bx + 0.05 or abs(y) > by + 0.05: return "TapisFond" if u < 0.25 else "TapisClair"
        if abs(x) > bx or abs(y) > by: return "TapisCreme"
        i, j = (x + bx) / c, abs(y / c); d = min(abs(i - k) + j for k in (4, 12, 20)); e = min(abs(i - k) + abs(j - 9) for k in (0, 8, 16, 24))
        if d < 1: return "TapisCreme"
        if d < 2: return "Tissu"
        if d < 3: return "TapisBord" if u < 0.3 else "TapisUse"
        if d < 4: return "TapisFond"
        if d < 5: return "TapisCreme" if u < 0.35 else "TapisUse"
        if e < 1: return "TapisBord"
        if e < 2: return "Tissu"
        return "TapisClair" if u > 0.2 else "TapisFond"
    for i in range(n - 1):
        for j in range(m - 1):
            a, b, k, d = i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1; x, y = (X[i] + X[i + 1]) / 2, (Y[j] + Y[j + 1]) / 2; q = (x + bx) / c; cx = min((4, 12, 20), key=lambda t: abs(q - t)); dedans = abs(q - cx) + abs(y / c) < 5
            sens = (q - cx) * y if dedans else -(q - min((0, 8, 16, 24), key=lambda t: abs(q - t))) * y
            for t, dx, dy in (((a, b, d), -1, -1), ((b, k, d), 1, 1)) if sens > 0 else (((a, b, k), 1, -1), ((a, k, d), -1, 1)):
                ex, ey = (X[i + 1] - X[i]) / 6 * dx, (Y[j + 1] - Y[j]) / 6 * dy; F.append((couleur(Vector((x + ex, y + ey, 0))), t))
    maille(o, som, F)
    # Tranche et franges
    T = [i * m for i in range(n)] + [(n - 1) * m + j for j in range(1, m)] + [i * m + m - 1 for i in range(n - 2, -1, -1)] + [j for j in range(m - 2, 0, -1)]; N = len(T); s2 = [som[i] for i in T] + [Vector((som[i].x, som[i].y, 0.001)) for i in T]
    maille(o, s2, [("TapisBord", (N + k, N + (k + 1) % N, (k + 1) % N, k)) for k in range(N)])
    nb = 40
    for s in (-1, 1):
        for k in range(nb):
            y = -1.0 + 2.0 * k / (nb - 1); a = P(s * 1.325, y); a.z -= 0.003; g = perlin(Vector((y * 14, s, 0))); b = Vector((a.x + s * (0.055 + 0.015 * g), a.y + 0.025 * perlin(Vector((y * 9, s, 4))), 0.005)); o.tube([a, a.lerp(b, 0.5) + Vector((0, 0.004 * g, 0.004)), b], 0.0045, "TapisCreme", 4)
o = Objet("Tapis", (6.3, 8.2, 0)); tapis(o); o.fini()

def canape(o):
    T, C = ("Tissu", "TissuSombre", "TissuMoyen"), ("TissuClair", "TissuMoyen", "TissuVif")
    for x in (-0.38, 0.38):
        for y in (-0.56, 0.56): o.rond(x, y, 0, 0.1, 0.02, 0.03, "BoisFonce", 8)
    mou(o, -0.44, -0.63, 0.09, 0.42, 0.63, 0.29, 0.03, T, 1, bosse=0.004)
    mou(o, -0.45, -0.65, 0.2, -0.2, 0.65, 0.85, 0.075, T, 2, gonfle=(0.015, 0, 0.012), bosse=0.008, pli=0.004)
    for y in (-1, 1): mou(o, -0.43, min(y * 0.66, y * 0.5), 0.12, 0.43, max(y * 0.66, y * 0.5), 0.565, 0.06, T, 4 + y, gonfle=(0.008, 0.008, 0.01), bosse=0.007, pli=0.004)
    # Assises : l'une garde la marque de quelqu'un.
    mou(o, -0.22, -0.5, 0.27, 0.455, -0.002, 0.42, 0.045, C, 7, gonfle=(0.018, 0, 0.03), bosse=0.009, pli=0.007, creux=[((0.08, -0.25, 0.45), 0.17, 0.034)], passepoil=(2, 1, "TissuSombre"))
    mou(o, -0.22, 0.002, 0.27, 0.455, 0.5, 0.42, 0.045, C, 8, gonfle=(0.018, 0, 0.034), bosse=0.009, pli=0.007, creux=[((0.12, 0.27, 0.45), 0.13, 0.014)], passepoil=(2, 1, "TissuSombre"))
    for y, g in ((-0.497, 9), (0.004, 10)): mou(o, -0.25, y, 0.42, -0.1, y + 0.492, 0.8, 0.055, C, g, gonfle=(0.045, 0, 0.012), bosse=0.01, pli=0.008, creux=[((-0.05, y + 0.25, 0.62), 0.12, 0.012)], tourne=-9, passepoil=(0, 1, "TissuSombre"))
    M = Matrix.Rotation(math.radians(7), 3, "X") @ Matrix.Rotation(math.radians(-24), 3, "Y") @ Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0)))
    oreiller(o, (0.035, -0.3, 0.605), 0.37, 0.36, 0.15, M, ("Coussin", "CoussinSombre", "CoussinClair"), 3, "CoussinSombre")
    # Plaid jeté sur l'accoudoir
    L = [(0.488, 0.45), (0.489, 0.52), (0.505, 0.568), (0.54, 0.586), (0.6, 0.588), (0.645, 0.575), (0.672, 0.535), (0.68, 0.46), (0.683, 0.36), (0.686, 0.21)]; nu, nv = 8, 12
    def trace(s): s *= len(L) - 1; i = min(int(s), len(L) - 2); f = s - i; return Vector((0, L[i][0] + (L[i + 1][0] - L[i][0]) * f, L[i][1] + (L[i + 1][1] - L[i][1]) * f))
    def nappe(i, j):
        u, s = i / nu, j / nv; p = trace(s * (0.95 + 0.05 * perlin(Vector((u * 3, 0.4, 2))))); t = trace(min(1, s + 0.02)) - trace(max(0, s - 0.02)); n = Vector((0, t.z, -t.y)).normalized(); n = -n if n.z < 0 or (abs(n.z) < 0.3 and s > 0.5 and n.y < 0) or (s < 0.2 and n.y > 0) else n
        libre = lisse((s - 0.55) / 0.45); p.x = -0.12 + 0.42 * u + 0.018 * perlin(Vector((s * 3, u, 7))) + (u - 0.5) * 0.05 * libre
        return p + n * (0.006 + (0.004 + 0.022 * libre) * (0.6 + perlin(Vector((u * 5.5, s * 0.9, 5))) * 1.5))
    def bandes(i, j, m): return "Coussin" if j in (1, 10) else "PlaidOmbre" if perlin(m * 9) < -0.12 else "Plaid"
    grille(o, nappe, nu, nv, bandes)
    for i in range(nu + 1):
        p = nappe(i, nv); q = p + Vector((0.006 * perlin(p * 40), 0.004, -0.032 - 0.008 * perlin(p * 60))); o.tube([p, (p + q) / 2 + Vector((0.002, 0.002, 0)), q], 0.0028, "Plaid", 4)
o = Objet("Canape", (5.05, 8.35, 0)); canape(o)
for v in o.bm.verts:  # accoudoirs et plaid serrés, pour tenir dans la place du canapé
    if abs(v.co.y) > 0.5: v.co.y = math.copysign(0.5 + (abs(v.co.y) - 0.5) * 0.7, v.co.y)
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

def plante(o):
    n = 14; T = ("TerreCuite", "TerreSombre", "TerreClaire")
    pro = [(0, 0.001), (0, 0.118), (0.02, 0.126), (0.07, 0.143), (0.12, 0.157), (0.18, 0.168), (0.235, 0.174), (0.243, 0.188), (0.262, 0.194), (0.288, 0.194), (0.3, 0.187), (0.3, 0.17), (0.27, 0.164)]
    tourne(o, pro, T, 2, 0.035, n)
    tourne(o, [(0.012, 0.2), (0.022, 0.205), (0.022, 0.196), (0.012, 0.185), (0.006, 0.12)], T, 5, 0.02, n); o.rond(0, 0, 0.001, 0.012, 0.15, 0.2, "TerreSombre", n)
    N = 7
    def terre(i, j): a, r = 2 * math.pi * i / n, 0.168 * (1 - j / N); return Vector((r * math.cos(a), r * math.sin(a), 0.278 + 0.018 * (1 - (r / 0.168) ** 2) + 0.022 * perlin(Vector((r * math.cos(a) * 16, r * math.sin(a) * 16, 4)))))
    grille(o, terre, n, N, ("Terreau", "Terreau", "TerreauClair"), 22, double=False)
    hasard = random.Random(8)
    seche, olive, brune = ("FeuilleSeche", "FeuilleBrune", "ManteauOcre"), ("FeuilleOlive", "ManteauOcre", "FeuilleOlive"), ("FeuilleBrune", "Paillasson", "FeuilleSeche")
    for i in range(17):
        a = i * 2.4 + hasard.uniform(-0.2, 0.2); k = i / 16; haut = 0.62 + 0.4 * (1 - k) + hasard.uniform(-0.04, 0.04); ouvre = 0.03 + 0.11 * k; d = Vector((math.cos(a), math.sin(a), 0))
        p0 = d * 0.035 + Vector((0, 0, 0.28)); pl = [p0.lerp(d * ouvre + Vector((0, 0, haut)), t) + Vector((perlin(Vector((t * 2, i, 0))), perlin(Vector((t * 2, i, 9))), 0)) * 0.035 * math.sin(math.pi * t) + d * 0.02 * math.sin(math.pi * t) for t in [x / 4 for x in range(5)]]
        o.tube(pl, 0.0055, "Paillasson" if i % 3 else "FeuilleOlive", 5)
        feuille(o, pl[-1], d * 0.75 + Vector((0, 0, 0.75 - 0.5 * k)), hasard.uniform(0.2, 0.25), hasard.uniform(0.04, 0.052), 1.7 + 0.5 * k, olive if i % 5 in (0, 2) else brune if i % 5 == 4 else seche, i)
        if i % 2 == 0: feuille(o, pl[len(pl) // 2 + 1], (d + Vector((-d.y, d.x, 0)) * (0.9 if i % 4 else -0.9)) + Vector((0, 0, 0.6)), 0.15, 0.032, 2.0, seche if i % 4 else olive, i + 30)
    for a, r, s in ((3.5, 0.27, 1), (4.4, 0.33, 2.4), (5.3, 0.27, 4), (5.9, 0.35, 5.1)):
        feuille(o, (r * math.cos(a), r * math.sin(a), 0.02), Vector((math.cos(s), math.sin(s), 0.25)), 0.13, 0.03, 0.45, brune if r > 0.3 else seche, a * 9)
# Personne ne l'arrose plus : elle sèche, des feuilles sont tombées.
o = Objet("Plante", (4.5, 11.5, 0)); plante(o)
for v in o.bm.verts:  # bouts de feuilles rentrés, pour tenir dans la place de la plante
    r = math.hypot(v.co.x, v.co.y)
    if r > 0.24: v.co.x *= (0.24 + (r - 0.24) * 0.5) / r; v.co.y *= (0.24 + (r - 0.24) * 0.5) / r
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
# Plan du quartier : un bloc de couleur par endroit, avec son nom. Les rues sont le blanc du papier.
fiche(0.03, 1.47, 0.9, 0.74, "Papier", 1)
carte = plan((fx - 0.004, 0.03, 1.455), "-X", 1)
def bloc(points, mat, devant=0): o.faces([carte(*p) - Vector((devant, 0, 0)) for p in points], [tuple(range(len(points)))], mat)
def nom(mots, u, v, haut=0.024, mat="Encre"): p = carte(u, v); o.texte(mots, p.x - 0.003, p.y, p.z, haut, mat, "-X", 1)
bloc([(-0.42, 0.06), (-0.17, 0.09), (-0.17, 0.29), (-0.42, 0.29)], "CarreauBleu"); bloc([(-0.14, 0.09), (0.13, 0.07), (0.13, 0.29), (-0.14, 0.29)], "Poire"); bloc([(0.16, 0.07), (0.42, 0.04), (0.42, 0.29), (0.16, 0.29)], "CartePlan")
bloc([(-0.42, -0.32), (-0.2, -0.32), (-0.17, 0.06), (-0.42, 0.03)], "AfficheOrange"); bloc([(-0.17, -0.32), (0.1, -0.32), (0.13, 0.04), (-0.14, 0.06)], "CouetteRoseClair"); bloc([(0.13, -0.32), (0.42, -0.32), (0.42, 0.01), (0.16, 0.04)], "CarreauVert")
for mots, u, v in (("TOUR ALTÉA", -0.295, 0.255), ("LA PLACE", -0.005, 0.255), ("PASSERELLE", 0.29, 0.255), ("CHEZ NOUS", -0.305, -0.29), ("GALERIE", -0.035, -0.29), ("PARKING", 0.275, -0.29)): nom(mots, u, v, 0.022)
# Petite maison : l'immeuble
bloc([(-0.34, -0.2), (-0.26, -0.2), (-0.26, -0.1), (-0.34, -0.1)], "Papier", 0.003); bloc([(-0.36, -0.1), (-0.24, -0.1), (-0.3, -0.04)], "LivreRouge", 0.003)
# Fermés par Altéa : hachurés et barrés au feutre rouge
rouge = lambda u, v: carte(u, v) + Vector((-0.005, 0, 0))
for u, v in ((-0.005, 0.158), (0.29, 0.146), (0.275, -0.13)):
    traits(o, [[(u - 0.09, v - 0.06), (u, v + 0.003), (u + 0.092, v + 0.062)], [(u - 0.088, v + 0.06), (u + 0.004, v - 0.004), (u + 0.09, v - 0.062)]], rouge, 0.013, "FilRouge")
    traits(o, [[(u + 0.118 * math.cos(t * 0.42 + 0.3) * (1 + t * 0.004), v + 0.072 * math.sin(t * 0.42 + 0.3) * (1 + t * 0.004)) for t in range(17)]], rouge, 0.006, "FilRouge")
e = [fiche(-0.92, 1.72, 0.2, 0.25, "Papier", 5, "PhotoBleue"), fiche(-0.6, 1.5, 0.2, 0.25, "Papier", -4, "PhotoGrise"), fiche(-0.93, 1.12, 0.17, 0.17, "NoteJaune", -6),
     fiche(0.62, 1.74, 0.2, 0.25, "Papier", -3, "PhotoGrise"), fiche(0.96, 1.58, 0.2, 0.25, "Papier", 6, "PhotoBleue"), fiche(0.68, 1.2, 0.17, 0.17, "NoteJaune", 4),
     fiche(1.0, 1.05, 0.24, 0.32, "Papier", -3), fiche(-0.55, 1.02, 0.24, 0.3, "Papier", 3), fiche(0.02, 0.96, 0.3, 0.17, "NoteJaune", -3)]
note = plan((fx - 0.0042, 0.02, 0.96), "-X", 3)
ecrit(o, "Ce n'est pas", lambda u, v: note(u, v + 0.028), 0.021, 0.0036, "Encre", 2); ecrit(o, "une panne.", lambda u, v: note(u + 0.01, v - 0.032), 0.021, 0.0036, "Encre", 5)
c = [(fx - 0.012, 0.03, 1.62), (fx - 0.012, 0.06, 1.36)]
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

# Câble orange de Moka, jusqu'à la penderie. Le mou fait une boucle devant le bureau.
def libre(p): return lisse((p.y - 4.0) / 0.5) * lisse((10.9 - p.y) / 0.3) * (0.35 if p.y > 10.15 and p.x > 7.6 else 1) * (0.5 if 5 < p.y < 5.9 else 1)
o = Objet("Cable")
cable(o, [(6.62, 11.42, 0.87), (6.76, 11.42, 0.85), (6.8, 11.3, 0.765), (6.78, 10.95, 0.765), (6.76, 10.87, 0.74), (6.74, 10.86, 0.3), (6.7, 10.82, 0.03), (6.5, 10.35, 0.02), (6.8, 10.25, 0.02), (7.55, 10.27, 0.02),
    (7.95, 10.24, 0.02), (8.12, 10.34, 0.02), (8.13, 10.53, 0.02), (7.96, 10.62, 0.02), (7.79, 10.53, 0.02), (7.78, 10.36, 0.026), (7.94, 10.25, 0.05), (8.16, 10.2, 0.02), (8.36, 10.22, 0.02),
    (8.47, 10.1, 0.02), (8.43, 9, 0.02), (8.46, 7.6, 0.02), (8.44, 6.4, 0.02), (8.42, 5.85, 0.02), (8.25, 5.75, 0.02), (7.55, 5.76, 0.02), (7.42, 5.65, 0.02), (7.4, 5.2, 0.02), (7.5, 5.02, 0.02), (8.15, 4.94, 0.02),
    (8.3, 4.8, 0.02), (8.3, 4.2, 0.02), (8.3, 3.6, 0.02)], libre, (0.47, 0.62, 0.75))
o.fini()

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
