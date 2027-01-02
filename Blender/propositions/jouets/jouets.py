"""Le magasin de jouets de la galerie (plan B, X 0-6, Y 5-12, Y = le Z du plan), entre la place et l'escalier 1. Z la hauteur.
Le sol est la même cuvette : il descend vers le kiosque, donc vers la porte de la place. Murs, comptoir et rayons sont de niveau.
A : le coffre à jouets (rayons rouges, jouets de bois, cheval à bascule, théâtre de Guignol). B : le ciel de papier (murs de nuit, étoiles, cerfs-volants et ballons pendus, robots).
Du plan : le comptoir sert de cachette (4,3 ; 8,6), la radio est piratable (0,5 ; 10,8). Rien d'autre ne cache."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cafe"))
from cafe import *
import cafe as K_
JOUETS = (0.0, 5.15, 6.0, 12.0); JX, JY1, JY2 = 5.85, 5.15, 11.85
PORTES_J = {0: (), 1: ((2.0, 3.2, 1.7),), 2: (), 3: ((7.9, 9.3, 1.55),)}
HAUT_J = .66   # dessus du comptoir : 1,1 m côté cachette, 1,22 m côté place
for n, h, b in (("NuitMur", "#22386b", 0), ("NuitMurOmb", "#1c3060", 0), ("NuitMurClr", "#294378", 0), ("Peluche", "#a9743f", 0), ("PelucheOmb", "#945f33", 0), ("PelucheClr", "#bd8850", 0)): couleur(n, h, b)
def W(k, u, d, h): return Vector(((u, JY1 + d, h), (u, JY2 - d, h), (d, u, h), (JX - d, u, h))[k])
def bouts_j(k):
    a, b = (0, JX) if k < 2 else (JY1, JY2); r = []; p = a
    for u1, u2, h in PORTES_J[k]: r.append((p, u1)); p = u2
    return r + [(p, b)]
def chez_jouets(f):
    """Les outils du café (murs, plaques, prises), le temps de ce dessin, dans la pièce des jouets."""
    def g(*a):
        garde = K_.W, K_.PORTES, K_.bouts; K_.W, K_.PORTES, K_.bouts = W, PORTES_J, bouts_j
        try: return f(*a)
        finally: K_.W, K_.PORTES, K_.bouts = garde
    return g
TOUR_ = (0, 180, -90, 90)
def sur_mur(o, k, u, d, z, f, t=0): q = Objet("t"); f(q); p = W(k, u, d, z); pose_(o, q, TR(p.x, p.y, p.z, TOUR_[k] + t))
C6 = ("RougeEmail", "BleuEmail", "NoteJaune", "VertKiosque", "OrangeEmail", "CremeEmail")

# ---------- Les jouets : posés en 0, de face vers +Y ----------
def boule(o, c, r, tons, g=0, n=9, b=.02, M=Matrix()):
    r = (r, r, r) if isinstance(r, (int, float)) else r
    couche(o, M @ Matrix.Translation(c) @ Matrix.Diagonal((*r, 1)), [(-1, .001), (-.8, .6), (-.32, .95), (.32, .95), (.8, .6), (1, .001)], tons, g, b, n)
def ours(q, k=1.0, m="Peluche"):
    T, V = trio(m), trio("PapierJauni"); d = Objet("t"); boule(d, (0, 0, .115), (.085, .07, .1), T, 1); boule(d, (0, .035, .11), (.05, .045, .065), V, 2); boule(d, (0, .01, .255), (.075, .068, .068), T, 3); boule(d, (0, .072, .238), (.032, .025, .025), V, 4); boule(d, (0, .096, .247), .011, ("PlastiqueNoir",) * 3, 0, 6)
    for i in (-1, 1): boule(d, (i * .056, 0, .315), (.028, .016, .028), T, 5 + i); boule(d, (i * .03, .067, .272), .0085, ("PlastiqueNoir",) * 3, 0, 6); boule(d, (i * .09, .035, .15), (.03, .045, .034), T, 7 + i); boule(d, (i * .058, .085, .035), (.036, .062, .036), T, 9 + i); boule(d, (i * .058, .143, .037), (.024, .008, .024), V, 3)
    pose_(q, d, Matrix.Scale(k, 4))
def cube(q, x, y, z, a, m, t, tour=0):
    d = Objet("t"); d.boite(-a / 2, -a / 2, 0, a / 2, a / 2, a, "BoisClair", a * .06); [d.boite(*v, m, 0) for v in ((-a * .38, a / 2, a * .12, a * .38, a / 2 + .002, a * .88), (a / 2, -a * .38, a * .12, a / 2 + .002, a * .38, a * .88), (-a / 2 - .002, -a * .38, a * .12, -a / 2, a * .38, a * .88), (-a * .38, -a / 2 - .002, a * .12, a * .38, -a / 2, a * .88))]
    for f, p in (("+Y", (0, a / 2 + .0035, a / 2)), ("+X", (a / 2 + .0035, 0, a / 2)), ("-X", (-a / 2 - .0035, 0, a / 2))): d.texte(t, *p, a * .55, "Papier" if m != "CremeEmail" else "RougeEmail", f)
    pose_(q, d, TR(x, y, z, tour))
def pile_cubes(q): cube(q, -.075, 0, 0, .12, "RougeEmail", "A", 8); cube(q, .075, .01, 0, .12, "BleuEmail", "B", -6); cube(q, .0, 0, .12, .12, "VertKiosque", "C", 14)
def roue(q, x, y, r, m="PlastiqueNoir", e=.016): couche(q, Matrix.Translation((x, y, r)) @ Matrix.Rotation(math.pi / 2, 4, "X"), [(-e, .001), (-e, r), (e, r), (e, .001)], (m,) * 3, 1, 0, 10); couche(q, Matrix.Translation((x, y, r)) @ Matrix.Rotation(math.pi / 2, 4, "X"), [(-e - .003, .001), (-e - .003, r * .4), (e + .003, r * .4), (e + .003, .001)], trio("NoteJaune"), 1, 0, 8)
def loco(q, m="RougeEmail"):
    q.boite(-.13, -.045, .035, .13, .045, .06, "BoisFonce", .006); couche(q, Matrix.Translation((-.04, 0, .1)) @ Matrix.Rotation(math.pi / 2, 4, "Y"), [(0, .001), (0, .042), (.15, .042), (.16, .03), (.16, .001)], trio(m), 3, .004, 11); q.boite(-.12, -.045, .06, -.035, .045, .17, m, .006); q.boite(-.13, -.055, .17, -.025, .055, .182, "BoisFonce", .004); [q.boite(-.1, y, .11, -.055, y + .002, .155, "NoteJaune", 0) for y in (-.047, .045)]
    couche(q, Matrix.Translation((.08, 0, .135)), [(0, .014), (.03, .014), (.045, .024), (.055, .022), (.055, .001)], trio("PlastiqueNoir"), 1, 0, 9); [roue(q, x, y, .03) for x in (-.085, 0, .085) for y in (-.05, .05)]
def wagon(q, m, g=0):
    q.boite(-.09, -.045, .035, .09, .045, .05, "BoisFonce", .005); q.boite(-.085, -.042, .05, .085, .042, .1, m, .006); [roue(q, x, y, .025) for x in (-.055, .055) for y in (-.05, .05)]; [boule(q, (x, 0, .11), .027, trio(C6[(g + i) % 5]), i, 7) for i, x in enumerate((-.05, 0, .05))]; q.tube([(.09, 0, .045), (.125, 0, .045)], .004, "Laiton", 4)
def voiture(q, m):
    mou(q, -.1, -.045, .025, .1, .045, .068, .014, trio(m), 2, bosse=.001, pas=.05); mou(q, -.055, -.038, .066, .045, .038, .108, .014, trio(m), 5, bosse=.001, pas=.04); [q.boite(-.04, y, .074, .03, y + .003, .098, "VitreNuit", 0) for y in (-.0405, .0375)]; [roue(q, x, y, .024) for x in (-.062, .062) for y in (-.044, .044)]
def toupie(q, g=0): couche(q, Matrix(), [(0, .001), (.03, .012), (.075, .075), (.1, .08), (.125, .055), (.135, .014), (.18, .01), (.185, .016), (.195, .001)], (C6[g % 5], C6[(g + 2) % 5], "CremeEmail"), g, .0, 12)
def quilles(q):
    for i, x in enumerate((-.1, 0, .1)): couche(q, TR(x, .02 * (i % 2), 0), [(0, .001), (0, .026), (.06, .038), (.13, .02), (.15, .017), (.175, .026), (.2, .02), (.21, .001)], trio("BoisClair"), i, .003, 10); couche(q, TR(x, .02 * (i % 2), .125), [(0, .0225), (.012, .0205)], trio(C6[i]), i, 0, 10)
def soldat(q, m="RougeEmail"):
    for i in (-1, 1): couche(q, TR(i * .018, 0, 0), [(0, .001), (0, .018), (.085, .017), (.085, .001)], trio("BleuSombre"), 1, 0, 8); q.tube([(i * .045, 0, .17), (i * .05, .012, .1)], .011, m, 6)
    couche(q, TR(0, 0, .085), [(0, .03), (.09, .038), (.1, .02), (.1, .001)], trio(m), 2, 0, 10); boule(q, (0, 0, .208), .026, trio("BoisClair"), 2, 9); couche(q, TR(0, 0, .222), [(0, .027), (.06, .03), (.066, .001)], trio("PlastiqueNoir"), 2, 0, 10); q.boite(-.03, .036, .12, .03, .04, .132, "NoteJaune", 0); [q.boite(x - .003, .024, .21, x + .003, .027, .216, "PlastiqueNoir", 0) for x in (-.01, .01)]
def boite_jeu(q, g=0):
    """Pile de boîtes de jeu : un motif simple sur la tranche, rien d'écrit."""
    z = 0
    for i in range(3 + g % 2):
        m = C6[(g + i * 2) % 6]; e = .05 + .012 * ((g + i) % 3); w = .16 - .012 * i; q.boite(-w, -.1, z, w, .1, z + e, m, .005); n = C6[(g + i * 2 + 1) % 6]; [q.boite(x - .013, .1, z + e / 2 - .013, x + .013, .102, z + e / 2 + .013, n, 0) for x in [-.09 + .045 * j for j in range(5)]]; z += e + .001
