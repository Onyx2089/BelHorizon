"""La librairie de la galerie (plan B, X 5-13, Y 12-17, Y = le Z du plan), entre la place et les livraisons. Z la hauteur.
Le sol est la même cuvette : il descend vers la porte de la place et le coin des livraisons. Murs, comptoir et rayons sont de niveau.
A : le cabinet de lecture (hauts rayons de bois, échelle, lampes vertes, fauteuil, mappemonde). B : les quais (boîtes vertes de bouquinistes sur un parapet, pavés, Paris peint au mur).
Du plan : le comptoir sert de cachette (8,7 ; 13,6), l'armoire réseau est piratable (12,5 ; 16,5). Rien d'autre ne cache."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cafe"))
from cafe import *
import cafe as K_
from hall import lanterne_plafond
LIB = (5.0, 12.0, 13.0, 17.0); LX1, LX2, LY1, LY2 = 5.15, 12.85, 12.15, 16.85
PORTES_L = {0: ((8.0, 9.4, 1.55),), 1: (), 2: (), 3: ((14.4, 15.6, 1.6),)}
HAUT_L = .5   # dessus du comptoir : 1,05 m au moins côté cachette
def W(k, u, d, h): return Vector(((u, LY1 + d, h), (u, LY2 - d, h), (LX1 + d, u, h), (LX2 - d, u, h))[k])
def bouts_l(k):
    a, b = (LX1, LX2) if k < 2 else (LY1, LY2); r = []; p = a
    for u1, u2, h in PORTES_L[k]: r.append((p, u1)); p = u2
    return r + [(p, b)]
def chez_libraire(f):
    """Les outils du café (murs, plaques, prises), le temps de ce dessin, dans la pièce de la librairie."""
    def g(*a):
        garde = K_.W, K_.PORTES, K_.bouts; K_.W, K_.PORTES, K_.bouts = W, PORTES_L, bouts_l
        try: return f(*a)
        finally: K_.W, K_.PORTES, K_.bouts = garde
    return g
TOUR_ = (0, 180, -90, 90)
def au_mur(o, k, u, z, f): q = Objet("t"); f(q); p = W(k, u, 0, z); pose_(o, q, TR(p.x, p.y, p.z, TOUR_[k]))
RELIURES = ("LivreRouge", "LivreVert", "LivreBleu", "LivreOcre", "LivrePrune", "Cuir", "PapierJauni")

# ---------- Livres ----------
def tome(q, x, y, z, l, h, p, m, a=0, g=0):
    """Un livre debout, tranche vers +Y, penché de a radians autour de son pied."""
    d = Objet("t"); d.boite(0, -p, 0, l, 0, h, m, 0); d.boite(.004, -p + .006, h - .003, l - .004, -.004, h + .001, "PapierOmbre", 0)
    if g % 3: d.boite(.0015, 0, h * .74, l - .0015, .0016, h * .74 + .014, "Laiton" if m != "PapierJauni" else "RougeEmail", 0)
    pose_(q, d, Matrix.Translation((x, y, z)) @ Matrix.Rotation(a, 4, "Y"))
def rangee(q, x1, x2, y, z, h, p, g, trou=.25, vers=1):
    """Des livres serrés, un vide par endroits, où les derniers se couchent du côté vers."""
    H = random.Random(g); x = x1
    while x < x2 - .05:
        l = H.uniform(.028, .062); hh = h * H.uniform(.72, 1); m = H.choice(RELIURES); m += H.choice(("", "Omb", "Clr"))
        if x + l > x2: break
        if H.random() < trou / 6 and x + .3 < x2:
            a = H.uniform(.22, .4)
            if vers > 0: tome(q, x + .002, y, z + .001, l, hh, p, m, a, H.randrange(9)); x += hh * math.sin(a) + l * math.cos(a) + .01
            else: x += hh * math.sin(a) + .004; tome(q, x, y, z + l * math.sin(a) + .001, l, hh, p, m, -a, H.randrange(9)); x += l * math.cos(a) + .004
            continue
        tome(q, x, y, z, l, hh, p * H.uniform(.86, 1), m, 0, H.randrange(9)); x += l + .0015
def couche_livres(q, x, y, z, n, g, k=1.0):
    """Pile de livres couchés."""
    H = random.Random(g)
    for i in range(n):
        l, p, e = H.uniform(.2, .27) * k, H.uniform(.14, .19) * k, H.uniform(.026, .05); d = Objet("t"); m = H.choice(RELIURES) + H.choice(("", "Omb", "Clr")); d.boite(-l / 2, -p / 2, 0, l / 2, p / 2, e, m, 0); d.boite(-l / 2 + .006, p / 2 - .004, .005, l / 2 - .006, p / 2 + .001, e - .005, "PapierOmbre", 0); d.boite(l / 2 - .004, -p / 2 + .01, .005, l / 2 + .001, p / 2 - .01, e - .005, "PapierOmbre", 0)
        pose_(q, d, TR(x + H.uniform(-.012, .012), y + H.uniform(-.012, .012), z, H.uniform(-14, 14))); z += e + .0008
    return z
def ouvert(q, x, y, z, tour, m, k=1.0):
    """Un livre ouvert, posé à plat."""
    d = Objet("t")
    for s_ in (-1, 1): a, b = sorted((0, s_ * .15 * k)); d.boite(a, -.1 * k, 0, b, .1 * k, .006, m, 0); a, b = sorted((s_ * .004, s_ * .142 * k)); d.boite(a, -.092 * k, .006, b, .092 * k, .022, "Papier", .004); [d.boite(min(s_ * .025, s_ * .12) * k, j * k, .022, max(s_ * .025, s_ * .12) * k, (j + .008) * k, .0228, "RezGris", 0) for j in (-.06, -.035, -.01, .015, .04)]
    pose_(q, d, TR(x, y, z, tour))
def au_sol(o, f, x, y, tour): penche(o, f, x, y, tour)

# ---------- Communs ----------
def commun_l(o, B, noir=True):
    C = "BoisFonce" if not B else "LivreVert"
    # livraisons, pas encore dessinées : du noir derrière la porte
    if noir:
        for a in ((14.3, 14.1, -1.2, 14.34, 15.9, 2), (LX2 + .02, 14.08, -1.2, 14.3, 14.1, 2), (LX2 + .02, 15.9, -1.2, 14.3, 15.92, 2), (LX2 + .02, 14.1, 1.96, 14.3, 15.9, 2), (LX2 + .02, 14.1, -1.2, 14.3, 15.9, s(13.4, 15.9) - .32)): o.boite(*a, "VilleSol", 0)
    # porte vitrée de la place, deux battants repliés contre le mur
    for x1, x2 in ((7.22, 7.88), (9.52, 10.18)):
        z = max(s(x1, LY1), s(x2, LY1)) + .015; y = LY1 + .06; [o.boite(a, y, z, b, y + .04, 1.53, C, .005) for a, b in ((x1, x1 + .08), (x2 - .08, x2))]; [o.boite(x1 + .07, y + .002, a, x2 - .07, y + .038, b, C, .005) for a, b in ((z, z + .5), (1.41, 1.528), (.52, .57))]
        o.boite(x1 + .07, y + .016, z + .49, x2 - .07, y + .022, 1.42, "VitreNuit", 0); x = x1 + .04 if x1 < 8 else x2 - .04; o.boite(x - .015, y + .04, .1, x + .015, y + .075, .3, "Laiton", .005)
def reseau_(o):
    """L'armoire réseau du plan : la seule chose d'Altéa ici, blanche et froide. Lampe verte et trois arcs = piratable."""
    x1, x2, y1, y2 = 12.15, 12.83, 16.15, 16.83; z = max(s(x, y) for x in (x1, x2) for y in (y1, y2)) + .02; h = z + 1.75
    o.boite(x1, y1, z + .06, x2, y2, h, "RezGrisClr", .012); o.boite(x1 + .03, y1 + .03, z - .3, x2 - .03, y2 - .03, z + .06, "MetalFonce", .004); o.boite(x1 - .012, y1 - .012, h, x2, y2, h + .03, "RezGris", .008)
    o.boite(x1 - .012, y1 + .05, z + .14, x1, y2 - .05, h - .3, "MetalFonce", .004); o.boite(x1 - .016, y1 + .075, z + .165, x1 - .012, y2 - .075, h - .325, "PlastiqueNoir", 0)
    for i in range(7):
        a = z + .2 + i * .165; o.boite(x1 - .026, y1 + .09, a, x1 - .016, y2 - .09, a + .125, ("MetalFonceClr", "MetalFonce")[i % 2], .003); [o.boite(x1 - .029, y1 + .13 + j * .05, a + .075, x1 - .026, y1 + .152 + j * .05, a + .097, "LampeFroide" if (i * 3 + j) % 4 else "EcranBleu", 0) for j in range(5)]; [o.boite(x1 - .028, y1 + .13 + j * .036, a + .025, x1 - .026, y1 + .155 + j * .036, a + .05, "PlastiqueNoir", 0) for j in range(9)]
    c = Vector((x1 - .004, (y1 + y2) / 2, h - .2)); o.boite(x1 - .006, c.y - .15, h - .26, x1, c.y + .15, h - .04, "BleuSombre", .004); o.boite(x1 - .011, c.y - .014, c.z - .014, x1 - .006, c.y + .014, c.z + .014, "VoyantVert", 0)
    for r in (.045, .075, .105): o.tube([Vector((x1 - .009, c.y + r * math.sin(a), c.z + r * math.cos(a))) for a in (-.8, -.4, 0, .4, .8)], .0062, "VoyantVert", 4)
    o.boite(x1 - .03, y2 - .045, z + .75, x1 - .012, y2 - .02, z + .95, "MetalClair", .004)
    q = prise_m(o, 3, 15.92, .0, .03); cable(o, [q, q + Vector((-.04, .01, -.1)), Vector((12.7, 16.03, -.16)), Vector((12.7, 16.16, -.1))])
def comptoir_l(o, B):
    x1, x2, y1, y2 = 7.6, 9.8, 13.2, 14.0; z = HAUT_L; C = "BoisFonce" if not B else "LivreVert"
    o.boite(x1 + .03, y1 + .04, -1.2, x2 - .03, y2 - .03, z - .05, C + "Omb", .004); planche(o, x1, y1, z - .05, x2, y2, z, "BoisClair" if B else "Cuir", 4, .01, .2)
    for i in range(4): a = x1 + .07 + i * .52; o.boite(a, y2 - .03, -.44, a + .49, y2 - .008, z - .1, C, .008); o.boite(a + .19, y2 - .008, .26, a + .3, y2 + .012, .28, "Laiton", .004)
    for i in range(5): a = x1 + .06 + i * .418; o.boite(a, y1 + .022, -.5, a + .4, y1 + .04, z - .1, C, .01); not B and o.boite(a + .05, y1 + .012, -.44, a + .35, y1 + .022, z - .16, "BoisFonceClr", .008)
    if B: [o.boite(x1 + .02, y1 + .006, h, x2 - .02, y1 + .022, h + .05, "LivreVertClr", .006) for h in (-.46, .33)]
def panneau_l(o, B):
    a, b, c, m, e = (.9, 1.38, "Laiton", "LivreVertOmb", "LampePapier") if not B else (.9, 1.38, "BoisClair", "Papier", "RougeEmail"); M_(o, 0, 10.42, 12.5, .0, .03, a, b, c, .01); M_(o, 0, 10.46, 12.46, .03, .034, a + .04, b - .04, m, 0); ecrit_(o, 0, "LIVRES TOMBÉS :", 11.46, .036, 1.235, .125, e); ecrit_(o, 0, "MOITIÉ PRIX", 11.46, .036, 1.04, .125, e)
def eboulis(o, g):
    """Au point bas, contre le mur : les livres que la pente a emportés."""
    H = random.Random(g)
    for i in range(26):
        x, y = 12.72 - 1.9 * H.random() ** 1.5, LY1 + .13 + .5 * H.random() ** 2.4; m = H.choice(RELIURES); l, p, e = H.uniform(.2, .27), H.uniform(.14, .19), H.uniform(.028, .05); d = Objet("t"); d.boite(-l / 2, -p / 2, 0, l / 2, p / 2, e, m, 0); d.boite(-l / 2 + .006, p / 2 - .004, .005, l / 2 - .006, p / 2 + .001, e - .005, "PapierOmbre", 0); d.boite(l / 2 - .004, -p / 2 + .01, .005, l / 2 + .001, p / 2 - .01, e - .005, "PapierOmbre", 0)
        pose_(o, d, pente(x, y) @ Matrix.Translation((0, 0, .002 + .033 * (i % 3))) @ Matrix.Rotation(H.uniform(0, 6.28), 4, "Z"))
    for i in range(9):  # une file de livres couchés en dominos, dans le sens de la pente
        y = 13.2 - i * .085; d = Objet("t"); a = max(.15, 1.18 - i * .02) if i < 8 else 1.2; d.boite(-.08, -.034, 0, .08, 0, .22, RELIURES[i % 6], 0); pose_(o, d, pente(11.9, y) @ Matrix.Translation((0, 0, .003 * i + .004)) @ Matrix.Rotation(a, 4, "X"))
    for x, y, t, m in ((11.1, 12.95, 30, "LivreBleu"), (12.35, 13.35, -50, "LivreRouge")): au_sol(o, lambda q: ouvert(q, 0, 0, .001, 0, m), x, y, t)
def table_l(o, B):
    """La table des nouveautés, remise de niveau : des livres sous les pieds."""
    X, Y, a, b = 6.85, 14.95, .7, .42; z = max(s(X + i * a, Y + j * b) for i in (-1, 1) for j in (-1, 1)) + .72; C = "BoisFonce" if not B else "LivreVert"
    planche(o, X - a - .06, Y - b - .06, z - .04, X + a + .06, Y + b + .06, z, "BoisClair" if B else "BoisFonce", 6, .008, .2); o.boite(X - a, Y - b, z - .12, X + a, Y + b, z - .04, C, .006)
    for n, (i, j) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        x, y = X + i * (a - .05), Y + j * (b - .05); o.boite(x - .03, y - .03, z - .72, x + .03, y + .03, z - .1, C, .006); h = z - .72; t = s(x, y) - .01; k = 0
        while h - t > .012:
            e = min(.036, h - t); d = Objet("t"); d.boite(-.11, -.08, 0, .11, .08, e - .001, RELIURES[(n * 2 + k) % 6], 0); d.boite(-.105, .076, .004, .105, .081, max(.006, e - .005), "PapierOmbre", 0); pose_(o, d, TR(x, y, h - e, 12 * ((k * 7 + n) % 5 - 2))); h -= e; k += 1
    for i, (x, y, n) in enumerate(((-.5, -.2, 5), (-.5, .2, 3), (-.12, .22, 4), (.24, .2, 6), (.56, .2, 2))): d = Objet("t"); couche_livres(d, 0, 0, 0, n, 40 + i); pose_(o, d, TR(X + x, Y + y, z + .001, 0))
    ouvert(o, X + .05, Y - .18, z + .001, 8, "LivreRouge"); ouvert(o, X + .47, Y - .2, z + .001, -12, "LivreBleu")
def sur_comptoir(o, B):
    z = HAUT_L + .001; [couche_livres(o, x, y, z, n, 60 + i) for i, (x, y, n) in enumerate(((7.85, 13.42, 5), (8.14, 13.45, 3), (9.55, 13.45, 4)))]; ouvert(o, 8.85, 13.72, z, 176, "LivreVert"); couche(o, TR(9.3, 13.4, z), [(0, .001), (0, .045), (.012, .045), (.03, .034), (.044, .012), (.052, .008), (.052, .001)], trio("Laiton"), 1, 0, 12)

# ---------- A : le cabinet de lecture ----------
def bibliotheque(o, k, u1, u2, prof=.32, haut=2.28, vers=1):
    """Grand rayonnage de niveau, plinthe jusqu'au sol, corniche."""
    L = u2 - u1; n = max(1, round(L / .95)); Z = (.12, .47, .82, 1.17, 1.52, 1.87); C = "BoisFonce"
    def f(q):
        q.boite(-L / 2, .002, .0, L / 2, .03, haut, C + "Omb", 0); q.boite(-L / 2, 0, -1.1, L / 2, prof + .03, .06, C, .006); q.boite(-L / 2 - .02, 0, .06, L / 2 + .02, prof + .05, .12, C + "Clr", .008)
        q.boite(-L / 2 - .03, 0, haut, L / 2 + .03, prof + .05, haut + .06, C + "Clr", .01); q.boite(-L / 2 - .05, 0, haut + .06, L / 2 + .05, prof + .08, haut + .1, C, .01)
        for i in range(n + 1): x = -L / 2 + (L - .04) * i / n; q.boite(x, .03, .12, x + .04, prof, haut, C, .005)
        for j, z in enumerate(Z):
            if j: q.boite(-L / 2, .03, z - .028, L / 2, prof - .006, z, C + "Clr", 0)
            for i in range(n): a, b = -L / 2 + (L - .04) * i / n + .05, -L / 2 + (L - .04) * (i + 1) / n - .01; rangee(q, a, b, prof - .035, z, .285 if z < 1.8 else .33, .2, int(k * 97 + u1 * 13) + i * 11 + j * 5, .5, vers)
        for i in range(n): x = -L / 2 + (L - .04) * (i + .5) / n + .02; q.boite(x - .07, prof - .006, haut - .055, x + .07, prof + .004, haut - .012, "Laiton", .003)
    au_mur(o, k, (u1 + u2) / 2, 0, f)
