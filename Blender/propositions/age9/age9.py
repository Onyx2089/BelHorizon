"""Le reste de la rue de l'agence, dans son repère (Y = Z de Unity) : cour sans portail, sols, immeubles, jardin.
b=False pour A : quartier neuf, grandes dalles et immeubles en béton. b=True pour B : vieux Paris, pavés, pierre et toits de zinc.
Les fenêtres allumées sont à part (FENETRES) : dans Unity, elles s'éteignent et se rallument."""
import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "age8"))
from age8 import *
Y_FACADES, PASSAGE = -15.9, (8.35, 11.3)
# Façades : place du coin, sens, longueur, hauteur. Sens 0 : regarde vers l'agence ; 180 : vers la route. Les nos 7, 10 et 13 n'ont rien en bas : jardin et cour privés. Le no 13 ferme le fond du jardin.
IMMEUBLES = ((-30, Y_FACADES, 0, 12, 11), (-18, Y_FACADES, 0, 11, 8), (-7, Y_FACADES, 0, 12, 13), (5, Y_FACADES, 0, 9, 9), (14, Y_FACADES, 0, 13, 12), (27, Y_FACADES, 0, 21, 8.5),
    (-14, 0, 180, 16, 9), (-14, 10, -90, 10, 9), (23, -5.2, 180, 5.9, 7.5), (48, -5.2, 180, 25, 10), (17.1, -5.2, 90, 15.3, 7.5), (-30, 10, -90, 32.3, 12), (48, -22.3, 90, 32.3, 11), (-.1, 10, 180, 13.9, 11.5))
# Dans le jeu (JEU), les fenêtres qui peuvent s'allumer sont notées dans FENETRES : (vitre, rideau, allumée au départ).
FENETRES, JEU, ICI_ = [], [False], [(0, 0, 0)]
def place_(x1, x2, y1, y2, z1, z2):
    """Une boîte de façade, dans le repère de l'agence."""
    x, y, t = ICI_[0]; c, s = round(math.cos(math.radians(t))), round(math.sin(math.radians(t))); X = [x + c * a - s * b for a in (x1, x2) for b in (y1, y2)]; Y = [y + s * a + c * b for a in (x1, x2) for b in (y1, y2)]
    return min(X), max(X), min(Y), max(Y), z1 - .02, z2 - .02

# ---------- La cour, sans portail ----------
def muret(o):
    """Le mur choisi de la cour, sans le portail : X -1,35 à 4,25, sur Y = 0."""
    mou(o, -1.35, -.17, 0, 4.25, .17, 2.5, .02, BLCD, 3, bosse=.008, pas=.4); mou(o, -1.35, -.19, 0, 4.25, .19, .3, .015, NUIT, 4, bosse=.004, pas=.35); mou(o, -1.38, -.2, 2.48, 4.25, .2, 2.6, .015, NUIT, 5, bosse=.004, pas=.35)
    mou(o, -1.3, .165, 2.36, 4.2, .19, 2.4, .003, ("LigneAltea",) * 3, 5, bosse=0, pas=.8)
    for x in (.5, 2.4): mou(o, x - .012, .16, .32, x + .012, .178, 2.34, .002, trio("AlteaBleu"), 5, bosse=0, pas=.5)
def bords(o):
    """Bords des trottoirs, abaissés devant l'entrée de la cour."""
    bordure(o, -14, PASSAGE[0], BORD_RUE, BORD_RUE + .28, -.012, g=2); bordure(o, PASSAGE[1], 34, BORD_RUE, BORD_RUE + .28, -.012, g=3); bordure(o, *PASSAGE, BORD_RUE, BORD_RUE + .28, -.1, g=4)
    bordure(o, -14, 34, EN_FACE - .28, EN_FACE, -.012, 1.3, 7)

def deux(o, P, m1, m2):
    """Une face visible des deux côtés."""
    n = tuple(range(len(P))); e = (P[1] - P[0]).cross(P[2] - P[0]).normalized() * .003; maille(o, [p + e for p in P], [(m1, n)]); maille(o, [p - e for p in P], [(m2, n[::-1])])
# ---------- Les façades : X de 0 à L, tournées vers +Y ----------
def mur_(d, L, h, tons, g, z=0, y=0):
    nu, nv = max(1, round(L / 1.3)), max(1, round((h - z) / 1.3))
    grille(d, lambda i, j: Vector((L * i / nu + (perlin(Vector((i, j, g))) * .5 if 0 < i < nu else 0), y, z + (h - z) * j / nv + (perlin(Vector((j, i, g + 5))) * .5 if 0 < j < nv else 0))), nu, nv, tons, .7, g)
