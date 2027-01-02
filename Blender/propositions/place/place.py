"""La place de la galerie marchande et son kiosque (plan B, X 6-18, Y 5-12, Y = le Z du plan). Z la hauteur.
Le sol est la même cuvette que dans la boutique. Murs, balustrade, toit et lampes sont droits ; seul le kiosque penche.
A : le passage (pierre, verrière de fer, kiosque à journaux). B : la halle (brique, charpente, stores rayés, kiosque de bois)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fleuriste"))
import fleuriste as F_
from fleuriste import *
def couleur(nom, hexa, br=0, lum=0):
    """Couleur neuve. Celles du choix A sont maintenant dans couleurs.txt : on ne les refait pas."""
    if nom in matieres: return
    lin = [(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4) for c in (int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5))]
    m = bpy.data.materials.new(nom); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    p.inputs["Base Color"].default_value = (*lin, 1); p.inputs["Roughness"].default_value = 1 - br; p.inputs["Emission Color"].default_value = (*lin, 1); p.inputs["Emission Strength"].default_value = lum; matieres[nom] = m
for n, h, b in (("VertKiosque", "#2f6650", .3), ("VertKiosqueOmb", "#285845", .3), ("VertKiosqueClr", "#38755d", .3), ("FerNuit", "#2a3448", .3), ("StoreRouge", "#b5483a", 0), ("StoreRougeOmb", "#a03f34", 0), ("StoreCreme", "#eadcc2", 0), ("StoreCremeOmb", "#d8c9ae", 0)): couleur(n, h, b)
XA, XB, YA, YB = 6.0, 18.0, 5.15, 12.0
ETAGE, HAUT = 3.0, 5.5     # sol de la mezzanine, naissance du toit
MURS = ((XA, XB, ((6.7, 8.1, 1.55), (9.8, 13.2, 1.55), (15.4, 16.8, 1.55))), (XA, XB, ((8, 9.4, 1.55), (14.6, 16, 1.55))), (YA, YB, ((7.9, 9.3, 1.55),)), (YA, YB, ((9.2, 10.4, 1.55),)))
FACE = ("+Y", "-Y", "+X", "-X")
FERMES = (6.14, 9.6, 14.4, 17.86)  # colonnes et fermes du toit : jamais devant une porte
def P(k, u, d, h): return Vector(((u, YA + d, h), (u, YB - d, h), (XA + d, u, h), (XB - d, u, h))[k])
def B_(o, k, u1, u2, d1, d2, z1, z2, m, bi=.006):
    a, b = P(k, u1, d1, z1), P(k, u2, d2, z2); o.boite(min(a.x, b.x), min(a.y, b.y), z1, max(a.x, b.x), max(a.y, b.y), z2, m, bi)
def pleins(k):
    a, b, T = MURS[k]; r = []; p = a
    for u1, u2, h in T: r.append((p, u1)); p = u2
    return r + [(p, b)]
def mots(o, k, t, u, d, z, h, m): p = P(k, u, d, z); o.texte(t, p.x, p.y, p.z, h, m, FACE[k])

def toile(o, L, F, m):
    """Feuille vue des deux côtés : l'envers est écarté de 2 mm, sinon les deux se battent à l'image."""
    som, T = [], []   # tout d'un coup : bien plus rapide que face par face
    for f in F:
        N = (L[f[1]] - L[f[0]]).cross(L[f[2]] - L[f[0]]).normalized() * .001; K = [L[i] for i in f]
        for q in ([k + N for k in K], [k - N for k in K][::-1]): T.append((m, tuple(range(len(som), len(som) + len(q))))); som += q
    maille(o, som, T)

# ---------- Sol ----------
PLACE = (XA, YA, XB, YB)
def coupe(L, R_=PLACE):
    """Garde le morceau d'une dalle qui est dans ce rectangle, la place par défaut."""
    for ax, lim, sg in ((0, R_[0], 1), (0, R_[2], -1), (1, R_[1], 1), (1, R_[3], -1)):
        R = []
        for i, p in enumerate(L):
            q = L[i - 1]; dp, dq = (p[ax] - lim) * sg, (q[ax] - lim) * sg
            if dp * dq < 0: t = dq / (dq - dp); R.append((q[0] + (p[0] - q[0]) * t, q[1] + (p[1] - q[1]) * t))
            if dp >= 0: R.append(p)
        L = R
        if len(L) < 3: return []
    return L
def lit(o, m, dz=.02, R_=PLACE):
    xa, ya, xb, yb = R_; n1, n2 = round((xb - xa) * 4), round((yb - ya) * 4); X = lambda i: xa + (xb - xa) * i / n1; Y = lambda j: ya + (yb - ya) * j / n2
    maille(o, [Vector((X(i), Y(j), s(X(i), Y(j)) - dz)) for j in range(n2 + 1) for i in range(n1 + 1)], [(m, (j * (n1 + 1) + i, j * (n1 + 1) + i + 1, (j + 1) * (n1 + 1) + i + 1, (j + 1) * (n1 + 1) + i)) for j in range(n2) for i in range(n1)])
