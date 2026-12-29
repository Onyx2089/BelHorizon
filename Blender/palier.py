"""Crée les objets : le palier et l'escalier, choisis par Arthur sur photos. Au-dessus, la montée est fermée par une grille.
Lancer : blender -b --factory-startup -P Blender/palier.py"""
import os, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from rez_technique import *
import murs as MU, rez_objets as RO
from murs_rez import Mur, T, ligne, usure
X1, X2, Y1, Y2, BORD, BAS, MI = 0.3, 7.1, 0.2, 2.9, 3.4, 1.2, 1.6
M_, Z_, FOND, HAUT, PL = 0.275, 1.5 / 8, -3.0, 5.6, 2.6
def plaque(o, P, tons, pas=0.3, g=0, f=1.6, bosse=0.0):
    """Surface à quatre coins, en triangles irréguliers. Coins dans le sens direct, vus de face."""
    a, b, c, d = (Vector(p) for p in P); nu, nv = max(1, round((b - a).length / pas)), max(1, round((d - a).length / pas)); som, F = [], []; w = (b - a).cross(d - a).normalized()
    for i in range(nu + 1):
        for j in range(nv + 1):
            u, v = i / nu, j / nv; p = a.lerp(b, u).lerp(d.lerp(c, u), v)
            if 0 < i < nu: p += (b - a).normalized() * pas * 0.6 * perlin(p * 3.1 + Vector((g, 0, 1)))
            if 0 < j < nv: p += (d - a).normalized() * pas * 0.6 * perlin(p * 3.1 + Vector((5, g, 0)))
            if 0 < i < nu and 0 < j < nv: p += w * bosse * perlin(p * 5)
            som.append(p)
    for i in range(nu):
        for j in range(nv):
            q = [i * (nv + 1) + j, (i + 1) * (nv + 1) + j, (i + 1) * (nv + 1) + j + 1, i * (nv + 1) + j + 1]
            for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3])) if (i + j) % 2 else ((q[0], q[1], q[3]), (q[1], q[2], q[3])): F.append((ton(sum((som[k] for k in t), Vector()) / 3, tons, f, g, 0.12), t))
    maille(o, som, F)
# ---------- Murs ----------
def mur(o, v, fixe, vers, a, b, z1, z2, sols, k, trous=()):
    """Mur de la cage : la bande peinte suit les marches. sols : (début, hauteur, fin, hauteur)."""
    m = Mur(o, v, fixe - vers * 0.003, vers, a, b, trous); m.morceaux = [(p, z1 if q == 0 else q, r, z2) for p, q, r, _ in m.morceaux]
    m.fond(z1, z2, T("RezGris")); haut = 1.1; L, D = [], []
    for u, h, w, j in sols:
        n = max(1, round(abs(w - u) / 0.4)); X = [u + (w - u) * i / n for i in range(n + 1)]; H_ = [h + (j - h) * i / n for i in range(n + 1)]
        for i in range(n):
            x, y, p, q = X[i], X[i + 1], H_[i], H_[i + 1]; c = haut * (0.5 + 0.25 * perlin(Vector((x * 3, h, m.g)))); t = T("RezBleu"); G = lambda s, r=0.0: m.nuance(x + r, p + s, t, 1.6)
            L += [(G(0.2), [(x, p - 0.2), (y, q - 0.2), (y, q + c)]), (G(0.5, 0.2), [(x, p - 0.2), (y, q + c), (x, p + c)]), (G(0.8), [(x, p + c), (y, q + c), (y, q + haut)]), (G(1.0, 0.2), [(x, p + c), (y, q + haut), (x, p + haut)])]
            for s, e, t in (((0, 0.045, T("RezListel")), (0.07, 0.016, T("RezOrange")))): D.append((t, [(x, p + haut + s), (y, q + haut + s), (y, q + haut + s + e), (x, p + haut + s + e)]))
        if h == j == 0:
            e, f = sorted((fixe, fixe + vers * 0.022))
            for p, q, r, _ in m.morceaux:
                p, r = max(p, u), min(r, w)
                if q <= 0 and r - p > 0.01: o.boite(*((e, p, 0, f, r, 0.09) if v else (p, e, 0, r, f, 0.09)), "RezPlinthe", 0)
    m.motifs(L, z1, z2); m.motifs(D, z1, z2, d=0.0117)
    E = [(t, P) for t, P in usure(m, 0.6, 0.2 if z1 == 0 else -1.8, 2.3, "RezGrisOmb", k)]; m.motifs(E, z1, z2, d=0.0124); return m
