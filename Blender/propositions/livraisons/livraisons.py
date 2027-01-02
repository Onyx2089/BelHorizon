"""Les livraisons de la galerie (plan B, X 13-24, Y 12-17, Y = le Z du plan), entre la librairie, la place et la porte de service. Z la hauteur.
Le sol est la même cuvette : presque plat à la porte de service, il plonge vers la place et la librairie. Murs, comptoir et casiers sont de niveau.
A : les messageries (brique, bois, casiers à colis, tonneaux roulés en bas). B : le quai aux rouleaux (béton, fer vert, colis glissés au bout du convoyeur).
Du plan : le comptoir sert de cachette (15,3 ; 13,6), entrée de service (24 ; 14,5). Rien d'autre ne cache."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "librairie"))
from librairie import *
import cafe as K_
LIV = (13.0, 12.0, 24.0, 17.0); VX1, VX2, VY1, VY2 = 13.15, 23.85, 12.15, 16.85
PORTES_V = {0: ((14.6, 16.0, 1.55),), 1: (), 2: ((14.4, 15.6, 1.6),), 3: ((13.8, 15.2, 2.1),)}
HAUT_V = .5   # dessus du comptoir : 1,05 m au moins côté cachette
def W(k, u, d, h): return Vector(((u, VY1 + d, h), (u, VY2 - d, h), (VX1 + d, u, h), (VX2 - d, u, h))[k])
def bouts_v(k):
    a, b = (VX1, VX2) if k < 2 else (VY1, VY2); r = []; p = a
    for u1, u2, h in PORTES_V[k]: r.append((p, u1)); p = u2
    return r + [(p, b)]
def chez_livreur(f):
    """Les outils du café (murs, plaques), le temps de ce dessin, dans la pièce des livraisons."""
    def g(*a):
        garde = K_.W, K_.PORTES, K_.bouts; K_.W, K_.PORTES, K_.bouts = W, PORTES_V, bouts_v
        try: return f(*a)
        finally: K_.W, K_.PORTES, K_.bouts = garde
    return g
def au_mur(o, k, u, z, f): q = Objet("t"); f(q); p = W(k, u, 0, z); pose_(o, q, TR(p.x, p.y, p.z, TOUR_[k]))
MAGASINS = (("FLEURS", "RoseSec"), ("CAFÉ", "BoisRadio"), ("JOUETS", "RougeEmail"), ("LIVRES", "BleuEmail"))

# ---------- Colis ----------
def colis(q, l, p, h, g, ruban=None):
    """Colis, posé en 0 : carton ou papier kraft, ficelle ou ruban, étiquette devant."""
    C = ("Carton", "CartonClair", "Jute")[g % 3]; q.boite(-l / 2, -p / 2, 0, l / 2, p / 2, h, C, .008); f = ruban or ("CuirFonce" if g % 2 else "Papier"); e = .008 if not ruban else .022; x = l * (.18 if g % 4 else 0); e2 = .004
    for a in ((x - e, -p / 2 - e2, -.0, x + e, p / 2 + e2, h + e2), (-l / 2 - e2, -e, .0, l / 2 + e2, e, h + e2 - .001)): q.boite(*a, f, 0)
    q.boite(-l * .38, p / 2, h * .32, -l * .38 + min(.13, l * .4), p / 2 + .002, h * .32 + min(.08, h * .4), "Papier", 0); q.boite(-l * .38 + .015, p / 2 + .002, h * .32 + .03, -l * .38 + min(.1, l * .3), p / 2 + .003, h * .32 + .04, "Encre", 0)
def caisse(q, l, p, h, m="BoisClair"):
    """Caisse à claire-voie."""
    q.boite(-l / 2 + .02, -p / 2 + .02, .01, l / 2 - .02, p / 2 - .02, h - .02, "BoisFonceOmb", 0); n = max(2, round(h / .13))
    for i in range(n):
        a, b = h * i / n + .006, h * (i + 1) / n - .006; [q.boite(-l / 2, y, a, l / 2, y + .02, b, m + ("", "Clr", "Omb")[(i + j) % 3], .003) for j, y in enumerate((-p / 2, p / 2 - .02))]; [q.boite(x, -p / 2 + .02, a, x + .02, p / 2 - .02, b, m + ("Omb", "")[i % 2], .003) for x in (-l / 2, l / 2 - .02)]
    for x in (-l / 2 + .03, l / 2 - .1):
        for y in (-p / 2 - .014, p / 2): q.boite(x, y, 0, x + .07, y + .014, h, m + "Omb", .003)
    k = max(3, round(l / .14)); [q.boite(-l / 2 + l * i / k + .004, -p / 2, h - .018, -l / 2 + l * (i + 1) / k - .004, p / 2, h, m + ("Clr", "", "Omb")[i % 3], .003) for i in range(k)]
def lot(o, L, faire=colis):
    """Colis posés sur le sol penché : (x, y, tour, l, p, h, g, dz)."""
    for x, y, t, l, p, h, g, dz in L: penche(o, lambda q: pose_(q, colis_(l, p, h, g), Matrix.Translation((0, 0, dz + .003))), x, y, t)
def colis_(l, p, h, g): d = Objet("t"); colis(d, l, p, h, g); return d
def tonneau(q, r=.25, l=.68):
    """Tonneau debout, posé en 0."""
    couche(q, Matrix(), [(.03, .001), (.03, r * .76), (0, r * .78), (0, r * .84), (l * .25, r * .97), (l * .5, r), (l * .75, r * .97), (l, r * .84), (l, r * .78), (l - .03, r * .76), (l - .03, .001)], trio("BoisRadioClair"), 3, .008, 14)
    for z, e in ((.04, .865), (l * .3, 1.0), (l * .7, 1.0), (l - .04, .865)): couche(q, Matrix(), [(z - .02, r * e), (z - .02, r * e + .008), (z + .02, r * e + .008), (z + .02, r * e)], trio("FerNuit") if "FerNuitOmb" in matieres else ("FerNuit",) * 3, 2, 0, 14)
def tonneau_roule(o, x, y, tour):
    d = Objet("t"); tonneau(d); pose_(o, d, TR(x, y, s(x, y) + .262, tour) @ Matrix.Rotation(math.pi / 2, 4, "Y") @ Matrix.Translation((0, 0, -.34)))
def ficelle(o, x, y, z, m="Jute"): couche(o, TR(x, y, z), [(0, .001), (0, .035), (.02, .048), (.055, .048), (.075, .035), (.075, .001)], trio(m), 2, .004, 9)
def panneau_v(o, B): M_(o, 0, 16.75, 18.45, 0, .03, 1.18, 1.62, "BoisClair" if not B else "FerNuit", .01); M_(o, 0, 16.79, 18.41, .03, .034, 1.22, 1.58, "Papier" if not B else "NoteJaune", 0); ecrit_(o, 0, "RIEN DE ROND ICI", 17.6, .036, 1.35, .125, "RougeEmail" if not B else "Encre")
def balance(o, x, y, z):
    """Balance de comptoir : deux plateaux de laiton, un colis d'un côté, des poids de l'autre."""
    o.boite(x - .2, y - .07, z, x + .2, y + .07, z + .05, "FerNuit", .01); o.boite(x - .02, y - .02, z + .05, x + .02, y + .02, z + .16, "Laiton", .004); o.tube([(x - .19, y, z + .12), (x, y, z + .15), (x + .19, y, z + .18)], .009, "Laiton", 6)
    for a, h in ((-.19, .12), (.19, .18)): o.tube([(x + a, y, z + h), (x + a, y, z + h + .04)], .008, "Laiton", 5); couche(o, TR(x + a, y, z + h + .04), [(0, .001), (0, .05), (.015, .105), (.02, .105), (.008, .05), (.008, .001)], trio("Laiton"), 2, 0, 12)
    d = Objet("t"); colis(d, .12, .1, .08, 4); pose_(o, d, TR(x - .19, y, z + .169, 10)); [couche(o, TR(x + .19 + a, y, z + .229), [(0, .001), (0, r), (r * 2, r), (r * 2.2, r * .4), (r * 2.8, r * .45), (r * 2.8, .001)], ("Laiton",) * 3, 1, 0, 8) for a, r in ((-.04, .016), (.02, .024))]
def dessus(o, B):
    """Sur le comptoir : balance, ficelle, papier kraft en rouleau, un colis pas fini."""
    z = HAUT_V + .001; balance(o, 14.75, 13.55, z); ficelle(o, 15.2, 13.45, z); d = Objet("t"); colis(d, .34, .26, .2, 1); pose_(o, d, TR(16.05, 13.52, z, 8))
    o.tube([(15.32, 13.75, z + .05), (15.8, 13.72, z + .05)], .05, "Jute", 10); o.tube([(15.29, 13.752, z + .05), (15.83, 13.718, z + .05)], .018, "BoisClair", 8)

# ---------- A : les messageries ----------
def casiers(o, u1, u2, prof=.48):
    """Grands casiers de bois, de niveau, un par magasin."""
    L = u2 - u1; n = 4; Z = (.12, .7, 1.24); T = 1.84; C = "BoisClair"
    def f(q):
        q.boite(-L / 2, 0, -1.1, L / 2, prof - .02, .06, "BoisFonce", .006); q.boite(-L / 2 - .02, 0, .06, L / 2 + .02, prof + .02, .12, C, .008); q.boite(-L / 2, .002, .12, L / 2, .068, T, "BoisFonce", 0); q.boite(-L / 2 - .03, 0, T, L / 2 + .03, prof + .03, T + .05, C, .008); q.boite(-L / 2 - .01, 0, T + .05, L / 2 + .01, .06, T + .1, "BoisFonce", .006)
        for i in range(n + 1): x = -L / 2 + (L - .05) * i / n; q.boite(x, .03, .12, x + .05, prof, T, C + ("", "Omb")[i % 2], .005)
        for z in Z[1:]: q.boite(-L / 2, .03, z - .035, L / 2, prof - .008, z, C + "Omb", 0)
        for i in range(n):  # face à +Y du casier, l'ordre se lit de gauche à droite pour le joueur
            a = L / 2 - (L - .05) * (i + 1) / n; b = a + (L - .05) / n; t, m = MAGASINS[i]; q.boite(a + .3, prof - .06, T + .05, b - .25, prof - .03, T + .34, m, .006); q.texte(t, (a + b) / 2 + .02, prof - .027, T + .13, .13, "Papier", "+Y")
            for j, z in enumerate(Z):
                H = random.Random(i * 7 + j * 3 + 2); x = a + .07; hm = (Z + (T,))[j + 1] - z - .06
                while True:
                    l = H.uniform(.2, .42)
                    if x + l > b - .02: break
                    if H.random() < .82: d = Objet("t"); h = H.uniform(.16, hm); g = H.randrange(99); colis(d, l, .32, h, g); pose_(q, d, TR(x + l / 2, .24 + H.uniform(-.02, .03), z + .001, H.uniform(-4, 4)))
                    x += l + .035
    au_mur(o, 1, (u1 + u2) / 2, 0, f)
def porte_bois(o):
    """Porte de service fermée : deux battants de planches, pentures de fer, barre en travers."""
    z = s(VX2, 14.5) + .02
    for a, b in ((13.8, 14.497), (14.503, 15.2)):
        n = 5; [M_(o, 3, a + (b - a) * i / n + .003, a + (b - a) * (i + 1) / n - .003, -.09, -.04, z, 2.1, "BoisRadio" if i % 2 else "BoisRadioClair", .004) for i in range(n)]
        for h in (.35, 1.75): M_(o, 3, a + .02, b - .02, -.04, -.028, h, h + .07, "FerNuit", .004); [M_(o, 3, u, u + .025, -.028, -.018, h + .022, h + .047, "MetalUse", .003) for u in (a + .08, a + .32, a + .56)]
    M_(o, 3, 14.05, 14.95, -.03, .012, 1.0, 1.1, "BoisClair", .008); [M_(o, 3, u, u + .06, -.03, .03, .97, 1.13, "FerNuit", .004) for u in (14.1, 14.84)]
def chariot(q):
    """Chariot plat, tiré par son timon ; posé en 0, longueur sur X."""
    for i in range(5): q.boite(-.5, -.3 + i * .12 + .003, .2, .5, -.3 + (i + 1) * .12 - .003, .235, "BoisClair" + ("", "Omb", "Clr")[i % 3], .004)
    for y in (-.24, .18): q.boite(-.48, y, .15, .48, y + .06, .2, "BoisFonce", .004)
    for x in (-.34, .34): [couche(q, Matrix.Translation((x, y, .09)) @ Matrix.Rotation(math.pi / 2, 4, "X"), [(-.022, .001), (-.022, .09), (.022, .09), (.022, .001)], ("FerNuit",) * 3, 1, 0, 12) for y in (-.31, .31)]; q.tube([(x, -.31, .09), (x, .31, .09)], .014, "MetalUse", 6); [q.boite(x - .03, y, .09, x + .03, y + .04, .16, "FerNuit", 0) for y in (-.24, .2)]
    q.tube([(.5, -.02, .2), (.62, -.02, .3), (.68, -.02, .55)], .014, "FerNuit", 6); q.tube([(.68, -.12, .55), (.68, .08, .55)], .016, "BoisClair", 6)
    d = Objet("t"); caisse(d, .46, .4, .32); pose_(q, d, TR(-.2, 0, .236, 3)); d = Objet("t"); colis(d, .26, .3, .2, 2); pose_(q, d, TR(.24, .04, .236, -9))
def comptoir_v(o, B):
    x1, x2, y1, y2 = 14.2, 16.4, 13.2, 14.0; z = HAUT_V
    if not B:
        o.boite(x1 + .04, y1 + .05, -1.3, x2 - .04, y2 - .04, z - .06, "BoisFonceOmb", .004); planche(o, x1, y1, z - .06, x2, y2, z, "BoisClair", 5, .01, .2)
        for y, e in ((y1 + .03, .02), (y2 - .04, .02)): [o.boite(x1 + .03 + i * .1783, y, -1.25, x1 + .03 + (i + 1) * .1783 - .006, y + e, z - .06, "BoisFonce" + ("", "Clr", "")[i % 3], .004) for i in range(12)]
        [o.boite(x1 + .02, y1 + .012, h, x2 - .02, y1 + .03, h + .08, "BoisClairOmb", .005) for h in (-.72, .3)]
    else:
        o.boite(x1 + .03, y1 + .03, -1.3, x2 - .03, y2 - .03, z - .05, "VertKiosqueOmb", .004); o.boite(x1, y1, z - .05, x2, y2, z, "ZincClair", .012)
        for i in range(4):
            a = x1 + .06 + i * .525
            for y, e in ((y1 + .012, .02), (y2 - .032, .02)): o.boite(a, y, -.56, a + .505, y + e, z - .09, "VertKiosque", .008); f = y - .012 if y < 13.5 else y + e; o.boite(a + .17, f, .26, a + .33, f + .012, .29, "MetalClair", .003)
def anneau(o, k, u, z): p = W(k, u, .05, z); M_(o, k, u - .05, u + .05, 0, .02, z - .05, z + .05, "FerNuit", .004); o.tube([p + Vector((.045 * math.cos(i * math.pi / 5), 0, -.03 + .045 * math.sin(i * math.pi / 5))) for i in range(11)], .009, "FerNuit", 5)
def livraisons_a(o):
    murs(o, False, ("BriqueParis", "BriqueParisOmb", "BriqueParisClr"), .2)
    for k in range(4):
        for u1, u2 in bouts_v(k): M_(o, k, u1, u2, 0, .04, -1.3, .22, "PierreParis2", .004); M_(o, k, u1, u2, 0, .06, .2, .27, "PierreParis3", .008)
        a, b = (VX1, VX2) if k < 2 else (VY1, VY2); M_(o, k, a, b, 0, .08, 2.48, PLAF, "PierreParis3", .015)
    for u in (16.45, 18.9, 21.35, 23.75):  # piles de pierre contre la brique
        for i in range(7): M_(o, 0, u - .13, min(u + .13, VX2), 0, .1, -.62 + i * .44 if i else -1.3, -.62 + (i + 1) * .44 - .006, ("PierreParis1", "PierreParis3", "PierreParis2")[(i + int(u)) % 3], .008)
    grille(o, lambda i, j: Vector((VX1 + (VX2 - VX1) * i / 14, VY1 + (VY2 - VY1) * j / 6, PLAF)), 14, 6, trio("BoisFonce"), 1.4, 77); [o.boite(x - .08, VY1, PLAF - .17, x + .08, VY2, PLAF, "BoisClairOmb", .012) for x in (14.1, 16.45, 18.9, 21.35, 23.3)]
    lit(o, "BoisFonceOmb", R_=LIV); H = random.Random(6)
    for j in range(23):
        y = 12 + j * .2174; x = 13 - H.uniform(0, 1.4)
        while x < 24: w = H.uniform(1.3, 2.4); [dalle(o, [(a + (.004 if a == x else 0), y + .004), (b - (.004 if b == x + w else 0), y + .004), (b - (.004 if b == x + w else 0), y + .2134), (a + (.004 if a == x else 0), y + .2134)], m, LIV) for m in (H.choice(("BoisClairOmb", "BoisRadio", "BoisRadioClair", "BoisClairOmb")),) for a, b in ((x, x + w / 2), (x + w / 2, x + w))]; x += w
    casiers(o, 16.5, 23.3); porte_bois(o); comptoir_v(o, False); dessus(o, False); panneau_v(o, False)
    # ce qui est rond a fini en bas : trois tonneaux dans le coin
    for x, y, t in ((13.62, 12.58, 125), (14.02, 12.98, 128), (13.5, 13.52, 100)): tonneau_roule(o, x, y, t)
    penche(o, tonneau, 13.55, 16.4, 20)
    # le chariot est attaché au mur, sinon il partirait
    penche(o, chariot, 19.75, 12.85, 8); anneau(o, 0, 21.0, .42); p = pente(19.75, 12.85) @ Matrix.Rotation(math.radians(8), 4, "Z") @ Vector((.5, -.1, .18)); r = W(0, 21.0, .055, .36); o.tube([p, p.lerp(r, .5) + Vector((0, 0, -.03)), r], .013, "Jute", 6); o.tube([r + Vector((-.03, .01, .0)), r + Vector((.0, .03, .03)), r + Vector((.03, .01, 0)), r + Vector((.01, .02, -.14))], .012, "Jute", 5)
    lot(o, ((22.3, 12.6, 5, .5, .4, .34, 3, 0), (22.85, 12.62, -8, .42, .4, .26, 1, 0), (22.45, 12.6, 14, .34, .3, .22, 5, .345), (17.3, 12.5, 12, .4, .34, .26, 7, 0)))
    [lampe_(o, x, y, 1.85, trio("Zinc")) for x, y in ((15.3, 14.6), (18.7, 14.5), (22.0, 14.5))]

# ---------- B : le quai aux rouleaux ----------
CY1, CY2 = 16.02, 16.62
def rouleaux(o, x1, x2):
    """Convoyeur à rouleaux, sans moteur. Ses pieds ont tous la même taille : il penche avec le sol."""
    h = lambda x: s(x, 16.3) + .6; n = 12
    for y in (CY1, CY2):
        p = [Vector((x1 + (x2 - x1) * i / n, y, h(x1 + (x2 - x1) * i / n))) for i in range(n + 1)]
        for a, b in zip(p, p[1:]): L = [a + Vector((0, e, z)) for e, z in ((-.02, -.09), (.02, -.09), (.02, .03), (-.02, .03))] + [b + Vector((0, e, z)) for e, z in ((-.02, -.09), (.02, -.09), (.02, .03), (-.02, .03))]; maille(o, L, [("VertKiosque", (0, 4, 5, 1)), ("VertKiosqueOmb", (1, 5, 6, 2)), ("VertKiosqueClr", (2, 6, 7, 3)), ("VertKiosque", (3, 7, 4, 0))])
    x = x1 + .08
    while x < x2: o.tube([(x, CY1 + .02, h(x) - .02), (x, CY2 - .02, h(x) - .02)], .028, ("MetalClair", "MetalClairOmb")[round(x * 7) % 2], 7); x += .125
    for i in range(7):
        x = x1 + .1 + (x2 - x1 - .2) * i / 6
        for y in (CY1, CY2): o.boite(x - .025, y - .025, s(x, y) - .02, x + .025, y + .025, h(x) - .06, "VertKiosqueOmb", .004); o.boite(x - .06, y - .05, s(x, y) - .02, x + .06, y + .05, s(x, y) + .02, "FerNuit", .003)
        o.boite(x - .015, CY1, h(x) - .36, x + .015, CY2, h(x) - .33, "VertKiosqueOmb", 0)
    o.boite(x1 - .03, CY1 - .02, h(x1) - .1, x1, CY2 + .02, h(x1) + .3, "NoteJaune", .006)  # la butée
    return h
def sur_rouleaux(o, h, x, dy, l, p, H_, g, dz=0, t=0):
    a = math.atan2(h(x + .2) - h(x - .2), .4); d = Objet("t"); colis(d, l, p, H_, g); pose_(o, d, Matrix.Translation((x, 16.32 + dy, h(x) + .012)) @ Matrix.Rotation(-a, 4, "Y") @ Matrix.Translation((0, 0, dz)) @ Matrix.Rotation(math.radians(t + 180), 4, "Z"))
def porte_fer(o):
    """Porte de service fermée : deux battants de tôle verte, hublots, barre anti-panique."""
    z = s(VX2, 14.5) + .02
    for a, b in ((13.8, 14.497), (14.503, 15.2)):
        M_(o, 3, a, b, -.09, -.045, z, 2.1, "VertKiosque", .006); M_(o, 3, a + .07, b - .07, -.045, -.037, .1, .82, "VertKiosqueClr", .006); M_(o, 3, a + .18, b - .18, -.045, -.034, 1.3, 1.82, "FerNuit", .006); M_(o, 3, a + .21, b - .21, -.034, -.031, 1.33, 1.79, "VitreNuit", 0); [M_(o, 3, u, u + .012, -.031, -.024, 1.33, 1.79, "FerNuit", 0) for u in (a + .3, b - .31)]
        M_(o, 3, a + .06, b - .06, .0, .03, .98, 1.03, "RougeEmail", .008); [M_(o, 3, u, u + .04, -.045, .0, .97, 1.04, "FerNuit", .003) for u in (a + .1, b - .14)]
def transpalette(q):
    """Transpalette et sa palette chargée, fourches le long de X."""
    for x in (-.5, -.04, .42): q.boite(x, -.36, .0, x + .1, .36, .07, "BoisClairOmb", .003)
    for i in range(6): q.boite(-.52, -.36 + i * .122, .07, .54, -.36 + i * .122 + .1, .09, "BoisClair" + ("", "Clr", "Omb")[i % 3], .003)
    for x, y, t, l, p, h, g, z in ((-.24, -.1, 4, .5, .44, .3, 3, .091), (.28, .06, -6, .4, .4, .24, 4, .091), (-.2, -.08, -10, .36, .3, .2, 8, .396)): d = Objet("t"); colis(d, l, p, h, g); pose_(q, d, TR(x, y, z, t))
    q.boite(.56, -.2, .06, .72, .2, .3, "OrangeEmail", .015); [q.boite(-.3, y, .03, .6, y + .1, .068, "OrangeEmail", 0) for y in (-.2, .1)]
    for y in (-.12, .12): couche(q, Matrix.Translation((.66, y, .07)) @ Matrix.Rotation(math.pi / 2, 4, "X"), [(-.03, .001), (-.03, .07), (.03, .07), (.03, .001)], ("PlastiqueNoir",) * 3, 1, 0, 12)
    q.tube([(.68, 0, .28), (.8, 0, .74)], .018, "FerNuit", 6); q.tube([(.8, -.13, .76), (.8, .13, .76)], .02, "PlastiqueNoir", 6)
def livraisons_b(o):
    murs(o, True, trio("MurCreme"), .5)
    for k in range(4):
        for u1, u2 in bouts_v(k): M_(o, k, u1, u2, 0, .02, -1.3, .52, "VertKiosque", .004); M_(o, k, u1, u2, 0, .03, .5, .56, "FerNuit", .004)
        a, b = (VX1, VX2) if k < 2 else (VY1, VY2); M_(o, k, a, b, 0, .09, 2.5, PLAF, "VertKiosqueOmb", .01)
    grille(o, lambda i, j: Vector((VX1 + (VX2 - VX1) * i / 14, VY1 + (VY2 - VY1) * j / 6, PLAF)), 14, 6, trio("MurCreme"), 1.4, 78)
    for x in (14.1, 16.45, 18.9, 21.35, 23.3):  # poutrelles de fer en I et leurs poteaux
        o.boite(x - .07, VY1, PLAF - .2, x + .07, VY2, PLAF - .18, "VertKiosque", 0); o.boite(x - .015, VY1, PLAF - .18, x + .015, VY2, PLAF, "VertKiosqueOmb", 0)
        for k in (0, 1):
            if k == 0 and 14.5 < x < 16.2: continue
            M_(o, k, x - .06, x + .06, .03, .05, -1.3, PLAF - .2, "VertKiosque", 0); M_(o, k, x - .012, x + .012, .05, .12, -1.3, PLAF - .2, "VertKiosqueOmb", 0); M_(o, k, x - .06, x + .06, .12, .14, -1.3, PLAF - .2, "VertKiosque", 0)
    for a, b in ((14.3, 16.25), (16.65, 18.7), (19.1, 21.15), (21.55, 23.1)):  # fenêtres hautes, il fait nuit
        M_(o, 1, a, b, 0, .03, 1.72, 2.36, "FerNuit", .004); n = 5; [M_(o, 1, a + .03 + (b - a - .03) * i / n, a + (b - a - .03) * (i + 1) / n, .03, .033, z, z + .275, "VitreNuit", 0) for i in range(n) for z in (1.75, 2.055)]
    for (t, m), u in zip(MAGASINS, (15.3, 17.65, 20.1, 22.3)): M_(o, 1, u - .48, u + .48, 0, .03, 1.24, 1.56, m, .008); ecrit_(o, 1, t, u, .033, 1.335, .14, "Papier")
    # béton coulé par plaques, allée peinte
    lit(o, "JointPave", R_=LIV); Y = ((12, 12.98), (12.98, 14.03), (14.1, 15.0), (15.07, 16.0), (16.0, 17.0)); H = random.Random(3)
    for j, (a, b) in enumerate(Y):
        for i in range(12): x = 13 - .5 * (j % 2) + i; [dalle(o, [(c + (.006 if c == x else 0), a + .005), (c + .5 - (.006 if c > x else 0), a + .005), (c + .5 - (.006 if c > x else 0), b - .005), (c + (.006 if c == x else 0), b - .005)], m, LIV) for m in (("BetonNu", "BetonNuOmb", "BetonNu", "BetonNuClr")[H.randrange(4)],) for c in (x, x + .5)]
    for y in (14.03, 15.0): [dalle(o, [(13 + i * .5, y), (13.5 + i * .5, y), (13.5 + i * .5, y + .07), (13 + i * .5, y + .07)], "NoteJaune", LIV) for i in range(22)]
    porte_fer(o); comptoir_v(o, True); dessus(o, True); panneau_v(o, True)
    h = rouleaux(o, 13.5, 23.2); x = 13.52; H = random.Random(8); haut_ = []
    for g in range(9):  # tous les colis ont glissé contre la butée
        l, e = H.uniform(.26, .42), H.uniform(.2, .34); sur_rouleaux(o, h, x + l / 2, H.uniform(-.03, .03), l, H.uniform(.36, .48), e, g); haut_.append((x + l / 2, e, l)); x += l + .006
    for i in (0, 2, 4): (a, e, l) = haut_[i]; sur_rouleaux(o, h, a, .02, l * .8, .3, .18, i + 20, e + .001, 9 * (i - 2))
    sur_rouleaux(o, h, 20.4, 0, .4, .4, .26, 12, 0, 4)
    lot(o, ((13.55, 12.5, 24, .42, .34, .28, 5, 0), (14.05, 12.55, -15, .34, .3, .24, 2, 0), (13.6, 13.0, 60, .36, .3, .2, 1, 0), (13.6, 12.55, 50, .3, .26, .2, 9, .285)))
    penche(o, transpalette, 20.3, 12.85, 5)
    for x, y in ((19.73, 12.6), (19.7, 13.0)): penche(o, lambda q: maille(q, [Vector(v) for v in ((-.09, -.06, 0), (.09, -.06, 0), (.09, .06, 0), (-.09, .06, 0), (.09, -.06, .08), (.09, .06, .08))], [("RougeEmail", (0, 4, 5, 3)), ("RougeEmail", (0, 1, 4)), ("RougeEmail", (3, 5, 2)), ("RougeEmail", (1, 2, 5, 4))]), x, y, 5)
    [lampe_(o, x, y, 1.85, trio("VertKiosque")) for x, y in ((15.3, 14.6), (18.7, 14.5), (22.0, 14.5))]

@chez_livreur
def les_livraisons(o, B): (livraisons_b if B else livraisons_a)(o)