def echelle(o):
    """Échelle à roulettes sur son rail de laiton."""
    y = LY2 - .4; o.tube([(5.5, y, 1.95), (12.0, y, 1.95)], .014, "Laiton", 6); [o.tube([(x, y, 1.95), (x, y + .09, 1.95)], .01, "Laiton", 5) for x in (5.6, 7.2, 8.8, 10.4, 11.9)]
    for x in (9.7, 10.12): p = Vector((x, y - .5, s(x, y - .5) + .05)); h = Vector((x, y - .015, 2.1)); o.tube([p, h], .024, "BoisClair", 6); o.tube([h, h + Vector((0, .03, -.13))], .009, "Laiton", 5); couche(o, Matrix.Translation(p - Vector((.016, 0, .008))) @ Matrix.Rotation(math.pi / 2, 4, "Y"), [(0, .001), (0, .042), (.032, .042), (.032, .001)], trio("PlastiqueNoir"), 1, 0, 10)
    a, b = Vector((0, y - .5, s(9.9, y - .5) + .05)), Vector((0, y - .015, 2.1))
    for i in range(1, 8): c = a.lerp(b, i / 8); o.boite(9.7, c.y - .04, c.z - .012, 10.12, c.y + .04, c.z + .012, "BoisClair", .004)
def fauteuil(q):
    """Fauteuil de cuir, dossier capitonné, face à +Y."""
    T = trio("LivreRouge"); mou(q, -.36, -.32, .16, .36, .36, .4, .05, trio("LivreRougeOmb") if "LivreRougeOmbOmb" in matieres else T, 3, bosse=.006, pas=.12); mou(q, -.27, -.2, .38, .27, .37, .5, .05, T, 4, bosse=.008, pas=.12); mou(q, -.34, -.38, .3, .34, -.2, 1.02, .07, T, 5, bosse=.01, pas=.12)
    for x in (-1, 1): a, b = sorted((x * .27, x * .41)); mou(q, a, -.3, .2, b, .36, .64, .055, T, 6 + x, bosse=.006, pas=.12); [q.boite(x * .3 - .03, y - .03, 0, x * .3 + .03, y + .03, .18, "BoisFonce", .006) for y in (-.27, .3)]
    for i in range(3):
        for j in range(2 + i % 2): boule_(q, (-.15 + j * .15 + (0 if i % 2 else .075), -.195, .62 + i * .13), .013, trio("Laiton"))
