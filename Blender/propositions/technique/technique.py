"""Le local technique de la galerie (plan B, X 18-24, Y 5-12, Y = le Z du plan), entre la place et l'escalier 2. Z la hauteur.
Le sol est la même cuvette : il descend vers la porte de la place, à l'ouest. Murs, meuble et armoire sont de niveau.
A : la chaufferie (brique, chaudière de fonte, tuyaux de cuivre, charbon qui a roulé). B : l'atelier du technicien (outils au mur, étagères de lanternes, bobines de câble roulées en bas).
Du plan : le meuble bas sert de cachette (20,2 ; 8,7), l'armoire électrique est à l'est (23,6 ; 8,2). Choix d'Arthur : A sans charbon, le_local(o, None). Rien d'autre ne cache, rien d'autre ne s'utilise."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "livraisons"))
from livraisons import *
import cafe as K_
TEC = (18.0, 5.0, 24.0, 12.0); TX1, TX2, TY1, TY2 = 18.15, 23.85, 5.15, 11.85
PORTES_T = {0: ((21.0, 22.2, 1.7),), 1: (), 2: ((9.2, 10.4, 1.55),), 3: ()}
HAUT_T = .68   # dessus du meuble : 1,05 m au moins côté cachette
def W(k, u, d, h): return Vector(((u, TY1 + d, h), (u, TY2 - d, h), (TX1 + d, u, h), (TX2 - d, u, h))[k])
def bouts_t(k):
    a, b = (TX1, TX2) if k < 2 else (TY1, TY2); r = []; p = a
    for u1, u2, h in PORTES_T[k]: r.append((p, u1)); p = u2
    return r + [(p, b)]
def chez_technicien(f):
    """Les outils du café (murs, plaques), le temps de ce dessin, dans le local technique."""
    def g(*a):
        garde = K_.W, K_.PORTES, K_.bouts; K_.W, K_.PORTES, K_.bouts = W, PORTES_T, bouts_t
        try: return f(*a)
        finally: K_.W, K_.PORTES, K_.bouts = garde
    return g
def au_mur(o, k, u, z, f): q = Objet("t"); f(q); p = W(k, u, 0, z); pose_(o, q, TR(p.x, p.y, p.z, TOUR_[k]))
def plat(o, k, L, d, m): toile(o, [W(k, u, d, z) for u, z in L], [tuple(range(len(L)))], m)

# ---------- Communs ----------
def commun_t(o, B, noir=True):
    if noir:  # l'escalier 2, pas encore dessiné : du noir derrière la porte
        for a in ((20.7, 3.4, -1, 22.5, 3.44, 2), (20.68, 3.4, -1, 20.7, 4.98, 2), (22.5, 3.4, -1, 22.52, 4.98, 2), (20.7, 3.4, 1.96, 22.5, 4.98, 2), (20.7, 3.4, -1, 22.5, 4.98, s(20.7, 4.98) - .06)): o.boite(*a, "VilleSol", 0)
def armoire_elec(o):
    """L'armoire électrique du plan : jaune, un éclair noir, un lecteur de badge. Rien de commun avec l'armoire réseau, blanche et ronde de signe."""
    y1, y2 = 7.6, 8.8; z = max(s(23.25, y) for y in (y1, y2)) + .02; h = z + 1.8; D = .58; c = (y1 + y2) / 2
    M_(o, 3, y1, y2, .01, D, z + .08, h, "MetalFonce", .012); M_(o, 3, y1 + .03, y2 - .03, .03, D - .03, z - .3, z + .08, "FerNuit", .004); M_(o, 3, y1 - .02, y2 + .02, .01, D + .02, h, h + .04, "MetalFonce", .008)
    for a, b in ((y1 + .03, c - .004), (c + .004, y2 - .03)): M_(o, 3, a, b, D, D + .025, z + .12, h - .03, "NoteJaune", .01); [M_(o, 3, a + .1, b - .1, D + .025, D + .03, z + .2 + i * .045, z + .22 + i * .045, "FerNuit", 0) for i in range(5)]
    # triangle et éclair
    u = c + .29; Z = z + 1.3; plat(o, 3, [(u - .2, Z - .16), (u + .2, Z - .16), (u, Z + .2)], D + .028, "FerNuit"); plat(o, 3, [(u - .155, Z - .134), (u + .155, Z - .134), (u, Z + .15)], D + .031, "NoteJaune")
    plat(o, 3, [(u + .012, Z + .1), (u - .052, Z - .03), (u - .006, Z - .03)], D + .034, "FerNuit"); plat(o, 3, [(u - .006, Z - .03), (u + .012, Z + .1), (u + .035, Z + .1), (u + .012, Z + .0), (u + .05, Z + .0), (u - .012, Z - .115), (u + .004, Z - .03)], D + .0345, "FerNuit")
    ecrit_(o, 3, "DANGER", u, D + .03, Z - .32, .078, "Encre")
    # lecteur de badge : voyant rouge, carte dessinée
    u = c - .29; M_(o, 3, u - .11, u + .11, D + .025, D + .06, Z - .2, Z + .16, "PlastiqueNoir", .012); M_(o, 3, u - .07, u + .07, D + .06, D + .063, Z - .04, Z + .05, "Papier", 0); M_(o, 3, u + .02, u + .055, D + .063, D + .065, Z - .02, Z + .03, "BleuSombre", 0); [M_(o, 3, u - .055, u + .008, D + .063, D + .065, a, a + .008, "Encre", 0) for a in (Z - .012, Z + .008)]
    M_(o, 3, u - .08, u + .08, D + .06, D + .064, Z - .13, Z - .1, "FerNuit", 0); M_(o, 3, u - .02, u + .02, D + .06, D + .068, Z + .09, Z + .13, "VoyantRouge", .004); ecrit_(o, 3, "BADGE", u, D + .03, Z - .32, .078, "Encre")
    M_(o, 3, c - .045, c - .02, D + .025, D + .06, z + .75, z + .95, "MetalClair", .005)
    # le courant arrive par le plafond : gaines fixées au mur
    for i, v in enumerate((7.8, 8.0, 8.2, 8.4)): o.tube([W(3, v, .12, h + .03), W(3, v, .12, PLAF)], .035, "MetalClairOmb", 8); [M_(o, 3, v - .055, v + .055, .0, .165, a, a + .035, "MetalFonce", .003) for a in (h + .15, 2.35)]
def panneau_t(o, k, u, z, t, B): L = len(t) * .096 + .2; M_(o, k, u - L / 2, u + L / 2, 0, .03, z, z + .32, "BoisClair", .008); M_(o, k, u - L / 2 + .035, u + L / 2 - .035, .03, .034, z + .035, z + .285, "Papier", 0); ecrit_(o, k, t, u, .036, z + .105, .115, "Encre")
def meuble(o, C, haut):
    x1, x2, y1, y2 = 19.8, 20.6, 7.7, 9.7; z = HAUT_T; o.boite(x1 + .03, y1 + .03, -1, x2 - .03, y2 - .03, z - .05, C + "Omb", .004); return x1, x2, y1, y2, z

# ---------- A : la chaufferie ----------
def anneaux(o, M, L, tons, n=16, g=1): couche(o, M, L, tons, g, .002, n)
def tuyau(o, pts, r, m="Cuivre"):
    o.tube(pts, r, m, 8)
    for a, b in zip(pts, pts[1:]):
        a, b = Vector(a), Vector(b); d = (b - a)
        if d.length > .5:
            for t in (.12 / d.length, 1 - .12 / d.length): c = a.lerp(b, t); e = d.normalized() * .02; o.tube([c - e, c + e], r * 1.35, m + "Omb", 8)
def cadran(o, x, y, z, r, a):
    """Manomètre face au sud."""
    couche(o, Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.pi / 2, 4, "X"), [(-.03, .001), (-.03, r), (.02, r), (.022, r * .86), (.012, r * .84), (.012, .001)], trio("Laiton"), 1, 0, 14); couche(o, Matrix.Translation((x, y - .0125, z)) @ Matrix.Rotation(math.pi / 2, 4, "X"), [(0, r * .83), (.001, r * .83), (.001, .001)], ("Papier",) * 3, 1, 0, 14); o.tube([(x, y - .017, z), (x + r * .7 * math.sin(a), y - .017, z + r * .7 * math.cos(a))], .005, "RougeEmail", 4)
    for i in range(7): t = -2.1 + i * .7; p = Vector((x + r * .68 * math.sin(t), y - .0145, z + r * .68 * math.cos(t))); o.boite(p.x - .005, p.y - .001, p.z - .005, p.x + .005, p.y + .001, p.z + .005, "Encre", 0)
def chaudiere(o, x, y):
    z = max(s(x + a, y + b) for a in (-.6, .6) for b in (-.55, .55)); o.boite(x - .66, y - .62, z - .5, x + .66, TY2, z + .12, "PierreParis2", .015); M = Matrix.Translation((x, y, z + .12)); T = trio("Fonte")
    anneaux(o, M, [(0, .001), (0, .56), (.05, .58), (.08, .54), (1.38, .54), (1.42, .57), (1.47, .57), (1.5, .52), (1.62, .4), (1.7, .22), (1.72, .001)], T, 18, 4); [anneaux(o, M, [(a, .54), (a, .562), (a + .05, .562), (a + .05, .54)], ("FonteClr",) * 3, 18) for a in (.5, .95)]
    for a in (.525, .975):
        for i in range(18): t = 2 * math.pi * (i + .5) / 18; c = Vector((x + .555 * math.cos(t), y + .555 * math.sin(t), z + .12 + a)); c.y < y + .2 and o.boite(c.x - .013, c.y - .013, c.z - .013, c.x + .013, c.y + .013, c.z + .013, "Laiton", .004)
    # foyer : porte de fonte, feu derrière les fentes
    f = y - .54; o.boite(x - .25, f - .06, z + .2, x + .25, f + .15, z + .58, "FonteOmb", .02); o.boite(x - .2, f - .066, z + .25, x + .2, f - .06, z + .53, "OrangeEmail", 0); [o.boite(x - .21 + i * .075, f - .085, z + .24, x - .21 + i * .075 + .045, f - .066, z + .54, "Fonte", .004) for i in range(6)]; o.boite(x - .22, f - .09, z + .52, x + .22, f - .06, z + .56, "FonteClr", .004); o.boite(x + .2, f - .12, z + .36, x + .225, f - .085, z + .44, "Laiton", .004)
    cadran(o, x - .16, y - .58, z + 1.33, .1, .6); cadran(o, x + .16, y - .58, z + 1.33, .1, -.9)
    tuyau(o, [(x, y, z + 1.8), (x, y, PLAF)], .13, "Fonte"); return z
def charbon(o, M, r, g): c = Vector((perlin(Vector((g * 1.3, 2, 3))), perlin(Vector((g * 1.7, 5, 1))), 0)); couche(o, M @ Matrix.Rotation(g * 1.1, 4, "Z") @ Matrix.Rotation(c.x * 2, 4, "X"), [(-r * .8, .001), (-r * .6, r * .7), (r * .1, r), (r * .6, r * .62), (r * .8, .001)], ("FerNuit", "PlastiqueNoir", "FonteOmb"), g, .02, 6)
def brouette(q):
    """Brouette de tôle, roue vers +X, posée en 0."""
    couche(q, Matrix.Translation((.5, .03, .16)) @ Matrix.Rotation(math.pi / 2, 4, "X"), [(0, .001), (0, .16), (.06, .16), (.06, .001)], trio("PlastiqueNoir"), 1, 0, 14)
    for y in (-.2, .2): q.tube([(.5, y * .3, .16), (.1, y, .3), (-.75, y * 1.25, .46)], .02, "BoisClair", 6); q.tube([(-.2, y, .33), (-.25, y, .0)], .016, "FerNuit", 5)
    B_, H_ = [(-.28, -.2, .33), (.22, -.17, .3), (.22, .17, .3), (-.28, .2, .33)], [(-.42, -.31, .6), (.42, -.28, .58), (.42, .28, .58), (-.42, .31, .6)]; V = [Vector(v) for v in B_ + H_]; toile(q, V, [(0, 1, 2, 3), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], "VertKiosque"); q.tube([V[4], V[5], V[6], V[7], V[4]], .012, "VertKiosqueOmb", 5)
def chaudiere_gaz(o):
    """Chaudière à gaz en tôle émaillée : cadrans, hublot, prise au mur, vase d'expansion rouge. Rend le haut du socle."""
    x1, x2, y1, y2 = 20.95, 22.05, 10.98, 11.72; z = max(s(x, y) for x in (x1, x2) for y in (y1, y2)); b, h = z + .12, z + 1.5; C = "CremeEmail"; f = y1
    o.boite(x1 - .1, y1 - .1, z - .5, x2 + .1, TY2, z + .1, "BetonClair", .012); o.boite(x1 + .04, y1 + .04, z + .1, x2 - .04, y2 - .04, b + .02, "FerNuit", 0); o.boite(x1, y1, b, x2, y2, h, C, .025); o.boite(x1 - .012, y1 - .012, h, x2 + .012, y2 + .012, h + .035, "MetalFonce", .01)
    # bandeau : deux cadrans, un bouton, un voyant
    o.boite(x1 + .05, f - .018, h - .36, x2 - .05, f + .01, h - .06, "MetalFonce", .01); [cadran(o, x, f - .032, h - .21, .09, a) for x, a in ((21.2, .5), (21.45, -.8))]
    o.boite(21.63, f - .026, h - .27, 21.75, f - .018, h - .15, "PlastiqueNoir", .004); o.boite(21.665, f - .046, h - .25, 21.715, f - .026, h - .17, "RougeEmail", .006); o.boite(21.84, f - .028, h - .235, 21.89, f - .018, h - .185, "LampeClaire", .005)
    # deux panneaux démontables, un hublot sur la flamme bleue, une grille d'air
    for a, c in ((x1 + .05, 21.495), (21.505, x2 - .05)): o.boite(a, f - .014, b + .06, c, f + .01, h - .41, C + "Clr", .008); [o.boite(a + e, f - .02, g, a + e + .02, f - .014, g + .02, "MetalUse", .003) for e in (.03, c - a - .05) for g in (b + .09, h - .46)]
    o.boite(21.1, f - .03, b + .42, 21.36, f - .014, b + .6, "MetalFonce", .008); o.boite(21.125, f - .033, b + .445, 21.335, f - .03, b + .575, "FerNuit", 0); [toile(o, [Vector((a - .02, f - .036, b + .455)), Vector((a + .02, f - .036, b + .455)), Vector((a, f - .036, b + .455 + e))], [(0, 1, 2)], "BleuClairClr") for a, e in ((21.16, .07), (21.205, .095), (21.25, .08), (21.295, .06))]
    [o.boite(21.62, f - .018, b + .14 + i * .05, 21.9, f - .014, b + .16 + i * .05, "FerNuit", 0) for i in range(6)]
    # conduit des fumées, en zinc, par le plafond
    x, y = 21.5, 11.45; couche(o, Matrix.Translation((x, y, h + .035)), [(0, .001), (0, .19), (.06, .19), (.12, .12), (PLAF - h - .035, .12)], trio("Zinc"), 2, .002, 14); [couche(o, Matrix.Translation((x, y, a)), [(0, .12), (0, .135), (.04, .135), (.04, .12)], ("ZincClair",) * 3, 1, 0, 14) for a in (h + .42, PLAF - .1)]
    # le gaz : fin tuyau jaune et son robinet
    o.tube([(20.99, 11.6, b + .3), (20.86, 11.6, b + .3), (20.86, TY2 - .09, b + .3), (20.86, TY2 - .09, PLAF)], .02, "NoteJaune", 7); o.boite(20.84, TY2 - .13, b + .7, 20.88, TY2 - .06, b + .78, "Laiton", .004); o.boite(20.8, TY2 - .15, b + .73, 20.92, TY2 - .13, b + .75, "NoteJaune", .003)
    # vase d'expansion rouge, tenu au mur
    M = Matrix.Translation((23.1, TY2 - .27, .98)); couche(o, M, [(0, .001), (.02, .1), (.09, .19), (.2, .2), (.42, .2), (.53, .19), (.6, .1), (.62, .001)], trio("RougeEmail"), 5, .003, 14); couche(o, M, [(.29, .2), (.29, .208), (.33, .208), (.33, .2)], ("FerNuit",) * 3, 1, 0, 14); o.boite(23.05, TY2 - .1, 1.24, 23.15, TY2, 1.34, "FerNuit", .004)
    # la prise et le câble
    p = prise_m(o, 1, 22.95, .16, .04); cable(o, [p, p + Vector((-.02, -.03, -.08)), Vector((22.7, 11.68, z + .12)), Vector((22.4, 11.62, z + .13)), Vector((22.03, 11.5, z + .3))])
    return b, h
