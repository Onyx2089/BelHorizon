"""Agence, le sol entier, dans le repère de son plan. b=False pour A : un sol par pièce. b=True pour B : le même granito partout.
Toujours plat, sous 1 cm : aucune collision ne change."""
import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "age4"))
from age4 import *

M_ = .1  # demi-épaisseur des murs
# Intérieur des pièces, puis passages dans l'épaisseur des murs
SOLS = dict(accueil=(M_, M_, 5 - M_, 5.5 - M_), archives=(M_, 5.5 + M_, 5 - M_, 10 - M_), bureaux=(5 + M_, 3.5 + M_, 12 - M_, 10 - M_), pause=(5 + M_, M_, 12 - M_, 3.5 - M_), chef=(12 + M_, 5.5 + M_, 17 - M_, 10 - M_), serveur=(12 + M_, M_, 17 - M_, 5.5 - M_))
SEUILS = ((5 - M_, 3.7, 5 + M_, 5), (5 - M_, 7.2, 5 + M_, 8.6), (8.7, 3.5 - M_, 10, 3.5 + M_), (12 - M_, 3.8, 12 + M_, 5), (12 - M_, 8.1, 12 + M_, 9.3), (1.2, -M_, 2.8, M_), (9.8, -M_, 11, M_))

def nappe(o, x1, y1, x2, y2, z, tons, pas=.3, g=0, f=1.6, seuil=.14):
    """Rectangle plat découpé en facettes : seule la couleur change, au bruit de Perlin."""
    nu, nv = max(1, round((x2 - x1) / pas)), max(1, round((y2 - y1) / pas))
    def P(i, j):
        u, v = x1 + (x2 - x1) * i / nu, y1 + (y2 - y1) * j / nv; e = Vector((u * 3.1 + g, v * 3.1, g * 1.3))
        if 0 < i < nu: u += perlin(e) * (x2 - x1) / nu * .7
        if 0 < j < nv: v += perlin(e + Vector((7, 3, 1))) * (y2 - y1) / nv * .7
        return Vector((u, v, z))
    grille(o, P, nu, nv, lambda i, j, m: ton(m, tons, f, g, seuil), double=False)
def dalles(o, r, t, tons, joint, j=.004, pas=None, f=1.6, decal=0):
    """Dalles posées depuis le milieu de la pièce : les coupes tombent sur les bords. tons : fonction (i, j) ou trio."""
    x1, y1, x2, y2 = r; nappe(o, x1, y1, x2, y2, .0045, (joint,) * 3, 1.5)
    nx, ny = math.ceil((x2 - x1) / 2 / t), math.ceil((y2 - y1) / 2 / t); cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    for i in range(-nx, nx):
        for k in range(-ny, ny):
            a, b, c, d = max(x1, cx + i * t), max(y1, cy + k * t), min(x2, cx + (i + 1) * t), min(y2, cy + (k + 1) * t)
            if c - a > .02 and d - b > .02: nappe(o, a + j, b + j, c - j, d - j, .007, tons(i, k) if callable(tons) else tons, pas or t / 2, (i * 7 + k * 13) % 29 + decal, f)
def cadre_(o, r, e, w, z, tons, g=0):
    """Bande posée à e du mur, large de w."""
    x1, y1, x2, y2 = r[0] + e, r[1] + e, r[2] - e, r[3] - e
    for q in ((x1, y1, x2, y1 + w), (x1, y2 - w, x2, y2), (x1, y1 + w, x1 + w, y2 - w), (x2 - w, y1 + w, x2, y2 - w)): nappe(o, *q, z, tons, .3, g)
def seuils(o, tons): [nappe(o, *r, .0085, tons, .22, k) for k, r in enumerate(SEUILS)]
def paillasson(o, x, y, l, h):
    """Tapis d'entrée, à lire en entrant."""
    nappe(o, x - l / 2, y - h / 2, x + l / 2, y + h / 2, .0095, trio("AlteaBleu"), .2, 3); nappe(o, x - l / 2 + .04, y - h / 2 + .04, x + l / 2 - .04, y + h / 2 - .04, .0112, NUIT, .16, 5)
    sur(o, lambda d: (logo_(d, -.42, .0, 3.0, "AlteaBlanc", 0), d.texte("ALTÉA", .14, 0, 0, .17, "AlteaBlanc", "Z")), TR(x, y, .013))

