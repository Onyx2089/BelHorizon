"""Boutique de fleurs d'Hélène, galerie marchande (plan B). X 0-9, Y 0-5 (le Z du plan), Z la hauteur.
Le sol est une cuvette : il descend vers le kiosque, en (12 ; 8,5). Tout le reste (murs, plafond, lampes) est droit.
A : Hélène corrige, chaque meuble est remis droit avec du carton plié. B : elle a laissé pencher."""
from plantes_objets import *
from tampon_helene import tulipe, ENCRE
MOUILLE = "EauSol"  # couleur neuve, à ajouter à couleurs.txt après le choix
KX, KY, CREUX = 12.0, 8.5, 0.85
def s(x, y):
    d = max(1.8, math.hypot(KX - x, KY - y)); return -CREUX * max(0, (14.7 - d) / 10.1) ** 1.3
def pente(x, y, tour=0):
    """Repère posé sur le sol penché."""
    e = .05; n = Vector((-(s(x + e, y) - s(x - e, y)) / (2 * e), -(s(x, y + e) - s(x, y - e)) / (2 * e), 1)).normalized()
    a = Vector((1, 0, 0)); a = (a - n * a.dot(n)).normalized(); M = Matrix((a, n.cross(a), n)).transposed().to_4x4()
    return Matrix.Translation((x, y, s(x, y))) @ M @ Matrix.Rotation(math.radians(tour), 4, "Z")
def cale(o, x, y, haut, g=0, l=.13):
    """Carton plié, du sol jusqu'au meuble."""
    bas = s(x, y) - .012; n = max(1, round((haut - bas) / .016)); h = (haut - bas) / n
    for i in range(n): o.boite(x - l / 2 + .008 * perlin(Vector((i * 1.7, g, 1))), y - l / 2, bas + i * h + .001, x + l / 2, y + l / 2, bas + (i + 1) * h - .001, ("CartonClair", "CartonSombre", "Carton")[(i + g) % 3], .002, 9 * perlin(Vector((i * 1.3, g, 5))))
def cales(o, x1, y1, x2, y2, z):
    for k, (x, y) in enumerate(((x1, y1), (x2, y1), (x2, y2), (x1, y2))):
        if z - s(x, y) > .012: cale(o, x, y, z, k)

def aplomb(o, X, Y, x, y, z, rb, g):
    """Vase remis droit sur un meuble penché (posé en X, Y) : son bord haut touche, l'autre repose sur du carton plié. Rend la place du vase."""
    R = pente(X, Y).to_3x3().inverted(); bas = R @ Vector((0, 0, -1)); u = Vector((-bas.x, -bas.y, 0)) if bas.z > 0 else Vector((bas.x, bas.y, 0)); a = u.length; u.normalize(); t = math.degrees(math.atan2(u.y, u.x))
    v = Vector((-u.y, u.x, 0)); e = .012; C = ("CartonClairClr", "CartonSombre")  # e : une épaisseur de carton du côté haut
    def pli(q, z1, z2, l, w, n, g_):
        for i in range(n):
            p = q + v * .014 * perlin(Vector((i * 1.7, g_, 3))) - u * .006 * i; k = (z2 - z1) / n; m = t + 12 * perlin(Vector((i * 2.3, g_, 8)))
            o.boite(p.x - l, p.y - w, z1 + k * i, p.x + l, p.y + w, z1 + k * (i + .72), C[0], 0, m); o.boite(p.x - l * .95, p.y - w * .97, z1 + k * (i + .72), p.x + l * .95, p.y + w * .97, z1 + k * (i + 1), C[i < n - 1], 0, m)
    c = Vector((x, y, 0)); pli(c - u * rb * .75, z, z + e, .035, rb * .75, 1, g); pli(c + u * rb * .85, z, z + e + 1.85 * rb * a, .055, rb * 1.3, 3, g + 5)
    return Matrix.Translation((x, y, z + e + rb * a)) @ R.to_4x4()