def tubes_roules(o):
    """Tubes de cuivre neufs : ils ont roulé contre le mur de la place."""
    for i, (x, y1, y2, r) in enumerate(((TX1 + .1, 7.15, 8.75, .035), (TX1 + .18, 6.3, 7.9, .035), (TX1 + .27, 7.0, 8.5, .035), (TX1 + .4, 6.45, 7.55, .028), (TX1 + .62, 7.3, 8.35, .028))):
        e = (.0, .02, -.03, .06, -.09)[i]; a, c = Vector((x, y1, s(x, y1) + r + .006)), Vector((x + e, y2, s(x + e, y2) + r + .006)); o.tube([a, c], r, ("Cuivre", "CuivreOmb")[i % 2], 9); d = (c - a).normalized(); [o.tube([q - d * .001, q + d * .001], r * .75, "FerNuit", 9) for q in (a, c)]
def local_a(o, gaz=False):
    murs(o, False, ("BriqueParis", "BriqueParisOmb", "BriqueParisClr"), .4)
    for k in range(4):
        for u1, u2 in bouts_t(k): M_(o, k, u1, u2, 0, .04, -1.3, .42, "PierreParis2", .004); M_(o, k, u1, u2, 0, .06, .4, .47, "PierreParis3", .008)
        a, b = (TX1, TX2) if k < 2 else (TY1, TY2); M_(o, k, a, b, 0, .08, 2.48, PLAF, "PierreParis3", .015)
    grille(o, lambda i, j: Vector((TX1 + (TX2 - TX1) * i / 8, TY1 + (TY2 - TY1) * j / 9, PLAF)), 8, 9, trio("MurCreme"), 1.4, 79); [o.boite(TX1, y - .07, PLAF - .16, TX2, y + .07, PLAF, "FerNuit", .01) for y in (6.6, 8.6, 10.5)]
    lit(o, "JointPave", R_=TEC); H = random.Random(5)
    for j in range(18):
        y = 5 + j * .4; x = 18 - .3 * (j % 2)
        while x < 24: dalle(o, [(x + .006, y + .006), (x + .594, y + .006), (x + .594, y + .394), (x + .006, y + .394)], H.choice(("PierreParis2Omb", "Granit", "GranitClr", "PierreParis2Omb")), TEC); x += .6
    armoire_elec(o)
    if gaz: local_gaz(o); return
    z = chaudiere(o, 21.5, 11.1)
    # tuyaux : de la chaudière au plafond, puis le long des murs
    for i, (u, h) in enumerate(((.12, 2.25), (.12, 2.02))): r = .045; tuyau(o, [(21.95 + i * .0, 11.35 - i * .25, z + 1.2 - i * .3), (22.45 + i * .2, 11.35 - i * .25, z + 1.2 - i * .3), (22.45 + i * .2, TY2 - u, z + 1.2 - i * .3), (22.45 + i * .2, TY2 - u, h), (TX2 - u, TY2 - u, h), (TX2 - u, 9.6 - i * .2, h), (TX2 - u, 9.6 - i * .2, PLAF)], r)
    tuyau(o, [(21.0, 11.45, z + 1.2), (20.6, 11.45, z + 1.2), (20.6, TY2 - .12, z + 1.2), (20.6, TY2 - .12, 2.12), (TX1 + .12, TY2 - .12, 2.12), (TX1 + .12, 5.9, 2.12), (TX1 + .12, 5.9, PLAF)], .045)
    c = Vector((20.6, TY2 - .22, 1.65)); o.tube([c + Vector((.09 * math.cos(i * math.pi / 6), 0, .09 * math.sin(i * math.pi / 6))) for i in range(13)], .012, "RougeEmail", 6); [o.tube([c - d, c + d], .008, "RougeEmail", 5) for d in (Vector((.09, 0, 0)), Vector((0, 0, .09)))]; o.tube([c, c + Vector((0, .1, 0))], .012, "Laiton", 6)
    # le bac à charbon, de niveau : c'est la cachette
    x1, x2, y1, y2, t = meuble(o, "BoisFonce", 0); n = 6
    for i in range(n): a, b = -.98 + i * .275, -.98 + (i + 1) * .275 - .008; m = "BoisClairOmb" if i % 2 else "BoisRadioClair"; o.boite(x1, y1, a, x1 + .03, y2, min(b, t), m, .004); o.boite(x2 - .03, y1, a, x2, y2, min(b, t), m, .004); [o.boite(x1 + .03, y, a, x2 - .03, y + .03, min(b, t), m, .004) for y in (y1, y2 - .03)]
    for x in (x1 - .02, x2 - .01):
        for y in (y1 + .02, (y1 + y2) / 2 - .04, y2 - .1): o.boite(x, y, -1, x + .03, y + .08, t + .015, "FerNuit", .003)
    H = random.Random(2)
    for i in range(60): u, v = H.uniform(-1, 1), H.uniform(-1, 1); charbon(o, Matrix.Translation((20.2 + u * .31, 8.7 + v * .9, t - .03 + .1 * (1 - u * u) * (1 - v * v))), H.uniform(.05, .09), i + 1)
    # ce qui a roulé contre le mur de la place
    for i in range(34): x, y = TX1 + .12 + .75 * H.random() ** 2.2, 6.3 + 2.5 * H.random(); r = H.uniform(.03, .065); charbon(o, Matrix.Translation((x, y, s(x, y) + r * .75)), r, i + 70)
    penche(o, brouette, 18.95, 6.35, 172); [charbon(o, pente(18.95, 6.35, 172) @ Matrix.Translation((-.12 + .13 * (i % 4), -.12 + .12 * (i // 4), .5)), .085, i + 120) for i in range(12)]
    # pelle et tisonnier, pendus d'aplomb
    for u, L_ in ((19.3, 1.0), (19.65, .95)): M_(o, 1, u - .03, u + .03, 0, .06, 1.45, 1.5, "FerNuit", .004); o.tube([W(1, u, .08, 1.5), W(1, u, .08, 1.5 - L_)], .014, "BoisClair" if u < 19.5 else "FerNuit", 6)
    M_(o, 1, 19.18, 19.42, .06, .085, .24, .56, "MetalUse", .01); panneau_t(o, 2, 7.6, 1.2, "CALER LA BROUETTE", False)
    [lampe_(o, x, y, 1.85, trio("Zinc")) for x, y in ((19.9, 9.8), (22.3, 8.2), (20.9, 6.5))]

def local_gaz(o):
    """A corrigée : la brique et le cuivre de A, sans charbon."""
    b, h = chaudiere_gaz(o); H1, H2 = b + .95, b + .3; Y = TY2 - .12
    # départ et retour : ils sortent du côté de la chaudière, montent, puis suivent les murs
    for x, y, z0, u in ((22.5, 11.3, H1, 2.25), (22.72, 11.12, H1 - .3, 2.05)): tuyau(o, [(22.03, y, z0), (x, y, z0), (x, Y, z0), (x, Y, u), (TX2 - .12, Y, u), (TX2 - .12, 9.6 if u > 2.1 else 9.35, u), (TX2 - .12, 9.6 if u > 2.1 else 9.35, PLAF)], .04)
    o.tube([(23.1, TY2 - .27, 1.58), (23.1, TY2 - .27, 1.72), (23.1, Y, 1.72), (23.1, Y, 2.05)], .018, "Cuivre", 7)
    tuyau(o, [(20.97, 11.3, H1), (20.6, 11.3, H1), (20.6, Y, H1), (20.6, Y, 2.12), (TX1 + .12, Y, 2.12), (TX1 + .12, 5.9, 2.12), (TX1 + .12, 5.9, PLAF)], .04)
    c = Vector((20.6, TY2 - .22, 1.72)); o.tube([c + Vector((.075 * math.cos(i * math.pi / 6), 0, .075 * math.sin(i * math.pi / 6))) for i in range(13)], .011, "RougeEmail", 6); [o.tube([c - d, c + d], .008, "RougeEmail", 5) for d in (Vector((.075, 0, 0)), Vector((0, 0, .075)))]; o.tube([c, c + Vector((0, .1, 0))], .012, "Laiton", 6)
    etabli(o); tubes_roules(o); outils(o, 1, 18.7, 20.4, 1.1, 1.75); panneau_t(o, 2, 7.6, 1.2, "CALER LES TUBES", False)
    [lampe_(o, x, y, 1.85, trio("Zinc")) for x, y in ((19.9, 9.8), (22.3, 8.2), (20.9, 6.5))]

# ---------- B : l'atelier du technicien ----------
def bobine(o, x, y, tour, r=.36, l=.42, m="PlastiqueNoir", pose=None):
    """Bobine de câble en bois, sur la tranche : elle roule."""
    M = (TR(x, y, s(x, y) + r + .012, tour) @ Matrix.Rotation(math.pi / 2, 4, "Y") @ Matrix.Translation((0, 0, -l / 2))) if pose is None else pose
    for a in (0, l - .045): couche(o, M, [(a, .001), (a, r), (a + .045, r), (a + .045, .001)], trio("BoisClair"), 3, .002, 18); [couche(o, M, [(b, .001), (b, .055), (b + .006, .055), (b + .006, .001)], ("FerNuit",) * 3, 1, 0, 8) for b in (a - .006, a + .045)]
    for i in range(5): a = .05 + (l - .1) * i / 5; e = (l - .1) / 5; couche(o, M, [(a, r * .6), (a + e * .2, r * .72), (a + e * .8, r * .72), (a + e, r * .6)], (m,) * 3, 1, 0, 16)
def ampoule(q, x, y, z, k=1.0, g=0): couche(q, Matrix.Translation((x, y, z)), [(0, .001), (0, .018 * k), (.03 * k, .018 * k), (.05 * k, .035 * k), (.085 * k, .042 * k), (.115 * k, .028 * k), (.125 * k, .001)], ("MiroirPale",) * 3, g, 0, 9); couche(q, Matrix.Translation((x, y, z)), [(-.002, .001), (-.002, .02 * k), (.032 * k, .02 * k), (.032 * k, .001)], ("Laiton",) * 3, 1, 0, 9)
def outils(o, k, u1, u2, z1, z2):
    """Panneau d'outils, silhouettes peintes à plat ; une seule est vide."""
    M_(o, k, u1, u2, 0, .03, z1, z2, "BoisClair", .008); M_(o, k, u1 + .04, u2 - .04, .03, .034, z1 + .04, z2 - .04, "BleuSombre", 0); Z = z2 - .14; d = .036
    def ombre(L): plat(o, k, L, d, "BleuClair")
    def clou(u, z): M_(o, k, u - .008, u + .008, .034, .07, z - .008, z + .008, "Laiton", 0)
    u = u1 + .2; clou(u, Z); M_(o, k, u - .014, u + .014, .04, .064, Z - .34, Z + .02, "BoisClair", .004); M_(o, k, u - .08, u + .06, .036, .07, Z - .0, Z + .05, "MetalUse", .006)  # marteau
    u += .27; clou(u, Z)  # clé
    M_(o, k, u - .016, u + .016, .038, .052, Z - .3, Z - .02, "MetalClair", .004)
    for z in (Z - .32, Z): plat(o, k, [(u + .042 * math.cos(t) , z + .042 * math.sin(t)) for t in [i * math.pi / 4 for i in range(8)]], .054, "MetalClair"); plat(o, k, [(u - .014, z), (u + .014, z), (u + .014, z + (.05 if z == Z else -.05)), (u - .014, z + (.05 if z == Z else -.05))], .0565, "BleuSombre")
    u += .3; clou(u - .08, Z)  # scie
    plat(o, k, [(u - .11, Z + .02), (u - .02, Z + .02), (u + .06, Z - .36), (u + .02, Z - .37)], .045, "MetalClair"); M_(o, k, u - .13, u + .0, .036, .06, Z - .02, Z + .06, "RougeEmail", .012)
    u += .24  # place vide : l'outil manque
    ombre([(u - .02, Z + .02), (u + .02, Z + .02), (u + .02, Z - .16), (u + .008, Z - .18), (u + .008, Z - .34), (u - .008, Z - .34), (u - .008, Z - .18), (u - .02, Z - .16)]); clou(u, Z + .035)
    for j, m in enumerate(("RougeEmail", "NoteJaune", "VertKiosqueClr")): u += .15; M_(o, k, u - .018, u + .018, .036, .07, Z - .13 + .01 * j, Z + .02, m, .008); M_(o, k, u - .006, u + .006, .046, .058, Z - .3 + .03 * j, Z - .12, "MetalClair", 0)
def etagere_t(o, k, u1, u2, prof=.42):
    """Étagère de fer, de niveau : lanternes de rechange, ampoules, rouleaux de câble."""
    L = u2 - u1; Z = (.12, .68, 1.2, 1.72)
    def f(q):
        for x in (-L / 2, 0, L / 2 - .04):
            for y in (.02, prof - .04): q.boite(x, y, -.9, x + .04, y + .04, 1.95, "FerNuit", .003)
        for z in Z: q.boite(-L / 2, .02, z - .03, L / 2, prof, z, "BoisClair", .004)
        q.boite(-L / 2 + .02, .03, -1, L / 2 - .02, prof - .03, .09, "FerNuit", 0)
        H = random.Random(4); n = int(L / .3)
        for i in range(n):  # lanternes de la place, neuves
            x = -L / 2 + .17 + i * .3; M = Matrix.Translation((x, .22, Z[1] + .001)); i % 4 != 2 and (couche(q, M, [(0, .001), (0, .06), (.03, .07), (.03, .001)], ("FerNuit",) * 3, 1, 0, 6), couche(q, M, [(.03, .06), (.24, .105)], ("MiroirPale",) * 3, 1, 0, 6), couche(q, M, [(.24, .12), (.26, .12), (.34, .04), (.37, .035), (.38, .001)], ("FerNuit",) * 3, 1, 0, 6))
        for i in range(int(L / .13)): x = -L / 2 + .1 + i * .13; [ampoule(q, x, y, Z[2] + .003, 1.25, i * 3 + int(y * 9)) for y in (.14, .3) if H.random() < .85]
        for i in range(int(L / .36)): x = -L / 2 + .22 + i * .36; m = ("RougeEmail", "BleuEmail", "NoteJaune", "VertKiosque")[i % 4]; [couche(q, Matrix.Translation((x, .22, Z[0] + .001 + j * .07)), [(0, .06), (0, .12), (.03, .145), (.06, .12), (.06, .06)], trio(m) if j % 2 else (m,) * 3, j, .003, 14) for j in range(2 + i % 3)]
        for i in range(int(L / .4)): x = -L / 2 + .24 + i * .4; d = Objet("t"); colis(d, .32, .3, .16, i + 1); pose_(q, d, TR(x, .22, Z[3] + .001, 3 * (i % 3 - 1)))
    au_mur(o, k, (u1 + u2) / 2, 0, f)
def etabli(o):
    x1, x2, y1, y2, z = meuble(o, "BleuEmail", 0); o.boite(x1 + .026, y1 + .026, -1, x2 - .026, y2 - .026, z - .07, "BleuEmail", .004); planche(o, x1, y1, z - .07, x2, y2, z, "BoisClair", 5, .012, .2)
    for i in range(4):
        a = y1 + .06 + i * .475
        for x, e in ((x1 + .012, 0), (x2 - .032, 1)): [o.boite(x, a, b, x + .02, a + .455, c, "BleuEmail", .008) for b, c in ((-.42, .12), (.14, .58))]; g = x - .014 if not e else x + .02; [o.boite(g, a + .15, c, g + .014, a + .3, c + .03, "Laiton", .003) for c in (.04, .5)]
    # étau, boîte à outils, lanterne démontée
    o.boite(19.98, 7.8, z, 20.16, 8.0, z + .07, "FerNuit", .008); o.boite(19.94, 7.84, z + .07, 20.04, 7.96, z + .2, "RougeEmail", .012); o.boite(20.1, 7.84, z + .07, 20.18, 7.96, z + .2, "RougeEmail", .012); o.tube([(20.18, 7.9, z + .12), (20.32, 7.9, z + .12)], .014, "MetalClair", 6); o.tube([(20.32, 7.82, z + .12), (20.32, 7.98, z + .12)], .009, "MetalClair", 5)
    o.boite(20.02, 9.05, z, 20.28, 9.5, z + .17, "OrangeSombre", .012); o.boite(20.01, 9.04, z + .17, 20.29, 9.51, z + .2, "OrangeSombreClr", .008); o.tube([(20.15, 9.17, z + .2), (20.15, 9.19, z + .27), (20.15, 9.36, z + .27), (20.15, 9.38, z + .2)], .011, "FerNuit", 5)
    M = Matrix.Translation((20.25, 8.55, z + .001)); couche(o, M, [(0, .001), (0, .06), (.03, .07), (.03, .001)], ("FerNuit",) * 3, 1, 0, 6); couche(o, M, [(.03, .06), (.24, .105)], ("MiroirPale",) * 3, 1, 0, 6); couche(o, TR(20.0, 8.65, z + .001), [(0, .12), (.02, .12), (.1, .04), (.13, .035), (.14, .001)], ("FerNuit",) * 3, 1, 0, 6); [ampoule(o, 20.02 + .1 * i, 8.33 + .03 * i, z + .003, 1.2, i * 5) for i in range(2)]
def local_b(o):
    murs(o, 2, trio("MurEau"), .6)
    for k in range(4):
        for u1, u2 in bouts_t(k): M_(o, k, u1, u2, 0, .025, -1.3, .62, "BleuEmail", .004); M_(o, k, u1, u2, 0, .035, .6, .65, "BoisClairOmb", .004)
        a, b = (TX1, TX2) if k < 2 else (TY1, TY2); M_(o, k, a, b, 0, .08, 2.5, PLAF, "BoisClairOmb", .012)
    grille(o, lambda i, j: Vector((TX1 + (TX2 - TX1) * i / 8, TY1 + (TY2 - TY1) * j / 9, PLAF)), 8, 9, trio("MurCreme"), 1.4, 80)
    lit(o, "JointPave", R_=TEC)
    for i in range(15):
        for j in range(18): x, y = 18 + i * .4, 5 + j * .4; dalle(o, [(x + .004, y + .004), (x + .396, y + .004), (x + .396, y + .396), (x + .004, y + .396)], ("CarreauClair" if (i + j) % 2 else "TerreCuite") + ("", "Omb", "Clr")[(i * 5 + j * 3) % 3], TEC)
    armoire_elec(o); etabli(o); etagere_t(o, 1, 20.3, 23.3); outils(o, 3, 5.75, 7.25, .95, 1.6)
    # les bobines ont roulé contre le mur de la place ; l'une se déroule depuis le haut
    for x, y, t, r, m in ((TX1 + .43, 8.35, 84, .38, "PlastiqueNoir"), (TX1 + .36, 7.62, 97, .31, "RougeEmail"), (TX1 + .4, 6.95, 88, .35, "BleuSombre")): bobine(o, x, y, t, r, .4, m)
    L = [Vector((x, y, s(x, y) + .02)) for x, y in ((18.83, 8.3), (19.1, 7.9), (19.4, 7.35), (19.9, 7.05), (20.5, 6.95), (21.0, 6.6), (21.35, 6.2), (21.9, 6.25), (22.4, 5.95))]; o.tube(L, .016, "PlastiqueNoir", 6)
    M = pente(22.75, 5.8) @ Matrix.Translation((0, 0, .004)); bobine(o, 0, 0, 0, .33, .4, "PlastiqueNoir", M)
    # escabeau replié, pendu au mur
    for u in (18.55, 18.95): M_(o, 0, u, u + .04, .03, .07, .45, 2.0, "BoisClair", .004)
    [M_(o, 0, 18.59, 18.95, .035, .065, .6 + i * .28, .64 + i * .28, "BoisClairOmb", .003) for i in range(5)]; [M_(o, 0, u, u + .03, 0, .1, 1.7, 1.73, "FerNuit", .003) for u in (18.68, 18.86)]
    panneau_t(o, 2, 7.6, 1.2, "CALER LES BOBINES", True)
    [lampe_(o, x, y, 1.85, trio("BleuEmail")) for x, y in ((19.9, 9.8), (22.3, 8.2), (20.9, 6.5))]

@chez_technicien
def le_local(o, B, noir=True): commun_t(o, B, noir); local_b(o) if B else local_a(o, B is None)