def dalle(o, L, m, R_=PLACE):
    L = coupe(L, R_)
    if len(L) < 3: return
    c = (sum(p[0] for p in L) / len(L), sum(p[1] for p in L) / len(L)); L = [Vector((*p, s(*p))) for p in L]
    if (L[1] - L[0]).cross(L[2] - L[0]).z < 0: L.reverse()
    maille(o, [Vector((*c, s(*c)))] + L, [(m, (0, i + 1, (i + 1) % len(L) + 1)) for i in range(len(L))])
def sol_ronds(o, R_=PLACE):
    """Pavés en cercles autour du kiosque : chaque cercle est une ligne de niveau, le creux se lit d'un coup."""
    lit(o, "JointPave", R_=R_); r = 0; k = 0
    while r < (8 if R_ == PLACE else 9.4):
        e = .2 if k % 4 == 3 else .38; n = max(6, round(2 * math.pi * (r + e / 2) / (.42 if e > .3 else .3))); j = .009
        for i in range(n):
            a, b = 2 * math.pi * (i + .5 * (k % 2)) / n, 2 * math.pi * (i + 1 + .5 * (k % 2)) / n; t = j / max(r, .3); q = perlin(Vector((i * 1.7, k * 2.3, 4)))
            L = [(KX + R * math.cos(A), KY + R * math.sin(A)) for R, A in ((r + j, a + t), (r + e - j, a + t), (r + e - j, b - t), (r + j, b - t))]
            T = trio("BleuSombre") if e < .3 else trio("PierreParis1") if k % 8 < 4 else trio("PierreParis3"); dalle(o, L, T[0 if abs(q) < .14 else 1 if q < 0 else 2], R_)
        r += e; k += 1
def sol_damier(o):
    """Grand damier : ses lignes droites plongent vers le kiosque."""
    lit(o, "JointClair"); c = .5; j = .006
    for i in range(24):
        for k in range(14):
            x, y = XA + i * c, YB - (k + 1) * c; q = perlin(Vector((i * 1.7, k * 2.3, 4))); T = trio("PierreClaire") if (i + k) % 2 else ("BriqueParis", "BriqueParisOmb", "BriqueParisClr")
            dalle(o, [(x + j, y + j), (x + c - j, y + j), (x + c - j, y + c - j), (x + j, y + c - j)], T[0 if abs(q) < .14 else 1 if q < 0 else 2])

# ---------- Les pièces derrière les portes : du noir, pas encore dessinées ----------
def derriere(o, hall=False, faits=(), tremie=None):
    """hall : vrai quand le hall est dessiné, on n'y met plus de noir. faits : les (mur, début) des portes dont la pièce est dessinée."""
    def tr(k, u1, u2, prof, h, m):
        L = [P(k, u, d, z) for u, d, z in ((u1, -.02, -1.4), (u1, -prof, -1.4), (u2, -prof, -1.4), (u2, -.02, -1.4), (u1, -.02, h), (u1, -prof, h), (u2, -prof, h), (u2, -.02, h))]
        toile(o, L, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (4, 5, 6, 7)], m); n = 6
        g = [P(k, u1 + (u2 - u1) * i / n, -prof * j / n, 0) for j in range(n + 1) for i in range(n + 1)]; g = [Vector((p.x, p.y, s(p.x, p.y))) for p in g]; toile(o, g, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], "BetonSombre")
    for k in range(4):
        for u1, u2, h in MURS[k][2]:
            if k == 0 and (u1 < 7 or hall and u1 < 10) or (k, u1) in faits: continue
            tr(k, u1 - .5, u2 + .5, 4.6 if u2 - u1 > 2 else 2.2, 2.55, "VilleSol")
    if not hall:
        for x in (10.62, 11.56): o.boite(x, .56, -.75, x + .84, .6, 1.5, "VilleVitre", 0)  # la porte de la rue, au fond du hall
    # l'étage n'est qu'esquissé : plancher, murs du fond, plafond sombre
    # tremie : le trou de l'escalier 2 dans le plancher ; l'escalier 1 dessine le sien, au-delà de Y 14
    t = tremie; sols = ((0, 0, 24, YA),) if not t else ((0, 0, t[0], YA), (t[2], 0, 24, YA), (t[0], t[3], t[2], YA), (t[0], 0, t[2], t[1]))
    for a in sols + ((0, YB, 24, 14), (0, YA, XA, YB), (XB, YA, 20, YB)): o.boite(a[0], a[1], ETAGE - .3, a[2], a[3], ETAGE, "BoisFonce", 0)
    for a in ((0, 0, 24, YA), (0, YB, 24, 14), (0, YA, XA, YB), (XB, YA, 20, YB)): o.boite(a[0], a[1], HAUT + .02, a[2], a[3], HAUT + .1, "BetonSombre", 0)
    for a in ((7 if t else 0, 14, 24, 14.1), (-.1, 0, 0, 14), (0, -.1, 24, 0)) + (((20, 0, 20.1, 14),) if not t else ((20, 5, 20.1, 12), (20, 5, 24, 5.1), (20, 11.9, 24, 12), (24, 0, 24.1, 14))): o.boite(a[0], a[1], ETAGE, a[2], a[3], HAUT + .1, "BetonSombre", 0)
    for x in (8.2, 11.4, 15.4): o.boite(x, 13.95, ETAGE, x + 1.2, 14, ETAGE + 2.1, "VilleVitre", .01)