# ---------- Fleurs ----------
ROUGE, ROSE, JAUNE, BLANCHE, VIOLET, ORANGE = trio("FilRouge"), trio("PhotoRose1"), trio("NoteJaune"), trio("Papier"), trio("EncreFleur"), trio("OrangeEmail")
def axe_(p, d): return Matrix.Translation(p) @ Vector(d).to_track_quat("Z", "Y").to_matrix().to_4x4()
def bouquet(o, x, y, z, r, haut, n, tons, g, sorte="tulipe", k=1.0):
    H = random.Random(g)
    for i in range(n):
        a = i * 2.4 + H.uniform(-.3, .3); q = r * math.sqrt((i + .5) / n); e = Vector((math.cos(a), math.sin(a), 0)); h = haut * H.uniform(.8, 1.08) * (1 - .25 * q / r)
        p = Vector((x, y, z)) + e * q * .45; t = Vector((x, y, z)) + e * q * 1.7 + Vector((0, 0, h)); m = (p + t) / 2 + Vector((0, 0, .03)); o.tube([p, m, t], .0045, "Feuille1", 4); d = (t - m).normalized()
        if sorte == "tulipe": couche(o, axe_(t - d * .008, d), [(0, .002), (.008 * k, .02 * k), (.032 * k, .028 * k), (.058 * k, .021 * k), (.07 * k, .012 * k), (.05 * k, .002)], tons, i, .05, 6)
        else:
            c = d.orthogonal().normalized(); b = d.cross(c); w = .05 * k
            for j in range(7): u = 2 * math.pi * j / 7; f = c * math.cos(u) + b * math.sin(u); v = c * -math.sin(u) + b * math.cos(u); L = [t, t + f * w * .55 + v * w * .24 + d * .006, t + f * w + d * .002, t + f * w * .55 - v * w * .24 + d * .006]; maille(o, L, [(tons[j % 3], (0, 3, 2, 1))]); maille(o, [q_ - d * .0015 for q_ in L], [(tons[j % 3], (0, 1, 2, 3))])
            couche(o, axe_(t, d), [(0, .012 * k), (.01 * k, .011 * k), (.013 * k, .001)], trio("NoteJaune") if tons != JAUNE else BRUNE, i, .02, 7)
        for j in range(2): feuille(o, p.lerp(m, .75), e + Vector((-e.y, e.x, 0)) * (j * 2 - 1) * .8 + Vector((0, 0, .9)), h * .5, .017, .9, VERT, i * 5 + j)
def seau(o, r, h, tons, g):
    couche(o, Matrix(), [(0, .001), (0, r * .74), (h * .3, r * .83), (h * .32, r * .86), (h * .36, r * .85), (h * .95, r * .98), (h, r * 1.05), (h * .97, r * .93), (h * .82, r * .9), (h * .8, .001)], tons, g, .012, 12)
ZINC = trio("Etain"); FL = ((ROSE, "tulipe"), (BLANCHE, "marguerite"), (ROUGE, "tulipe"), (JAUNE, "marguerite"), (VIOLET, "tulipe"), (ORANGE, "marguerite"))
def seau_fleuri(o, M, r, h, g, haut=.34, n=11, tons=ZINC):
    d = Objet("t"); seau(d, r, h, tons, g); T, f = FL[g % 6]; bouquet(d, 0, 0, h * .8, r * .85, haut, n, T, g, f, 1.15); pose_(o, d, M)
def verdure(o, M, r, h, g, tons=TERRE, n=11, long=.2):
    d = Objet("t"); z = pot(d, r, h, tons, g)
    for i in range(n): a = i * 2.4; e = Vector((math.cos(a), math.sin(a), 0)); feuille(d, e * r * .3 + Vector((0, 0, z)), e * .6 + Vector((0, 0, 1.0 - .5 * (i % 3) / 2)), long * (.8 + .1 * (i % 4)), long * .2, 1.3, VERT, i + g)
    pose_(o, d, M)
