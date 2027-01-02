"""Le café de la galerie (plan B, X 14-19, Y 0-5, Y = le Z du plan), entre le hall, la place et l'escalier 2. Z la hauteur.
Le sol est la même cuvette : il descend vers le kiosque, donc vers la place. Murs, comptoir et lampes sont de niveau.
A : le bistrot (zinc, banquettes rouges, damier, percolateur). B : la brûlerie (carreaux verts, bois clair, torréfacteur, sacs de grains).
Du plan : le comptoir sert de cachette (16,8 ; 3,4), le distributeur est piratable (18,6 ; 0,6). Rien d'autre ne cache."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hall"))
from hall import *
import hall as H_
CAFE = (14.0, 0.0, 19.0, 5.15); C1, C2 = 14.15, 19.0
PORTES = {0: (), 1: ((15.4, 16.8, 1.55),), 2: ((1.4, 2.6, 1.7),), 3: ((3.2, 4.4, 1.7),)}
HAUT_C = .52   # dessus du comptoir : 1,05 m côté cachette, 1,2 m côté place
for n, h, b in (("CafeVerse", "#3d2517", .7), ("Moleskine", "#8c2f2b", .25), ("MoleskineOmb", "#772824", .25), ("MoleskineClr", "#a03a34", .25), ("Jute", "#b0946a", 0), ("JuteOmb", "#9a8059", 0), ("JuteClr", "#c1a67c", 0), ("DamierNoir", "#353842", .2), ("DamierNoirClr", "#40444f", .2)): couleur(n, h, b)
def W(k, u, d, h): return Vector(((u, d, h), (u, 5 - d, h), (C1 + d, u, h), (C2 - d, u, h))[k])
def M_(o, k, u1, u2, d1, d2, z1, z2, m, bi=.006):
    if u2 - u1 < .01: return
    a, b = W(k, u1, d1, z1), W(k, u2, d2, z2); o.boite(min(a.x, b.x), min(a.y, b.y), z1, max(a.x, b.x), max(a.y, b.y), z2, m, bi)
def bouts(k):
    a, b = (C1, C2) if k < 2 else (0, 5); r = []; p = a
    for u1, u2, h in PORTES[k]: r.append((p, u1)); p = u2
    return r + [(p, b)]
def ecrit_(o, k, t, u, d, z, h, m): p = W(k, u, d, z); o.texte(t, p.x, p.y, p.z, h, m, FACES[k])
def prise_m(o, k, u, z, d=0):
    """Prise électrique : plaque, creux rond, fiche branchée. Rend le départ du câble."""
    M_(o, k, u - .05, u + .05, 0, d + .012, z - .05, z + .05, "Papier", .004); M_(o, k, u - .032, u + .032, d + .012, d + .014, z - .032, z + .032, "RezGris", 0); M_(o, k, u - .022, u + .022, d + .014, d + .05, z - .022, z + .022, "PlastiqueNoir", .006); return W(k, u, d + .05, z)
def cable(o, pts): o.tube(pts, .008, "PlastiqueNoir", 5)

# ---------- Communs ----------
def commun_c(o, B, noir=True):
    # épaisseur du mur vers le hall, et noir derrière la porte de l'escalier, pas encore dessiné
    C = "BoisFonce" if not B else "BoisClairOmb"
    for a in ((13.98, 1.3, -1.2, C1, 1.4, 1.8), (13.98, 2.6, -1.2, C1, 2.7, 1.8), (13.98, 1.3, 1.7, C1, 2.7, 1.8)): o.boite(*a, C, .004)
    for a in () if not noir else ((20.3, 2.7, -1, 20.34, 4.9, 2), (19.02, 2.68, -1, 20.3, 2.7, 2), (19.02, 4.9, -1, 20.3, 4.92, 2), (19.02, 2.7, 1.96, 20.3, 4.9, 2), (19.02, 2.7, -1, 20.3, 4.9, s(19.3, 3.8) - .03)): o.boite(*a, "VilleSol", 0)
    # porte vitrée du hall, deux battants repliés contre le mur
    for y1, y2 in ((.8, 1.38), (2.62, 3.2)):
        z = max(s(C1, y1), s(C1, y2)) + .015; x = C1 + .06; [o.boite(x, a, z, x + .04, b, 1.68, C, .005) for a, b in ((y1, y1 + .08), (y2 - .08, y2))]; [o.boite(x + .002, y1 + .07, a, x + .038, y2 - .07, b, C, .005) for a, b in ((z, z + .5), (1.56, 1.678), (.74, .79))]
        o.boite(x + .016, y1 + .07, z + .49, x + .022, y2 - .07, 1.57, "VitreNuit", 0); y = y1 + .04 if y1 < 1 else y2 - .04; o.boite(x + .04, y - .015, .38, x + .075, y + .015, .58, "Laiton", .005)
def murs(o, B, haut, h1):
    for k in range(4):
        for u1, u2 in bouts(k): paroi(o, lambda u, h: W(k, u, 0, h), u1, u2, h1 - .02, PLAF, haut, .45, k * 3 + 60 + B)
        for u1, u2, h in PORTES[k]:
            paroi(o, lambda u, h_: W(k, u, 0, h_), u1, u2, h, PLAF, haut, .45, k + 67); C = "BoisFonce" if not B else "BoisClairOmb"
            for u in (u1 - .106, u2 - .004): M_(o, k, u, u + .11, 0, .085, -1.2, h, C, .008)
            M_(o, k, u1 - .14, u2 + .14, 0, .095, h, h + .11, C, .008)
def soucoupe(o, M, cafe=True, g=0):
    T = trio("EmailBlanc"); couche(o, M, [(0, .001), (0, .035), (.008, .062), (.011, .06), (.005, .03), (.005, .001)], T, g, .002, 12); couche(o, M, [(.007, .022), (.03, .036), (.055, .04), (.055, .035), (.042, .033), (.042, .001)], T, g + 1, .002, 12)
    if cafe: couche(o, M, [(.043, .034), (.0435, .001)], ("CafeVerse",) * 3, 1, 0, 12)
    d = Objet("t"); d.tube([(.036, 0, .045), (.058, 0, .042), (.056, 0, .022), (.032, 0, .02)], .005, "EmailBlanc", 5); pose_(o, d, M)
def chaise_b(q, bois, assise):
    """Chaise de bistrot : bois courbé."""
    for a in (.8, 2.34, 3.94, 5.48): x, y = .17 * math.cos(a), .17 * math.sin(a); q.tube([(x * 1.25, y * 1.25, .0), (x, y, .45)], .014, bois, 6)
    n = 14; q.tube([(.165 * math.cos(2 * math.pi * i / n), .165 * math.sin(2 * math.pi * i / n), .2) for i in range(n + 1)], .008, bois, 5)
    couche(q, Matrix(), [(.44, .001), (.44, .195), (.462, .2), (.475, .18), (.478, .001)], assise, 3, .004, 14)
    for e, h in ((.0, .88), (.06, .76)): q.tube([(-.13 + e * .3, -(.18 - e), .46), (-.2, -(.175 - e), .7), (-.215, -(.1 - e * .6), h - .03), (-.22, 0, h), (-.215, .1 - e * .6, h - .03), (-.2, .175 - e, .7), (-.13 + e * .3, .18 - e, .46)], .013 if e == 0 else .009, bois, 6)
def table_b(q, dessus, pied, r=.29, h=.74):
    couche(q, Matrix(), [(h - .03, .001), (h - .03, r), (h - .004, r + .004), (h, r - .004), (h, .001)], dessus, 4, .002, 20); q.tube([(0, 0, .05), (0, 0, h - .03)], .024, pied, 8)
    for i in range(3): a = i * 2.094 + .5; e = Vector((math.cos(a), math.sin(a), 0)); q.tube([Vector((0, 0, .14)), e * .1 + Vector((0, 0, .1)), e * .24 + Vector((0, 0, .012))], .015, pied, 6)
def pieds3(): return [(.24 * math.cos(i * 2.094 + .5), .24 * math.sin(i * 2.094 + .5)) for i in range(3)]
def droit_(o, f, x, y, tour, P3, l=.07):
    """De niveau : sous le pied le plus bas, des sous-bocks pliés."""
    c, si = math.cos(math.radians(tour)), math.sin(math.radians(tour)); P3 = [(a * c - b * si, a * si + b * c) for a, b in P3]; z = max(s(x + a, y + b) for a, b in P3); d = Objet("t"); f(d); pose_(o, d, TR(x, y, z, tour)); [cale(o, x + a, y + b, z, k, l) for k, (a, b) in enumerate(P3) if z - s(x + a, y + b) > .01]; return z
def table_mise(o, x, y, B, g):
    """Table dressée : de niveau dans A, laissée penchée dans B, où la tasse a glissé jusqu'au bord."""
    f = lambda q: table_b(q, trio("PierreClaire") if not B else trio("BoisClair"), "FerNuit")
    if not B: z = droit_(o, f, x, y, g * 20, pieds3()) + .74; soucoupe(o, Matrix.Translation((x + .06, y - .08, z)), True, g); d = Matrix.Translation((x - .1, y + .1, z))
    else: penche(o, f, x, y, g * 20); M = pente(x, y); u = (M.to_3x3().inverted() @ Vector((0, 0, -1))); u.z = 0; u.normalize(); soucoupe(o, M @ Matrix.Translation(u * .21 + Vector((0, 0, .741))), True, g); d = M @ Matrix.Translation(Vector((-u.y, u.x, 0)) * .13 + u * .16 + Vector((0, 0, .741)))
    couche(o, d, [(0, .001), (0, .03), (.05, .034), (.065, .02), (.085, .008), (.085, .001)], trio("Etain"), g, .002, 10)  # le sucrier