# ---------- Communs ----------
def lanterne(o, k, u, z, m):
    """Applique : bras de fer, verre à pans."""
    a = P(k, u, .16, z + .22); b = P(k, u, .42, z + .26); o.tube([a, (a + b) / 2 + Vector((0, 0, .1)), b, b - Vector((0, 0, .06))], .014, m, 5); p = P(k, u, .42, z)
    couche(o, Matrix.Translation(p), [(-.16, .001), (-.15, .05), (-.13, .055)], (m,) * 3, 1, 0, 6); couche(o, Matrix.Translation(p), [(-.13, .05), (.1, .095), (.1, .001)], ("LampeClaire", "LampePapier", "LampeClaire"), 1, 0, 6); couche(o, Matrix.Translation(p), [(.1, .11), (.17, .05), (.22, .012), (.22, .001)], (m,) * 3, 1, 0, 6)
def flaque(o, a, r1, r2, g):
    """L'eau s'est arrêtée au pied du kiosque."""
    cx, cy = KX + 1.75 * math.cos(a), KY + 1.45 * math.sin(a); n = 22; L = [Vector((cx, cy, 0))]
    for i in range(n): t = 2 * math.pi * i / n; e = 1 + .5 * perlin(Vector((math.cos(t) * 1.4, math.sin(t) * 1.4, g))); L.append(Vector((cx + r1 * e * math.cos(t), cy + r2 * e * math.sin(t), 0)))
    for v in L: v.z = s(v.x, v.y) + .009
    maille(o, L, [(F_.MOUILLE, (0, i + 1, (i + 1) % n + 1)) for i in range(n)])
def ballon(o, x, y, r, T, g):
    couche(o, Matrix.Translation((x, y, s(x, y) + r)) @ Matrix.Rotation(g, 4, "X") @ Matrix.Rotation(g * 1.7, 4, "Y"), [(-r, .001)] + [(-r * math.cos(math.pi * i / 7), r * math.sin(math.pi * i / 7)) for i in range(1, 7)] + [(r, .001)], T, g, .01, 12)
def bac(o, x, y, B, g):
    d = Objet("t"); C = trio("BoisClair") if B else trio("Zinc"); mou(d, -.24, -.24, 0, .24, .24, .42, .012, C, g, bosse=.004, pas=.14); d.boite(-.215, -.215, .4, .215, .215, .425, "Terreau", .004)
    for i in range(16): a = i * 2.4; e = Vector((math.cos(a), math.sin(a), 0)); feuille(d, e * .1 + Vector((0, 0, .42)), e * .5 + Vector((0, 0, 1.1 - .5 * (i % 3) / 2)), .55 * (.8 + .1 * (i % 4)), .1, 1.2, VERT, i + g)
    pose_(o, d, pente(x, y))
def penche_kiosque(o, f):
    """Le kiosque s'enfonce d'un côté : 5 degrés. Son socle descend sous le sol, rien ne flotte."""
    d = Objet("t"); f(d); u = Vector((-.8, .6, 0)); ax = Vector((0, 0, 1)).cross(u); pose_(o, d, Matrix.Translation((KX, KY, s(KX, KY) - .06)) @ Matrix.Rotation(math.radians(5), 4, ax))

# ---------- A : le passage ----------
def octo_(a, b, c): return [(-a, -b + c), (-a + c, -b), (a - c, -b), (a, -b + c), (a, b - c), (a - c, b), (-a + c, b), (-a, b - c)]
def etages(o, T, tons, g, pas=.35):
    """Volume à huit pans, étage par étage : (z, demi-largeur, demi-profondeur, pan coupé)."""
    A = [[Vector((x, y, z)) for x, y in octo_(a, b, c)] for z, a, b, c in T]
    for L, M in zip(A, A[1:]):
        for i in range(8):
            p, q, r, t = L[i], L[(i + 1) % 8], M[(i + 1) % 8], M[i]; n = max(1, round((q - p).length / pas)); m = max(1, round((t - p).length / pas))
            grille(o, lambda x, y: (p.lerp(q, x / n)).lerp(t.lerp(r, x / n), y / m), n, m, tons, 2.2, g + i, double=False)
    maille(o, A[-1], [(tons[0], tuple(range(8)))])