def pendue_(o, x, y, bas, r, h, g, tons, n=8, long=.45):
    """Pot pendu : la corde est toujours d'aplomb."""
    d = Objet("t"); q = Objet("t"); z = pot(q, r, h, tons, g, False) + bas; pose_(d, q, TR(0, 0, bas)); noeud = bas + h + .34
    for k in range(3): a = k * 2.094 + g; e = Vector((math.cos(a), math.sin(a), 0)); d.tube([e * r * .7 + Vector((0, 0, bas)), e * r * 1.05 + Vector((0, 0, bas + h * .95)), Vector((0, 0, noeud))], .005, "PapierJauni", 5)
    d.tube([(0, 0, noeud), (0, 0, 2.595)], .006, "PapierJauni", 5)
    for k in range(n): a = k * 2.4 + g; e = Vector((math.cos(a), math.sin(a), 0)); L = long * (.5 + .5 * ((k * 3) % 4) / 3); liane(d, [e * r * .3 + Vector((0, 0, z)), e * r * .95 + Vector((0, 0, z + .06)), e * r * 1.4 + Vector((0, 0, z - .03)), e * r * 1.5 + Vector((0, 0, z - L * .5)), e * r * 1.4 + Vector((0, 0, z - L))], VERT, k + g, .08, .06, "Feuille1")
    pose_(o, d, TR(x, y, 0))
def lampe_(o, x, y, z, tons):
    o.tube([(x, y, 2.59), (x, y, z + .2)], .008, "PlastiqueNoir", 6); couche(o, TR(x, y, 2.575), [(0, .001), (0, .05), (.02, .05)], ("Laiton",) * 3)
    couche(o, TR(x, y, z), [(0, .235), (.012, .24), (.09, .15), (.16, .06), (.21, .045), (.215, .001)], tons, 3, .015, 14); couche(o, TR(x, y, z), [(.01, .225), (.085, .14), (.12, .001)], ("LampeClaire", "LampePapier", "LampeClaire"), 4, 0, 14)
    couche(o, TR(x, y, z), [(-.035, .001), (-.02, .032), (.02, .04), (.05, .02)], ("LampeClaire",) * 3, 2, 0, 9)

# ---------- La pièce ----------
def nappe_(o, x1, y1, x2, y2, pas, coul, dz=0):
    nx, ny = max(1, round((x2 - x1) / pas)), max(1, round((y2 - y1) / pas)); som, F = [], []
    for i in range(nx):
        for j in range(ny):
            j_ = .004; a, b, c, d = x1 + (x2 - x1) * i / nx + j_, x1 + (x2 - x1) * (i + 1) / nx - j_, y1 + (y2 - y1) * j / ny + j_, y1 + (y2 - y1) * (j + 1) / ny - j_
            k = len(som); som += [Vector((u, v, s(u, v) + dz)) for u, v in ((a, c), (b, c), (b, d), (a, d))]; F.append((coul(i, j), (k, k + 1, k + 2, k + 3)))
    maille(o, som, F)
    maille(o, [Vector((x1 + (x2 - x1) * i / 20, y1 + (y2 - y1) * j / 20, s(x1 + (x2 - x1) * i / 20, y1 + (y2 - y1) * j / 20) + dz - .004)) for j in range(21) for i in range(21)], [("JointClair", (j * 21 + i, j * 21 + i + 1, j * 21 + i + 22, j * 21 + i + 21)) for j in range(20) for i in range(20)])
def paroi(o, P, a, b, z1, z2, tons, pas=.4, g=0):
    """Mur à facettes ; P(u, h) donne le point."""
    if b - a < .02 or z2 - z1 < .02: return
    nx, nz = max(1, round((b - a) / pas)), max(1, round((z2 - z1) / pas))
    def q(i, j):
        u, h = a + (b - a) * i / nx, z1 + (z2 - z1) * j / nz
        if 0 < i < nx: u += pas * .7 * perlin(Vector((u * 3, h * 3, g)))
        if 0 < j < nz: h += pas * .7 * perlin(Vector((u * 3, h * 3, g + 9)))
        return P(u, h)
    grille(o, lambda i, j: q(i, j), nx, nz, tons, 1.7, g, double=True)