def boule_(o, c, r, tons, g=0, n=8): couche(o, Matrix.Translation(c) @ Matrix.Diagonal((r, r, r, 1)), [(-1, .001), (-.8, .6), (-.32, .95), (.32, .95), (.8, .6), (1, .001)], tons, g, .01, n)
def mappemonde(o, c, r, tour):
    """Terre à facettes : bleue, continents ocre et verts tirés du bruit."""
    n, m = 18, 11; R = Matrix.Rotation(tour, 3, "Z") @ Matrix.Rotation(.41, 3, "X"); V = [Vector((math.sin(math.pi * j / m) * math.cos(2 * math.pi * i / n), math.sin(math.pi * j / m) * math.sin(2 * math.pi * i / n), math.cos(math.pi * j / m))) for j in range(m + 1) for i in range(n)]; F = []
    for j in range(m):
        for i in range(n):
            a, b, c_, d = j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i; v = (V[a] + V[c_]) / 2; t = perlin(v * 1.5 + Vector((3.1, 7.7, 1.2))); F.append((("LivreOcre" if t > .24 else "LivreVertClr") if t > .1 and 0 < j < m - 1 else "Papier" if j in (0, m - 1) else ("LivreBleu", "LivreBleuClr")[(i + j) % 2], (d, c_, b, a) if 0 < j < m - 1 else ((d, c_, a) if j == 0 else (d, b, a))))
    maille(o, [c + R @ (v * r) for v in V], F)