def vitre_(d, x, z, w, h, al, y=.03):
    v = al.random()
    if JEU[0] and v < .38: r = w * (al.uniform(.3, .5) if v < .24 else .4); FENETRES.append((place_(x, x + w, y + .002, y + .01, z, z + h), place_(x, x + r, y + .01, y + .016, z + h * .55, z + h), v < .24))
    if v < .24 and not JEU[0]: d.boite(x, 0, z, x + w, y, z + h, "LampeOmbre", 0); d.boite(x, y, z + h * .55, x + w * al.uniform(.3, .5), y + .01, z + h, "LampeClaire", 0)
    else: d.boite(x, 0, z, x + w, y, z + h, "VitreNuit", 0); d.boite(x, y - .01, z + h * .1, x + w * .42, y + .001, z + h * .9, "VitreNuitClr", 0)
def neuf_(L, h, g, bas=True):
    """Immeuble en béton : bandeaux, balcons pleins, rideaux de fer en bas."""
    def f(d):
        al = random.Random(g * 7 + 1); T = trio(("BetonSoir", "BetonBleu", "BetonRose")[g % 3]); mur_(d, L, h, T, g); d.boite(0, -4, 0, L, -.02, h, T[0], 0)
        n = max(1, int((h - 3.2) / 2.7)); e = (h - 3.4) / n; m = max(1, round(L / 2.6)); p = L / m
        mou(d, 0, 0, 2.95, L, .3, 3.2, .02, trio("BetonBande"), g, bosse=.006, pas=.8)
        for i in range(m):
            x = i * p + p * .14; w = p * .72
            if not bas: pass
            elif i % 3 == g % 3: d.boite(x + w * .2, 0, 0, x + w * .8, .05, 2.4, "AlteaNuit", 0); d.boite(x + w * .28, .05, 1.1, x + w * .72, .07, 2.2, "LampeOmbre" if g % 2 else "VitreNuit", 0)
            else:
                for k in range(9): d.boite(x, 0, .1 + k * .28, x + w, .05 + .03 * (k % 2), .37 + k * .28, ("RideauFer", "RideauFerOmb", "RideauFerClr")[al.randrange(3)], 0)
                d.boite(x - .05, 0, 2.6, x + w + .05, .16, 2.82, "MetalFonce", 0)
            for j in range(n):
                z = 3.4 + j * e
                if (i + g) % 2: mou(d, x - .1, 0, z - .12, x + w + .1, .75, z + .02, .01, trio("BetonBande"), i + j, bosse=.004, pas=.7); mou(d, x - .1, .68, z, x + w + .1, .75, z + .92, .01, trio(("AlteaBleu", "BetonBande", "AlteaPale")[g % 3]), j, bosse=.004, pas=.6); vitre_(d, x, z + .05, w, e * .78, al)
                else: d.boite(x + w * .08, 0, z + .7, x + w * .92, .02, z + .78 + e * .5, "BetonBande", 0); vitre_(d, x + w * .12, z + .74, w * .76, e * .5, al)
        for j in range(1, n + 1): d.boite(0, 0, 3.32 + j * e - .12, L, .09, 3.32 + j * e, "BetonBande", 0)
        mou(d, 0, -.3, h - .1, L, .14, h + .35, .02, trio("BetonBande"), g + 2, bosse=.008, pas=.9)
        for x in (L * .25, L * .7): mou(d, x, -2.6, h, x + 1.5, -1.2, h + .9, .02, T, g, bosse=.01, pas=.5)
    return f