COTES = ((lambda u, h: Vector((u, 0, h)), 0, 9, ()), (lambda u, h: Vector((u, 5, h)), 0, 9, ((6.7, 8.1, 1.55),)), (lambda u, h: Vector((0, u, h)), 0, 5, ()), (lambda u, h: Vector((9, u, h)), 0, 5, ((1.4, 2.6, 1.7),)))
def boite_mur(o, k, u1, u2, z1, z2, e, mat, bi=.004):
    """Barre droite contre le mur k, épaisseur e vers la pièce."""
    if u2 - u1 < .01: return
    if k == 0: o.boite(u1, 0, z1, u2, e, z2, mat, bi)
    if k == 1: o.boite(u1, 5 - e, z1, u2, 5, z2, mat, bi)
    if k == 2: o.boite(0, u1, z1, e, u2, z2, mat, bi)
    if k == 3: o.boite(9 - e, u1, z1, 9, u2, z2, mat, bi)
def morceaux(k):
    _, a, b, T = COTES[k]; r = []; p = a
    for x1, x2, h in T: r.append((p, x1)); p = x2
    return r + [(p, b)]
def piece(o, B):
    haut = trio("PierreParis2") if B else trio("MurRose") if False else trio("PlaidOmbre") if False else trio("PapierJauni")
    if B: haut = ("BriqueParis", "BriqueParis", "BriqueParisClr")
    for k, (P, a, b, T) in enumerate(COTES):
        for u1, u2 in morceaux(k): paroi(o, P, u1, u2, -1.3, 2.6, haut, .45, k * 3 + B)
        for x1, x2, h in T:
            paroi(o, P, x1, x2, h, 2.6, haut, .45, k + 7)
            C = "Volet" if not B else "BoisFonce"
            boite_mur(o, k, x1 - .1, x1, -1.3, h + .1, .05, C); boite_mur(o, k, x2, x2 + .1, -1.3, h + .1, .05, C); boite_mur(o, k, x1 - .13, x2 + .13, h, h + .12, .065, C)
        for u1, u2 in morceaux(k):
            u1 += .1 * (u1 > a); u2 -= .1 * (u2 < b); L = u2 - u1
            if B:  # lambris de planches couchées, toutes de niveau
                for i in range(13): boite_mur(o, k, u1, u2, -1.31 + i * .17 + .003, -1.31 + (i + 1) * .17 - .003, .018 + .004 * (i % 2), ("BoisClair", "BoisClairOmb", "BoisClairClr", "BoisClair")[(i * 3 + k) % 4], .002)
                boite_mur(o, k, u1, u2, .9, .945, .045, "BoisFonce")
            else:  # carreaux de métro, rangs de niveau, coupés par le sol
                w = .3; m = max(1, round(L / w)); boite_mur(o, k, u1, u2, -1.3, 1.0, .006, "JointClair", 0)
                for i in range(15):
                    z = -1.25 + i * .15
                    for j in range(m + 1):
                        c = max(u1, u1 + (j - .5 * (i % 2)) * L / m) + .004; d = min(u2, u1 + (j + 1 - .5 * (i % 2)) * L / m) - .004; t = "CarreauMurSauge" if i in (13,) else "CarreauMurCreme"
                        if d - c > .03: boite_mur(o, k, c, d, z + .004, z + .146, .012, t + ("", "Omb", "Clr", "")[int(4 * abs(perlin(Vector((i * 1.3, j * 1.7, k + .5))) * 1.6)) % 4], 0)
                boite_mur(o, k, u1, u2, 1.0, 1.04, .035, "Volet")
    if B: nappe_(o, 0, 0, 9, 5.15, .25, lambda i, j: ("TerreCuite", "TerreCuiteOmb", "TerreCuiteClr", "TerreSombre", "TerreCuite")[(i * 7 + j * 3 + i * j) % 5])
    else: nappe_(o, 0, 0, 9, 5.15, .333, lambda i, j: (("CarreauMurCreme", "CarreauMurCremeClr") if (i + j) % 2 else ("CarreauMurSauge", "CarreauMurSaugeOmb"))[(i * 5 + j * 3) % 4 == 0])
    grille(o, lambda i, j: Vector((9 * i / 14, 5 * j / 8, 2.6)), 14, 8, trio("Plaid") if not B else ("PierreParis1", "PierreParis1", "PierreParis1Clr"), 1.2, 4)
    if B:
        for x in (1.5, 3.7, 5.9, 8.1): planche(o, x - .06, 0, 2.47, x + .06, 5, 2.6, "BoisFonce", x, .01, .5)