def murs(o):
    bas1, bas2 = [(X1, -1.5, BAS, -1.5), (BAS, -1.5, BORD, 0)], [(X1, -1.5, BAS, -1.5), (BAS, -1.5, BORD, -3)]; h1, h2 = [(X1, 1.5, BAS, 1.5), (BAS, 1.5, BORD, 0)], [(X1, 1.5, BAS, 1.5), (BAS, 1.5, BORD, 3)]
    mur(o, True, X2, -1, Y1, Y2, 0, PL, [(Y1, 0, Y2, 0)], 1); s = mur(o, False, Y1, 1, BORD, X2, 0, PL, [(BORD, 0, X2, 0)], 2); mur(o, False, Y2, -1, BORD, X2, 0, PL, [(BORD, 0, X2, 0)], 3, [(5, 6, 0, 2.2)])
    mur(o, False, Y1, 1, X1, BORD, FOND, HAUT, bas2 + h1, 4); mur(o, False, Y2, -1, X1, BORD, FOND, HAUT, bas1 + h2, 5); mur(o, True, X1, 1, Y1, Y2, FOND, HAUT, [(Y1, -1.5, Y2, -1.5), (Y1, 1.5, Y2, 1.5)], 6)
    # Dos des marches, vu du couloir d'en bas
    mur(o, True, BORD, 1, MI, Y2, FOND, -0.11, [(MI, -3, Y2, -3)], 7)
    # Plafond du palier, tranche de l'étage du dessus, haut de la cage dans le noir
    c = trio("BetonClair"); plaque(o, [(BORD, Y1, PL - 0.004), (BORD, Y2, PL - 0.004), (X2, Y2, PL - 0.004), (X2, Y1, PL - 0.004)], c, 0.7, 1); n = trio("RezTole"); plaque(o, [(BORD, Y2, PL), (BORD, Y1, PL), (BORD, Y1, 3), (BORD, Y2, 3)], n, 0.5, 2)
    plaque(o, [(BORD + 1, Y2, 3), (BORD + 1, Y1, 3), (BORD + 1, Y1, HAUT), (BORD + 1, Y2, HAUT)], trio("RezNoir"), 0.7, 3); plaque(o, [(BORD, Y1, 3), (BORD + 1, Y1, 3), (BORD + 1, Y1, HAUT), (BORD, Y1, HAUT)][::-1], trio("RezNoir"), 0.7, 4); plaque(o, [(BORD, Y2, 3), (BORD + 1, Y2, 3), (BORD + 1, Y2, HAUT), (BORD, Y2, HAUT)], trio("RezNoir"), 0.7, 5)
    plaque(o, [(X1, Y1, HAUT), (X1, Y2, HAUT), (BORD + 1, Y2, HAUT), (BORD + 1, Y1, HAUT)], trio("RezNoir"), 0.8, 6); plaque(o, [(BORD, Y1, 3), (BORD + 1, Y1, 3), (BORD + 1, Y2, 3), (BORD, Y2, 3)], trio("RezMortier"), 0.6, 6)
    plaque(o, [(X1, Y1, FOND + 0.004), (BORD, Y1, FOND + 0.004), (BORD, Y2, FOND + 0.004), (X1, Y2, FOND + 0.004)], trio("RezMortier"), 0.5, 7)
def sol(o):
    n, m = 6, 5; a, b = (X2 - BORD) / n, (Y2 - Y1) / m; o.boite(BORD, Y1, 0.0002, X2, Y2, 0.0055, "BetonSombreJoint", 0)
    for i in range(n):
        for j in range(m): x, y = BORD + i * a + 0.003, Y1 + j * b + 0.003; plaque(o, [(x, y, 0.007), (x + a - 0.006, y, 0.007), (x + a - 0.006, y + b - 0.006, 0.007), (x, y + b - 0.006, 0.007)], ("BetonSombre",) * 3 if (i + j) % 2 else ("Marche",) * 3, 0.6, i)