def librairie_a(o):
    murs(o, False, trio("MurSauge"), .3)
    for k in range(4):
        for u1, u2 in bouts_l(k): M_(o, k, u1, u2, 0, .025, -1.2, .32, "BoisFonce", .004); M_(o, k, u1, u2, 0, .05, .3, .35, "BoisFonceClr", .008)
        a, b = (LX1, LX2) if k < 2 else (LY1, LY2); M_(o, k, a, b, 0, .09, 2.5, PLAF, "BoisFonce", .02)
    grille(o, lambda i, j: Vector((LX1 + (LX2 - LX1) * i / 11, LY1 + (LY2 - LY1) * j / 7, PLAF)), 11, 7, trio("MurCreme"), 1.4, 75); [o.boite(x - .06, LY1, PLAF - .1, x + .06, LY2, PLAF, "BoisFonce", .012) for x in (6.7, 8.2, 9.75, 11.3)]; [o.boite(LX1, y - .05, PLAF - .085, LX2, y + .05, PLAF, "BoisFonce", .01) for y in (13.7, 15.3)]
    lit(o, "BoisFonceOmb", R_=LIB); l, e = .62, .3; n = 0
    for i in range(14):  # point de Hongrie
        x = 5 + i * .6
        for j in range(24):
            y = 11.7 + j * .24; v = .42 if i % 2 else -.42; dalle(o, [(x + .003, y + (0 if v > 0 else -v) + .003), (x + .597, y + (v if v > 0 else 0) + .003), (x + .597, y + (v if v > 0 else 0) + .237), (x + .003, y + (0 if v > 0 else -v) + .237)], ("BoisFonceClr", "BoisRadio", "BoisRadioClair", "BoisFonce", "BoisRadio")[(i * 3 + j * 7) % 5], LIB)
    bibliotheque(o, 1, 5.25, 12.05, vers=-1); bibliotheque(o, 2, 12.3, 16.35, vers=-1); bibliotheque(o, 3, 12.62, 14.15, .3)
    comptoir_l(o, False); sur_comptoir(o, False); reseau_(o); table_l(o, False); echelle(o); panneau_l(o, False); eboulis(o, 5)
    droit_(o, fauteuil, 6.25, 13.2, -25, [(-.3, -.27), (.3, -.27), (.3, .3), (-.3, .3)], .09)
    # le pied de la mappemonde est resté debout, la boule est au bas de la pente
    mappemonde(o, Vector((12.5, 13.0, s(12.5, 13.0) + .19)), .17, 1.1)
    au_sol(o, lambda q: (couche(q, Matrix(), [(0, .001), (0, .15), (.03, .14), (.05, .03), (.42, .022), (.45, .04), (.46, .001)], trio("BoisFonce"), 2, .001, 10), q.tube([(.21 * math.sin(a), 0, .67 - .21 * math.cos(a)) for a in [math.pi * i / 10 for i in range(11)]], .012, "Laiton", 6)), 10.55, 15.55, 30)
    [lampe_(o, x, y, 1.85, trio("LivreVert")) for x, y in ((7.0, 14.6), (8.9, 13.6), (11.0, 14.6))]

