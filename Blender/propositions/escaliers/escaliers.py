"""Les deux escaliers de la galerie (plan B). Escalier 2 : X 19-24, Y 0-5, entre le café et le local technique. Escalier 1 : X 0-5, Y 12-17, derrière les jouets. Y = le Z du plan, Z la hauteur.
Les deux cages ont la même taille et le même dessin, en miroir : u part du mur ouest, v part du mur du fond (sud pour le 2, nord pour le 1).
Le sol est la même cuvette ; les marches, elles, sont de niveau, donc la première s'enfonce d'un côté.
A : l'escalier de pierre (deux volées droites, tapis, rampe de fer). B : le colimaçon de fonte. Choix d'Arthur : B=None, le colimaçon de B dans la cage de A (pierre, carreaux, plaque bleue). Rien ne cache, rien ne s'utilise : on monte."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "technique"))
from technique import *
import cafe as K_
ETAGE_, HAUT_ = 3.0, 5.5
class Cage: pass
def cage(n):
    c = Cage(); c.n = n; c.x = 19.15 if n == 2 else .15; c.y = .15 if n == 2 else 16.85; c.s = 1 if n == 2 else -1
    c.rect = (19.0, 0.0, 24.0, 5.0) if n == 2 else (0.0, 12.0, 5.0, 17.0); c.fond = 0 if n == 2 else 1; c.ouest = n == 2   # ouest : à l'étage, le vide est ouvert de ce côté
    c.portes = {0: (), 1: ((21.0, 22.2, 1.7),), 2: ((3.2, 4.4, 1.7),), 3: ()} if n == 2 else {0: ((2.0, 3.2, 1.7),), 1: (), 2: (), 3: ()}; return c
C_ = cage(2)
def L_(u, v, z): return Vector((C_.x + u, C_.y + C_.s * v, z))
def b_(o, u1, v1, z1, u2, v2, z2, m, bi=.006):
    a, b = L_(u1, v1, z1), L_(u2, v2, z2); o.boite(min(a.x, b.x), min(a.y, b.y), z1, max(a.x, b.x), max(a.y, b.y), z2, m, bi)
def Wc(k, u, d, h):
    x1, y1, x2, y2 = C_.rect; return Vector(((u, y1 + .15 + d, h), (u, y2 - .15 - d, h), (x1 + .15 + d, u, h), (x2 - .15 - d, u, h))[k])
def bouts_e(k):
    x1, y1, x2, y2 = C_.rect; a, b = (x1 + .15, x2 - .15) if k < 2 else (y1 + .15, y2 - .15); r = []; p = a
    for u1, u2, h in C_.portes[k]: r.append((p, u1)); p = u2
    return r + [(p, b)]
def dans(f):
    """Dessine dans la cage n avec les outils du café."""
    def g(o, B, n, *a):
        global C_; garde = K_.W, K_.PORTES, K_.bouts, C_; C_ = cage(n); K_.W, K_.PORTES, K_.bouts = Wc, C_.portes, bouts_e
        try: return f(o, B, n, *a)
        finally: K_.W, K_.PORTES, K_.bouts, C_ = garde
    return g
def poutre(o, a, b, e, h, m):
    """Barre en pente de a à b (points u, v, z du bas), large de e en u, haute de h."""
    P8 = [L_(p[0] + q * e, p[1], p[2] + z) for p in (a, b) for q in (0, 1) for z in (0, h)]; toile(o, P8, [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (1, 3, 7, 5), (0, 2, 6, 4)], m)
def tubes(o, pts, r, m, n=6): o.tube([L_(*p) for p in pts], r, m, n)
def boule(o, u, v, z, r, m="Laiton"): couche(o, Matrix.Translation(L_(u, v, z)), [(-r, .001), (-r * .7, r * .7), (0, r), (r * .7, r * .7), (r, .001)], trio(m), 1, 0, 9)

# ---------- La cage ----------
def la_cage(o, B, trou):
    U, V = trou; x1, y1, x2, y2 = C_.rect; haut = trio("PierreParis3") if not B else ("BriqueParis", "BriqueParis", "BriqueParisClr"); bas = trio("PierreParis2") if not B else trio("PierreParis1")
    K_.murs(o, B, haut, -1.0)
    for k in range(4):   # soubassement de niveau : le sol descend le long de lui
        for u1, u2 in bouts_e(k):
            P_ = C_.portes[k]; a = u1 + .106 * any(abs(u1 - p[1]) < .01 for p in P_); b = u2 - .106 * any(abs(u2 - p[0]) < .01 for p in P_)
            if b - a > .02: M_(o, k, a, b, 0, .03, -1, .42, bas[0], .004); M_(o, k, a, b, 0, .045, .42, .48, bas[2], .006)
    # le sol
    lit(o, "JointPave", R_=C_.rect); i = 0
    if not B:
        c = .334; j = .005
        for i in range(15):
            for k in range(15):
                x, y = x1 + i * c, y1 + k * c; q = perlin(Vector((i * 1.7, k * 2.3, 4))); bord = i in (1, 13) and 0 < k < 14 or k in (1, 13) and 0 < i < 14; T = trio("BleuSombre") if bord else trio("PierreClaire"); dalle(o, [(x + j, y + j), (x + c - j, y + j), (x + c - j, y + c - j), (x + j, y + c - j)], T[0 if abs(q) < .14 else 1 if q < 0 else 2], C_.rect)
    else:
        r = .17; w = r * math.sqrt(3)   # tomettes
        for k in range(21):
            for i in range(19):
                x, y = x1 + (i + .5 * (k % 2)) * w, y1 + k * r * 1.5; q = perlin(Vector((i * 1.7, k * 2.3, 4))); dalle(o, [(x + (r - .006) * math.sin(math.pi * a / 3), y + (r - .006) * math.cos(math.pi * a / 3)) for a in range(6)], trio("BriqueParis")[0 if abs(q) < .14 else 1 if q < 0 else 2], C_.rect)
    # plafond, percé au-dessus des marches
    T = trio("PierreClaire") if not B else trio("BoisFonce")
    for (a, b, c, d), g in (((U, 0, 4.7, 4.7), 1), ((0, V, U, 4.7), 2)): grille(o, lambda i, j: L_(a + (c - a) * i / 6, b + (d - b) * j / 7, PLAF + .02 * perlin(Vector((i * 1.3, j * 1.7, g))) * (0 < i < 6 and 0 < j < 7)), 6, 7, T, 1.7, g, double=True)
    # bord du trou, puis murs qui montent jusqu'à l'étage
    m = "PierreParis2" if not B else "BoisFonceClr"
    b_(o, U - .001, 0, PLAF - .03, U + .05, V, ETAGE_ + .02, m); b_(o, 0, V - .001, PLAF - .03, U + .05, V + .05, ETAGE_ + .012, m)
    if C_.ouest: b_(o, -.05, 0, PLAF - .03, .012, V, ETAGE_ + .02, m)
    k = C_.fond; paroi(o, lambda u, h: Wc(k, u, 0, h), C_.x, C_.x + 4.7, PLAF, HAUT_ + .02, haut, .45, 81)
    if not C_.ouest: paroi(o, lambda u, h: Wc(2, u, 0, h), C_.y - 2.85, C_.y, PLAF, HAUT_ + .02, haut, .45, 82)
    if C_.n == 1:   # l'étage au-dessus de l'escalier 1, seulement esquissé
        y = C_.y - V
        for a in ((C_.x + U, 14, 7, 17),) + (((0, 14, C_.x + U, y),) if y > 14.01 else ()): o.boite(a[0], a[1], ETAGE_ - .3, a[2], a[3], ETAGE_, "BoisFonce", 0)
        o.boite(0, 14, HAUT_ + .02, 7, 17, HAUT_ + .1, "BetonSombre", 0); o.boite(7, 14, ETAGE_, 7.1, 17, HAUT_ + .1, "BetonSombre", 0); o.boite(4.85, 16.9, ETAGE_, 7, 17, HAUT_ + .1, "BetonSombre", 0)
    # épaisseur des murs aux portes
    C = "BoisFonce" if not B else "BoisClairOmb"
    for k in range(4):
        for u1, u2, h in C_.portes[k]:
            p = -.148 if C_.n == 2 and k == 2 else -.298   # le mur du café est moins épais
            for u in (u1 - .1, u2): M_(o, k, u, u + .1, p, .002, -1.2, h + .1, C, .004)
            M_(o, k, u1 - .1, u2 + .1, p, .002, h, h + .1, C, .004)
def noir_e(o):
    for k in range(4):
        for u1, u2, h in C_.portes[k]:
            for a in ((u1 - .3, u2 + .3, -1.44, -1.4), (u1 - .32, u1 - .3, -1.4, -.31), (u2 + .3, u2 + .32, -1.4, -.31)): M_(o, k, *a, -1.2, 2, "VilleSol", 0)
            M_(o, k, u1 - .3, u2 + .3, -1.4, -.31, 1.96, 2, "VilleSol", 0); M_(o, k, u1 - .3, u2 + .3, -1.4, -.31, -1.2, min(s(*Wc(k, u, -.4, 0).xy) for u in (u1, u2)) - .05, "VilleSol", 0)
def applique(o, k, u, z, m):
    a, b = Wc(k, u, 0, z + .22), Wc(k, u, .26, z + .26); M_(o, k, u - .05, u + .05, 0, .02, z + .13, z + .31, m, .006); o.tube([a, (a + b) / 2 + Vector((0, 0, .08)), b, b - Vector((0, 0, .06))], .014, m, 5); M = Matrix.Translation(Wc(k, u, .26, z))
    couche(o, M, [(-.16, .001), (-.15, .05), (-.13, .055)], (m,) * 3, 1, 0, 6); couche(o, M, [(-.13, .05), (.1, .095), (.1, .001)], ("LampeClaire", "LampePapier", "LampeClaire"), 1, 0, 6); couche(o, M, [(.1, .11), (.17, .05), (.22, .012), (.22, .001)], (m,) * 3, 1, 0, 6)
def fleche(o, k, u, z, d, sens, m, monte=.0):
    """Flèche plate, vers sens (+1 ou -1 le long du mur)."""
    P2 = [(-.13, -.018), (.05, -.018), (.05, -.06), (.14, 0), (.05, .06), (.05, .018), (-.13, .018)]; c, si = math.cos(monte), math.sin(monte); L = [(a * c - b * si, a * si + b * c) for a, b in P2]; q = [Wc(k, u + sens * a, d, z + b) for a, b in L]; toile(o, q, [(0, 1, 5, 6), (2, 3, 4)], m)
def garde_fou(o, pts, B, z=ETAGE_ + .02):
    """Rampe droite de l'étage, entre des points (u, v)."""
    m = "FerNuit" if not B else "VertKiosque"
    for (a, b), (c, d) in zip(pts, pts[1:]):
        tubes(o, [(a, b, z + .06), (c, d, z + .06)], .012, m); tubes(o, [(a, b, z + .8), (c, d, z + .8)], .012, m); tubes(o, [(a, b, z + .95), (c, d, z + .95)], .028, "BoisFonce" if not B else m, 8); l = math.hypot(c - a, d - b); n = max(2, round(l / .15))
        for i in range(1, n): t = i / n; u, v = a + (c - a) * t, b + (d - b) * t; tubes(o, [(u, v, z), (u, v, z + .8)], .009, m, 5)
    for a, b in pts: tubes(o, [(a, b, z - .02), (a, b, z + .97)], .022, m, 8); boule(o, a, b, z + 1.0, .036)