def porte(o, B):
    """Porte du hall : elle est droite, le sol non. Le jour s'ouvre en biais dessous."""
    z = s(9, 1.4) + .008; C = "BoisFonce" if B else "Volet"; o.boite(9.0, 1.38, z, 9.045, 2.62, 1.72, C, .006)
    for a, b, c, d in ((1.55, 1.95, z + .15, .4), (2.05, 2.45, z + .15, .4), (1.55, 1.95, .55, 1.5), (2.05, 2.45, .55, 1.5)): o.boite(8.985, a, c, 9.0, b, d, C + "Clr", .012)
    o.boite(8.95, 2.46, .42, 9.0, 2.5, .58, "Laiton", .006); o.boite(9.12, 1.3, -1.0, 9.14, 2.7, -.1, "LampeFroide", 0)
def filet(o, pts, l, g):
    """Eau qui a coulé vers le point bas, posée sur le sol."""
    K = courbe([Vector((*p, 0)) for p in pts], .08); som = []
    for i, p in enumerate(K):
        d = (K[min(i + 1, len(K) - 1)] - K[max(i - 1, 0)]).normalized(); c = Vector((-d.y, d.x, 0)); w = l * min(1, i / 6 + .15) * (.45 + .6 * i / len(K) + .7 * perlin(Vector((i * .4, g, 0)))); p = p + c * .06 * perlin(Vector((i * .25, g, 4)))
        for q in (p + c * w, p - c * w): som.append(Vector((q.x, q.y, s(q.x, q.y) + .006)))
    maille(o, som, [(MOUILLE, (i * 2 + 1, i * 2 + 3, i * 2 + 2, i * 2)) for i in range(len(K) - 1)])
def mare(o, cx, cy, rx, ry, g, n=26):
    P = lambda x, y: Vector((min(x, 8.97), min(y, 4.97), s(min(x, 8.97), min(y, 4.97)) + .007)); som = [P(cx, cy)]
    for r in (.5, 1):
        for k in range(n): a = 2 * math.pi * k / n; e = r * (1 + .4 * perlin(Vector((math.cos(a) * 1.3, math.sin(a) * 1.3, g)))); som.append(P(cx + rx * e * math.cos(a), cy + ry * e * math.sin(a)))
    maille(o, som, [(MOUILLE, (0, 1 + k, 1 + (k + 1) % n)) for k in range(n)] + [(MOUILLE, (1 + k, 1 + n + k, 1 + n + (k + 1) % n, 1 + (k + 1) % n)) for k in range(n)])
def roule(o, x, y, r, h, tons, g, tour):
    """Pot couché, arrêté par le mur, avec sa terre."""
    d = Objet("t"); pot(d, r, h, tons, g, False); pose_(o, d, Matrix.Translation((x, y, s(x, y) + r * .97)) @ Matrix.Rotation(math.radians(tour), 4, "Z") @ Matrix.Rotation(math.radians(97), 4, "Y"))
