"""La ville vue par les fenêtres, choisie par Arthur sur photos : « les terrasses ». Repère de l'appartement, en mètres.
Le joueur regarde depuis (6 ; 12), au premier étage : la dalle est à -3 m. La même ville, tournée, sert aux fenêtres de gauche.
Le sol commence à Y = 14,6 et reste 6 cm sous celui du rez-de-chaussée : tourné, il ne doit pas entrer dans le couloir."""
from perlin import *
from outils import *
OEIL, SOL = Vector((6, 12, 0)), -3.0
def trio(n): return (n, n + "Omb", n + "Clr")
PRES, MOYEN, LOIN, BRIQUE, ALTEA = (trio("Ville" + n) for n in ("Pres", "Moyen", "Loin", "Brique", "Altea"))

def vu(a, b):
    """La façade a-b (sens inverse des aiguilles) regarde-t-elle vers le joueur ?"""
    n = Vector((b[1] - a[1], a[0] - b[0], 0)); m = Vector(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0)); return n.dot(m - OEIL) < 0
def mur(o, a, b, z0, z1, tons, pas=1.5, g=0.0):
    A, B = Vector((*a, 0)), Vector((*b, 0)); L = (B - A).length; nu, nv = max(1, round(L / pas)), max(1, round((z1 - z0) / pas)); d = (B - A) / L
    def P(i, j):
        p = A + (B - A) * (i / nu) + Vector((0, 0, z0 + (z1 - z0) * j / nv)); e = p * 0.7 + Vector((g, g * 1.3, 0))
        if 0 < i < nu: p += d * perlin(e) * pas * 0.55
        if 0 < j < nv: p.z += perlin(e + Vector((9, 4, 7))) * pas * 0.55
        return p
    grille(o, P, nu, nv, tons, f=0.45, g=g, double=False)
def prisme(o, pts, z0, z1, tons, pas=1.5, g=0.0, toit=True):
    """Immeuble de plan quelconque : seuls les côtés visibles sont dessinés."""
    for k in range(len(pts)):
        a, b = pts[k], pts[(k + 1) % len(pts)]
        if vu(a, b): mur(o, a, b, z0, z1, tons, pas, g + k * 2.3)
    if toit and z1 < 9:
        c = sum((Vector((*p, z1)) for p in pts), Vector()) / len(pts); maille(o, [Vector((*p, z1)) for p in pts] + [c], [(tons[k % 3], (k, (k + 1) % len(pts), len(pts))) for k in range(len(pts))])
def rect(x1, y1, x2, y2): return [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]
class Face:
    """Dessins posés sur une façade : u le long du mur, d vers le joueur."""
    def __init__(s, o, a, b): s.o = o; s.A = Vector((*a, 0)); d = Vector((*b, 0)) - s.A; s.L = d.length; s.d = d / s.L; s.n = Vector((s.d.y, -s.d.x, 0)); s.vu = vu(a, b)
    def p(s, u, d, z): return s.A + s.d * u + s.n * d + Vector((0, 0, z))
    def plat(s, u1, z1, u2, z2, m, d=0.06): s.o.faces([s.p(u1, d, z1), s.p(u2, d, z1), s.p(u2, d, z2), s.p(u1, d, z2)], [(0, 1, 2, 3)], m)
    def bloc(s, u1, u2, d1, d2, z1, z2, tons):
        v = [s.p(u, d, z) for z in (z1, z2) for u, d in ((u1, d1), (u1, d2), (u2, d2), (u2, d1))]
        maille(s.o, v, [(tons[0], (1, 2, 6)), (ton(v[5], tons, 0.9), (1, 6, 5)), (tons[2], (4, 5, 6, 7)), (tons[1], (3, 2, 1, 0)), (tons[1], (0, 1, 5, 4)), (tons[2], (2, 3, 7, 6))])
    def fenetre(s, u, z, l, h, r, chance=0.3, altea=False):
        if r.random() > chance: s.plat(u, z, u + l, z + h, "VilleVitre"); return
        if altea: s.plat(u, z, u + l, z + h, "FenetreAltea"); return
        s.plat(u, z, u + l, z + h, r.choice(("VilleLueur", "VilleLueur", "VilleLueurClaire")))
        k = r.random()  # un rideau tiré à moitié, un store baissé, ou rien
        if k < 0.3: s.plat(u, z, u + l * 0.4, z + h, "VilleRideau", 0.1)
        elif k < 0.5: s.plat(u, z + h * 0.55, u + l, z + h, "VilleRideau", 0.1)
        s.plat(u + l * 0.48, z, u + l * 0.53, z + h, "VilleVitre", 0.13)