def paris_(L, h, g, bas=True, pied=0, fond=4):
    """Immeuble de Paris : pierre, volets, balcons en fer, toit de zinc avec lucarnes et cheminées. pied : hauteur où il commence, au-dessus d'un autre bâtiment."""
    def f(d):
        al = random.Random(g * 11 + 3); T = trio("PierreParis%d" % (g % 3 + 1)); zt = h - 1.9; mur_(d, L, zt, T, g, pied); d.boite(0, -fond, pied, L, -.02, zt + .14, T[0], 0); d.boite(0, -fond, zt + .14, L, -.65, zt + 1.6, "Zinc", 0)
        for x in (0, L): deux(d, [Vector((x, .1, zt + .14)), Vector((x, -.65, zt + .14)), Vector((x, -.65, zt + 1.64))], "Zinc", "Zinc")
        n = max(1, round((zt - 3.3) / 2.6)); e = (zt - 3.3) / n; m = max(2, round(L / 1.9)); p = L / m; F = ("MetalFonce", "MetalFonceOmb", "MetalFonce")
        for z, y in ((3.0, .22), (zt - .06, .34))[pied > 0:]: mou(d, 0, 0, z, L, y, z + .2, .02, trio("PierreClaire"), g, bosse=.006, pas=.8)
        for k in range(0 if pied else 4): d.boite(0, 0, .55 + k * .62, L, .012, .57 + k * .62, T[1], 0)
        for x in (0, L - .35):
            for k in range(math.ceil(pied / .55), int(zt / .55)): d.boite(x, 0, k * .55, x + .35 - .08 * (k % 2), .06, k * .55 + .5, "PierreClaire", 0)
        # En bas : des boutiques fermées, sans nom, et une porte cochère.
        nb = max(1, round(L / 4)); q = L / nb
        for i in range(nb if bas else 0):
            x, w = i * q + .45, q - .9; C = trio(("BoisRadio", "VertSauge", "AlteaNuit", "RoseSombre")[(i + g) % 4])
            if i == g % nb: mou(d, x + w / 2 - .95, 0, 0, x + w / 2 + .95, .1, 2.75, .02, trio("PierreClaire"), g, bosse=.005, pas=.6); [mou(d, x + w / 2 + s, .06, .05, x + w / 2 + s + .76, .14, 2.5, .01, C, g, bosse=.004, pas=.5) for s in (-.78, .02)]
            else:
                mou(d, x, 0, 0, x + w, .16, 2.8, .015, C, i, bosse=.004, pas=.6); d.boite(x + .15, .16, .65, x + w - .15, .175, 2.15, "VitreNuit", 0); d.boite(x + w * .5 - .04, .16, .65, x + w * .5 + .04, .2, 2.15, C[1], 0)
                for k in range(8): a = x + .05 + (w - .1) * k / 8; deux(d, [Vector(v) for v in ((a, .16, 2.55), (a + (w - .1) / 8, .16, 2.55), (a + (w - .1) / 8, .95, 2.15), (a, .95, 2.15))], *(("PierreClaire",) * 2 if k % 2 else C[:2]))
        for j in range(n):
            z = 3.3 + j * e; H = e * .7; long = j in (0, n - 1)
            for i in range(m):
                x = i * p + p / 2 - .42; d.boite(x - .1, 0, z + .08, x + .94, .05, z + H + .22, "PierreClaire", 0); vitre_(d, x, z + .12, .84, H, al, .07); d.boite(x + .4, .07, z + .12, x + .44, .095, z + .12 + H, "PierreClaire", 0); d.boite(x, .07, z + H * .72, x + .84, .09, z + H * .72 + .04, "PierreClaire", 0)
                if (g + j) % 2 == 0 and p > 1.75:
                    for a in (x - .5, x + .92): mou(d, a, .04, z + .12, a + .42, .09, z + .12 + H, .005, trio("Volet"), i, bosse=.003, pas=.4)
                if not long: d.boite(x - .08, 0, z + .02, x + .92, .24, z + .08, "PierreClaire", 0); [d.boite(x - .06, .2, z + .3 + .3 * k, x + .9, .22, z + .33 + .3 * k, "MetalFonce", 0) for k in range(2)]; [d.boite(x - .05 + k * .155, .2, z + .08, x - .03 + k * .155, .22, z + .62, "MetalFonce", 0) for k in range(7)]
            if long:
                mou(d, .3, 0, z - .1, L - .3, .62, z + .02, .015, trio("PierreClaire"), j, bosse=.004, pas=.9); d.boite(.32, .56, z + .8, L - .32, .59, z + .84, "MetalFonce", 0); d.boite(.32, .56, z + .1, L - .32, .59, z + .13, "MetalFonce", 0)
                for k in range(int((L - .64) / .2) + 1): d.boite(.32 + k * .2, .565, z, .34 + k * .2, .585, z + .82, "MetalFonce", 0)
        # Toit de zinc, penché vers l'arrière
        nu = max(2, round(L / .7)); grille(d, lambda i, k: Vector((L * i / nu, .1 - .75 * k, zt + .14 + 1.5 * k)), nu, 1, trio("Zinc"), 1.2, g); d.boite(0, -fond, zt + 1.6, L, -.65, zt + 1.68, "ZincOmb", 0)
        for i in range(0, m, 2): x = i * p + p / 2 - .45; mou(d, x - .08, -.9, zt + .3, x + .98, .08, zt + 1.5, .02, trio("ZincClair"), i, bosse=.004, pas=.5); vitre_(d, x + .09, zt + .42, .72, .9, al, .1)
        for x in (L * .12, L * .82): mou(d, x, -1.9, zt + 1, x + 1.3, -1.3, h + 1.0, .02, trio("BriqueParis"), g, bosse=.012, pas=.35); [sur(d, lambda e_: tourne(e_, [(0, .09), (.35, .07), (.36, .0005)], trio("TerreCuite"), k, .03, 7), TR(x + .2 + k * .3, -1.6, h + 1.0)) for k in range(4)]
    return f