def kiosque_a(o):
    V_ = trio("VertKiosque"); etages(o, [(-.6, 1.5, 1.1, .42), (.28, 1.5, 1.1, .42), (.32, 1.44, 1.04, .4), (2.12, 1.44, 1.04, .4)], V_, 1)
    etages(o, [(2.12, 1.62, 1.22, .45), (2.5, 1.62, 1.22, .45), (2.5, 1.74, 1.34, .48), (2.62, 1.74, 1.34, .48)], V_, 5)
    for z, a, b, c in ((2.12, 1.62, 1.22, .45), (2.5, 1.74, 1.34, .48)): maille(o, [Vector((x, y, z)) for x, y in octo_(a, b, c)], [("VertKiosqueOmb", tuple(range(7, -1, -1)))])  # dessous du bandeau et du toit, sinon on voit à travers
    D = [(2.62 + .8 * math.sin(t), .12 + 1.42 * math.cos(t), .1 + 1.04 * math.cos(t), .05 + .4 * math.cos(t)) for t in [math.pi / 2 * i / 6 for i in range(7)]]; etages(o, D, trio("Zinc"), 9)
    couche(o, Matrix(), [(3.4, .16), (3.47, .2), (3.52, .1), (3.6, .11), (3.68, .05), (3.95, .008), (3.95, .001)], trio("Laiton"), 2, .01, 8)
    for i, (x, y) in enumerate(octo_(1.62, 1.22, .45)):  # arêtes du dôme et colonnettes
        k = octo_(1.44, 1.04, .4)[i]; o.tube([(k[0], k[1], .32), (k[0], k[1], 2.12)], .035, "VertKiosqueClr", 6); o.tube([Vector((*octo_(a, b, c)[i], z)) for z, a, b, c in D], .022, "ZincOmb", 5)
    for sy in (-1, 1):
        for x1, x2 in ((-1.0, -.03), (.03, 1.0)):
            for i in range(11): z = .92 + i * .1; o.boite(x1, sy * 1.055 - .018, z, x2, sy * 1.055 + .018, z + .088, "VertKiosqueOmb" if i % 2 else "VertKiosqueClr", .01)
            o.boite(x1, sy * 1.06 - .03, .42, x2, sy * 1.06 + .03, .8, "VertKiosque", .02)
        o.boite(-1.06, sy * 1.13 - .11, .82, 1.06, sy * 1.13 + .11, .88, "BoisFonce", .01)
        o.texte("JOURNAUX", 0, sy * 1.236, 2.3, .22, "LampePapier", "+Y" if sy > 0 else "-Y")
    for sx in (-1, 1):  # affiches sans texte : une grande lune sur la nuit, deux feuilles passées
        x = sx * 1.45; o.boite(x - .02, -.56, .5, x + .02, .56, 2.0, "BoisFonce", .01); f = lambda y1, z1, y2, z2, m, e: o.boite(x - .02 - e, y1, z1, x + .02 + e, y2, z2, m, 0)
        f(-.5, .62, .14, 1.88, "PapierJauni", .003); f(-.46, .66, .1, 1.84, "MurNuit", .005); f(-.46, .66, .1, .92, "BleuSombre", .007)
        couche(o, Matrix.Translation((x + sx * .028, -.2, 1.42)) @ Matrix.Rotation(math.pi / 2, 4, "Y"), [(-.001, .001), (-.001, .17), (.001, .17), (.001, .001)], ("PapierJauni",) * 3, 1, 0, 14)
        f(.2, 1.32, .5, 1.8, "PapierOmbre", .003); f(.24, 1.5, .46, 1.75, "RoseSec", .005); f(.19, .7, .49, 1.2, "PapierJauni", .003); f(.23, .92, .45, 1.15, "VertSauge", .005)
def arc(o, k, u1, u2, z, h, m, mv, n=12):
    """Imposte vitrée en arc au-dessus d'une porte."""
    c, r = (u1 + u2) / 2, (u2 - u1) / 2; L = [P(k, c + r * math.cos(math.pi * i / n), .012, z + h * math.sin(math.pi * i / n)) for i in range(n + 1)]; toile(o, [P(k, c, .012, z)] + L, [(0, i + 1, i + 2) for i in range(n)], mv)
    o.tube([p + P(k, 0, .02, 0) - P(k, 0, 0, 0) for p in L], .045, m, 6)
    for i in (3, 6, 9): o.tube([P(k, c, .02, z), L[i]], .014, "FerNuit", 4)