def chevrons(o, r, L=.6, w=.12):
    """Parquet en chevrons, coupé au bord de la pièce."""
    x1, y1, x2, y2 = r; nappe(o, *r, .0045, ("BoisFonce",) * 3, 1.5); T = Objet("t"); c = L / math.sqrt(2); h = w * math.sqrt(2); e = .003
    for i in range(math.ceil((x2 - x1) / c) + 1):
        s = 1 if i % 2 else -1; a = x1 + i * c
        for k in range(-6, math.ceil((y2 - y1) / h) + 6):
            y = y1 + k * h - (0 if s > 0 else -c); P = [Vector((a + e, y + e, .007)), Vector((a + c - e, y + s * c + e, .007)), Vector((a + c - e, y + s * c + h - e, .007)), Vector((a + e, y + h - e, .007))]
            maille(T, P, [("Parquet%d" % (1 + int(abs(perlin(Vector((i * 3.7 + .3, k * 1.9 + .4, 2)))) * 9) % 3), (0, 1, 2, 3))])
    for co, no in (((x1, 0, 0), (-1, 0, 0)), ((x2, 0, 0), (1, 0, 0)), ((0, y1, 0), (0, -1, 0)), ((0, y2, 0), (0, 1, 0))):
        bmesh.ops.bisect_plane(T.bm, geom=T.bm.verts[:] + T.bm.edges[:] + T.bm.faces[:], plane_co=co, plane_no=no, clear_outer=True)
    pose_(o, T, TR(0, 0))
def eclats(o, r, z, n, M, g):
    """Petits éclats de pierre du granito."""
    al = random.Random(g); x1, y1, x2, y2 = r
    for _ in range(int(n * (x2 - x1) * (y2 - y1))):
        k = al.uniform(.012, .034); x, y = al.uniform(x1 + k, x2 - k), al.uniform(y1 + k, y2 - k); a = al.uniform(0, 6.3); q = al.choice((3, 4, 5))
        maille(o, [Vector((x + k * al.uniform(.7, 1) * math.cos(a + 6.283 * i / q), y + k * al.uniform(.6, 1) * math.sin(a + 6.283 * i / q), z)) for i in range(q)], [(al.choice(M), tuple(range(q)))])
def metal(o, r):
    """Plancher technique : grandes plaques, une sur quatre percée pour l'air froid."""
    dalles(o, r, .6, trio("Etain"), "MetalFonceOmb", .005, .3); x1, y1, x2, y2 = r; cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    for i in range(-4, 4):
        for k in range(-5, 5):
            a, b = cx + i * .6, cy + k * .6
            if (i + 2 * k) % 4 == 0 and a > x1 and b > y1 and a + .6 < x2 and b + .6 < y2: [maille(o, [Vector((a + .1 + u * .08 + p, b + .12 + v * .09 + q, .0088)) for p, q in ((-.022, -.028), (.022, -.028), (.022, .028), (-.022, .028))], [("MetalFonceOmb", (0, 1, 2, 3))]) for u in range(6) for v in range(5)]

def sol_agence(o, b=False):
    if not b:  # A : chaque pièce a son sol
        dalles(o, SOLS["accueil"], .8, trio("AlteaBlanc"), "JointClair"); cadre_(o, SOLS["accueil"], .22, .1, .0085, trio("AlteaBleu"), 2); paillasson(o, 2, .85, 1.5, .8)
        dalles(o, SOLS["archives"], 1.2, trio("BetonNu"), "BetonJoint", .005, .4)
        dalles(o, SOLS["bureaux"], .5, lambda i, k: trio("BleuEmail") if (i + k) % 2 else ("AlteaBleu", "AlteaBleuOmb", "AlteaBleu"), "BleuSombre", .002, .25, 2.4)
        dalles(o, SOLS["pause"], .4, lambda i, k: trio("CarreauBleu") if (i + k) % 2 else trio("AlteaBlanc"), "JointClair", .004, .4)
        chevrons(o, SOLS["chef"]); t = (13.55, 6.75, 16.65, 9.25); nappe(o, *t, .0085, trio("Laiton"), .3, 4); nappe(o, t[0] + .07, t[1] + .07, t[2] - .07, t[3] - .07, .0102, NUIT, .25, 6); cadre_(o, t, .2, .035, .0118, trio("AlteaPale"), 3)
        metal(o, SOLS["serveur"]); seuils(o, trio("Etain"))
    else:  # B : le même granito partout, avec une frise bleu nuit
        G = ("BetonClair", "BetonClairOmb", "BetonClairClr")
        for k, (n, r) in enumerate(SOLS.items()):
            nappe(o, *r, .006, G, .45, k * 3, 1.1); eclats(o, r, .0078, 34, ("AlteaBleu", "AlteaNuit", "AlteaBlancClr", "AlteaPale", "BetonJoint", "AlteaBlancClr"), k + 1)
            cadre_(o, r, .16, .14, .0092, NUIT, k); cadre_(o, r, .36, .03, .0092, trio("AlteaBleu"), k)
        seuils(o, NUIT); sur(o, lambda d: (fo(d, rondf(0, 0, .8, n=24), NUIT, 0, .2, 2), fo(d, rondf(0, 0, .74, n=24), ("AlteaBlanc", "AlteaBlancOmb", "AlteaBlanc"), .0015, .2, 3), logo_(d, 0, 0, 10, "AlteaNuit", .003)), TR(2, 1.45, .0085))