def enseigne(o, y, z, B):
    """La tulipe du tampon d'Hélène, sur un disque de bois pendu d'aplomb."""
    r = .42; x = .09; d = Objet("t"); couche(d, Matrix(), [(0, .001), (0, r), (.03, r), (.032, .001)], trio("Papier") if not B else trio("BoisClair"), 3, .004, 24); couche(d, Matrix(), [(-.004, r), (.0, r * 1.05), (.034, r * 1.05), (.036, r * .97)], ("Volet",) * 3 if not B else ("BoisFonce",) * 3, 3, .004, 24)
    t = tulipe(); L = [Vector((v.co.x * r * .82, v.co.y * r * .82, .038)) for v in t.bm.verts]; t.bm.verts.index_update(); maille(d, L, [(ENCRE, tuple(v.index for v in f.verts)) for f in t.bm.faces])
    pose_(o, d, Matrix.Translation((x, y, z)) @ Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0))).to_4x4())
    for k in (-.3, .3): o.tube([(x + .015, y + k, z + .3), (x + .015, y + k, 2.6)], .006, "PapierJauni", 5)

# ---------- Les meubles ----------
def comptoir(o, B):
    """Repère du meuble : centre au sol, 1 × 1,6 × 0,9."""
    C = "BoisClair" if B else "VertSauge"
    for a, b, c, e in ((-.46, -.76, .46, -.72), (-.46, .72, .46, .76), (.42, -.72, .46, .72)): mou(o, a, b, .0, c, e, .85, .006, trio(C), 3, bosse=.002, pas=.16)
    for y in (-.45, 0, .45): mou(o, .46, y - .19, .1, .475, y + .19, .75, .006, trio(C), 8 + y, bosse=.002, pas=.15)
    planche(o, -.5, -.8, .85, .5, .8, .9, "BoisFonce" if not B else "Zinc", 5, .008, .16)
    # rouleau de papier kraft, ciseaux posés, ruban, vase de tulipes
    d = Objet("t"); couche(d, Matrix(), [(-.24, .001), (-.24, .045), (.24, .045), (.24, .001)], trio("Carton"), 2, .01, 10); pose_(o, d, TR(-.25, -.35, .947) @ Matrix.Rotation(math.pi / 2, 4, "X")); mou(o, -.21, -.58, .901, .22, -.12, .905, .001, trio("Carton"), 4, bosse=.001, pas=.09)
    for k, m in enumerate(("FilRouge", "EncreFleur", "Papier")): couche(o, TR(.32, .02 + k * .1, .9), [(0, .001), (0, .04), (.03, .04), (.03, .015), (.02, .001)], trio(m), k, .01, 10)
    vase(o, aplomb(o, 1.0, 3.6, .05, .5, .9, .06, 5) if B else TR(.05, .5, .9), 5, ROSE)
def vase(o, M, g, tons, haut=.36):
    d = Objet("t"); couche(d, Matrix(), [(0, .001), (0, .06), (.06, .082), (.15, .06), (.19, .05), (.21, .062), (.205, .054), (.17, .001)], trio("BleuEmail"), g, .02, 11); bouquet(d, 0, 0, .15, .07, haut, 9, tons, g, "tulipe", 1.25); pose_(o, d, M)
def presentoir(o, B):
    """Cache basse, 2,2 × 0,9 : gradins fermés, seaux de fleurs dessus."""
    if B:
        for i in range(4):  # caisses de marché empilées
            for z, dy in ((0, 0), (.36, .02)):
                x = -1.1 + i * .55
                for h in (0, .12, .24):
                    for y in (-.45 + dy, .43 - dy): planche(o, x + .01, y, z + h + .005, x + .54, y + .02, z + h + .105, "BoisClair", i + h * 9 + z, .004, .2)
                    if i in (0, 3): u = -1.1 if i == 0 else 1.08; planche(o, u, -.43 + dy, z + h + .005, u + .02, .43 - dy, z + h + .105, "BoisClair", i + h * 7, .004, .2)
                for u in (x + .03, x + .5):
                    for y in (-.43 + dy, .4 - dy): o.boite(u, y, z, u + .03, y + .03, z + .35, "BoisClairOmb", .003)
        o.boite(-1.07, -.42, .66, 1.07, .42, .69, "BoisClairOmb", .003); H_ = [(x, y, .69) for x in (-.82, -.28, .28, .82) for y in (-.2, .22)]
    else:
        for y1, y2, h in ((-.45, .02, .5), (.02, .45, .76)): mou(o, -1.1, y1, 0, 1.1, y2, h, .008, trio("VertSauge"), h * 9, bosse=.003, pas=.2); planche(o, -1.12, y1 - .015, h, 1.12, y2 + (.015 if h > .6 else 0), h + .03, "BoisFonce", h, .006, .25)
        H_ = [(x, y, h) for y, h in ((-.22, .53), (.24, .79)) for x in (-.82, -.28, .28, .82)]
    for k, (x, y, z) in enumerate(H_): seau_fleuri(o, aplomb(o, 3.6, 3.0, x, y, z, .097, k) if B and k in (1, 4, 6) else TR(x, y, z), .13, .24, k + 2, .26 if z > .6 else .32, 10)