def murs_a(o):
    T3 = trio("PierreParis3")
    for k in range(4):
        a, b, T = MURS[k]
        for u1, u2 in pleins(k): paroi(o, lambda u, h: P(k, u, 0, h), u1, u2, -1.4, 2.7, T3, .5, k * 3 + 1); B_(o, k, u1, u2, 0, .05, -1.4, -.2, "PierreParis2", .004); B_(o, k, u1, u2, 0, .07, -.2, -.14, "PierreParis3Clr", .008)
        for u1, u2, h in T:
            paroi(o, lambda u, h_: P(k, u, 0, h_), u1, u2, h, 2.7, T3, .5, k + 7)
            for u in (u1, u2): v = u - .106 if u == u1 else u - .004; B_(o, k, v, v + .11, -.15, .09, -1.4, h, "PierreParis3Clr", .008)
            B_(o, k, u1 - .14, u2 + .14, -.15, .1, h, h + .09, "PierreParis3Clr", .008); arc(o, k, u1, u2, h + .09, .5, "PierreParis3Clr", "VitreNuit")
        # corniche au bord de l'étage
        B_(o, k, a, b, 0, .12, 2.7, 2.82, "PierreParis3Clr", .02); B_(o, k, a, b, 0, .2, 2.82, 3.0, "PierreParis3", .02)
    DEV = ((1, 6.35, 7.8, "BleuEmail"), (1, 9.85, 12.5, "BleuEmail"), (2, 5.5, 7.7, "RougeEmail"), (2, 9.5, 11.7, "RougeEmail"), (0, 14.6, 15.25, "BoisFonce"), (0, 16.95, 17.6, "BoisFonce"))
    for k, u1, u2, c in DEV:  # devantures peintes, vitres noires
        B_(o, k, u1, u2, 0, .1, -1.4, .02, c); B_(o, k, u1 + .06, u2 - .06, .04, .06, .02, 1.6, "VitreNuit", 0); B_(o, k, u1, u2, 0, .16, 0, .06, c + "Clr" if c + "Clr" in matieres else c); B_(o, k, u1, u2, 0, .14, 1.6, 1.72, c); n = max(1, round((u2 - u1) / .75))
        for i in range(n + 1): u = u1 + (u2 - u1 - .07) * i / n; B_(o, k, u, u + .07, 0, .11, .02, 1.65, c)
        B_(o, k, u1, u2, .05, .08, 1.22, 1.26, c, 0)
    for k, u, t in ((0, 7.4, "FLEURS"), (0, 16.1, "CAFÉ"), (1, 8.7, "LIVRES"), (2, 8.6, "JOUETS")): B_(o, k, u - .62, u + .62, .05, .1, 2.24, 2.62, "FerNuit", .012); mots(o, k, t, u, .104, 2.43, .2, "LampePapier")
    for k in (0, 1):
        for i, u in enumerate(FERMES):  # pilastres, puis colonnes de fonte
            B_(o, k, u - .14, u + .14, 0, .16, -1.4, 2.7, "PierreParis1Clr", .015); B_(o, k, u - .18, u + .18, 0, .2, 2.5, 2.7, "PierreParis3Clr", .02)
            q = P(k, u, -.04, 0); couche(o, Matrix.Translation(q), [(3.0, .001), (3.0, .11), (3.12, .11), (3.16, .065), (5.2, .055), (5.3, .12), (5.4, .13), (5.4, .001)], trio("VertKiosque"), i, .01, 8)
        for u in FERMES[1:3]: lanterne(o, k, u, 1.5, "FerNuit")
    for k, u in ((2, 6.0), (2, 11.2), (3, 7.2), (3, 11.2)): lanterne(o, k, u, 1.95, "FerNuit")
def balustrade_a(o):
    for k in range(4):
        a, b, _ = MURS[k]; [o.tube([P(k, a, .02, z), P(k, b, .02, z)], r, "FerNuit", 6) for z, r in ((3.08, .018), (3.88, .018), (4.02, .032))]; n = round((b - a) / .3)
        for i in range(n):
            u = a + (b - a) * (i + .5) / n; o.tube([P(k, u, .02, 3.08), P(k, u, .02, 3.88)], .011, "FerNuit", 4); o.tube([P(k, u - .15 + .11 * math.sin(t) + 0, .02, 3.48 + .3 * math.cos(t)) for t in [2 * math.pi * j / 10 for j in range(11)]], .009, "FerNuit", 4)
def verriere_a(o):
    """Voûte de fer et de verre : on voit le ciel."""
    cy, R, H_ = (YA + YB) / 2, (YB - YA) / 2 + .08, 2.3; A = lambda x, t, d=0: Vector((x, cy - (R - d) * math.cos(t), HAUT - .08 + (H_ - d) * math.sin(t)))
    X_ = [XA + (XB - XA) * i / 12 for i in range(13)]; T_ = [math.pi * j / 12 for j in range(13)]
    for x in X_: o.tube([A(x, t) for t in T_], .022, "FerNuit", 4)
    for t in T_: o.tube([A(XA, t), A(XB, t)], .02 if t not in (T_[0], T_[-1]) else .05, "FerNuit", 4)
    for x in FERMES:
        o.tube([A(x, t, .06) for t in T_], .05, "VertKiosque", 6); o.tube([A(x, t, .42) for t in T_[1:-1]], .03, "VertKiosque", 5); [o.tube([A(x, T_[j], .06), A(x, T_[j + 1], .42)], .014, "FerNuit", 4) for j in range(1, 11)]
    for x in (XA, XB):  # pignons vitrés
        for j in range(1, 12): p = A(x, T_[j]); o.tube([(x, p.y, HAUT - .08), p], .018, "FerNuit", 4)
def suspendue(o, z, m):
    """Une lampe pendue pile au-dessus du kiosque : la chaîne est droite, le kiosque non."""
    o.tube([(KX, KY, 7.7), (KX, KY, z + .5)], .012, "FerNuit", 5); couche(o, TR(KX, KY, z), [(0, .001), (.02, .1), (.3, .19), (.3, .001)], ("LampeClaire", "LampePapier", "LampeClaire"), 1, 0, 8); couche(o, TR(KX, KY, z), [(.3, .22), (.42, .1), (.5, .02), (.5, .001)], (m,) * 3, 1, 0, 8)