# ---------- B : les quais ----------
def parapet(o, k, u1, u2, prof=.46):
    """Muret de pierre, dessus de niveau."""
    L = u2 - u1; n = round(L / .7)
    def f(q):
        for j, z in enumerate((-.9, -.55, -.2, .12)):
            for i in range(n + 1):
                a, b = max(-L / 2, -L / 2 + (i - .5 * (j % 2)) * L / n), min(L / 2, -L / 2 + (i + 1 - .5 * (j % 2)) * L / n)
                if b - a > .03: q.boite(a + .004, 0, z, b - .004, prof - .03, min(z + .34, .4), ("PierreParis1", "PierreParis2", "PierreParis1Clr", "PierreParis3")[(i * 3 + j * 5) % 4], .012)
        for i in range(n): q.boite(-L / 2 + i * L / n + .003, 0, .4, -L / 2 + (i + 1) * L / n - .003, prof + .03, .48, ("PierreParis3", "PierreParis3Clr")[i % 2], .014)
    au_mur(o, k, (u1 + u2) / 2, 0, f)
def boite_quai(q, L, g):
    """Boîte de bouquiniste ouverte : caisse verte, couvercle levé, livres en rang et gravures sous le couvercle."""
    T, C = "LivreVert", "LivreVertOmb"; q.boite(-L / 2, .02, 0, L / 2, .42, .03, C, .004); q.boite(-L / 2, .02, .03, L / 2, .045, .36, C, 0)
    for x in (-L / 2, L / 2 - .025): q.boite(x, .02, .03, x + .025, .42, .3, T, .004)
    q.boite(-L / 2, .4, .03, L / 2, .425, .17, T, .005); rangee(q, -L / 2 + .035, L / 2 - .035, .38, .031, .28, .19, g, .5, -1); rangee(q, -L / 2 + .035, L / 2 - .035, .17, .09, .3, .11, g + 7, .3, 1); q.boite(-L / 2 + .03, .05, .03, L / 2 - .03, .18, .09, C, 0)
    d = Objet("t"); d.boite(-L / 2 - .01, 0, 0, L / 2 + .01, .03, .5, T, .006); [d.boite(a, .03, b, c, .042, e, "LivreVertClr", .004) for a, b, c, e in ((-L / 2, 0, L / 2, .035), (-L / 2, .465, L / 2, .5), (-L / 2, 0, -L / 2 + .035, .5), (L / 2 - .035, 0, L / 2, .5))]
    H = random.Random(g); n = max(2, round(L / .33))
    for i in range(n):  # gravures : images plates
        x = -L / 2 + L * (i + .5) / n; w, h = .105, .16; z = .25; m = H.choice(("PapierJauni", "Papier", "RezCreme")); d.boite(x - w, .032, z - h, x + w, .0335, z + h, m, 0); k = (g + i) % 4; y = .0345
        def p(L_, m_): toile(d, [Vector((x + a, y, z + b)) for a, b in L_], [tuple(range(len(L_)))], m_)
        if k == 0: p([(-.012, .12), (.012, .12), (.02, 0), (.05, -.11), (.028, -.11), (0, -.05), (-.028, -.11), (-.05, -.11), (-.02, 0)], "BleuSombre")
        elif k == 1: p([(.055 * math.cos(t * .628), .045 + .055 * math.sin(t * .628)) for t in range(10)], "OrangeEmail"); y += .001; p([(-.09, -.12), (.09, -.12), (.09, -.04), (.03, .0), (-.03, -.05), (-.09, -.02)], "LivreBleu")
        elif k == 2: p([(-.004, -.12), (.004, -.12), (.004, .03), (-.004, .03)], "Feuille1"); y += .001; p([(-.035, .02), (.035, .02), (.045, .1), (.018, .07), (0, .11), (-.018, .07), (-.045, .1)], "RougeEmail")
        else: [p([(-.075 + j * .055, -.11), (-.035 + j * .055, -.11), (-.035 + j * .055, -.02 + .05 * (j % 2)), (-.055 + j * .055, .03 + .05 * (j % 2)), (-.075 + j * .055, -.02 + .05 * (j % 2))], ("RezBleu", "BleuSombre", "LivrePrune")[j]) for j in range(3)]
    pose_(q, d, Matrix.Translation((0, .02, .36)) @ Matrix.Rotation(.2, 4, "X"))