def etages(z1, pas=2.8):
    z = SOL + 0.9
    while z + 1.7 < z1: yield z; z += pas

# ---------- Commun : la dalle, les arbres, les lampadaires ----------
def dalle(o, r):
    grille(o, lambda i, j: Vector((-24 + i * 4 + (perlin(Vector((i * .7, j * .9, 2))) * 2 if 0 < i < 18 else 0), 14.6 + j * 4, SOL - 0.06)), 18, 14, trio("VilleSol"), f=0.12, g=2, double=False)
def arbre(o, x, y, h, g):
    o.rond(x, y, SOL, SOL + h * .45, .13, .09, "VilleArbreOmb", 5)
    for k, (dx, dz, s) in enumerate(((0, .62, .34), (.2, .5, .22), (-.18, .8, .22))):
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=h * s)
        som = [v.co * (1 + perlin(v.co * 1.3 + Vector((g, k, 0))) * .5) + Vector((x + dx * h * .5, y, SOL + h * dz)) for v in bm.verts]; F = [[v.index for v in f.verts] for f in bm.faces]; bm.free()
        maille(o, som, [(ton(sum((som[i] for i in f), Vector()) / 3, trio("VilleArbre"), 1.1, g), f) for f in F])
def buisson(o, c, f, r):
    """Touffe ronde qui déborde du bac."""
    a, b, h, g = r.uniform(.4, .75), .38, r.uniform(.3, .55), r.uniform(0, 40); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1)
    som = []
    for v in bm.verts: q = v.co * (1 + perlin(v.co * 1.4 + Vector((g, 0, 0))) * .6); som.append(c + f.d * q.x * a + f.n * (q.y * b + (.12 if q.z < 0 else 0)) + Vector((0, 0, q.z * (h if q.z > 0 else h * 1.5))))
    F = [[v.index for v in k.verts] for k in bm.faces]; bm.free(); maille(o, som, [(ton(sum((som[i] for i in k), Vector()) / 3, trio("VilleArbre"), 2.2, g), k) for k in F])
def lampadaire(o, x, y, h=3.6):
    o.rond(x, y, SOL, SOL + h, .06, .045, "VilleLoinOmb", 5); o.rond(x, y, SOL + h, SOL + h + .1, .3, .22, "VilleLoinOmb", 7); o.rond(x, y, SOL + h - .16, SOL + h, .13, .24, "VilleLueurClaire", 7)
def verdure(o, cote, r, ys=(20, 26)):
    for k in range(13):
        x = -14 + k * 4.4 + r.uniform(-1, 1); arbre(cote if -2 < x < 6 else o, x, r.uniform(*ys), r.uniform(2.1, 3.0), k * 1.9)
    for k in range(9): lampadaire(o, -13 + k * 6.2, ys[0] + 1.5 + (k % 2) * 4)