# ---------- B : la halle ----------
def kiosque_b(o):
    """Kiosque à confiseries en bois, volets fermés, toit de toile rayée."""
    for x1, y1, x2, y2 in ((-1.42, -1.02, 1.42, -.98), (-1.42, .98, 1.42, 1.02), (-1.42, -.98, -1.38, .98), (1.38, -.98, 1.42, .98)):
        for i in range(16): o.boite(x1, y1, -.6 + i * .18, x2, y2, -.6 + i * .18 + .172, ("BoisClair", "BoisClairClr", "BoisClairOmb", "BoisClair")[(i * 3 + int(y1 * 2)) % 4], .006)
    for x in (-1.44, 1.44):
        for y in (-1.04, 1.04): o.boite(x - .06, y - .06, -.6, x + .06, y + .06, 2.3, "BoisFonce", .012)
    o.boite(-1.5, -1.1, -.6, 1.5, 1.1, .2, "BoisFonce", .02); o.boite(-1.5, -1.1, 2.2, 1.5, 1.1, 2.32, "BoisFonce", .012)
    for sy in (-1, 1):
        o.boite(-1.36, sy * 1.12 - .16, .86, 1.36, sy * 1.12 + .16, .92, "BoisFonce", .012)
        for x1, x2 in ((-1.34, -.46), (-.44, .44), (.46, 1.34)):
            o.boite(x1, sy * 1.03 - .025, .94, x2, sy * 1.03 + .025, 2.0, "StoreRouge", .012); o.boite(x1 + .09, sy * 1.055 - .012, 1.03, x2 - .09, sy * 1.055 + .012, 1.91, "StoreRougeOmb", .01)
            q = ((x1 + x2) / 2, sy * 1.07, 1.47); couche(o, Matrix.Translation(q) @ Matrix.Rotation(math.pi / 2, 4, "X"), [(-.012, .001), (-.012, .13), (.012, .13), (.012, .001)], trio("StoreCreme"), 3, 0, 8)
    o.boite(1.405, -.42, .3, 1.455, .42, 2.0, "StoreRouge", .012)
    o.boite(1.45, .28, 1.05, 1.49, .34, 1.15, "Laiton", .006)
    # toile : bandes du bord au faîte, puis lambrequin
    E_ = .33
    for sy in (-1, 1):
        for i in range(14):
            a, b = -1.5 - E_ + (3 + 2 * E_) * i / 14, -1.5 - E_ + (3 + 2 * E_) * (i + 1) / 14; c, d = [max(-.75, min(.75, v)) for v in (a, b)]; m = "StoreRouge" if i % 2 else "StoreCreme"
            bas = lambda v: 2.34; L = [Vector((a, sy * (1.1 + E_), 2.3)), Vector((b, sy * (1.1 + E_), 2.3)), Vector((d, 0, 3.15)), Vector((c, 0, 3.15))]; toile(o, L, [(0, 1, 2, 3)] if abs(c - d) > .001 else [(0, 1, 2)], m)
            toile(o, [L[0], L[1], L[1] - Vector((0, 0, .2)), (L[0] + L[1]) / 2 - Vector((0, 0, .27)), L[0] - Vector((0, 0, .2))], [(0, 1, 2, 3, 4)], m)
    for sx in (-1, 1):
        for i in range(10):
            a, b = [-(1.1 + E_) + (2.2 + 2 * E_) * (i + t) / 10 for t in (0, 1)]; m = "StoreRouge" if i % 2 else "StoreCreme"; x = sx * (1.5 + E_)
            toile(o, [Vector((x, a, 2.3)), Vector((x, b, 2.3)), Vector((sx * .75, 0, 3.15))], [(0, 1, 2)], m); toile(o, [Vector((x, a, 2.3)), Vector((x, b, 2.3)), Vector((x, b, 2.1)), Vector((x, (a + b) / 2, 2.03)), Vector((x, a, 2.1))], [(0, 1, 2, 3, 4)], m)
    o.tube([(-.8, 0, 3.16), (.8, 0, 3.16)], .035, "BoisFonce", 6); [couche(o, TR(x, 0, 3.16), [(0, .001), (0, .05), (.1, .07), (.18, .05), (.24, .001)], trio("Laiton"), 2, .01, 8) for x in (-.8, .8)]
    for sy in (-1, 1): o.boite(-.85, sy * 1.46 - .012, 2.32, .85, sy * 1.46 + .012, 2.62, "BoisFonce", .01); o.texte("CONFISERIE", 0, sy * 1.474, 2.47, .17, "LampePapier", "+Y" if sy > 0 else "-Y")
def store(o, k, u1, u2, z=2.32):
    n = round((u2 - u1) / .22) | 1
    for i in range(n):
        a, b = u1 + (u2 - u1) * i / n, u1 + (u2 - u1) * (i + 1) / n; m = "StoreCreme" if i % 2 else "StoreRouge"; L = [P(k, a, .02, z), P(k, b, .02, z), P(k, b, .75, z - .42), P(k, a, .75, z - .42)]; toile(o, L, [(0, 1, 2, 3)], m); toile(o, [L[3], L[2], L[2] - Vector((0, 0, .13)), (L[2] + L[3]) / 2 - Vector((0, 0, .19)), L[3] - Vector((0, 0, .13))], [(0, 1, 2, 3, 4)], m)
    o.tube([P(k, u1, .75, z - .42), P(k, u2, .75, z - .42)], .014, "FerNuit", 5); [o.tube([P(k, u, .02, z - .5), P(k, u, .75, z - .42)], .012, "FerNuit", 5) for u in (u1 + .02, u2 - .02)]
