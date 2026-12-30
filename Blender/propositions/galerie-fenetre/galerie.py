"""La galerie marchande vue des fenêtres de l'appartement, propositions A (la verrière) et B (les arcades).
Elle est posée devant les terrasses. Allumée, puis éteinte : seules les lumières changent."""
import ville_objets as V
from ville_objets import *
def couleur(nom, hexa, lum):
    lin = [(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4) for c in (int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5))]
    m = bpy.data.materials.new(nom); m.diffuse_color = (*lin, 1); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    p.inputs["Base Color"].default_value = (*lin, 1); p.inputs["Roughness"].default_value = 1; p.inputs["Emission Color"].default_value = (*lin, 1); p.inputs["Emission Strength"].default_value = lum; matieres[nom] = m
for n, h, l in (("GalSol", "#8a7476", .22), ("GalSolOmb", "#776a78", .18), ("GalSolClr", "#a08078", .26), ("GalStore", "#b5563c", .16), ("GalStoreClr", "#e6d3bb", .16), ("GalStoreNuit", "#5a3f55", .05), ("GalStoreClrNuit", "#7f86a6", .05)): couleur(n, h, l)
PIERRE, ARDOISE, SOLC = ("VillePresClr", "VillePres", "VillePresClr"), trio("VilleLoin"), trio("GalSol")
X1, X2, Y = .5, 13.5, 25.0
POTEAUX = (1.2, 7, 12.8)
# Une place dégagée devant la galerie : sans cela, les arbres cachent les vitrines.
_arbre = V.arbre
def arbre(o, x, y, h, g):
    if not X1 - 1.5 < x < X2 + 1.5: _arbre(o, x, y, h, g)
V.arbre = arbre
_lampadaire = V.lampadaire
def lampadaire(o, x, y, h=3.6):
    if not X1 - 1 < x < X2 + 1: _lampadaire(o, x, y, h)
V.lampadaire = lampadaire

def arche(o, f, u1, u2, z1, z2, m, d=.07, n=6):
    """Vitrine en plein cintre."""
    c, r = (u1 + u2) / 2, (u2 - u1) / 2
    P = [(u1, z1), (u2, z1)] + [(c + r * math.cos(math.pi * k / n), z2 - r + r * math.sin(math.pi * k / n)) for k in range(n + 1)]
    o.faces([f.p(u, d, z) for u, z in P], [tuple(range(len(P)))], m)
def lueur(o, allume):
    """Lumière des vitrines au sol, au bord découpé, et lampadaires de la place."""
    if allume:
        def P(i, j): return Vector((X1 + .2 + i * 1.05 + (perlin(Vector((i * .9, j, 8))) * .5 if j else 0), Y - (0, .9, 1.7, 2.3)[j] - (perlin(Vector((i * 1.3, j, 1))) * 1.5 + (.5 if 1 < i < 11 else -.5) if j == 3 else 0), SOL - .03))
        grille(o, P, 12, 3, SOLC, f=.5, g=3, double=False, dos=None)
    for x in POTEAUX:
        o.rond(x, Y - 3.2, SOL, SOL + 3.6, .06, .045, "VilleLoinOmb", 5); o.rond(x, Y - 3.2, SOL + 3.6, SOL + 3.7, .3, .22, "VilleLoinOmb", 7); o.rond(x, Y - 3.2, SOL + 3.44, SOL + 3.6, .13, .24, "VilleLueurClaire" if allume else "VilleVitre", 7)