# ---------- A : l'escalier de pierre ----------
VA, PAL, LA = 2.85, .95, .95   # longueur du trou, profondeur du palier, largeur d'une volée
def escalier_a(o, n):
    la_cage(o, False, (2.0, VA)); zf = min(s(*L_(u, VA, 0).xy) for u in (1.05, 2.0)); h = (ETAGE_ - zf) / 17; P1, P2, P3 = trio("PierreParis1"), trio("PierreParis2"), trio("PierreClaire"); g1, g2 = (VA - PAL) / 8, (VA - PAL) / 7; TAP = trio("Moleskine") if n == 1 else trio("BleuSombre")
    def marche(u1, u2, v1, v2, z, i, nez):
        """v1 : bord d'où l'on monte. nez : +1 si l'on monte vers les v qui baissent."""
        a, b = min(v1, v2), max(v1, v2); b_(o, u1, a, -1, u2, b, z - .045, P1[i % 3], 0); b_(o, u1, a - .02 * (nez < 0), z - .045, u2, b + .02 * (nez > 0), z, P3[(i * 2) % 3], .008)
        c = (u1 + u2) / 2; b_(o, c - .29, a - .024 * (nez < 0), z - .002, c + .29, b + .024 * (nez > 0), z + .009, TAP[0], .002); f = v1 + .02 * nez; b_(o, c - .29, min(f, f + .009 * nez), z - h + .008, c + .29, max(f, f + .009 * nez), z + .006, TAP[1], 0)
        [b_(o, c + e - .012, a, z + .009, c + e + .012, b, z + .0105, "NoteJaune", 0) for e in (-.24, .24)]; tubes(o, [(c - .33, v1 + .012 * nez, z - h + .022), (c + .33, v1 + .012 * nez, z - h + .022)], .009, "Laiton", 6)
    for i in range(8): marche(1.05, 2.0, VA - i * g1, VA - (i + 1) * g1, zf + (i + 1) * h, i, 1)
    zp = zf + 9 * h; b_(o, 0, 0, -1, 2.0, PAL, zp - .045, P1[0], 0); b_(o, 0, 0, zp - .045, 2.0, PAL, zp, P3[0], .008)
    b_(o, .16, .18, zp, 1.84, PAL - .04, zp + .009, TAP[0], .002); b_(o, 1.05 + .185, PAL + .02, zp - h + .008, 1.815, PAL + .029, zp + .006, TAP[1], 0); [b_(o, .21, a, zp + .009, 1.79, a + .024, zp + .0105, "NoteJaune", 0) for a in (.23, PAL - .11)]; [b_(o, a, .254, zp + .009, a + .024, PAL - .11, zp + .0105, "NoteJaune", 0) for a in (.21, 1.766)]
    for i in range(7): marche(0, LA, PAL + i * g2, PAL + (i + 1) * g2, zp + (i + 1) * h, i + 3, -1)
    # mur sous la seconde volée, face à la pièce, et flanc de la première volée
    grille(o, lambda i, j: L_(1.05 * i / 3, VA + .006 + .012 * perlin(Vector((i * 1.9, j * 1.3, 5))) * (0 < i < 3 and 0 < j < 8), -1 + (ETAGE_ - h - .05 + 1) * j / 8), 3, 8, P2, 1.7, 5, double=True)
    N1 = lambda v: zf + h * (1 + (VA - v) / g1) if v > PAL else zp + .0   # hauteur du nez de marche
    grille(o, lambda i, j: L_(2.004 + .012 * perlin(Vector((i * 1.9, j * 1.3, 6))) * (0 < j < 6), VA * i / 9, -1 + (min(zp, N1(VA * i / 9)) - .1 + 1) * j / 6), 9, 6, P2, 1.7, 6, double=True)
    # limons : une bande de pierre en pente de chaque côté des marches
    poutre(o, (1.97, VA + .03, zf + h - .16), (1.97, PAL, zp - .14), .065, .24, P3[2]); poutre(o, (1.97, PAL, zp - .14), (1.97, 0, zp - .14), .065, .24, P3[2])
    poutre(o, (.96, PAL, zp - .3), (.96, VA + .01, ETAGE_ - .28), .085, .42, P3[2]); b_(o, .96, PAL, -1, 1.05, VA, zf + h, P1[1], 0)
    grille(o, lambda i, j: L_(1.048, PAL + (VA - PAL) * i / 7, zf - .1 + (zp - .2 + (ETAGE_ - .28 - zp + .3) * i / 7 - zf + .1) * j / 6), 7, 6, P2, 1.7, 7, double=True)
    # rampes : barreaux de fer, main courante de bois, boule de laiton au départ
    def rampe(pts, m0=True):
        tubes(o, [(u, v, z + .86) for u, v, z in pts], .028, "BoisFonce", 8); tubes(o, [(u, v, z + .74) for u, v, z in pts], .01, "FerNuit")
        for (u, v, z), (a, b, c) in zip(pts, pts[1:]):
            q = max(1, round(abs(b - v) / .13))
            for i in range(q): t = (i + .5) / q; x, y, w = u + (a - u) * t, v + (b - v) * t, z + (c - z) * t; tubes(o, [(x, y, w - .02), (x, y, w + .74)], .009, "FerNuit", 5); i % 2 or boule(o, x, y, w + .37, .024, "FerNuit")
    e = 2.002; rampe([(e, VA + .02, zf + h + .08), (e, PAL, zp + .1), (e, .03, zp + .1)]); e = 1.003; rampe([(e, PAL, zp + .12), (e, VA, ETAGE_ + .14)])
    for u, v, z, t in ((2.002, VA + .07, s(*L_(2.0, VA + .07, 0).xy) - .05, zf + h + .98), (1.003, PAL - .05, zp, zp + 1.0)): b_(o, u - .05, v - .05, z, u + .05, v + .05, t, P3[2], .01); boule(o, u, v, t + .05, .06)
    garde_fou(o, [(2.03, .05), (2.03, VA + .03), (1.0, VA + .03)], False)
    if C_.ouest: garde_fou(o, [(-.03, .05), (-.03, VA + .03)], False)
    # plaque bleue émaillée, sur le flanc
    c = L_(0, .62, 0).y; M_(o, 2, c - .3, c + .3, 1.99, 2.03, .64, 1.14, "Papier", .008); M_(o, 2, c - .28, c + .28, 2.03, 2.034, .66, 1.12, "BleuEmail", 0); ecrit_(o, 2, "ÉTAGE", c, 2.036, .98, .1, "EmailBlanc"); fleche(o, 2, c, .81, 2.037, -C_.s, "EmailBlanc", .6)
    applique(o, C_.fond, C_.x + 1.0, 3.35, "FerNuit"); x, y = L_(3.35, 3.45, 0).xy; lanterne_plafond(o, x, y, "FerNuit")