def murs_b(o):
    BR = ("BriqueParis", "BriqueParis", "BriqueParisClr")
    for k in range(4):
        a, b, T = MURS[k]
        for u1, u2 in pleins(k):
            paroi(o, lambda u, h: P(k, u, 0, h), u1, u2, -1.4, 2.7, BR, .45, k * 3 + 1)
            B_(o, k, u1, u2, 0, .045, -1.4, -.16, "BoisFonce", .004); n = max(1, round((u2 - u1) / .55))
            for i in range(n): B_(o, k, u1 + (u2 - u1) * i / n + .04, u1 + (u2 - u1) * (i + 1) / n - .04, .045, .062, -1.4, -.26, "BoisFonceClr", .012)
            B_(o, k, u1, u2, 0, .08, -.16, -.1, "BoisFonceClr", .008)
        for u1, u2, h in T:
            paroi(o, lambda u, h_: P(k, u, 0, h_), u1, u2, h, 2.7, BR, .45, k + 7)
            for u in (u1, u2): v = u - .12 if u == u1 else u; B_(o, k, v, v + .12, -.15, .09, -1.4, h, "BoisFonce", .01)
            B_(o, k, u1 - .18, u2 + .18, -.15, .1, h, h + .16, "BoisFonce", .01)
        B_(o, k, a, b, 0, .16, 2.7, 3.0, "BoisFonce", .02); [B_(o, k, u - .06, u + .06, .1, .26, 2.76, 2.9, "BoisFonceClr", .01) for u in [a + .5 + (b - a - 1) * i / round((b - a) / 1.2) for i in range(round((b - a) / 1.2) + 1)]]
    DEV = ((1, 6.35, 7.7), (1, 9.85, 12.5), (2, 5.5, 7.6), (2, 9.6, 11.7), (0, 14.6, 15.2), (0, 17.0, 17.6))
    for k, u1, u2 in DEV:
        B_(o, k, u1, u2, 0, .08, .0, 1.6, "BoisFonce"); n = max(1, round((u2 - u1) / .7))
        for i in range(n): w = (u2 - u1 - .08) / n; B_(o, k, u1 + .08 + i * w, u1 + (i + 1) * w, .06, .085, .08, 1.12, "VitreNuit", 0); B_(o, k, u1 + .08 + i * w, u1 + (i + 1) * w, .06, .085, 1.2, 1.52, "VitreNuit", 0)
        B_(o, k, u1 - .04, u2 + .04, 0, .16, -.06, .0, "BoisFonceClr")
        if u2 - u1 > 1: store(o, k, u1 - .1, u2 + .1)
    for k, u, t in ((0, 7.4, "FLEURS"), (0, 16.1, "CAFÉ"), (1, 8.7, "LIVRES"), (2, 8.6, "JOUETS")): B_(o, k, u - .62, u + .62, .03, .08, 1.9, 2.32, "StoreCreme", .012); mots(o, k, t, u, .084, 2.11, .22, "StoreRougeOmb")
    for k in (0, 1):
        for i, u in enumerate(FERMES):
            B_(o, k, u - .13, u + .13, 0, .18, -1.4, 2.7, "BoisFonce", .02); q = P(k, u, -.08, 0); o.boite(q.x - .11, q.y - .11, 3, q.x + .11, q.y + .11, HAUT, "BoisFonce", .02)
        for u in FERMES[1:3]: lanterne(o, k, u, 1.5, "FerNuit")
    for k, u in ((2, 5.36), (2, 11.86), (3, 7.2), (3, 11.2)): lanterne(o, k, u, 1.6 if k == 3 else 2.05, "FerNuit")
def balustrade_b(o):
    for k in range(4):
        a, b, _ = MURS[k]; n = round((b - a) / 1.0); B_(o, k, a, b, -.06, .06, 3.95, 4.03, "BoisFonceClr", .012); B_(o, k, a, b, -.03, .03, 3.08, 3.14, "BoisFonce", .008)
        for i in range(n + 1): u = a + .05 + (b - a - .1) * i / n; B_(o, k, u - .045, u + .045, -.045, .045, 3, 3.95, "BoisFonce", .01)
        for i in range(n): u, v = a + .05 + (b - a - .1) * i / n, a + .05 + (b - a - .1) * (i + 1) / n; o.tube([P(k, u, 0, 3.14), P(k, v, 0, 3.93)], .02, "BoisFonce", 4); o.tube([P(k, u, .015, 3.93), P(k, v, .015, 3.14)], .02, "BoisFonce", 4)