def distributeur_(o, B):
    """Distributeur de boissons, sur le réseau : 0,7 × 0,9 × 1,8, face au comptoir. Lampe verte ronde et trois arcs = piratable."""
    x1, x2, y1, y2 = 18.25, 18.95, .15, 1.05; b = max(s(x, y) for x in (x1, x2) for y in (y1, y2)) + .01; h = b + 1.8
    C = ("AlteaBlanc", "AlteaBleu") if not B else ("RougeEmail", "CremeEmail")
    [cale(o, x, y, b, i, .1) for i, (x, y) in enumerate(((x1 + .08, y1 + .08), (x1 + .08, y2 - .08), (x2 - .08, y2 - .08))) if b - s(x, y) > .012]
    if B: mou(o, x1 + .03, y1, b, x2, y2, h, .05, trio("RougeEmail"), 4, bosse=.002, pas=.2)
    else: o.boite(x1 + .03, y1, b, x2, y2, h, C[0], .03)
    f = x1 + .03; o.boite(f - .02, y1 + .04, b + .62, f + .002, y2 - .28, h - .24, "AlteaNuit", .006)
    T = ("OrangeEmail", "BleuEmail", "NoteJaune", "VertSauge", "RougeEmail", "EmailBlanc")
    for i in range(4):
        z = b + .67 + i * .215; o.boite(f - .05, y1 + .06, z - .02, f - .02, y2 - .3, z - .008, "MetalClair", 0)
        for j in range(5): y = y1 + .1 + j * .104; couche(o, TR(f - .045, y + .012, z - .006), [(0, .001), (0, .026), (.012, .031), (.105, .031), (.115, .025), (.115, .001)], trio(T[(i * 2 + (j > 2)) % 6]), i, 0, 9)
    for y in (y1 + .04, y2 - .3): o.boite(f - .09, y, b + .6, f, y + .02, h - .22, C[0], .003)
    for z in (b + .6, h - .24): o.boite(f - .09, y1 + .04, z, f, y2 - .28, z + .02, C[0], .003)
    o.boite(f - .085, y1 + .07, h - .255, f - .06, y2 - .31, h - .243, "LampeFroide", 0)
    o.boite(f - .03, y1 + .05, h - .19, f, y2 - .05, h - .05, C[1], .008); o.texte("BOISSONS", f - .032, (y1 + y2) / 2, h - .12, .085, "Papier" if not B else "RougeEmail", "-X")
    # à droite : écran, monnayeur, voyant de réseau
    y = y2 - .13; o.boite(f - .02, y - .09, b + .72, f, y + .09, b + 1.42, C[1], .008); o.boite(f - .024, y - .065, b + 1.2, f - .02, y + .065, b + 1.36, "EcranBleu", 0); o.boite(f - .026, y - .05, b + .95, f - .02, y - .035, b + 1.02, "PlastiqueNoir", 0)
    for i in range(6): o.boite(f - .03, y - .02 + (i % 2) * .04, b + .92 + (i // 2) * .04, f - .02, y + .005 + (i % 2) * .04, b + .945 + (i // 2) * .04, "MetalClair", .002)
    c = Vector((f - .03, y, b + 1.105)); o.boite(c.x, c.y - .012, c.z - .03, f - .02, c.y + .012, c.z - .006, "VoyantVert", 0)
    for r_ in (.025, .043, .061): o.tube([c + Vector((0, r_ * math.sin(a), r_ * math.cos(a) - .018)) for a in (-.8, -.4, 0, .4, .8)], .0045, "VoyantVert", 4)
    o.boite(f - .02, y1 + .12, b + .22, f, y2 - .3, b + .44, "PlastiqueNoir", .01); o.boite(f - .035, y1 + .1, b + .43, f, y2 - .28, b + .46, "MetalClair", .004)
    q = prise_m(o, 3, 1.3, b + .3); cable(o, [q, q + Vector((-.03, 0, -.12)), Vector((18.94, 1.22, s(18.94, 1.22) + .015)), Vector((18.9, 1.04, b + .06))])
def coule(o, pts, l, g): m = F_.MOUILLE; F_.MOUILLE = "CafeVerse"; filet(o, pts, l, g); F_.MOUILLE = m
def bas_bar(o, C, dessus):
    """Meuble du mur, derrière le comptoir : de niveau, le sol passe dessous en biais."""
    x1, x2, z = 15.5, 17.95, .5
    o.boite(x1, .0, -.8, x2, .42, z - .04, C, .006); n = 4
    for i in range(n): a = x1 + (x2 - x1) * i / n + .03; b = x1 + (x2 - x1) * (i + 1) / n - .03; o.boite(a, .42, -.24, b, .435, z - .08, C + "Clr", .012); o.boite((a + b) / 2 - .05, .435, .3, (a + b) / 2 + .05, .455, .32, "Laiton", .005)
    o.boite(x1 - .03, 0, z - .04, x2 + .03, .47, z, dessus, .008); return x1, x2, z
def ardoise(o, k, u, z, l, h, titre, L, cadre, bas=None):
    M_(o, k, u - l / 2, u + l / 2, .0, .03, z - h / 2, z + h / 2, cadre, .01); M_(o, k, u - l / 2 + .04, u + l / 2 - .04, .03, .034, z - h / 2 + .04, z + h / 2 - .04, "BleuSombre", 0); e = (h - .16) / (len(L) + 1)
    for i, t in enumerate([titre] + L): ecrit_(o, k, t, u, .036, (z + h / 2 - .1 - i * e if h > .5 else z + .06 - i * .13), .085 if i == 0 else .06, "LampePapier" if i == 0 else "Papier")

# ---------- A : le bistrot ----------
def percolateur(o, x, z):
    d = Objet("t"); L3 = trio("Laiton"); d.boite(-.3, -.15, 0, .3, .17, .05, "MetalFonce", .01); d.boite(-.29, -.13, .05, .29, .06, .3, "RougeEmail", .02); d.boite(-.3, -.14, .29, .3, .16, .33, "Laiton", .01)
    couche(d, Matrix.Translation((0, 0, .33)), [(0, .13), (.02, .145), (.06, .125), (.3, .125), (.33, .14), (.36, .125), (.44, .07), (.5, .022), (.53, .03), (.56, .001)], L3, 5, .003, 14)
    for a in (-.16, .16):
        couche(d, Matrix.Translation((a, .11, .2)), [(0, .001), (0, .035), (.06, .035), (.06, .001)], trio("MetalClair"), 1, 0, 10); d.tube([(a, .12, .2), (a, .27, .19)], .012, "PlastiqueNoir", 6); d.tube([(a, .1, .26), (a + .02, .12, .42)], .008, "Laiton", 5); soucoupe(d, Matrix.Translation((a, .1, .052)), False, 2)
    couche(d, Matrix.Translation((0, .125, .5)) @ Matrix.Rotation(-math.pi / 2, 4, "X"), [(0, .001), (0, .045), (.015, .045), (.015, .001)], trio("Papier"), 1, 0, 12); d.tube([(.27, .1, .28), (.31, .16, .24), (.31, .17, .1)], .008, "MetalClair", 5); pose_(o, d, TR(x, .21, z))
def zinc(o):
    """Comptoir du plan, 2 × 0,8 : bouts arrondis, dessus de zinc de niveau, barres de laiton droites."""
    x1, x2, y1, y2, r = 15.8, 17.8, 3.0, 3.8, .3
    def tour_(e):
        L = []
        for cx, cy, a0 in ((x2 - r, y2 - r, 0), (x1 + r, y2 - r, 1), (x1 + r, y1 + r, 2), (x2 - r, y1 + r, 3)): L += [Vector((cx + (r + e) * math.cos((a0 + i / 4) * math.pi / 2), cy + (r + e) * math.sin((a0 + i / 4) * math.pi / 2), 0)) for i in range(5)]
        return L
    def bande(e, z1, z2, T):
        L = tour_(e); n = len(L); maille(o, [p + Vector((0, 0, z)) for z in (z1, z2) for p in L], [(T[(i * 7) % len(T)], (i, (i + 1) % n, n + (i + 1) % n, n + i)) for i in range(n)])
    def plat(e, z, m, sens=1): L = tour_(e); n = len(L); maille(o, [p + Vector((0, 0, z)) for p in L] + [Vector(((x1 + x2) / 2, (y1 + y2) / 2, z))], [(m, (i, (i + 1) % n, n) if sens > 0 else ((i + 1) % n, i, n)) for i in range(n)])
    bande(-.05, -1.1, HAUT_C - .05, ("BoisFonce", "BoisFonceClr", "BoisFonce", "BoisFonceOmb")); bande(.02, HAUT_C - .06, HAUT_C, ("Zinc", "ZincClair")); plat(.02, HAUT_C, "ZincClair"); plat(.02, HAUT_C - .06, "Zinc", -1)
    for z, e in ((HAUT_C - .13, -.035), (-.12, -.035)): L = tour_(e); o.tube([p + Vector((0, 0, z)) for p in L + L[:1]], .012, "Laiton", 5)
    for i in range(5): x = x1 + .36 + i * .27; o.boite(x, y2 - .055, -.05, x + .21, y2 - .035, .32, "BoisFonceClr", .012)
    o.tube([(x1 + .2, y2 + .1, -.42), (x2 - .2, y2 + .1, -.42)], .02, "Laiton", 7); [o.tube([(x, y2 - .06, -.42), (x, y2 + .1, -.42)], .012, "Laiton", 5) for x in (x1 + .35, 16.8, x2 - .35)]
def cafe_a(o):
    murs(o, False, trio("PapierJauni"), .42)
    for k in range(4):
        for u1, u2 in bouts(k):
            M_(o, k, u1, u2, 0, .03, -1.2, .44, "BoisFonce", .004); n = max(1, round((u2 - u1) / .5))
            for i in range(n): a, b = u1 + (u2 - u1) * i / n + .05, u1 + (u2 - u1) * (i + 1) / n - .05; M_(o, k, a, b, .03, .046, -1.1, .32, "BoisFonceClr", .012)
            M_(o, k, u1, u2, 0, .06, .42, .47, "BoisFonceClr", .01)
        a, b = (C1, C2) if k < 2 else (0, 5); M_(o, k, a, b, 0, .09, 2.5, PLAF, "CremeEmail", .02)
    n1, n2 = 7, 7; grille(o, lambda i, j: Vector((C1 + (C2 - C1) * i / 8, 5 * j / 8, PLAF)), 8, 8, trio("CremeEmail"), 1.4, 71)
    for i in range(1, n1): x = C1 + (C2 - C1) * i / n1; o.boite(x - .02, 0, PLAF - .035, x + .02, 5, PLAF, "CremeEmailClr" if "CremeEmailClr" in matieres else "CremeEmail", .006)
    for j in range(1, n2): y = 5 * j / n2; o.boite(C1, y - .02, PLAF - .03, C2, y + .02, PLAF, "CremeEmail", .006)
    nappe_(o, 14.0, 0, 19.02, 5.15, .4, lambda i, j: (("CarreauMurCreme", "CarreauMurCremeClr", "CarreauMurCremeOmb") if (i + j) % 2 else ("DamierNoir", "DamierNoirClr", "DamierNoir"))[(i * 5 + j * 3) % 3])
    zinc(o); x1, x2, z = bas_bar(o, "BoisFonce", "ZincClair"); percolateur(o, 16.2, z); q = prise_m(o, 0, 15.72, z + .16); cable(o, [q, q + Vector((.0, .03, -.1)), Vector((15.8, .1, z + .012)), Vector((15.92, .16, z + .02))])
    # grande glace, étagères de verres et de bouteilles, toutes de niveau
    o.boite(15.5, 0, 1.16, 17.95, .03, 2.12, "BoisFonce", .01); o.boite(15.58, .03, 1.24, 17.87, .034, 2.04, "MiroirPale", 0)
    for zz in (1.18, 1.62): o.boite(15.52, .0, zz, 17.93, .2, zz + .025, "BoisFonceClr", .004)
    T = ("VertKiosque", "RougeEmail", "OrangeEmail", "BleuEmail", "NoteJaune", "VertKiosque", "BoisRadio")
    for i in range(13): x = 15.68 + i * .175; h = .24 + .05 * ((i * 5) % 3) / 2; couche(o, TR(x, .11, 1.645), [(0, .001), (0, .036), (h * .55, .036), (h * .72, .014), (h, .013), (h, .001)], trio(T[(i * 3) % 7]), i, .003, 9)
    for i in range(11): x = 15.7 + i * .2; [couche(o, TR(x, .11, 1.205 + k * .056), [(0, .001), (0, .024), (.055, .038), (.055, .033), (.04, .001)], trio("EmailBlanc"), i, .001, 10) for k in range(1 + (i * 7) % 4)]
    # banquettes de moleskine dans les coins, et leurs tables
    for a, b, y1, y2, dos in ((14.22, 15.22, 4.56, 4.96, 4.88), (14.22, 15.3, .05, .45, .05)):
        zz = max(s(x, y) for x in (a, b) for y in (y1, y2)) + .02; o.boite(a, y1, -1.1, b, y2, zz + .28, "BoisFonce", .006); mou(o, a, y1 - .01, zz + .28, b, y2, zz + .45, .04, trio("Moleskine"), 5, bosse=.006, pas=.1); mou(o, a, dos, zz + .45, b, dos + .09, zz + .95, .035, trio("Moleskine"), 6, bosse=.006, pas=.1)
        for i in range(4): o.boite(a + .12 + i * (b - a - .24) / 3 - .008, dos - .006 if dos > 1 else dos + .09, zz + .7, a + .12 + i * (b - a - .24) / 3 + .008, dos if dos > 1 else dos + .097, zz + .716, "Laiton", 0)
    table_mise(o, 14.76, 4.12, False, 1); table_mise(o, 14.78, .82, False, 2); pc = [(.21 * math.cos(a), .21 * math.sin(a)) for a in (.8, 2.34, 3.94, 5.48)]
    droit_(o, lambda q: chaise_b(q, "BoisFonce", trio("BoisRadioClair")), 15.3, .95, 205, pc, .05)
    for x in (17.0, 17.45): droit_(o, lambda q: (couche(q, Matrix(), [(.7, .001), (.7, .15), (.73, .165), (.77, .15), (.78, .001)], trio("Moleskine"), 3, .004, 14), q.tube([(0, 0, .02), (0, 0, .7)], .02, "Laiton", 8), couche(q, Matrix(), [(0, .001), (0, .17), (.02, .16), (.05, .03), (.05, .001)], trio("Laiton"), 2, .002, 14)), x, 4.1, 0, coins(.11, .11), .05)
    # tasse renversée : le café file vers la place
    M = Matrix.Translation((16.35, 3.62, HAUT_C)); soucoupe(o, M, True, 4); coule(o, [(15.62, 3.95), (15.5, 4.2), (15.55, 4.55), (15.42, 5.0), (15.3, 5.14)], .035, 6)
    ardoise(o, 2, 4.0, 1.42, .74, .74, "À BOIRE", ["CAFÉ", "CRÈME", "CHOCOLAT", "THÉ"], "BoisFonce"); ardoise(o, 1, 17.9, 1.3, 1.25, .42, "CAFÉ RENVERSÉ,", ["CAFÉ OFFERT"], "Laiton")
    distributeur_(o, False); [globe(o, x, y, 1.95) for x, y in ((14.95, 2.6), (16.8, 2.05), (17.6, 4.2))]

# ---------- B : la brûlerie ----------
def torrefacteur(o, x, y, tour, z):
    """Tambour de cuivre, entonnoir, bac rond où les grains refroidissent."""
    d = Objet("t"); d.boite(-.2, -.16, 0, .2, .16, .07, "Fonte", .01); [d.boite(a, -.05, .07, a + .05, .05, .2, "Fonte", .006) for a in (-.17, .12)]
    couche(d, Matrix.Translation((-.2, 0, .28)) @ Matrix.Rotation(math.pi / 2, 4, "Y"), [(0, .001), (0, .11), (.02, .135), (.36, .135), (.38, .11), (.38, .001)], trio("Cuivre"), 4, .004, 14); couche(d, Matrix.Translation((0, 0, .4)), [(0, .04), (.08, .04), (.2, .11), (.2, .095), (.12, .001)], trio("Cuivre"), 5, .003, 12)
    couche(d, Matrix.Translation((.3, 0, .06)), [(0, .001), (0, .14), (.06, .15), (.06, .135), (.035, .13), (.04, .001)], trio("Fonte"), 5, .002, 14); H = random.Random(4)
    for i in range(34): a, r = H.uniform(0, 6.28), .115 * math.sqrt(H.random()); couche(d, Matrix.Translation((.3 + r * math.cos(a), r * math.sin(a), .098)) @ Matrix.Rotation(a, 4, "Z"), [(0, .001), (.005, .013), (.012, .009), (.014, .001)], trio("BoisRadioSombre"), i, .02, 6)
    d.tube([(-.2, 0, .28), (-.27, 0, .3), (-.27, 0, .75), (-.27, -.1, .85)], .025, "Fonte", 7); pose_(o, d, TR(x, y, z, tour))
def bocal(o, x, y, z, r, h, g):
    couche(o, TR(x, y, z), [(0, .001), (0, r), (h * .72, r)], trio(("BoisRadioSombre", "BoisRadio", "CuirFonce")[g % 3]), g, .006, 10); couche(o, TR(x, y, z), [(h * .72, r), (h * .9, r), (h, r * .8)], trio("MiroirPale"), g, .001, 10); couche(o, TR(x, y, z + h), [(0, r * .86), (.025, r * .86), (.03, r * .3), (.05, r * .25), (.05, .001)], trio("BoisClair"), g, .002, 10)
def sac(o, x, y, r, h, g, plein=True):
    M = pente(x, y) @ Matrix.Rotation(g, 4, "Z"); couche(o, M, [(0, .001), (0, r * .92), (h * .2, r * 1.06), (h * .6, r), (h * .85, r * .9), (h, r * 1.0), (h * 1.03, r * .92), (h * .9, r * .8), (h * .88, .001)], trio("Jute"), g, .03, 13); H = random.Random(g)
    for i in range(46): a, q = H.uniform(0, 6.28), r * .74 * math.sqrt(H.random()); couche(o, M @ Matrix.Translation((q * math.cos(a), q * math.sin(a), h * .885)) @ Matrix.Rotation(a, 4, "Z"), [(0, .001), (.007, .02), (.018, .014), (.022, .001)], trio("BoisRadioSombre"), i, .02, 6)
def cafe_b(o):
    murs(o, True, trio("MurCreme") if "MurCreme" in matieres else trio("PapierJauni"), .85)
    for k in range(4):
        for u1, u2 in bouts(k):
            M_(o, k, u1, u2, 0, .008, -1.2, .88, "JointClair", 0); n = max(1, round((u2 - u1) / .26))
            for i in range(14):
                z = -1.2 + i * .148
                for j in range(n + 1):
                    c = max(u1, u1 + (j - .5 * (i % 2)) * (u2 - u1) / n) + .004; e = min(u2, u1 + (j + 1 - .5 * (i % 2)) * (u2 - u1) / n) - .004
                    if e - c > .03: M_(o, k, c, e, .008, .016, z + .004, z + .144, ("VertKiosque" if i != 12 else "CarreauMurCreme") + ("", "Omb", "Clr", "")[int(4 * abs(perlin(Vector((i * 1.3, j * 1.7, k + .5))) * 1.6)) % 4], 0)
            M_(o, k, u1, u2, 0, .035, .87, .91, "BoisClairOmb", .006)
    grille(o, lambda i, j: Vector((C1 + (C2 - C1) * i / 8, 5 * j / 8, PLAF)), 8, 8, trio("MurCreme"), 1.4, 72)
    for i in range(5): x = 14.6 + i * .98; o.boite(x - .06, 0, PLAF - .12, x + .06, 5, PLAF, "BoisClairOmb", .012)
    lit(o, "BoisFonceOmb", R_=CAFE); n = 26
    for j in range(n):
        y1, y2 = 5.15 * j / n, 5.15 * (j + 1) / n; x = 14 - .9 * ((j * 7) % 5) / 5
        while x < 19: dalle(o, [(x + .004, y1 + .004), (x + .896, y1 + .004), (x + .896, y2 - .004), (x + .004, y2 - .004)], ("BoisRadioClair", "BoisClairOmb", "BoisClair", "BoisClairOmb")[(j * 5 + int(x * 3)) % 4], CAFE); x += .9
    # comptoir de bois clair et de carreaux, de niveau ; les rangs sont coupés par le sol
    x1, x2, y1, y2 = 15.8, 17.8, 3.0, 3.8; o.boite(x1 + .04, y1 + .04, -1.1, x2 - .04, y2 - .05, HAUT_C - .06, "JointClair", 0); planche(o, x1, y1, HAUT_C - .06, x2, y2, HAUT_C, "BoisClair", 3, .01, .18)
    for i in range(9):
        z = HAUT_C - .08 - (i + 1) * .148
        for j in range(9): a = max(x1 + .04, x1 + .04 + (j - .5 * (i % 2)) * .24) + .004; b = min(x2 - .04, x1 + .04 + (j + 1 - .5 * (i % 2)) * .24) - .004; b - a > .02 and o.boite(a, y2 - .05, z + .004, b, y2 - .036, z + .144, ("CarreauMurCreme", "CarreauMurCremeClr", "CarreauMurCreme", "CarreauMurSauge")[(i * 3 + j * 5) % 4], 0)
    for a, b in ((x1, x1 + .06), (x2 - .06, x2)): o.boite(a, y1 + .02, -1.1, b, y2 - .02, HAUT_C - .06, "BoisClairOmb", .006)
    # côté cachette : quatre portes de placard, de niveau
    for i in range(4): a = x1 + .09 + i * .46; o.boite(a, y1 + .012, -1.1, a + .44, y1 + .04, HAUT_C - .08, "BoisClair", .004); o.boite(a + .05, y1 + .002, -.42, a + .39, y1 + .012, HAUT_C - .14, "BoisClairClr", .006); o.boite(a + .17, y1 - .02, .28, a + .27, y1 + .002, .3, "Laiton", .005)
    x1_, x2_, z = bas_bar(o, "BoisClair", "BoisClairOmb"); torrefacteur(o, 16.15, .23, 0, z); q = prise_m(o, 0, 15.66, z + .16); cable(o, [q, q + Vector((.0, .03, -.1)), Vector((15.76, .12, z + .012)), Vector((15.96, .16, z + .02))])
    for zz in (1.16, 1.56, 1.96):
        o.boite(16.75 if zz < 1.5 else 15.55, .0, zz, 17.95, .22, zz + .03, "BoisClairOmb", .004)
        for i in range(12): x = 15.68 + i * .195; (x > 16.8 or zz > 1.5) and bocal(o, x, .115, zz + .03, .062, .24, i + int(zz * 10))
    for i, (x, y, r, h) in enumerate(((14.62, .42, .24, .5), (15.12, .36, .21, .42), (14.45, .9 - .02, .17, .34))): sac(o, x, y, r, h, i + 1)
    # caisse enregistreuse à levier, seule sur le comptoir
    d = Objet("t"); d.boite(-.16, -.14, 0, .16, .14, .1, "Laiton", .01); d.boite(-.15, -.12, .1, .15, .04, .3, "Laiton", .03); d.boite(-.1, -.03, .28, .1, .02, .38, "CremeEmail", .008); [d.boite(-.11 + i * .05, -.128 - k * .001, .12 + k * .045, -.085 + i * .05, -.118, .145 + k * .045, "Papier", .003) for i in range(5) for k in range(3)]; pose_(o, d, TR(17.35, 3.35, HAUT_C))
    for k, (x, y, g) in enumerate(((14.76, 4.2, 1), (15.0, 3.55, 4))): k == 0 and table_mise(o, x, y, True, g)
    for x, y, t in ((15.12, 4.55, 215), (14.5, 3.72, 60)): penche(o, lambda q: chaise_b(q, "FerNuit", trio("BoisClair")), x, y, t)
    coule(o, [(14.9, 4.32), (14.72, 4.62), (14.62, 4.95)], .03, 6); coule(o, [(15.62, 3.95), (15.5, 4.2), (15.55, 4.55), (15.42, 5.0), (15.3, 5.14)], .035, 6)
    ardoise(o, 2, 4.0, 1.5, .8, .8, "À BOIRE", ["CAFÉ", "CRÈME", "CHOCOLAT", "THÉ"], "BoisClair"); ardoise(o, 1, 17.9, 1.35, 1.25, .42, "CAFÉ RENVERSÉ,", ["CAFÉ OFFERT"], "BoisClair")
    distributeur_(o, True); [lampe_(o, x, y, 1.8, trio("VertKiosque")) for x, y in ((14.95, 2.6), (16.3, 3.4), (17.4, 3.4))]

def le_cafe(o, B, noir=True): commun_c(o, B, noir); (cafe_b if B else cafe_a)(o)