# ---------- Marches ----------
def volee(o, x0, s, z0, y1, y2, g, fond=None, cote=0, n=8):
    """Des marches montant de x0 dans le sens s. fond : massif jusque-là ; sinon paillasse en pente."""
    m = trio("RezParpaing"); cm = trio("RezMortier"); nez = trio("RezJaune")
    q = lambda x, y, z: (x, y, z)
    for i in range(n if fond is None else n + 1):
        x, z = x0 + s * i * M_, z0 + (i + 1) * Z_; xx = x + s * M_
        A = [q(x, y1, z), q(xx, y1, z), q(xx, y2, z), q(x, y2, z)]; i < n and plaque(o, A if s > 0 else A[::-1], m, 0.27, g + i, 2.2)
        C = [q(x, y2, z - Z_), q(x, y1, z - Z_), q(x, y1, z), q(x, y2, z)]; plaque(o, C if s > 0 else C[::-1], cm, 0.3, g + i + 9, 2.2)
        mou(o, *sorted((x - s * 0.012, x + s * 0.035))[:1], y1 + 0.02, z - 0.022, sorted((x - s * 0.012, x + s * 0.035))[1], y2 - 0.02, z + 0.005, 0.003, nez, g + i, bosse=0.0015, pas=0.16)
        for y, k in ((y1, 1), (y2, -1)):
            if i == n or cote and k != cote: continue
            z3 = fond if fond is not None else z0 + i * Z_ - 0.16; z4 = fond if fond is not None else z0 + (i + 1) * Z_ - 0.16; D = [q(x, y, z3), q(xx, y, z4), q(xx, y, z), q(x, y, z)]; plaque(o, D if (s > 0) == (k > 0) else D[::-1], trio("RezTole"), 0.5, g + i + 3)
    if fond is None: L = 8 * M_ * s; D = [q(x0, y2, z0 - 0.16), q(x0 + L, y2, z0 + 1.34), q(x0 + L, y1, z0 + 1.34), q(x0, y1, z0 - 0.16)]; plaque(o, D if s > 0 else D[::-1], trio("RezTole"), 0.35, g, 1.6, 0.0)
def garde(o, a, b_, n, g):
    """Garde-corps entre deux points du sol : barreaux de fer, main courante en bois."""
    a, c = Vector(a), Vector(b_); p = lambda t, h: a.lerp(c, t) + Vector((0, 0, h)); fer = trio("MetalFonce")
    tuyau(o, [p(k / 8, 0.95 + 0.004 * math.sin(k * 2)) for k in range(9)], 0.03, bois(trio("BoisFonce"), g), g, 7, 0.1); tuyau(o, [p(k / 4, 0.12) for k in range(5)], 0.013, fer, g, 5)
    for k in range(1, n + 1): t = k / (n + 1); tuyau(o, [p(t, 0.12), p(t, 0.53), p(t, 0.94)], 0.0095, fer, k, 5)
def poteau(o, x, y, z1, z2, g): mou(o, x - 0.036, y - 0.036, z1, x + 0.036, y + 0.036, z2, 0.006, trio("MetalFonce"), g, bosse=0.002, pas=0.2); mou(o, x - 0.05, y - 0.05, z2, x + 0.05, y + 0.05, z2 + 0.045, 0.01, bois(trio("BoisFonce"), g), g, bosse=0.003, pas=0.05)
def marches(o):
    sol(o); volee(o, BAS + M_, 1, -1.5, MI, Y2, 1, FOND, 1, 7); volee(o, BORD - M_, -1, -3, Y1, MI, 20, FOND, 0, 7)
    plaque(o, [(BAS, MI, -1.5), (BAS + M_, MI, -1.5), (BAS + M_, Y2, -1.5), (BAS, Y2, -1.5)], trio("RezParpaing"), 0.27, 4, 2.2); plaque(o, [(BAS, MI, -1.8), (BAS + M_, MI, -1.8), (BAS + M_, MI, -1.5), (BAS, MI, -1.5)], trio("RezTole"), 0.4, 4)
    volee(o, BORD, -1, 0, Y1, MI, 40); volee(o, BAS, 1, 1.5, MI, Y2, 60)
    m = trio("RezParpaing"); plaque(o, [(X1, Y1, -1.5), (BAS, Y1, -1.5), (BAS, Y2, -1.5), (X1, Y2, -1.5)], m, 0.4, 3, 2.2); plaque(o, [(X1, Y1, 1.5), (BAS, Y1, 1.5), (BAS, Y2, 1.5), (X1, Y2, 1.5)], m, 0.4, 5, 2.2)
    plaque(o, [(X1, Y2, 1.34), (BAS, Y2, 1.34), (BAS, Y1, 1.34), (X1, Y1, 1.34)], trio("RezTole"), 0.4, 6)
    p = Z_ / M_; garde(o, (BORD + 0.05, MI, 0), (BAS + 0.035, MI, -1.5 + 0.02), 17, 1); garde(o, (BORD - 0.06, MI - 0.09, Z_ * 0.6), (BAS + 0.035, MI - 0.09, 1.5), 17, 3); garde(o, (BAS + 0.035, MI + 0.09, 1.5 + Z_ * 0.5), (BORD, MI + 0.09, 3), 17, 5)
    poteau(o, BORD + 0.05, MI, -0.1, 1.02, 1); poteau(o, BAS + 0.035, MI, -1.5, -0.45, 2); poteau(o, BAS + 0.035, MI, 1.34, 2.55, 3)