def paris(o, k, u1, u2, g):
    """Paris peint à plat sur le mur : toits, cheminées, dômes, deux tons de bleu."""
    H = random.Random(g)
    def plat(L, m, d): toile(o, [W(k, u, d, z) for u, z in L], [tuple(range(len(L)))], m)
    for m, d, h0 in (("EtoilePale", .004, 1.62), ("RezBleu", .008, 1.3)):
        u = u1
        while u < u2 - .02:
            w = min(H.uniform(.45, .8), u2 - u); h = h0 + H.uniform(-.1, .16); t = .16; plat([(u, .4), (u + w, .4), (u + w, h), (u + w - min(.09, w * .2), h + t), (u + min(.09, w * .2), h + t), (u, h)], m, d)
            for c in range(H.randrange(1, 3)):
                x = u + w * (.24 + .36 * c + H.uniform(0, .1)); plat([(x, h + t), (x + .07, h + t), (x + .07, h + t + .13), (x, h + t + .13)], m, d)
            if m == "RezBleu" and w > .4:
                for i in range(max(1, int(w / .2))):
                    for z in (h - .14, h - .4):
                        if H.random() < .55: x = u + .1 + i * .2; x + .07 < u + w and plat([(x, z), (x + .07, z), (x + .07, z + .11), (x, z + .11)], "NoteJaune", d + .003)
            u += w