def etagere_(o, B):
    """Étagère de 2,2 × 0,36 × 1,75, dos au mur Y = 0."""
    C = "BoisClair" if B else "VertSauge"
    for x in (-1.1, 1.06): planche(o, x, .03, 0, x + .04, .39, 1.75, C, x + 4, .005, .3)
    for x in (-.02,): planche(o, x, .03, .05, x + .03, .05, 1.75, C, 3, .004, .3)
    Z = (.08, .5, .92, 1.34, 1.72)
    for z in Z: planche(o, -1.06, .03, z, 1.06, .39, z + .03, C, z * 7, .005, .25)
    g = 0; HH = random.Random(4)
    for i, z in enumerate(Z[:-1]):
        n = 5
        for k in range(n):
            # B : tout a glissé vers le bout bas (+X)
            x = (.95 - (n - 1 - k) * .235 if B else -.86 + k * .43); g += 1; T = (TERRE, ("BleuEmail", "BleuSombre", "BleuClair"), ("CremeEmail", "MokaSale", "ToucheClaire"), trio("OrangeEmail"))[g * 3 % 4]
            if g % 4 == 0: seau_fleuri(o, TR(x, .21, z + .03), .085, .15, g, .17, 7)
            elif g % 4 == 2: couche(o, TR(x, .21, z + .03), [(0, .001), (0, .055), (.08, .075), (.17, .05), (.22, .035), (.24, .045), (.22, .001)], T, g, .02, 11)
            else: verdure(o, TR(x, .21, z + .03), .08, .12, g, T, 9, .13)
def gradin(o, n, B):
    """Banc bas le long du mur Y = 5, avec ses seaux."""
    planche(o, -1.0, -.2, .3, 1.0, .2, .335, "BoisClair" if B else "BoisFonce", 3, .006, .25)
    for x in (-.9, .86): planche(o, x, -.18, 0, x + .04, .18, .3, "BoisClair" if B else "BoisFonce", x, .005, .2)
    for k in range(4): x = -.72 + k * .48 + (.1 if B else 0); seau_fleuri(o, aplomb(o, 5.2, 4.72, x, 0, .335, .104, k + 9) if B and k != 1 else TR(x, 0, .335), .14, .27, k * 5 + 1 + B, .36, 11)
def droit(o, f, x, y, tour, coins):
    """Pose un meuble de niveau : son point haut touche le sol, le reste est calé."""
    z = max(s(x + a, y + b) for a, b in coins); d = Objet("t"); f(d); pose_(o, d, TR(x, y, z, tour)); [cale(o, x + a, y + b, z, k) for k, (a, b) in enumerate(coins) if z - s(x + a, y + b) > .012]
def penche(o, f, x, y, tour): d = Objet("t"); f(d); pose_(o, d, pente(x, y) @ Matrix.Rotation(math.radians(tour), 4, "Z"))
def coins(a, b): return ((-a, -b), (a, -b), (a, b), (-a, b))