def robot(q, m="Etain"):
    for i in (-1, 1): q.boite(i * .035 - .022, -.03, 0, i * .035 + .022, .045, .02, "RougeEmail", .004); q.boite(i * .035 - .014, -.015, .02, i * .035 + .014, .015, .08, "MetalFonce", .003); q.tube([(i * .075, 0, .17), (i * .098, .01, .14), (i * .095, .04, .1)], .011, "MetalFonce", 6)
    q.boite(-.07, -.045, .08, .07, .045, .19, m, .01); q.boite(-.05, -.04, .2, .05, .04, .275, m, .01); q.tube([(0, 0, .19), (0, 0, .202)], .02, "MetalFonce", 8); q.boite(-.045, .045, .1, .045, .048, .17, "BleuEmail", 0); q.tube([(0, 0, .275), (0, 0, .31)], .004, "MetalFonce", 4); boule(q, (0, 0, .315), .01, ("RougeEmail",) * 3, 0, 6)
    for i in (-1, 1): boule(q, (i * .022, .041, .245), (.012, .006, .012), ("NoteJaune",) * 3, 0, 8); boule(q, (i * .022, .049, .14), (.01, .005, .01), (C6[i % 3],) * 3, 0, 7)
def fusee(q):
    couche(q, Matrix(), [(.03, .001), (.03, .035), (.08, .05), (.18, .05), (.25, .032), (.3, .001)], trio("CremeEmail"), 1, .001, 12); couche(q, Matrix(), [(.235, .039), (.255, .032), (.306, .001)], trio("RougeEmail"), 1, 0, 12); boule(q, (0, .046, .17), (.018, .008, .018), ("BleuEmail",) * 3, 0, 9)
    for i in range(3): a = i * 2.094 + .5; d = Objet("t"); d.boite(.035, -.005, 0, .09, .005, .09, "RougeEmail", .004); pose_(q, d, Matrix.Rotation(a, 4, "Z"))