def immeubles(o, b, quels=range(14)):
    for g, (x, y, t, L, h) in enumerate(IMMEUBLES):
        if g not in quels: continue
        ICI_[0] = (x, y, t); sur(o, (paris_ if b else neuf_)(L, h, g, g not in (7, 10, 13)), TR(x, y, -.02, t))

# ---------- Les sols ----------
def touffes(o, x1, y1, x2, y2, n, z, g):
    """Herbe qui pousse entre les pierres."""
    al = random.Random(g)
    for _ in range(n):
        x, y = al.uniform(x1, x2), al.uniform(y1, y2)
        for k in range(5): a = al.uniform(0, 6.3); r, h = al.uniform(.03, .07), al.uniform(.05, .13); P = [Vector((x + .012 * math.sin(a), y - .012 * math.cos(a), z)), Vector((x - .012 * math.sin(a), y + .012 * math.cos(a), z)), Vector((x + r * math.cos(a), y + r * math.sin(a), z + h))]; deux(o, P, al.choice(("FeuilleOlive", "Feuille2")), "FeuilleOlive")
def cour_altea(o):
    """La cour est à Altéa : bitume neuf, bande bleue, place du fourgon et passage vers la porte de service, peints au sol."""
    Q = BORD_RUE + .28; nappe(o, 8.5, Q, 17.1, 0, -.014, trio("BitumeNeuf"), .8, 3, .9); nappe(o, 8.35, Q, 8.5, -.1, -.009, NUIT, .5, 2)
    for q in ((12.35, -2.5, 17, -2.4), (12.35, -2.4, 12.45, -.1)): trait_(o, *q, -.009)
    for k in range(6): x = 9.0 + k * .42; maille(o, [Vector(v + (-.009,)) for v in ((x, -1.5), (x + .16, -1.5), (x + .56, -.6), (x + .4, -.6))], [("AlteaPale", (0, 1, 2, 3))])
    o.boite(8.62, Q, -.013, 8.68, -.1, -.006, "LigneAltea", 0)
def toit_altea(o, h=0, dessus=True):
    """h : toit plus haut, au-dessus des étages. Côté gauche et toit de l'agence : panneaux clairs, ligne bleue, blocs d'air et panneaux solaires."""
    for k in range(5): mou(o, -.14, -.08 + k * 2.036, 0, -.06, -.08 + (k + 1) * 2.036 - .02, 2.7, .012, BLCD, k, bosse=.006, pas=.5)
    mou(o, -.16, -.08, 0, -.06, 10.1, .3, .012, NUIT, 6, bosse=.004, pas=.5); mou(o, -.17, -.08, 2.7, -.06, 10.1, 3.2, .015, NUIT, 7, bosse=.004, pas=.5); o.boite(-.155, -.06, 2.62, -.08, 10.08, 2.66, "LigneAltea", 0)
    if dessus: sur(o, dessus_altea, TR(0, 0, h))
def dessus_altea(o):
    nappe(o, -.1, -.08, 17.1, 10.1, 3.112, trio("AlteaPale"), 1.1, 8, .9)
    for q in ((-.1, 9.95, 17.1, 10.12), (16.95, -.08, 17.1, 10.1)): mou(o, q[0], q[1], 3.05, q[2], q[3], 3.3, .015, NUIT, 9, bosse=.004, pas=.6)
    for k in range(2):
        x = 2.2 + k * 2.6; mou(o, x, 2.6, 3.1, x + 1.7, 3.9, 4.2, .03, BLCD, k + 3, bosse=.008, pas=.4); mou(o, x - .02, 2.58, 3.1, x + 1.72, 3.92, 3.3, .02, NUIT, k, bosse=.004, pas=.5)
        for j in range(5): o.boite(x + .2, 2.57, 3.45 + j * .12, x + 1.5, 2.6, 3.51 + j * .12, "AlteaNuit", 0)
        o.boite(x + .2, 2.565, 4.06, x + 1.5, 2.6, 4.09, "LigneAltea", 0)
    for i in range(5):
        for j in range(2):
            x, y = 8.4 + i * 1.6, 3 + j * 2.6; grille(o, lambda u, v: Vector((x + .7 * u, y + .6 * v, 3.25 + .33 * v)), 2, 2, NUIT, .6, i + j); o.boite(x, y + 1.14, 3.1, x + 1.4, y + 1.2, 3.88, "AlteaPale", 0)