def charpente_b(o):
    """Deux pans de bois, un long jour vitré au faîte."""
    cy, D = (YA + YB) / 2, (YB - YA) / 2 + .25; Z = lambda y: HAUT + (D - abs(y - cy)) * .52
    for sg in (-1, 1):
        n = 12
        for i in range(n): a, b = [cy + sg * (D - (D - 1.15) * (i + t) / n) for t in (0, 1)]; toile(o, [Vector((XA - .2, a, Z(a) + .1)), Vector((XB + .2, a, Z(a) + .1)), Vector((XB + .2, b, Z(b) + .1)), Vector((XA - .2, b, Z(b) + .1))], [(0, 1, 2, 3)], ("BoisClairOmb", "BoisClair")[i % 2])
        for y in (cy + sg * 1.15, cy + sg * 2.4): o.boite(XA - .2, y - .07, Z(y) - .06, XB + .2, y + .07, Z(y) + .09, "BoisFonce", .012)
    for x in FERMES:
        o.boite(x - .09, YA - .1, HAUT - .02, x + .09, YB + .1, HAUT + .18, "BoisFonce", .015); o.boite(x - .07, cy - .07, HAUT + .15, x + .07, cy + .07, Z(cy), "BoisFonce", .01)
        for sg in (-1, 1): o.tube([(x, cy + sg * D, Z(cy + D)), (x, cy, Z(cy))], .09, "BoisFonce", 4); o.tube([(x, cy, HAUT + .2), (x, cy + sg * 1.7, Z(cy + 1.7) - .04)], .06, "BoisFonce", 4)
    for i in range(17): x = XA + (XB - XA) * i / 16; o.tube([(x, cy - 1.15, Z(cy + 1.15) + .1), (x, cy, Z(cy) + .1), (x, cy + 1.15, Z(cy + 1.15) + .1)], .018, "FerNuit", 4)
    for x in (XA - .1, XB + .1): toile(o, [Vector((x, cy - D, HAUT)), Vector((x, cy + D, HAUT)), Vector((x, cy, Z(cy) + .1))], [(0, 1, 2)], "BoisClairOmb")
def guirlandes(o):
    """Les guirlandes de la façade, éteintes : la galerie est fermée."""
    for (x1, y1), (x2, y2) in (((9.6, YA), (9.6, YB)), ((14.4, YA), (14.4, YB)), ((6.2, YA), (12, 8.57)), ((17.8, YA), (12, 8.57)), ((6.2, YB), (12, 8.57)), ((17.8, YB), (12, 8.57))):
        a, b = Vector((x1, y1, 4.6)), Vector((x2, y2, 4.6 if x2 != 12 else 5.2)); n = 14; K = [a.lerp(b, i / n) - Vector((0, 0, .75 * math.sin(math.pi * i / n))) for i in range(n + 1)]; o.tube(K, .009, "FerNuit", 4)
        for p in K[1:-1]: couche(o, Matrix.Translation(p), [(-.13, .001), (-.11, .03), (-.06, .042), (-.02, .02), (0, .02)], ("StoreCreme",) * 3, 1, 0, 6)
    o.tube([(12, 8.57, 7.4), (12, 8.57, 5.2)], .012, "FerNuit", 4)

def grilles(o):
    """En attendant les pièces : une grille fermée devant chaque porte, sauf chez Hélène. À retirer une par une."""
    for k in range(4):
        for u1, u2, h in MURS[k][2]:
            if k == 0 and u1 < 7: continue
            n = round((u2 - u1) / .14)
            for i in range(1, n): u = u1 + (u2 - u1) * i / n; o.tube([P(k, u, -.06, -1.2), P(k, u, -.06, h)], .012, "FerNuit", 4)
            for z in (-.85, 0, .75, h - .12): B_(o, k, u1, u2, -.075, -.045, z, z + .035, "FerNuit", .004)
            c = (u1 + u2) / 2; B_(o, k, c - .07, c + .07, -.09, -.02, -.02, .13, "Laiton", .008)

def la_place(o, B, sol=True, hall=False, faits=(), tremie=None):
    """Sans le sol : dans Unity, il est à part, c'est lui qui porte Elias."""
    derriere(o, hall, faits, tremie)
    if sol: (sol_damier if B else sol_ronds)(o)
    (murs_b if B else murs_a)(o); (balustrade_b if B else balustrade_a)(o); (charpente_b if B else verriere_a)(o)
    if B: guirlandes(o); suspendue(o, 4.0, "StoreRouge")
    else: suspendue(o, 4.5, "VertKiosque")
    penche_kiosque(o, kiosque_b if B else kiosque_a)
    filet(o, [(7.9, 5.3), (8.4, 5.9), (8.9, 6.7), (9.6, 7.25), (9.93, 7.62)], .07, 6); flaque(o, math.radians(205), .55, .4, 3); flaque(o, math.radians(120), .4, .3, 7)
    # trois ballons du magasin de jouets ont roulé jusqu'au creux
    for x, y, r, T, g in ((10.18, 8.75, .13, trio("RougeEmail"), 1), (10.27, 9.12, .1, trio("NoteJaune"), 2), (10.05, 9.05, .075, trio("BleuClair"), 3)): ballon(o, x, y, r, T, g)
    for x, y, g in ((6.42, 5.5, 1), (17.55, 5.5, 4), (17.55, 11.6, 6), (13.6, 11.62, 9)): bac(o, x, y, B, g)