# ---------- Ce qui bloque la montée : dessiné vers -Y, 1,4 m de large ----------
def panneau(d, a, b_): entete(d, a, b_, 0, 0.075); fo(d, R4(-a + 0.02, -0.03, a - 0.02, 0.04), ("RougeEmail",) * 3, 0.003, 0.04); tx(d, "ACCÈS FERMÉ", 0, 0.004, 0.034, "PhotoBlanc"); tx(d, "Étages 2 à 4", 0, -0.092, 0.042, "Encre")
def grille_(o):
    """Grille dépliante d'Altéa, chaîne et cadenas."""
    f = trio("RezTole"); n = 7; X = [-0.62 + 1.24 * k / n for k in range(n + 1)]
    for x in (-0.665, 0.665): mou(o, x - 0.03, -0.03, 0, x + 0.03, 0.03, 2.3, 0.006, f, 3, bosse=0.002, pas=0.2)
    for z in (0.035, 2.27): mou(o, -0.64, -0.028, z - 0.03, 0.64, 0.028, z + 0.03, 0.005, f, 5, bosse=0.002, pas=0.2)
    for x in X[1:-1]: tuyau(o, [(x, 0, 0.05), (x, 0, 0.8), (x, 0, 1.6), (x, 0, 2.25)], 0.011, f, int(x * 50), 5)
    for k in range(n):
        for j in range(7): z = 0.09 + j * 0.305; tuyau(o, [(X[k], -0.013, z), (X[k + 1], -0.013, z + 0.305)], 0.0065, f, k + j, 4); tuyau(o, [(X[k], 0.013, z + 0.305), (X[k + 1], 0.013, z)], 0.0065, f, k + j, 4)
    # Chaîne : deux tours serrés autour du montant de la grille et du poteau de la rampe, fermés par le cadenas
    r = lambda v: math.copysign(abs(v) ** 0.55, v); N = 52; tour = []
    for k in range(N):
        a = 4 * math.pi * k / N - math.pi / 2; devant = max(0, -math.sin(a)) ** 3; bas = 0.5 - 0.5 * math.cos(2 * math.pi * k / N)
        tour.append(Vector((0.697 + 0.112 * r(math.cos(a)), 0.074 * r(math.sin(a)), 0.88 - 0.05 * bas - 0.022 * devant)))
    # Anneaux posés à distance égale : chacun passe dans le suivant
    long = [0.0]
    for p, q in zip(tour, tour[1:] + tour[:1]): long.append(long[-1] + (q - p).length)
    def place(s):
        k = next(i for i in range(N) if long[i + 1] >= s - 1e-9); return tour[k].lerp(tour[(k + 1) % N], (s - long[k]) / (long[k + 1] - long[k]))
    n = 2 * round(long[-1] / 0.0275 / 2); e = long[-1] / n
    for k in range(n):
        c = place(k * e); u = (place(((k + 0.4) * e) % long[-1]) - place(((k - 0.4) * e) % long[-1])).normalized(); w = u.cross(Vector((0, 0, 1))).normalized(); w = (w + u.cross(w) * (1 if k % 2 else -1)).normalized()
        tuyau(o, [c + u * 0.0215 * math.cos(q) + w * 0.0125 * math.sin(q) for q in [i * math.pi / 4 for i in range(8)]], 0.0042, trio("Etain"), k, 5, ferme=True)
    x, y = 0.697, -0.082; mou(o, x - 0.052, y - 0.024, 0.68, x + 0.052, y + 0.014, 0.785, 0.01, trio("RougeEmail"), 2, bosse=0.002, pas=0.04); tuyau(o, courbe([(x - 0.03, y - 0.004, 0.775), (x - 0.03, y - 0.004, 0.85), (x, y - 0.004, 0.892), (x + 0.03, y - 0.004, 0.85), (x + 0.03, y - 0.004, 0.775)], 0.02), 0.0075, trio("MetalClair"), 1, 6); o.boite(x - 0.006, y - 0.027, 0.712, x + 0.006, y - 0.022, 0.742, "PlastiqueNoir", 0)
    o.boite(-0.235, -0.028, 1.3, 0.235, -0.022, 1.66, "MetalOmbre", 0); aumur(o, panneau, 0.44, 0.33, 0, 1.48, 0, 0.0, 2, -0.028)