def sols(o, b):
    Q = BORD_RUE + .28; EF = EN_FACE - .28; m = (FIN_PLACE + EN_FACE) / 2
    nappe(o, -30, EN_FACE, 48, BORD_RUE, H_ROUTE, trio("Bitume"), .9 if not b else .6, 4, .9)
    for k in range(26): trait_(o, -29 + 3 * k, m - .06, -27.5 + 3 * k, m + .06, g=k)
    dal = lambda r, t, T, J, dec=0: sur(o, lambda d: dalles(d, r, t, T, J, .008, t / 1.01, 1.1, dec), TR(0, 0, -.02))
    if not b:
        T, J = trio("DalleNeuve"), "DalleJoint"; dal((-30, Q, 8.5, -.1), 1.2, T, J); dal((-30, Y_FACADES, 48, EF), 1.3, T, J, 3); dal((-30, -.1, -14, 0), 1, T, J)
        nappe(o, -14, -.62, 8.5, -.42, -.008, NUIT, .5, 2)
        cour_altea(o)
    else:
        T = trio("Asphalte"); nappe(o, -30, Q, 8.35, 0, -.014, T, .7, 2, .9); nappe(o, -30, Y_FACADES, 48, EF, -.014, T, .8, 6, .9); al = random.Random(12)
        for x, y, w, h in ((-1.2, -3.9, 1.7, .9), (2.7, -2.2, 1.1, 1.3), (6.0, -3.7, 1.5, .7), (-7, -2.6, 2.2, 1.1), (4.4, -1.3, .8, .6)): nappe(o, x, y, x + w, y + h, -.0095, trio("AsphalteNeuf"), .5, int(x * 3) + 20)
        for x, y, w, h in ((-4, -9.4, 3.2, 1.2), (6.5, -12.4, 2.1, 1.6), (10.4, -8.9, 4, .8), (17, -11.8, 2.6, 1.3), (-12, -11.6, 3, 1.4)): nappe(o, x, y, x + w, y + h, H_ROUTE + .004, trio("AsphalteNeuf"), .6, int(x) + 30)
        cour_altea(o)
        touffes(o, -13, -.35, 4, -.12, 18, -.01, 8)
        sur(o, lambda d: tourne(d, [(0, .0005), (0, .36), (.006, .35), (.007, .0005)], trio("Fonte"), 3, .005, 14), TR(3.9, -8.4, H_ROUTE + .002))
def jardin(o, b):
    """Le jardin fermé, à gauche de l'agence, et sa clôture."""
    nappe(o, -14, .1, -.1, 10, -.015, ("FeuilleOlive", "FeuilleOliveOmb", "FeuilleOlive"), .6, 2, 1.2); al = random.Random(4)
    if not b:
        mou(o, -14, -.07, 0, -.1, .07, .35, .015, trio("BetonBande"), 3, bosse=.005, pas=.6)
        for k in range(8): x = -13.95 + k * 1.977; mou(o, x - .04, -.06, .3, x + .04, .06, 1.85, .01, NUIT, k, bosse=.002, pas=.4)
        for k in range(7): x = -13.95 + k * 1.977; [mou(o, x + .05, -.02, .42 + j * .235, x + 1.927, .02, .62 + j * .235, .006, BLEUD if j == 5 else NUIT, k + j, bosse=.003, pas=.5) for j in range(6)]
    else:
        mou(o, -14, -.1, 0, -.1, .1, 1.62, .015, trio("BriqueParis"), 3, bosse=.006, pas=.3); mou(o, -14, -.15, 1.6, -.1, .15, 1.8, .02, trio("PierreClaire"), 4, bosse=.01, pas=.4)
        for j in range(9): o.boite(-14, -.112, .17 + j * .17, -.1, -.1, .18 + j * .17, "BriqueParisOmb", 0)
        for k in range(150): x = -1.2 - abs(al.gauss(0, 3.2)); z = 1.8 - abs(al.gauss(0, .5)); feuille_p(o, Vector((max(x, -13.8), -.155, max(z, .15))), Vector((al.uniform(-.7, .7), -.5, al.uniform(-.8, .3))), al.uniform(.14, .24), .06, .5, trio(al.choice(("Feuille2", "FeuilleOlive"))), k)
    for k in range(7): x = -13 + k * 1.95; mou(o, x, .5, 0, x + 1.3, 1.6, al.uniform(1.3, 2.3), .4, trio(al.choice(("Feuille2", "FeuilleOlive"))), k, bosse=.09, pas=.3)
def exterieur(o, b=False): sols(o, b); jardin(o, b); immeubles(o, b)