# ---------- Habillage de tous les murs. Les décors déjà choisis se posent dessus, à 12 mm du mur ----------
import murs as _m
_m.H = 3.0
Mur = _m.Mur
# pièce : (vertical, face, côté pièce, début, fin, ouvertures (début, fin, bas, haut))
P_ = 2.2
FACES = dict(
    accueil=((0, .1, 1, .1, 4.9, ((1.2, 2.8, 0, 2.4), (2.8, 4.5, .5, 2.4))), (0, 5.4, -1, .1, 4.9, ()), (1, .1, 1, .1, 5.4, ()), (1, 4.9, -1, .1, 5.4, ((3.7, 5, 0, P_),))),
    archives=((0, 5.6, 1, .1, 4.9, ()), (0, 9.9, -1, .1, 4.9, ()), (1, .1, 1, 5.6, 9.9, ()), (1, 4.9, -1, 5.6, 9.9, ((7.2, 8.6, 0, P_),))),
    bureaux=((0, 3.6, 1, 5.1, 11.9, ((8.7, 10, 0, P_),)), (0, 9.9, -1, 5.1, 11.9, ()), (1, 5.1, 1, 3.6, 9.9, ((3.7, 5, 0, P_), (7.2, 8.6, 0, P_))), (1, 11.9, -1, 3.6, 9.9, ((3.8, 5, 0, P_), (8.1, 9.3, 0, P_)))),
    pause=((0, .1, 1, 5.1, 11.9, ((9.8, 11, 0, P_),)), (0, 3.4, -1, 5.1, 11.9, ((8.7, 10, 0, P_),)), (1, 5.1, 1, .1, 3.4, ()), (1, 11.9, -1, .1, 3.4, ())),
    chef=((0, 5.6, 1, 12.1, 16.9, ()), (0, 9.9, -1, 12.1, 16.9, ()), (1, 12.1, 1, 5.6, 9.9, ((8.1, 9.3, 0, P_),)), (1, 16.9, -1, 5.6, 9.9, ())),
    serveur=((0, .1, 1, 12.1, 16.9, ()), (0, 5.4, -1, 12.1, 16.9, ()), (1, 12.1, 1, .1, 5.4, ((3.8, 5, 0, P_),)), (1, 16.9, -1, .1, 5.4, ())))
def peint(o, x, y, t, h, f, d=.0135):
    """Dessin peint sur un mur. t : 0 regarde vers -Y, 180 vers +Y, 90 vers +X, -90 vers -X."""
    sur(o, f, TR(x, y, h) @ R3(t) @ TR(0, -d, 0) @ MURM)
def logo_(d, x, y, k, m, z=0):
    """La clé d'Altéa, un trait au-dessus de l'autre : aucun ne se bat avec son voisin."""
    r = .0052 * k
    for i, L in enumerate(([(0, .013), (0, -.052)], [(-.017, .013), (.017, .013)], [(-.024, -.002), (0, .05)], [(0, .05), (.024, -.002)], [(0, -.036), (.016, -.036)], [(0, -.05), (.016, -.05)])): trait(d, [(x + u * k, y + v * k) for u, v in L], r, m, z + i * .0004)
def rond_(d, r, k, m1=None, m2="AlteaBlanc"): fo(d, rondf(0, 0, r, n=24), m1 or NUIT, 0, .25, 2); logo_(d, 0, .02 * r, k, m2, .0012)
def cadres(m, trous, tons, w=.1):
    """Encadrement peint autour des portes."""
    for a, z, bas, haut in trous:
        if bas == 0: m.motifs([(tons, [(a - w, 0), (a, 0), (a, haut + w), (a - w, haut + w)]), (tons, [(z, 0), (z + w, 0), (z + w, haut + w), (z, haut + w)]), (tons, [(a, haut), (z, haut), (z, haut + w), (a, haut + w)])], d=.0128)