def boutique(o, B):
    piece(o, B); porte(o, B); enseigne(o, 3.9, 1.72, B)
    M = ((lambda q: comptoir(q, B), 1.0, 3.6, 0, coins(.4, .7)), (lambda q: presentoir(q, B), 3.6, 3.0, 0, coins(1.0, .38)), (lambda q: gradin(q, 4, B), 5.2, 4.72, 0, coins(.88, .14)))
    for f, x, y, t, c in M: droit(o, f, x, y, t, c) if not B else penche(o, f, x, y, t)
    if B: penche(o, lambda q: etagere_(q, B), 6.6, .03, 0)
    else: droit(o, lambda q: etagere_(q, B), 6.6, .03, 0, ((-1.04, .3), (0, .3), (1.04, .3)))
    # l'eau et les pots vont au point bas : le coin du kiosque
    filet(o, [(5.75, 4.62), (6.1, 4.42), (6.6, 4.33), (7.4, 4.45), (8.5, 4.7)], .06, 3); mare(o, 8.55, 4.55, .5, .42, 2)
    roule(o, 8.62, 4.6, .13, .22, TERRE, 5, 215); roule(o, 8.3, 4.78, .09, .15, ("BleuEmail", "BleuSombre", "BleuClair"), 7, 260)
    if B:
        roule(o, 8.72, 4.2, .1, .17, TERRE, 9, 190)
        for k, x in enumerate((2.3, 3.6, 4.9, 6.2)): pendue_(o, x, 4.5, 1.5, .12, .17, k + 3, (TERRE, ("CremeEmail", "MokaSale", "ToucheClaire"), ("BleuEmail", "BleuSombre", "BleuClair"), TERRE)[k], 8, .5)
        lampe_(o, 1.2, 2.9, 1.9, trio("OrangeEmail")); lampe_(o, 4.4, 1.9, 1.9, trio("OrangeEmail")); lampe_(o, 7.4, 3.0, 1.75, trio("OrangeEmail"))
        verdure(o, pente(8.55, .6), .2, .34, 3, TERRE, 15, .5)
    else:
        for x, z in ((1.0, 1.95), (3.6, 1.85), (6.4, 1.7)): lampe_(o, x, 2.9 if x > 2 else 3.6, z, trio("Volet"))
        droit(o, lambda q: verdure(q, Matrix(), .2, .34, 3, ("CremeEmail", "MokaSale", "ToucheClaire"), 15, .5), 8.5, .6, 0, coins(.12, .12))

def place(o):
    """La place, juste pour situer : sol en cuvette et volume du kiosque, pas encore dessinés."""
    nappe_(o, 3, 5.15, 18, 12, .6, lambda i, j: ("GalSol", "GalSolOmb", "GalSolClr", "GalSol")[(i * 5 + j * 3 + i * j) % 4])
    nappe_(o, 9.2, 0, 14, 5.15, .6, lambda i, j: ("GalSol", "GalSolOmb")[(i + j) % 2])
    for a in ((3, 12, 18.1, 12.1), (18, 5, 18.1, 12), (14, 0, 14.1, 5.1), (2.9, 5.2, 3, 12)): o.boite(*a[:2], -1.8, *a[2:], 4.5, "BetonSombre", 0)
    o.boite(3, 5, 4.5, 18, 12, 4.6, "BetonSombre", 0)
    z = s(KX, KY) - .02; o.boite(10.5, 7.4, z, 13.5, 9.6, z + 1.0, "Volet", .02); o.boite(10.6, 7.5, z + 1.0, 13.4, 9.5, z + 2.1, "VoletClr", .01); o.boite(10.3, 7.2, z + 2.1, 13.7, 9.8, z + 2.3, "VoletOmb", .02)
    for x in (10.52, 11.5, 12.5, 13.42): o.boite(x, 7.42, z + 1, x + .06, 7.5, z + 2.1, "Volet", .004)
    for y in (7.42, 8.45, 9.5): o.boite(10.52, y, z + 1, 10.6, y + .06, z + 2.1, "Volet", .004)
