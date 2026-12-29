"""La ville vue par les fenêtres, propositions A (les tours de la dalle) et B (les terrasses). Repère de l'appartement, en mètres.
Le joueur regarde depuis (6 ; 12), au premier étage : la dalle est à -3 m. La même ville, tournée, sert aux fenêtres de gauche."""
from perlin import *
from outils import *
OEIL, SOL = Vector((6, 12, 0)), -3.0
def couleur(nom, hexa, lum=0.0):
    lin = [(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4) for c in (int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5))]
    m = bpy.data.materials.new(nom); m.diffuse_color = (*lin, 1); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    p.inputs["Base Color"].default_value = (*lin, 1); p.inputs["Roughness"].default_value = 1; p.inputs["Emission Color"].default_value = (*lin, 1); p.inputs["Emission Strength"].default_value = lum; matieres[nom] = m
NEUVES = """VillePres #7d8bb0;VillePresOmb #64729a;VillePresClr #98a5c6;VilleMoyen #5f70a0;VilleMoyenOmb #4c5c8c;VilleMoyenClr #7587b6;VilleLoin #42548a;VilleLoinOmb #35467a;VilleLoinClr #51659e
VilleBrique #8a6f7c;VilleBriqueOmb #705868;VilleBriqueClr #a58994;VilleVitre #1c2747;VilleSol #46547c;VilleSolOmb #3c4a70;VilleSolClr #505f89;VilleArbre #31536a;VilleArbreOmb #274558;VilleArbreClr #3d647a;VilleAltea #2b4a86;VilleAlteaOmb #234079;VilleAlteaClr #355898""".replace("\n", ";")
for l in NEUVES.split(";"): couleur(*l.split())
couleur("VilleLueur", "#ff9f4d", 0.95); couleur("VilleLueurClaire", "#ffd08a", 1.15); couleur("VilleRideau", "#c8683a", 0.6)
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
    grille(o, lambda i, j: Vector((-24 + i * 4 + (perlin(Vector((i * .7, j * .9, 2))) * 2 if 0 < i < 18 else 0), 12.4 + j * 4, SOL)), 18, 14, trio("VilleSol"), f=0.12, g=2, double=False)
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
def verdure(o, r, ys=(20, 26)):
    for k in range(13): arbre(o, -14 + k * 4.4 + r.uniform(-1, 1), r.uniform(*ys), r.uniform(2.1, 3.0), k * 1.9)
    for k in range(9): lampadaire(o, -13 + k * 6.2, ys[0] + 1.5 + (k % 2) * 4)