# Nom de la pièce où mène chaque porte : x, y, sens, texte
PORTES = ((4.9, 4.35, -90, "BUREAUX"), (4.9, 7.9, -90, "BUREAUX"), (5.1, 4.35, 90, "ACCUEIL"), (5.1, 7.9, 90, "ARCHIVES"), (9.35, 3.6, 180, "PAUSE"), (9.35, 3.4, 0, "BUREAUX"), (11.9, 4.4, -90, "SERVEUR"), (11.9, 8.7, -90, "DIRECTION"), (12.1, 8.7, 90, "BUREAUX"), (12.1, 4.4, 90, "BUREAUX"))
def immeubles(m, g, haut, bas, large, marge, tons, d, fen=None, orange=False):
    """Une rangée d'immeubles peints. fen : fenêtres allumées."""
    al = random.Random(g); u = m.a; L, F = [], []
    while u < m.b:
        w, h = al.uniform(*large), al.uniform(bas, haut); v = min(u + w, m.b); q = al.choice((0, 0, .1, -.1)); L += [(tons, [(u, 0), (v, 0), (v, h + max(0, -q)), (u, h + max(0, q))])]
        if fen and v - u > .24:
            n = int((v - u - .06) / .095)
            for i in range(n):
                for k in range(int((h - .22) / .12)):
                    if al.random() < .55: x, y = u + (v - u - n * .095) / 2 + i * .095 + .022, .2 + k * .12; F.append((fen, [(x, y), (x + .05, y), (x + .05, y + .065), (x, y + .065)]))
        u = v + (al.uniform(0, marge) if marge else 0)
    m.motifs(L, d=d)
    if orange and F: k = al.randrange(len(F)); F[k] = ("AfficheOrange", F[k][1])
    if F: m.motifs(F, d=d + .0005)
def murs_altea(o, b=False):
    n = 0
    for piece, faces in FACES.items():
        for v, fixe, vers, a, z, trous in faces:
            m = Mur(o, bool(v), fixe, vers, a, z, trous); n += 1
            if not b:  # A : l'uniforme Altéa. Bas bleu pâle, double bande, haut blanc froid
                m.fond(.1, 1.0, trio("AlteaPale"), .4); m.fond(1.0, 1.1, NUIT, .3); m.fond(1.1, 1.14, trio("AlteaBlanc"), .5); m.fond(1.14, 1.17, trio("AlteaBleu"), .5); m.fond(1.17, 2.82, BLCD, .5, f=.9); m.fond(2.82, 3, trio("AlteaBleu"), .4); m.fond(0, .1, NUIT, .4)
                cadres(m, trous, NUIT)
            else:  # B : la fresque. Belhorizon la nuit, tout autour des pièces, sous un ciel blanc
                m.fond(0, 3, BLCD, .5, f=.9); immeubles(m, n * 7, 1.24, .8, (.4, .9), .5, trio("AlteaPale"), .0111); immeubles(m, n * 7 + 1, 1.0, .5, (.35, .75), .25, trio("AlteaBleu"), .0116, "AlteaPaleClr"); immeubles(m, n * 7 + 2, .68, .3, (.3, .7), 0, NUIT, .0122, "AlteaBlancClr", True)
                m.fond(0, .1, NUIT, .4, d=.0131); cadres(m, trous, trio("AlteaBleu"), .07)
    for x, y, t, s in PORTES:
        l = .14 + len(s) * .125
        if not b: peint(o, x, y, t, 2.5, lambda d: (fo(d, R4(-l / 2, -.12, l / 2, .12), NUIT, 0, .2, 2), d.texte(s, 0, 0, .0012, .12, "AlteaBlanc", "Z")), .013)
        else: peint(o, x, y, t, 2.45, lambda d: d.texte(s, 0, 0, 0, .15, "AlteaNuit", "Z"))
    def signe(x, y, t, h, s, k, m, z=.0135, sous=None): peint(o, x, y, t, h, lambda d: (d.texte(s, 0, 0, 0, k, m, "Z"), sous and d.texte(sous, 0, -k * 1.05, 0, k * .42, "AlteaBleu", "Z")), z)
    if not b:
        peint(o, 1.35, 5.4, 0, 2.3, lambda d: rond_(d, .42, 5.6)); signe(1.35, 5.4, 0, 1.66, "ALTÉA", .34, "AlteaNuit", sous="s'en occupe.")
        peint(o, 16.9, 7.7, -90, 2.0, lambda d: rond_(d, .6, 8)); peint(o, 14.5, 5.4, 0, 2.0, lambda d: rond_(d, .6, 8)); peint(o, 11.9, 1.75, -90, 2.0, lambda d: rond_(d, .55, 7.4))
        signe(6.9, 3.6, 180, 2.0, "TOUT VA BIEN", .27, "AlteaNuit"); signe(2.5, 5.6, 180, 2.0, "TOUT EST CLASSÉ", .27, "AlteaNuit")
    else:
        signe(1.35, 5.4, 0, 2.05, "ALTÉA", .42, "AlteaNuit", sous="veille sur Belhorizon"); signe(6.9, 3.6, 180, 2.0, "Dormez, on s'en occupe.", .2, "AlteaBleu"); signe(11.9, 1.75, -90, 2.0, "Une petite pause ?", .2, "AlteaBleu")
        for x, y, t in ((16.9, 7.7, -90), (14.5, 5.4, 0), (2.5, 5.6, 180)): peint(o, x, y, t, 2.05, lambda d: logo_(d, 0, 0, 8, "AlteaNuit"))