def blocage(o): sur(o, grille_, TR(BORD + 0.05, (Y1 + MI) / 2 - 0.02, 0) @ R3(90))
# ---------- Ascenseur, coffret, sonnette, tuyaux, lampe ----------
def objets(o):
    # Coffret électrique du palier, sur le mur sud (tourné vers +Y)
    def coffret(q):
        c = metal("MetalClair", 3, 0.42); mou(q, -0.28, -0.1, 0, 0.28, 0, 0.6, 0.012, c, 4, bosse=0.003, pas=0.1); mou(q, -0.245, -0.112, 0.035, 0.245, -0.096, 0.565, 0.006, c, 9, bosse=0.002, pas=0.1); mou(q, 0.18, -0.128, 0.25, 0.205, -0.11, 0.35, 0.004, trio("PlastiqueNoir"), 2, bosse=0.001, pas=0.05)
        sur(q, lambda w: eclair(w, 0.055, 0.05), TR(-0.05, -0.114, 0.4) @ MURM); [q.boite(-0.17, -0.1145, 0.1 + k * 0.035, 0.1, -0.111, 0.112 + k * 0.035, "PlastiqueNoir", 0) for k in range(4)]
    sur(o, coffret, TR(4.475, Y1 + 0.008, 1.35) @ R3(180)); [tuyau(o, [(4.475 + dx, Y1 + 0.05, 1.95 + k * 0.128) for k in range(6)], 0.018, metal("Cuivre" if dx > 0 else "MetalClair", 3, 0.36), k_, 7) for k_, dx in enumerate((-0.12, 0.12))]
    # Sonnette
    mou(o, 4.775, 2.862, 1.195, 4.865, 2.894, 1.325, 0.006, trio("CremeEmail"), 3, bosse=0.001, pas=0.05); sur(o, lambda q: tourne(q, [(0, 0.017), (0.007, 0.016), (0.009, 0.0005)], trio("RougeEmail"), 1, 0.02, 9), TR(4.82, 2.862, 1.235) @ MURM); o.boite(4.79, 2.8595, 1.275, 4.85, 2.8625, 1.305, "Papier", 0); o.texte("MOREL", 4.82, 2.859, 1.289, 0.0095, "Encre", "-Y")
    for y, m in ((0.25, "Cuivre"), (0.33, "MetalClair")):
        tuyau(o, [(7.03, y, k * PL / 8) for k in range(9)], 0.022, metal(m, 2, 0.36), 2, 8); [tuyau(o, [(7.03, y, z), (7.03, y, z + 0.05)], 0.029, trio("MetalFonce"), 3, 8) for z in (0.4, 1.5, 2.3)]
def lampe(o): sur(o, lampe_, TR(5.0, 1.55, PL - 0.004))

random.seed(25)
s = Objet("Palier"); murs(s)
s.boite(BORD - 0.01, Y1, -0.1, BORD, MI, 0.004, "BetonSombreJoint", 0); s.boite(BORD - 0.01, Y1, -0.108, 4.4, Y2, -0.1, "Plafond", 0); s.fini()
o = Objet("EscalierBeton"); marches(o); o.fini()
o = Objet("GrillePalier"); blocage(o); o.fini()
o = Objet("Ascenseur", (6.69, 1.15, 0)); sur(o, lambda q: RO.ascenseur(q, PL - 0.005, RO.FEUILLES_HAUT, grand=True), R3(-90)); o.fini()
o = Objet("PalierObjets"); objets(o); lampe(o); o.fini()
enregistre("palier")