def verriere(o, L):
    """A : pavillon de pierre et grande voûte de verre, comme un passage couvert."""
    clair, vif = ("VilleLueur", "VilleLueurClaire") if L else ("VilleVitre", "VilleVitre"); lueur(o, L)
    pts = rect(X1, Y, X2, Y + 4.6); prisme(o, pts, SOL, .3, PIERRE, 1.3, 4); f = Face(o, pts[0], pts[1])
    n = 7; t = f.L / n
    for i in range(n):
        if i == 3: continue
        arche(o, f, i * t + .25, (i + 1) * t - .25, SOL + .25, -.35, vif if i % 2 else clair); u = (i + .5) * t
        f.plat(u - .035, SOL + .25, u + .035, -.38, "VilleLoinOmb", .11); f.plat(i * t + .25, -1.35, (i + 1) * t - .25, -1.27, "VilleLoinOmb", .11); f.bloc(i * t - .1, i * t + .1, 0, .16, SOL, .2, PIERRE)
    f.bloc(-.15, f.L + .15, -.1, .3, .2, .5, PIERRE)
    # la voûte : verre allumé, nervures sombres
    R, k_, m_ = 2.1, 8, 13
    def P(i, j): a = math.pi * j / k_; return Vector((X1 + .3 + (X2 - X1 - .6) * i / m_, Y + 2.3 - R * math.cos(a), .45 + R * .95 * math.sin(a)))
    for i in range(m_):
        for j in range(k_ // 2 + 1): o.faces([P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)], [(0, 1, 2, 3)], ("VilleLueurClaire" if perlin(Vector((i * .7, j * .8, 3))) > .02 else "VilleLueur") if L else r_(i, j))
    for i in range(m_ + 1): o.tube([P(i, j) + (P(i, j) - Vector((P(i, j).x, Y + 2.3, .45))) * .015 for j in range(k_ // 2 + 2)], .05 if i % 3 else .075, "VilleLoinOmb", 4)
    for j in (1, 2, 3, 4): o.tube([P(0, j), P(m_, j)], .035, "VilleLoinOmb", 4)
    # le pavillon du milieu, son œil-de-bœuf et son nom
    q = rect(5.55, Y - .7, 8.45, Y + 1.6); prisme(o, q, SOL, 1.7, PIERRE, 1.1, 9); g = Face(o, q[0], q[1])
    arche(o, g, .45, g.L - .45, SOL + .1, .0, vif); [g.plat(u - .04, SOL + .1, u + .04, -.05, "VilleLoinOmb", .12) for u in (1.05, 1.45, 1.85)]; g.plat(.45, -1.5, g.L - .45, -1.4, "VilleLoinOmb", .12)
    g.bloc(-.12, g.L + .12, -.1, .25, 1.6, 1.85, PIERRE); g.bloc(.1, g.L - .1, 0, .14, .16, .78, ("VilleLoinOmb",) * 3)
    o.texte("GALERIE", 7, Y - .7 - .16, .47, .42, vif if L else "VilleLoinClr", "-Y")
    maille(o, [Vector(v) for v in ((5.45, Y - .85, 1.85), (8.55, Y - .85, 1.85), (7, Y - .85, 2.75), (5.45, Y + 1.7, 1.85), (8.55, Y + 1.7, 1.85), (7, Y + 1.7, 2.75))], [("VillePres", (0, 1, 2)), (ARDOISE[0], (1, 4, 5, 2)), (ARDOISE[1], (3, 0, 2, 5))])
    o.rond(7, 1.22, Y - .86, Y - .7, .3, .3, "VilleLueurClaire" if L else "VillePresOmb", 12, "Y"); o.tube([(7 + 0.29, Y - .88, 1.22 + 0), (7 - 0.29, Y - .88, 1.22 - 0)], .02, "VilleLoinOmb", 4); o.tube([(7 + 0, Y - .88, 1.22 + 0.29), (7 - 0, Y - .88, 1.22 - 0.29)], .02, "VilleLoinOmb", 4)
def r_(i, j): return "VilleLoinOmb" if perlin(Vector((i * .7, j * .8, 3))) > .05 else "VilleVitre"

def arcades(o, L):
    """B : deux étages de brique, toit d'ardoise à lucarnes, stores rayés, guirlandes et enseigne sur le toit."""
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
def galerie(o, choix, allume): (verriere, arcades)[choix](o, allume)