# ---------- Lampes du plafond : (pièce, x, y) ----------
LAMPES = (("accueil", 2.5, 1.5), ("accueil", 2.5, 4.4), ("archives", 2.5, 7.4), ("bureaux", 6.9, 7.3), ("bureaux", 9.9, 7.3), ("bureaux", 7.2, 4.6), ("bureaux", 10.6, 4.6), ("pause", 6.9, 1.8), ("pause", 10.2, 1.8), ("chef", 14.5, 7.7), ("serveur", 14.4, 2.7))
# B, la nuit : une seule lampe allumée par pièce, plus une lampe de bureau chaude
VEILLE = ((2.5, 1.5), (2.5, 7.4), (8.4, 6.6), (8.1, 1.8), (14.5, 7.7), (14.4, 2.7))
def lampe_poste(o, x, y, z, t):
    """Petite lampe de bureau restée allumée, abat-jour bleu nuit. t : côté éclairé."""
    from formes import anneaux as tour_
    c, s = math.cos(math.radians(t)), math.sin(math.radians(t)); X, Y = x + .13 * c, y + .13 * s
    R = lambda a, b, r, h, n=9: [(a + r * math.cos(2 * math.pi * k / n), b + r * math.sin(2 * math.pi * k / n), h) for k in range(n)]
    tour_(o, [R(x, y, .075, z), R(x, y, .072, z + .014), R(x, y, .012, z + .022)], list(trio("Laiton")[:2])); tuyau(o, [(x, y, z + .015), (x - .03 * c, y - .03 * s, z + .2), (x + .04 * c, y + .04 * s, z + .37), (X, Y, z + .375)], .008, trio("Laiton"), 3, 6)
    tour_(o, [R(X, Y, .1, z + .29), R(X, Y, .05, z + .375), R(X, Y, .03, z + .4)], ["AlteaNuit", "AlteaNuitClr"]); tour_(o, [R(X, Y, .001, z + .33), R(X, Y, .096, z + .294)], ["LampeClaire"])
def lampes(o, b=False):
    if not b:  # A : grands carrés blancs, partout pareils
        for k, (_, x, y) in enumerate(LAMPES):
            mou(o, x - .46, y - .46, 2.93, x + .46, y + .46, 3, .012, trio("MetalClair"), k, bosse=.003, pas=.2); mou(o, x - .4, y - .4, 2.915, x + .4, y + .4, 2.94, .006, ("NeonFroid",) * 3, k + 5, bosse=.002, pas=.2)
    else:  # B : longs tubes suspendus, au-dessus d'une ligne bleue tout autour de la pièce
        for k, (x, y) in enumerate(VEILLE):
            mou(o, x - .75, y - .07, 2.6, x + .75, y + .07, 2.68, .015, NUIT, k, bosse=.004, pas=.15); mou(o, x - .7, y - .045, 2.575, x + .7, y + .045, 2.605, .008, ("NeonVeille",) * 3, k + 5, bosse=.002, pas=.15)
            for u in (-.6, .6): tuyau(o, [(x + u, y, 2.67), (x + u, y, 3)], .008, trio("MetalFonce"), k, 5)
        lampe_poste(o, 7.02, 9.6, .75, -60); lampe_poste(o, 15.34, 8.98, .75, -120)
        for faces in FACES.values():
            for v, fixe, vers, a, z, trous in faces:
                m = Mur(o, bool(v), fixe, vers, a, z, trous); m.fond(2.88, 2.93, ("LigneAltea",) * 3, .5, d=.02)