# ---------- Les terrasses, les tours rondes et la grande tour d'Altéa ----------
def gradins(o, x, y, l, n, tons, r, chance=.32):
    """Résidence en gradins : chaque étage recule et porte un bac de plantes."""
    g = r.uniform(0, 50)
    for k in range(n):
        x1, x2, y1, z = x + k * 1.15, x + l - k * 1.15, y + k * 1.7, SOL + k * 2.8; c = 1.3
        pts = [(x1 + c, y1), (x2 - c, y1), (x2, y1 + c), (x2, y + 11), (x1, y + 11), (x1, y1 + c)]; prisme(o, pts, z, z + 2.8, tons, 1.5, g + k)
        for q in (5, 0, 1, 2):
            f = Face(o, pts[q], pts[(q + 1) % 6])
            if not f.vu: continue
            m = max(1, int(f.L // 2.3)); t = f.L / m
            for i in range(m): f.fenetre(i * t + t * .14, z + .35, t * .72, 1.75, r, chance)
            if q == 2: continue
            f.bloc(-.1, f.L + .1, -.1, .55, z + 2.45, z + 3.25, tons)
            for i in range(m * 2):  # feuillage qui déborde du bac
                if r.random() < .55: buisson(o, f.p((i + .5) * t / 2, .4, z + 3.25), f, r)
def petales(o, x, y, ray, z1, tons, r, chance=.28, n=10):
    """Tour ronde aux balcons en pétales."""
    pts = [(x + ray * math.cos(2 * math.pi * k / n), y + ray * math.sin(2 * math.pi * k / n)) for k in range(n)]; prisme(o, pts, SOL, z1, tons, 1.8, r.uniform(0, 50))
    for k in range(n):
        f = Face(o, pts[k], pts[(k + 1) % n])
        if not f.vu: continue
        for z in etages(z1):
            f.fenetre(f.L * .2, z - .5, f.L * .6, 1.75, r, chance); P = [f.p(u * f.L, d, 0) for u, d in ((.04, 0), (.2, .8), (.5, 1.1), (.8, .8), (.96, 0))]
            som = [p + Vector((0, 0, h)) for h in (z - .75, z + .2) for p in P]; maille(o, som, [(ton(som[i], tons, 1.3, k), (i, i + 1, i + 6, i + 5)) for i in range(4)] + [(tons[1], (4, 3, 2, 1, 0)), (tons[1], (5, 6, 7, 8, 9))])
    o.rond(x, y, z1, z1 + .5, ray + .35, ray + .35, tons[2], n); o.rond(x, y, z1 + .5, z1 + 2, ray * .45, ray * .4, tons[0], 7)
def fleche_altea(o, x, y, ray, z1, r):
    n = 6; H_ = z1 - SOL
    for s in range(8):  # la tour s'affine et tourne un peu
        def an(q): e = q / 8; return [(x + ray * (1 - .5 * e) * math.cos(2 * math.pi * k / n + e * .7), y + ray * (1 - .5 * e) * math.sin(2 * math.pi * k / n + e * .7)) for k in range(n)]
        a, b, za, zb = an(s), an(s + 1), SOL + H_ * s / 8, SOL + H_ * (s + 1) / 8
        for k in range(n):
            j = (k + 1) % n
            if not vu(a[k], a[j]): continue
            som = [Vector((*a[k], za)), Vector((*a[j], za)), Vector((*b[j], zb)), Vector((*b[k], zb))]; maille(o, som, [(r.choice(ALTEA), (0, 1, 2)), (r.choice(ALTEA), (0, 2, 3))])
            nn = Vector((a[j][1] - a[k][1], a[k][0] - a[j][0], 0)).normalized() * .12
            for q in range(2):
                for c in range(3):
                    if r.random() > .5: continue
                    pt = lambda u, v: (som[0].lerp(som[1], u)).lerp(som[3].lerp(som[2], u), v) + nn
                    u, v = .08 + c * .3, .15 + q * .45; o.faces([pt(u, v), pt(u + .22, v), pt(u + .22, v + .24), pt(u, v + .24)], [(0, 1, 2, 3)], "FenetreAltea")
    o.rond(x, y, z1, z1 + .4, ray * .66, ray * .66, "FenetreAltea", 9); o.rond(x, y, z1 + .4, z1 + .8, ray * .7, ray * .6, "VilleAlteaClr", 9); o.rond(x, y, z1 + .8, z1 + 5, .12, .03, "VilleLoinClr", 5)
# ---------- La galerie marchande, choisie par Arthur : les arcades, reculées à 20 m, à gauche. Allumée ou éteinte. ----------
PIERRE, ARDOISE, SOLC = ("VillePresClr", "VillePres", "VillePresClr"), trio("VilleLoin"), trio("GalSol")
X1, X2, Y = .5, 13.5, 25.0
POTEAUX = (1.2, 7, 12.8)
def lueur(o, allume):
    """Lumière des vitrines au sol, au bord découpé, et lampadaires de la place."""
    if allume:
        def P(i, j): return Vector((X1 + .2 + i * 1.05 + (perlin(Vector((i * .9, j, 8))) * .5 if j else 0), Y - (0, .9, 1.7, 2.3)[j] - (perlin(Vector((i * 1.3, j, 1))) * 1.5 + (.5 if 1 < i < 11 else -.5) if j == 3 else 0), SOL - .03))
        grille(o, P, 12, 3, SOLC, f=.5, g=3, double=False, dos=None)
    for x in POTEAUX:
        o.rond(x, Y - 3.2, SOL, SOL + 3.6, .06, .045, "VilleLoinOmb", 5); o.rond(x, Y - 3.2, SOL + 3.6, SOL + 3.7, .3, .22, "VilleLoinOmb", 7); o.rond(x, Y - 3.2, SOL + 3.44, SOL + 3.6, .13, .24, "VilleLueurClaire" if allume else "VilleVitre", 7)
def arcades(o, L):
    """Deux étages de brique, toit d'ardoise à lucarnes, stores rayés, guirlandes et enseigne sur le toit."""
    clair, vif = ("VilleLueur", "VilleLueurClaire") if L else ("VilleVitre", "VilleVitre"); lueur(o, L)
    sa, sb = ("GalStore", "GalStoreClr") if L else ("GalStoreNuit", "GalStoreClrNuit")
    pts = rect(X1, Y, X2, Y + 4.6); prisme(o, pts, SOL, .55, BRIQUE, 1.2, 14); f = Face(o, pts[0], pts[1]); n = 6; t = f.L / n
    for i in range(n):
        a, b = i * t + .2, (i + 1) * t - .2; f.plat(a, SOL + .3, b, SOL + 1.75, vif if i % 2 else clair); [f.plat(u - .03, SOL + .3, u + .03, SOL + 1.75, "VilleLoinOmb", .1) for u in (a + (b - a) / 3, a + (b - a) * 2 / 3)]
        k = 7
        for s in range(k):  # store rayé
            u1, u2 = a - .08 + (b - a + .16) * s / k, a - .08 + (b - a + .16) * (s + 1) / k
            o.faces([f.p(u1, .08, SOL + 2.2), f.p(u1, .8, SOL + 1.72), f.p(u2, .8, SOL + 1.72), f.p(u2, .08, SOL + 2.2), f.p(u1, .8, SOL + 1.52), f.p(u2, .8, SOL + 1.52)], [(0, 1, 2, 3), (1, 4, 5, 2)], sb if s % 2 else sa)
        f.bloc(i * t - .1, i * t + .1, 0, .12, SOL, .5, PIERRE)
        for q in (.3, 1.25):
            f.plat(i * t + q - .08, -.68, i * t + q + .7, .22, "VillePresClr", .05); f.plat(i * t + q, -.6, i * t + q + .62, .14, clair if (i * 2 + (q > 1)) % 3 else vif, .08); f.plat(i * t + q + .29, -.6, i * t + q + .33, .14, "VilleLoinOmb", .11)
    f.bloc(-.12, f.L + .12, -.1, .25, .5, .75, PIERRE)
    # toit d'ardoise
    B = [Vector((X1 - .1, Y - .1, .75)), Vector((X2 + .1, Y - .1, .75)), Vector((X2 - .7, Y + 1.1, 2.1)), Vector((X1 + .7, Y + 1.1, 2.1))]
    grille(o, lambda i, j: (B[0].lerp(B[1], i / 12)).lerp(B[3].lerp(B[2], i / 12), j / 2) + Vector((0, 0, perlin(Vector((i, j, 5))) * .1 if j == 1 else 0)), 12, 2, ARDOISE, f=.9, g=6, double=False)
    o.faces([Vector((X1 + .7, Y + 1.1, 2.1)), Vector((X2 - .7, Y + 1.1, 2.1)), Vector((X2 - .7, Y + 4, 2.1)), Vector((X1 + .7, Y + 4, 2.1))], [(0, 1, 2, 3)], "VilleLoinClr")
    for i in range(n):
        x = X1 + (i + .5) * t; o.boite(x - .42, Y - .02, .85, x + .42, Y + 1, 1.62, "VillePresClr", .02); o.boite(x - .3, Y - .06, .92, x + .3, Y, 1.5, clair, .01); o.boite(x - .5, Y - .1, 1.6, x + .5, Y + 1, 1.72, "VilleLoinOmb", .02)
    # enseigne en lettres sur le toit
    for x in (4.3, 5.6, 7, 8.4, 9.7): o.tube([(x, Y + 1.2, 2.05), (x, Y + 1.2, 3.1)], .035, "VilleLoinOmb", 4)
    for z in (2.3, 3.05): o.tube([(4.1, Y + 1.2, z), (9.9, Y + 1.2, z)], .03, "VilleLoinOmb", 4)
    o.boite(4.2, Y + 1.16, 2.12, 9.8, Y + 1.24, 3.24, "VilleVitre", .02)
    o.texte("GALERIE", 7, Y + 1.1, 2.68, .95, vif if L else "VilleLoinClr", "-Y")
    for a in ((1.2, 7), (7, 12.8)):  # guirlandes entre les lampadaires
        G = [Vector((a[0] + (a[1] - a[0]) * s / 12, Y - 3.2, SOL + 3.45 - 1.0 * math.sin(math.pi * s / 12))) for s in range(13)]; o.tube(G, .015, "VilleLoinOmb", 3)
        for p in G[1:-1]: o.rond(p.x, p.y, p.z - .16, p.z - .02, .05, .075, vif, 5)
def galerie(o, allume):
    arcades(o, allume); o.bm.transform(Matrix.Translation((-4.5, 7.0, 0)))

def ville(o, cote):
    """cote : la petite résidence et les arbres à la place de la galerie, pour les fenêtres de gauche seulement."""
    import random as R; r = R.Random(7); dalle(o, r); verdure(o, cote, r)
    for x, y, l, n, m in ((-19, 32, 14, 3, PRES), (-3, 30, 12, 2, BRIQUE), (12, 31, 15, 3, PRES), (29, 32, 14, 3, BRIQUE)): gradins(cote if x == -3 else o, x, y, l, n, m, r)
    for x, y, a, z in ((-13, 49, 3.6, 9.5), (-3, 47, 3.2, 7), (4.5, 50, 3.6, 11.5), (24, 48, 3.8, 9), (34, 50, 3.4, 12), (44, 48, 3.8, 8)): petales(o, x, y, a, z, MOYEN, r)
    for x, y, l, n in ((-32, 60, 18, 5), (-14, 64, 16, 6), (20, 62, 17, 6), (37, 60, 18, 5)): gradins(o, x, y, l, n, LOIN, r, .25)
    petales(o, 4, 70, 4, 16, LOIN, r, .22, 9); petales(o, 31, 72, 4, 18, LOIN, r, .22, 9); petales(o, -19, 74, 4, 17, LOIN, r, .22, 9)
    fleche_altea(o, 13.5, 54, 4, 22, r)