def maison(q, k=1.0):
    d = Objet("t"); d.boite(-.2, -.12, 0, .2, .12, .3, "CremeEmail", .004); T = "RougeEmail"
    for s_ in (-1, 1): e = Objet("t"); e.boite(-.01, -.14, 0, .27, .14, .016, T, .003); pose_(d, e, Matrix.Translation((s_ * .222, 0, .285)) @ Matrix.Rotation(math.pi if s_ > 0 else 0, 4, "Z") @ Matrix.Rotation(-.72, 4, "Y"))
    toile(d, [Vector((-.2, .115, .3)), Vector((.2, .115, .3)), Vector((0, .115, .475))], [(0, 1, 2)], "CremeEmail"); toile(d, [Vector((-.2, -.115, .3)), Vector((.2, -.115, .3)), Vector((0, -.115, .475))], [(0, 1, 2)], "CremeEmail")
    for x, z in ((-.12, .19), (.0, .19), (.12, .19), (-.12, .06), (.12, .06)): d.boite(x - .036, .12, z, x + .036, .124, z + .075, "BleuEmail", 0); d.boite(x - .03, .124, z + .006, x + .03, .126, z + .069, "FenetreHabitant", 0); d.boite(x - .003, .126, z + .006, x + .003, .128, z + .069, "BleuEmail", 0)
    d.tube([(0, -.143, .487), (0, .143, .487)], .017, T, 6)
    d.boite(-.035, .12, .0, .035, .126, .12, "VertKiosque", 0); pose_(q, d, Matrix.Scale(k, 4))
def cheval(q):
    """Cheval à bascule, couché vers +X."""
    T = trio("BoisClair"); boule(q, (0, 0, .5), (.27, .12, .13), T, 2, 11); d = Objet("t"); boule(d, (0, 0, 0), (.085, .06, .2), T, 4, 10); pose_(q, d, Matrix.Translation((.25, 0, .66)) @ Matrix.Rotation(.5, 4, "Y")); boule(q, (.385, 0, .8), (.13, .055, .066), T, 6, 10)
    for y in (-.035, .035): boule(q, (.31, y, .885), (.017, .012, .04), T, 3, 7); boule(q, (.385, y * 1.55, .825), .011, ("PlastiqueNoir",) * 3, 0, 6)
    for i in range(6): t = i / 5; boule(q, (.27 - .16 * t, 0, .87 - .26 * t), (.05, .028, .05), trio("BoisFonce"), i, 7)
    q.tube([(-.26, 0, .54), (-.36, 0, .52), (-.4, 0, .4), (-.39, 0, .3)], .025, "BoisFonce", 7); mou(q, -.12, -.125, .57, .12, .125, .645, .03, trio("RougeEmail"), 3, bosse=.004, pas=.07); q.boite(-.03, -.128, .4, .03, .128, .6, "NoteJaune", .006); q.tube([(.31, -.09, .72), (.31, .09, .72)], .013, "RougeEmail", 7)
    q.tube([(.47, .05, .79), (.36, .066, .74), (.22, .1, .66)], .006, "RougeEmail", 4); q.tube([(.47, -.05, .79), (.36, -.066, .74), (.22, -.1, .66)], .006, "RougeEmail", 4)
    for x, dx in ((.17, .1), (-.17, -.1)): [q.tube([(x, y, .44), (x + dx, y * 1.7, .1)], .026, "BoisClair", 7) for y in (-.08, .08)]
    for y in (-.145, .145): L = [Vector((x, y, .02 + .28 * (x / .6) ** 2)) for x in [-.55 + 1.1 * i / 10 for i in range(11)]]; q.tube([p + Vector((0, 0, .012)) for p in L], .024, "RougeEmail", 6)
    for x in (-.32, .32): q.tube([(x, -.145, .115), (x, .145, .115)], .016, "BoisFonce", 6)