# ---------- A : les tours de la dalle ----------
def barre(o, x1, y1, x2, y2, z1, tons, r, balcons=True, chance=0.3, pas=1.6):
    pts = rect(x1, y1, x2, y2); g = r.uniform(0, 50); prisme(o, pts, SOL, z1, tons, pas, g)
    for k in range(4):
        f = Face(o, pts[k], pts[(k + 1) % 4])
        if not f.vu: continue
        n = max(1, int(f.L // 2.6)); t = f.L / n
        for z in etages(z1):
            for i in range(n):
                u = i * t + t * .22; b = balcons and k == 0 and i % 3 != 1
                f.fenetre(u, z - (.55 if b else 0), t * .56, 1.35 + (.55 if b else 0), r, chance)
                if b: f.bloc(u - .25, u + t * .56 + .25, 0, 1.0, z - .75, z - .62, tons); f.bloc(u - .25, u + t * .56 + .25, .9, 1.0, z - .62, z + .3, tons)
            if k == 0 and not balcons: f.bloc(0, f.L, 0, .16, z - .75, z - .6, tons)
        f.bloc(-.12, f.L + .12, 0, .15, z1 - .35, z1 + .3, tons)  # acrotère
def toiture(o, x, y, z, tons, r):
    k = r.random(); f = Face(o, (x - 1.3, y), (x + 1.3, y))
    if k < .4: f.bloc(0, 2.6, -2, 0, z, z + 1.7, tons)                    # édicule d'ascenseur
    elif k < .7:                                                            # château d'eau
        for dx in (-.7, .7): o.boite(x + dx - .07, y, z, x + dx + .07, y + .15, z + 1.1, tons[1], 0)
        o.rond(x, y + .5, z + 1.1, z + 2.6, 1.05, .95, tons[0], 8); o.rond(x, y + .5, z + 2.6, z + 3.1, 1.05, .1, tons[2], 8)
    else:                                                                   # antennes râteau
        for dx, h in ((-.6, 2.4), (.5, 1.7)):
            o.boite(x + dx - .04, y, z, x + dx + .04, y + .08, z + h, tons[1], 0)
            for q in range(3): o.boite(x + dx - .5 + q * .1, y - .02, z + h - .15 - q * .3, x + dx + .5 - q * .1, y + .04, z + h - .09 - q * .3, tons[1], 0)
def tour_altea(o, x, y, l, z1, r):
    c = l * .22; pts = [(x + c, y), (x + l - c, y), (x + l, y + c), (x + l, y + l), (x, y + l), (x, y + c)]; prisme(o, pts, SOL, z1, ALTEA, 1.5, 3)
    for k in range(6):
        f = Face(o, pts[k], pts[(k + 1) % 6])
        if not f.vu: continue
        for z in etages(z1 - 1.5, 2.0):
            n = max(1, round(f.L / 1.2)); t = f.L / n
            for i in range(n): f.fenetre(i * t + .1, z, t - .2, 1.1, r, .42, True)
        f.plat(0, z1 - .9, f.L, z1 - .45, "FenetreAltea", .08)             # bandeau du sommet
    o.boite(x + l / 2 - .07, y + l / 2, z1, x + l / 2 + .07, y + l / 2 + .14, z1 + 4, "VilleLoinClr", 0)
def ville_a(o):
    import random as R; r = R.Random(12); dalle(o, r); verdure(o, r)
    for x1, l, y, z, m in ((-17, 9, 32, 3.4, PRES), (-6, 11, 30, 5.6, BRIQUE), (12.5, 13, 31, 4.2, PRES), (28, 10, 33, 6, BRIQUE)):
        barre(o, x1, y, x1 + l, y + 7, z, m, r); toiture(o, x1 + l * r.uniform(.3, .7), y + 2, z, m, r)
    for x1, l, y, z in ((-22, 7, 44, 9), (-11, 6, 46, 7), (-1, 7, 45, 11.5), (17, 7, 45, 8.5), (27, 8, 47, 11), (39, 8, 44, 8)):
        barre(o, x1, y, x1 + l, y + 7, z, MOYEN, r, balcons=l > 6, chance=.26, pas=2); toiture(o, x1 + l * .5, y + 2, z, MOYEN, r)
    for k, (x1, l, z) in enumerate(((-30, 7, 12), (-17, 6, 16.5), (-6, 7, 13), (4, 6, 18), (22, 6, 15.5), (33, 7, 19), (45, 8, 13))):
        barre(o, x1, 60 + k % 3 * 3, x1 + l, 69 + k % 3 * 3, z, LOIN, r, balcons=False, chance=.22, pas=2.4); toiture(o, x1 + l * .5, 62 + k % 3 * 3, z, LOIN, r)
    tour_altea(o, 9.5, 50, 6, 21, r)
    # passerelle entre deux immeubles
    f = Face(o, (5, 32.2), (12.5, 32.6)); f.bloc(0, f.L, 0, 2, .55, .85, PRES); f.bloc(0, f.L, 1.9, 2, .85, 1.85, PRES); f.bloc(0, f.L, 0, 2.2, 3.2, 3.4, PRES)
    for i in range(6): f.bloc(.2 + i * 1.4, .32 + i * 1.4, 1.85, 2, 1.85, 3.2, PRES)
    for i in range(3): f.plat(1.2 + i * 2.4, 2.95, 1.9 + i * 2.4, 3.1, "VilleLueurClaire", 1.95)
    f.bloc(3.4, 3.9, .7, 1.2, SOL, .55, PRES)

# ---------- B : les terrasses ----------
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
def ville_b(o):
    import random as R; r = R.Random(7); dalle(o, r); verdure(o, r)
    for x, y, l, n, m in ((-19, 32, 14, 3, PRES), (-3, 30, 12, 2, BRIQUE), (12, 31, 15, 3, PRES), (29, 32, 14, 3, BRIQUE)): gradins(o, x, y, l, n, m, r)
    for x, y, a, z in ((-13, 49, 3.6, 9.5), (-3, 47, 3.2, 7), (4.5, 50, 3.6, 11.5), (24, 48, 3.8, 9), (34, 50, 3.4, 12), (44, 48, 3.8, 8)): petales(o, x, y, a, z, MOYEN, r)
    for x, y, l, n in ((-32, 60, 18, 5), (-14, 64, 16, 6), (20, 62, 17, 6), (37, 60, 18, 5)): gradins(o, x, y, l, n, LOIN, r, .25)
    petales(o, 4, 70, 4, 16, LOIN, r, .22, 9); petales(o, 31, 72, 4, 18, LOIN, r, .22, 9); petales(o, -19, 74, 4, 17, LOIN, r, .22, 9)
    fleche_altea(o, 13.5, 54, 4, 22, r)
def ville(o, b): (ville_b if b else ville_a)(o)