# ---------- B : le colimaçon de fonte ----------
UC, VC, RC, RUB, RVB = 1.2, 1.25, 1.1, 2.4, 2.4
def escalier_b(o, n, pierre=False):
    la_cage(o, not pierre, (RUB, RVB)); V_ = trio("VertKiosque"); t0, t1, N = math.radians(45), math.radians(450), 17
    p = lambda r, t, z: (UC + r * math.cos(t), VC + r * math.sin(t), z); zf = min(s(*L_(*p(r, t0, 0)).xy) for r in (.4, RC)); h = (ETAGE_ - zf) / N; dt = (t1 - t0) / (N - 1); Z = lambda t: zf + h * (1 + (t - t0) / dt)
    # poteau : socle de pierre, bagues, boule
    M = Matrix.Translation(L_(UC, VC, 0)); couche(o, M, [(-1, .001), (-1, .2), (zf + .05, .19), (zf + .09, .13), (zf + .09, .001)], trio("PierreParis1"), 2, .004, 12); couche(o, M, [(zf + .08, .075), (3.95, .07), (3.95, .001)], V_, 3, .001, 10)
    def secteur(a, b, r1, r2, z, e, m, k=3):
        L = [L_(*p(r, a + (b - a) * i / k, w)) for w in (z - e, z) for r in (r1, r2) for i in range(k + 1)]; K = k + 1; F = []
        for i in range(k): F += [(i, i + 1, K + i + 1, K + i), (2 * K + i, 2 * K + i + 1, 3 * K + i + 1, 3 * K + i), (i, i + 1, 2 * K + i + 1, 2 * K + i), (K + i, K + i + 1, 3 * K + i + 1, 3 * K + i)]
        F += [(0, K, 3 * K, 2 * K), (k, K + k, 3 * K + k, 2 * K + k)]; toile(o, L, F, m)
    for i in range(N - 1):
        a, b, z = t0 + i * dt, t0 + (i + 1) * dt + .05, zf + (i + 1) * h
        couche(o, M, [(z - .14, .078), (z - .12, .1), (z - .0, .1), (z + .015, .078)], V_, i, 0, 10)
        for q in (a + .012, b - .012):   # les deux bords du pas
            c, si = -math.sin(q) * .014, math.cos(q) * .014; A, D = p(.07, q, 0), p(RC, q, 0); K = [L_(P_[0] + e * c, P_[1] + e * si, w) for P_ in (A, D) for e in (-1, 1) for w in (z - .05, z)]; toile(o, K, [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (1, 3, 7, 5), (0, 2, 6, 4)], V_[2])
        for j, r in enumerate((.2, .34, .48, .62, .76, .9)): secteur(a + .02, b - .02, r, r + .092, z - .004, .022, V_[(i + j) % 2])
        secteur(a, b, RC - .06, RC, z, .05, V_[2])
        # contremarche ajourée : deux ronds de fonte
        for r in (.42, .78): c = p(r, a + .012, z - .05 - h / 2 + .02); d = (math.cos(a), math.sin(a)); tubes(o, [(c[0] + d[0] * .055 * math.cos(w), c[1] + d[1] * .055 * math.cos(w), c[2] + .055 * math.sin(w)) for w in [2 * math.pi * x / 8 for x in range(9)]], .008, V_[1], 4)
    # limon extérieur et rampe en hélice
    K = 34; H_ = [t0 + (t1 - t0) * i / K for i in range(K + 1)]
    for a, b in zip(H_, H_[1:]): X = [L_(*p(r, t, Z(t) + w)) for t in (a, b) for r in (RC, RC + .025) for w in (-.2, .05)]; toile(o, X, [(0, 1, 5, 4), (2, 3, 7, 6), (1, 3, 7, 5), (0, 2, 6, 4)], V_[0])
    R = RC + .012; tubes(o, [p(R, t, Z(t) + .92) for t in H_], .026, "BoisFonce", 8); tubes(o, [p(R, t, Z(t) + .78) for t in H_], .01, V_[2], 5)
    for i in range((N - 1) * 2): t = t0 + (i + .5) * dt / 2; tubes(o, [p(R, t, Z(t)), p(R, t, Z(t) + .78)], .01, V_[0], 5)
    a = p(R, t0, 0); z = Z(t0); tubes(o, [(a[0], a[1], s(*L_(*a).xy) - .05), (a[0], a[1], z + .95)], .035, V_[0], 8); boule(o, a[0], a[1], z + 1.0, .055)
    # palier d'arrivée : grille de fonte au ras de l'étage, dans le coin du trou
    b_(o, 0, VC, ETAGE_ - .06, UC + .04, VC + .05, ETAGE_, V_[2]); b_(o, UC - .01, VC, ETAGE_ - .06, UC + .04, RVB, ETAGE_, V_[2]); q = 11
    for i in range(q): v = VC + .05 + (RVB - VC - .05) * i / q; b_(o, 0, v + .006, ETAGE_ - .035, UC, v + (RVB - VC - .05) / q - .006, ETAGE_ - .003, V_[i % 2], .002)
    garde_fou(o, [(RUB + .03, .05), (RUB + .03, RVB + .03), (UC + .04, RVB + .03)], True); garde_fou(o, [(.03, VC + .025), (UC - .1, VC + .025)], True)
    if C_.ouest: garde_fou(o, [(-.03, .05), (-.03, RVB + .03)], True)
    boule(o, UC, VC, 4.02, .085)
    # panneau de bois au mur du fond, flèche vers les marches
    k = C_.fond; c = C_.x + 3.3; F = "FerNuit" if pierre else "VertKiosque"
    if pierre: M_(o, k, c - .56, c + .56, 0, .03, .95, 1.27, "Papier", .008); M_(o, k, c - .54, c + .54, .03, .034, .97, 1.25, "BleuEmail", 0); ecrit_(o, k, "ÉTAGE", c + .16, .036, 1.055, .12, "EmailBlanc"); fleche(o, k, c - .35, 1.11, .037, -1, "EmailBlanc")
    else: M_(o, k, c - .56, c + .56, .045, .075, .95, 1.27, "BoisClair", .008); M_(o, k, c - .53, c + .53, .075, .079, .98, 1.24, "Papier", 0); ecrit_(o, k, "ÉTAGE", c + .16, .081, 1.055, .12, "Encre"); fleche(o, k, c - .35, 1.11, .082, -1, "Encre"); [M_(o, k, c + e - .02, c + e + .02, 0, .05, 1.0, 1.2, "BoisClairOmb", .002) for e in (-.3, .3)]
    applique(o, C_.fond, C_.x + UC, 3.75, F); x, y = L_(3.5, 3.45, 0).xy; lanterne_plafond(o, x, y, F)

@dans
def un_escalier(o, B, n, noir=True):
    escalier_b(o, n, True) if B is None else escalier_b(o, n) if B else escalier_a(o, n)
    x, y = L_(4.25, .5, 0).xy; bac(o, x, y, B, 3 + n)
    if noir: noir_e(o)
def tremie(B):
    """Le trou de l'escalier 2 dans le plancher de l'étage, pour la_place."""
    U, V = (2.0, VA) if B is False else (RUB, RVB); return (19.15, .15, 19.15 + U, .15 + V)
def les_escaliers(o, B, noir=True): [un_escalier(o, B, n, noir) for n in (1, 2)]