def etoile(o, k, u, z, r, m="NoteJaune", d=.006): L = [W(k, u + r * (1 if i % 2 == 0 else .42) * math.sin(i * math.pi / 5), d, z + r * (1 if i % 2 == 0 else .42) * math.cos(i * math.pi / 5)) for i in range(10)] + [W(k, u, d, z)]; toile(o, L, [(i, (i + 1) % 10, 10) for i in range(10)], m)
def fil(o, x, y, z): o.tube([(x, y, z), (x, y, PLAF - .02)], .003, "Papier", 4)
def cerf_volant(o, x, y, z, tour, a, b, k=1.0):
    """Pendu à plat sous le plafond, sa queue tombe d'aplomb."""
    P = [Vector(v) * k for v in ((0, .42, 0), (.28, .1, .02), (0, -.5, 0), (-.28, .1, .02), (0, .1, .06))]; d = Objet("t"); toile(d, P, [(0, 4, 1)], a); toile(d, P, [(1, 4, 2)], b); toile(d, P, [(2, 4, 3)], a); toile(d, P, [(3, 4, 0)], b); d.tube([P[0], P[4], P[2]], .006, "BoisClair", 4); d.tube([P[3], P[4], P[1]], .006, "BoisClair", 4); pose_(o, d, Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(tour), 4, "Z") @ Matrix.Rotation(.95, 4, "X")); M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(tour), 4, "Z") @ Matrix.Rotation(.95, 4, "X"); fil(o, *(M @ P[4])); c = M @ P[2]
    o.tube([c, c + Vector((0, 0, -.36 * k))], .003, "Papier", 4)
    for i in range(4): h = c + Vector((0, 0, -.08 * k * (i + 1))); toile(o, [h, h + Vector((.05, .02, .025)), h + Vector((.05, .02, -.025)), h + Vector((-.05, -.02, .025)), h + Vector((-.05, -.02, -.025))], [(0, 1, 2), (0, 4, 3)], (a, b)[i % 2])
def montgolfiere(o, x, y, z, r, a, b):
    n = 12; H = ((-1.25, .28), (-.9, .55), (-.4, .9), (.1, 1), (.55, .82), (.88, .46), (1, .001)); L = [Vector((x + r * w * math.cos(2 * math.pi * i / n), y + r * w * math.sin(2 * math.pi * i / n), z + r * h)) for h, w in H for i in range(n)]
    maille(o, L, [((a, b)[i % 2], (j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)) for j in range(len(H) - 1) for i in range(n)]); maille(o, L[:n], [("LampePapier", tuple(range(n))[::-1])])
    q = z - r * 2.05; [o.tube([(x + sx * r * .16, y + sy * r * .16, q + r * .2), (x + sx * r * .2, y + sy * r * .2, z - r * 1.24)], .003, "Papier", 4) for sx in (-1, 1) for sy in (-1, 1)]; o.boite(x - r * .2, y - r * .2, q - r * .1, x + r * .2, y + r * .2, q + r * .22, "BoisRadioClair", .006); fil(o, x, y, z + r * .99)
def avion(o, x, y, z, tour, m):
    d = Objet("t"); couche(d, Matrix.Translation((-.22, 0, 0)) @ Matrix.Rotation(math.pi / 2, 4, "Y"), [(0, .001), (0, .02), (.25, .05), (.4, .05), (.42, .03), (.42, .001)], trio(m), 2, .002, 10); [d.boite(.03, -.32, h, .14, .32, h + .012, "BoisClair", .004) for h in (-.045, .085)]; d.boite(-.22, -.11, .0, -.15, .11, .01, "BoisClair", .003); d.boite(-.22, -.005, 0, -.15, .005, .09, m, .003); [d.tube([(xx, yy, -.035), (xx, yy, .088)], .005, "BoisFonce", 4) for xx in (.05, .12) for yy in (-.22, .22)]; d.boite(.2, -.09, -.012, .212, .09, .012, "BoisFonce", .003); pose_(o, d, TR(x, y, z, tour)); fil(o, x + .085 * math.cos(math.radians(tour)), y + .085 * math.sin(math.radians(tour)), z + .095)