def librairie_b(o):
    murs(o, True, trio("MurRose"), .3)
    for k in range(4):
        for u1, u2 in bouts_l(k): M_(o, k, u1, u2, 0, .03, -1.2, .4, "PierreParis2", .004); M_(o, k, u1, u2, 0, .05, .38, .44, "PierreParis3", .008)
        a, b = (LX1, LX2) if k < 2 else (LY1, LY2); M_(o, k, a, b, 0, .08, 2.52, PLAF, "LivreVert", .015)
    paris(o, 1, LX1, LX2, 3); paris(o, 2, LY1, LY2, 5); paris(o, 0, 5.2, 7.85, 7)
    toile(o, [W(1, 7.6 + .2 * math.cos(i * math.pi / 9), .002, 2.16 + .2 * math.sin(i * math.pi / 9)) for i in range(18)], [tuple(range(18))], "NoteJaune")  # le soleil bas, peint
    grille(o, lambda i, j: Vector((LX1 + (LX2 - LX1) * i / 11, LY1 + (LY2 - LY1) * j / 7, PLAF)), 11, 7, trio("MurRose"), 1.4, 76)
    lit(o, "PaveOmb", R_=LIB); H = random.Random(4)
    for j in range(25):
        x = 5 - .4 * ((j * 7) % 5) / 5; y = 12 + j * .2
        while x < 13: w = H.uniform(.3, .42); dalle(o, [(x + .008, y + .008), (x + w - .008, y + .008), (x + w - .008, y + .192), (x + .008, y + .192)], H.choice(("Pave", "PaveClr", "Pave", "PierreParis2Omb")), LIB); x += w
    for k, u1, u2, n in ((1, 5.65, 12.0, 5), (2, 12.3, 16.36, 3), (3, 12.7, 14.1, 1)):
        parapet(o, k, u1, u2); L = (u2 - u1) / n
        for i in range(n): au_mur(o, k, u1 + L * (i + .5), .481, lambda q: boite_quai(q, L - .1, int(k * 31 + i * 17 + 2)))
    comptoir_l(o, True); sur_comptoir(o, True); reseau_(o); table_l(o, True); panneau_l(o, True); eboulis(o, 5)
    # pliants : le banc du bouquiniste, et des affiches roulées qui ont fini en bas
    for x, y, t in ((6.0, 13.3, 20), (10.9, 15.55, -30)): au_sol(o, lambda q: ([q.tube([(-.17 * i, y_, 0), (.17 * i, y_, .4)], .014, "BoisClair", 6) for i in (-1, 1) for y_ in (-.17, .17)], [q.tube([(i * .17, -.19, .4), (i * .17, .19, .4)], .014, "BoisClair", 6) for i in (-1, 1)], toile(q, [Vector((-.17, -.17, .405)), Vector((0, -.17, .365)), Vector((.17, -.17, .405)), Vector((.17, .17, .405)), Vector((0, .17, .365)), Vector((-.17, .17, .405))], [(0, 1, 4, 5), (1, 2, 3, 4)], "RougeEmail")), x, y, t)
    for i, y in enumerate((13.35, 13.44, 13.54)): p = [Vector((x, y, s(x, y) + .042)) for x in (12.1 + i * .05, 12.62 + i * .04)]; o.tube(p, .036, ("Papier", "PapierJauni", "RezCreme")[i], 9); c = p[0].lerp(p[1], .5); e = (p[1] - p[0]).normalized() * .012; o.tube([c - e, c + e], .0385, "RougeEmail", 9)
    [lanterne_plafond(o, x, y, "FerNuit", 1.9) for x, y in ((7.0, 14.6), (8.9, 13.6), (11.0, 14.6))]

@chez_libraire
def le_libraire(o, B, noir=True): commun_l(o, B, noir); (librairie_b if B else librairie_a)(o)