def ballon_sol(o, x, y, r, a, b, g):
    n = 12; H = [(-math.cos(math.pi * j / 6), math.sin(math.pi * j / 6)) for j in range(7)]; R = Matrix.Rotation(1.1, 3, Vector((math.cos(g), math.sin(g), 0))); c = Vector((x, y, s(x, y) + r * 1.01)); L = [c + R @ (Vector((max(w, .001) * math.cos(2 * math.pi * i / n), max(w, .001) * math.sin(2 * math.pi * i / n), h)) * r) for h, w in H for i in range(n)]
    maille(o, L, [((a, b, "CremeEmail")[(i // 2) % 3], (j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)) for j in range(6) for i in range(n)])
def au_sol(o, f, x, y, tour): penche(o, f, x, y, tour)
def billes(o, x, y1, y2, n, g):
    """Des billes, toutes au point bas, contre le mur."""
    H = random.Random(g)
    for i in range(n): u, v = x - .02 - .1 * H.random() ** 2.5, H.uniform(y1, y2); boule(o, (u, v, s(u, v) + .018), .018, (C6[i % 5],) * 3, i, 6, 0)

# ---------- La pièce ----------
def commun_j(o, B, noir=True):
    C = "BoisFonce" if not B else "BoisClairOmb"
    if noir:  # sans l'escalier 1 : du noir
        for a in ((1.7, 13.2, -1, 3.5, 13.24, 2), (1.68, JY2 + .02, -1, 1.7, 13.2, 2), (3.5, JY2 + .02, -1, 3.52, 13.2, 2), (1.7, JY2 + .02, 1.96, 3.5, 13.2, 2), (1.7, JY2 + .16, -1, 3.5, 13.2, s(2.2, 12.6) - .03)): o.boite(*a, "VilleSol", 0)
    # porte vitrée de la place, deux battants repliés contre le mur
    for y1, y2 in ((7.12, 7.78), (9.42, 10.08)):
        z = max(s(JX, y1), s(JX, y2)) + .015; x = JX - .1; [o.boite(x, a, z, x + .04, b, 1.53, C, .005) for a, b in ((y1, y1 + .08), (y2 - .08, y2))]; [o.boite(x + .002, y1 + .07, a, x + .038, y2 - .07, b, C, .005) for a, b in ((z, z + .5), (1.41, 1.528), (.62, .67))]
        o.boite(x + .016, y1 + .07, z + .49, x + .022, y2 - .07, 1.42, "VitreNuit", 0); y = y1 + .04 if y1 < 8 else y2 - .04; o.boite(x - .035, y - .015, .28, x, y + .015, .48, "Laiton", .005)
def radio_j(o, B):
    """La radio du plan : sur son meuble de niveau, branchée au mur. Lampe verte et trois arcs = piratable."""
    x1, x2, y1, y2 = .15, .85, 10.4, 11.2; b = s(x1, y1); z = max(s(x, y) for x in (x1, x2) for y in (y1, y2)) + .012 + .7; C = "RougeEmail" if not B else "BoisClair"
    o.boite(x1, y1, z - .64, x2, y2, z - .03, C, .008); o.boite(x1 - .02, y1 - .02, z - .03, x2 + .02, y2 + .02, z, "BoisFonce" if not B else "BoisClairOmb", .008)
    for i, (x, y) in enumerate(((x1 + .06, y1 + .06), (x2 - .06, y1 + .06), (x2 - .06, y2 - .06), (x1 + .06, y2 - .06))): o.boite(x - .03, y - .03, z - .7, x + .03, y + .03, z - .63, "BoisFonce", .004); z - .7 - s(x, y) > .012 and cale(o, x, y, z - .7, i, .08)
    for i in (0, 1): a = y1 + .04 + i * .37; o.boite(x2, a, z - .6, x2 + .012, a + .35, z - .07, C + "Clr" if C + "Clr" in matieres else C, .006); boule(o, (x2 + .024, y1 + .34 + i * .12, z - .33), .015, trio("Laiton"), 1, 7)
    d = Objet("t"); mou(d, -.2, -.08, 0, .2, .08, .25, .03, trio("BoisRadio"), 3, bosse=.001, pas=.09); d.boite(-.175, .078, .03, .03, .084, .22, "PapierJauni", .004); [d.boite(-.165, .084, .045 + i * .024, .02, .088, .055 + i * .024, "BoisRadioSombre", 0) for i in range(7)]; d.boite(.05, .078, .13, .175, .084, .22, "RadioCadran", .003); d.boite(.105, .084, .135, .109, .087, .215, "RougeEmail", 0); [couche(d, Matrix.Translation((x, .08, .06)) @ Matrix.Rotation(-math.pi / 2, 4, "X"), [(0, .001), (0, .02), (.02, .018), (.02, .001)], trio("Laiton"), 1, 0, 10) for x in (.075,)]
    d.tube([(-.17, -.03, .24), (-.24, -.04, .5)], .004, "MetalClair", 5); c = Vector((.145, .0865, .05)); d.boite(c.x - .007, .08, c.z - .012, c.x + .007, .0865, c.z + .002, "VoyantVert", 0)
    for r_ in (.02, .034, .048): d.tube([c + Vector((r_ * math.sin(a), 0, r_ * math.cos(a) - .008)) for a in (-.8, -.4, 0, .4, .8)], .0036, "VoyantVert", 4)
    pose_(o, d, TR(.5, 10.8, z, -90)); q = prise_m(o, 2, 10.18, z - .32, .03); cable(o, [q, q + Vector((.03, .02, -.09)), Vector((.08, 10.3, z - .28)), Vector((.09, 10.42, z + .012)), Vector((.2, 10.55, z + .012)), Vector((.4, 10.7, z + .06))])
def rayon(o, k, u1, u2, prof, Z, cote, dessus, fond, faire, bas=True):
    """Rayonnage de niveau : le sol passe dessous en biais. faire(i, j) donne le jouet de la case."""
    h = Z[-1] + .42; n = max(1, round((u2 - u1) / 1.0)); M_(o, k, u1, u2, .004, .058, Z[0] - .05, h, fond, 0)
    if bas: M_(o, k, u1 + .02, u2 - .02, .0, prof - .02, -1.0, Z[0] - .04, cote, .004)
    for i in range(n + 1): u = u1 + (u2 - u1 - .035) * i / n; M_(o, k, u, u + .035, .0, prof, Z[0] - .05, h, cote, .005)
    for z in Z + (h,): M_(o, k, u1 - .015, u2 + .015, 0, prof + .012, z - .035, z, dessus, .006)
    if bas:
        for i in range(n): a = u1 + (u2 - u1) * i / n + .05; b = u1 + (u2 - u1) * (i + 1) / n - .05; M_(o, k, a, b, prof - .02, prof - .006, Z[0] - .42, Z[0] - .09, cote + "Clr" if cote + "Clr" in matieres else cote, .008); p = W(k, (a + b) / 2, prof + .006, Z[0] - .25); boule(o, p, .016, trio("Laiton"), 1, 7)
    m = n * 3
    for j, z in enumerate(Z):
        for i in range(m): u = u1 + (u2 - u1) * (i + .5) / m; sur_mur(o, k, u, prof * .58, z + .001, faire(i, j), 14 * perlin(Vector((i * 1.7, j * 2.3, k + .4))))
def comptoir_j(o, B):
    x1, x2, y1, y2 = 3.9, 4.7, 7.5, 9.7; z = HAUT_J; C = "RougeEmail" if not B else "BoisClair"
    o.boite(x1 + .03, y1 + .03, -1.1, x2 - .04, y2 - .03, z - .05, "BoisFonce" if not B else "BoisClairOmb", .004); planche(o, x1, y1, z - .05, x2, y2, z, "BoisClair" if not B else "BoisFonce", 4, .01, .2)
    for i in range(5): a = y1 + .06 + i * .418; o.boite(x2 - .04, a, -.28, x2 - .022, a + .4, z - .1, (C, "CremeEmail")[i % 2] if not B else ("BleuEmail", "NuitMurClr")[i % 2], .01)
    for i in range(4): a = y1 + .07 + i * .52; o.boite(x1 + .008, a, -.36, x1 + .03, a + .49, z - .1, C, .008); o.boite(x1 - .012, a + .19, .36, x1 + .008, a + .3, .38, "Laiton", .004)
    if B: [toile(o, [Vector((x2 - .018, y1 + .26 + i * .418 + r * math.sin(j * math.pi / 5), .15 + r * math.cos(j * math.pi / 5))) for j in range(10) for r in (.11 if j % 2 == 0 else .046,)] + [Vector((x2 - .018, y1 + .26 + i * .418, .15))], [(j, (j + 1) % 10, 10) for j in range(10)], "NoteJaune") for i in range(5)]
JA = (lambda q: ours(q, .95), pile_cubes, lambda q: soldat(q), quilles, lambda q: boite_jeu(q, 1), lambda q: loco(q, "VertKiosque"), lambda q: toupie(q, 1), lambda q: maison(q, .56), lambda q: voiture(q, "BleuEmail"), lambda q: ours(q, .8, "PapierJauni"), lambda q: soldat(q, "BleuEmail"), lambda q: boite_jeu(q, 4))
JB = (robot, lambda q: boite_jeu(q, 2), fusee, lambda q: voiture(q, "OrangeEmail"), lambda q: ours(q, .95), lambda q: toupie(q, 3), lambda q: robot(q, "NoteJaune"), pile_cubes, lambda q: maison(q, .56), lambda q: boite_jeu(q, 5), lambda q: voiture(q, "VertKiosque"), lambda q: robot(q, "RougeEmail"))
def panneau(o, B): M_(o, 3, 10.3, 11.55, 0, .03, .92, 1.36, "Laiton" if not B else "BoisClair", .01); M_(o, 3, 10.34, 11.51, .03, .034, .96, 1.32, "BleuSombre" if not B else "Papier", 0); ecrit_(o, 3, "TENEZ BIEN", 10.925, .036, 1.21, .1, "LampePapier" if not B else "RougeEmail"); ecrit_(o, 3, "VOS BILLES", 10.925, .036, 1.06, .1, "LampePapier" if not B else "RougeEmail")
def guignol(q):
    q.boite(-.6, -.2, 0, .6, .2, .72, "CremeEmail", .006); [q.boite(-.6 + i * .2, .2, .01, -.5 + i * .2, .206, .71, "RougeEmail", 0) for i in range(6)]; q.boite(-.64, -.2, .72, .64, .26, .76, "BoisFonce", .008)
    for x in (-.6, .52): q.boite(x, -.2, .76, x + .08, .2, 1.4, "RougeEmail", .008)
    q.boite(-.6, -.2, .76, .6, -.18, 1.4, "BleuSombre", 0); q.boite(-.66, -.2, 1.4, .66, .24, 1.62, "RougeEmail", .012); q.texte("GUIGNOL", 0, .243, 1.51, .13, "NoteJaune", "+Y")
    for s_ in (-1, 1):  # rideaux
        for i in range(4): x = s_ * (.49 - i * .045); q.tube([(x, .13, 1.4), (x + s_ * .01, .13, 1.1), (x + s_ * .03 * (1 + i * .5), .13, .77)], .03, ("StoreRouge", "StoreRougeOmb")[i % 2], 6)
    for x, m, n in ((-.14, "VertKiosque", "PlastiqueNoir"), (.16, "BleuEmail", "RougeEmail")):  # deux marionnettes à gaine
        couche(q, TR(x, .05, .7), [(0, .09), (.16, .075), (.24, .03)], trio(m), 2, .02, 10); boule(q, (x, .05, 1.0), (.055, .055, .065), trio("BoisClair"), 3, 10); couche(q, TR(x, .045, 1.03), [(0, .058), (.03, .056), (.06, .03), (.065, .001)], trio(n), 2, .02, 10); boule(q, (x, .108, .995), .013, trio("RougeEmail"), 1, 6); [boule(q, (x + e, .1, 1.018), .006, ("PlastiqueNoir",) * 3, 0, 6) for e in (-.02, .02)]
        for e in (-1, 1): q.tube([(x + e * .03, .06, .9), (x + e * .1, .11, .92)], .022, m, 6); boule(q, (x + e * .115, .12, .925), .02, trio("BoisClair"), 1, 7)
def jouets_a(o):
    murs(o, False, trio("PapierJauni"), .5)
    for k in range(4):
        for u1, u2 in bouts_j(k):
            M_(o, k, u1, u2, 0, .025, -1.2, .52, "CremeEmail", .004); M_(o, k, u1, u2, 0, .05, .5, .55, "RougeEmail", .008); n = max(1, round((u2 - u1) / .34))
            for i in range(n): u = u1 + (u2 - u1) * (i + .5) / n; M_(o, k, u - .055, u + .055, 0, .004, .55, 2.5, "StoreRouge" if i % 2 else "StoreCreme", 0)  # papier peint rayé
        for u1, u2, h in PORTES_J[k]:
            for i in range(4): u = u1 + (u2 - u1) * (i + .5) / 4; M_(o, k, u - .055, u + .055, 0, .004, h + .11, 2.5, "StoreRouge" if i % 2 else "StoreCreme", 0)
        a, b = (0, JX) if k < 2 else (JY1, JY2); M_(o, k, a, b, 0, .08, 2.5, PLAF, "CremeEmail", .02)
    grille(o, lambda i, j: Vector((JX * i / 8, JY1 + (JY2 - JY1) * j / 9, PLAF)), 8, 9, trio("CremeEmail"), 1.4, 73); [o.boite(.0, y - .06, PLAF - .11, JX, y + .06, PLAF, "BoisFonce", .012) for y in (6.4, 7.75, 9.1, 10.45)]
    lit(o, "BoisFonceOmb", R_=JOUETS); n = 34
    for i in range(n):
        x1, x2 = 6 * i / n, 6 * (i + 1) / n; y = 5.15 - 1.1 * ((i * 7) % 5) / 5
        while y < 12: dalle(o, [(x1 + .004, y + .004), (x2 - .004, y + .004), (x2 - .004, y + 1.096), (x1 + .004, y + 1.096)], ("BoisClair", "BoisClairOmb", "BoisRadioClair", "BoisClairOmb")[(i * 5 + int(y * 3)) % 4], JOUETS); y += 1.1
    comptoir_j(o, False); radio_j(o, False); rayon(o, 0, .3, 5.3, .36, (.42, .84, 1.26), "RougeEmail", "BoisFonce", "CremeEmail", lambda i, j: JA[(i * 5 + j * 7) % 12]); rayon(o, 2, 6.0, 9.7, .36, (.42, .84, 1.26), "RougeEmail", "BoisFonce", "CremeEmail", lambda i, j: JA[(i * 7 + j * 5 + 3) % 12])
    droit_(o, guignol, 4.5, 11.6, 180, [(-.54, -.15), (.54, -.15), (.54, .15), (-.54, .15)], .1)
    # cheval à bascule, bloqué par deux cubes ; le train de bois est resté sur le comptoir, de niveau
    au_sol(o, cheval, 1.75, 7.35, 20); M = pente(1.75, 7.35) @ Matrix.Rotation(math.radians(20), 4, "Z")
    for y, t in ((-.145, "D"), (.145, "E")): d = Objet("t"); cube(d, .43, y, 0, .1, "BleuEmail", t); pose_(o, d, M)
    for i, y in enumerate((9.42, 9.16, 8.94, 8.72)): d = Objet("t"); (loco(d) if i == 0 else wagon(d, C6[i], i)); pose_(o, d, TR(4.45, y, HAUT_J, 90))
    # ce qui roule finit contre le mur de la place
    for y, m, t in ((10.42, "BleuEmail", 4), (10.6, "OrangeEmail", -7), (10.8, "VertKiosque", 6)): au_sol(o, lambda q: voiture(q, m), JX - .15, y, t)
    ballon_sol(o, 5.7, 6.75, .13, "RougeEmail", "BleuEmail", 1); ballon_sol(o, 5.735, 6.42, .1, "NoteJaune", "VertKiosque", 2); billes(o, JX - .03, 11.0, 11.7, 26, 4)
    panneau(o, False); [globe(o, x, y, 1.95) for x, y in ((2.2, 7.1), (4.3, 8.45), (2.9, 9.8))]
def jouets_b(o):
    murs(o, True, trio("NuitMur"), .3); H = random.Random(8)
    for k in range(4):
        for u1, u2 in bouts_j(k): M_(o, k, u1, u2, 0, .03, -1.2, .3, "BoisClair", .004); M_(o, k, u1, u2, 0, .05, .28, .33, "BoisClairOmb", .008)
        a, b = (0, JX) if k < 2 else (JY1, JY2)
        for i in range(17): etoile(o, k, a + .2 + (b - a - .4) * (i + H.random() * .7) / 17, H.uniform(1.95, 2.52), H.choice((.022, .03, .045)), d=.05)
    L = [W(2, 10.75 + .3 * math.sin(a), .05, 1.72 + .3 * math.cos(a)) for a in [2 * math.pi * i / 18 for i in range(18)]]; toile(o, L + [W(2, 10.75, .05, 1.72)], [(i, (i + 1) % 18, 18) for i in range(18)], "LampePapier")  # la lune peinte
    grille(o, lambda i, j: Vector((JX * i / 8, JY1 + (JY2 - JY1) * j / 9, PLAF)), 8, 9, trio("NuitMur"), 1.4, 74)
    for i in range(46): x, y, r = H.uniform(.3, 5.5), H.uniform(5.5, 11.5), H.choice((.02, .03, .045)); toile(o, [Vector((x + r * (1 if j % 2 == 0 else .42) * math.sin(j * math.pi / 5), y + r * (1 if j % 2 == 0 else .42) * math.cos(j * math.pi / 5), PLAF - .03)) for j in range(10)] + [Vector((x, y, PLAF - .03))], [(j, (j + 1) % 10, 10) for j in range(10)], "NoteJaune")
    lit(o, "BoisFonceOmb", R_=JOUETS); n = 13
    for i in range(12):
        for j in range(n): a, b = i * .5, 5.15 + 6.85 * j / n; e = 6.85 / n; dalle(o, [(a + .004, b + .004), (a + .496, b + .004), (a + .496, b + e - .004), (a + .004, b + e - .004)], ("BleuClair", "CremeEmail")[(i + j) % 2], JOUETS)
    comptoir_j(o, True); radio_j(o, True); rayon(o, 0, .3, 5.3, .36, (.42, .84, 1.26), "BoisClair", "BoisClairOmb", "NuitMurClr", lambda i, j: JB[(i * 5 + j * 7) % 12]); rayon(o, 2, 6.0, 9.7, .36, (.42, .84, 1.26), "BoisClair", "BoisClairOmb", "NuitMurClr", lambda i, j: JB[(i * 7 + j * 5 + 3) % 12])
    # maison de poupées sur un banc de niveau, tour de cubes qui penche avec le sol
    droit_(o, lambda q: (q.boite(-.62, -.17, .34, .62, .17, .38, "BoisClairOmb", .006), [q.boite(x, -.15, 0, x + .05, .15, .34, "BoisClair", .005) for x in (-.56, .51)], pose_(q, (lambda d: (maison(d, 1.35), d)[1])(Objet("t")), TR(-.2, 0, .381)), pose_(q, (lambda d: (ours(d, 1.1), d)[1])(Objet("t")), TR(.38, 0, .381))), 4.55, 11.62, 180, [(-.53, -.13), (.53, -.13), (.53, .13), (-.53, .13)], .08)
    au_sol(o, lambda q: [cube(q, .01 * ((i * 3) % 4 - 1), .012 * ((i * 5) % 3 - 1), i * .2, .2, C6[i % 5], "TEUOJ"[i], 90 * (i % 2) + 7 * ((i * 5) % 3 - 1)) for i in range(5)], 1.9, 7.2, 0)
    for i, (x, y, t) in enumerate(((1.35, 6.75, 20), (2.35, 7.75, -35))): au_sol(o, lambda q: cube(q, 0, 0, 0, .2, C6[i + 2], "SE"[i]), x, y, t)
    for a in ((1.25, 9.15, 2.2, 60, "RougeEmail", "CremeEmail", 1.1), (3.5, 6.2, 2.2, 160, "OrangeEmail", "NoteJaune", 1.0), (5.0, 10.9, 2.24, 110, "VertKiosque", "CremeEmail", .85)): cerf_volant(o, *a)
    montgolfiere(o, 2.6, 8.35, 2.1, .3, "RougeEmail", "CremeEmail"); montgolfiere(o, .95, 6.35, 2.25, .2, "OrangeEmail", "BleuEmail"); avion(o, 4.6, 7.0, 2.0, 200, "RougeEmail"); avion(o, 3.4, 10.7, 2.1, 40, "NoteJaune")
    # une montgolfière de bureau et un robot sur le comptoir
    pose_(o, (lambda d: (robot(d, "BleuEmail"), d)[1])(Objet("t")), TR(4.4, 9.35, HAUT_J, -70)); pose_(o, (lambda d: (fusee(d), d)[1])(Objet("t")), TR(4.35, 7.85, HAUT_J, -90))
    ballon_sol(o, 5.7, 6.75, .13, "OrangeEmail", "BleuEmail", 1); ballon_sol(o, 5.735, 10.5, .1, "RougeEmail", "NoteJaune", 2); billes(o, JX - .03, 10.7, 11.7, 34, 4)
    panneau(o, True); [lampe_(o, x, y, 1.85, trio("NoteJaune")) for x, y in ((3.3, 7.6), (4.3, 9.1), (1.6, 10.2))]

@chez_jouets
def le_jouets(o, B, noir=True): commun_j(o, B, noir); (jouets_b if B else jouets_a)(o)
