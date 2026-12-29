"""Tampon fleur d'Hélène, A et B, posé à plat sur ses vrais papiers."""
from atelier_objets import *
import rez_locaux as RL, elias_objets as EO, enquete_objets as EN
ENCRE = "EncreFleur"
TAILLE = .0145  # un seul vrai tampon, donc une seule taille sur tous les papiers

def petale(a, r1, r2, l):
    c, s = math.cos(a), math.sin(a); P = [(r1, -l * .35), ((r1 + r2) * .55, -l), (r2 * .96, -l * .55), (r2 * .9, 0), (r2 * .97, l * .55), ((r1 + r2) * .55, l), (r1, l * .35)]
    return courbef([(u * c - v * s, u * s + v * c) for u, v in P], 3)
def bague(d, r1, r2, n=30):
    a, b = [[(r * (1 + .012 * perlin(Vector((k * .9, r, 3)))) * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n)] for r in (r1, r2)]
    maille(d, [Vector((*p, 0)) for p in a + b], [(ENCRE, (k, n + k, n + (k + 1) % n, (k + 1) % n)) for k in range(n)])
def pleine(d, P, pas=.09, g=0): masse(d, P, lambda p: ENCRE, 0, pas, g)

def dessin(sorte):
    """Fleur dans un rond de rayon 1."""
    d = Objet("f")
    if sorte == 0:  # A : fleur ouverte, cinq pétales, coeur rond
        for k in range(5): pleine(d, petale(math.pi / 2 + k * 2 * math.pi / 5, .3, 1.0, .37), .085, k)
        pleine(d, [(.19 * math.cos(k * math.pi / 5), .19 * math.sin(k * math.pi / 5)) for k in range(10)], .1, 7)
    else:  # B : cachet rond, tulipe avec sa tige et deux feuilles
        bague(d, .9, 1.0)
        pleine(d, courbef([(-.3, .56), (-.33, .22), (-.2, .02), (0, -.04), (.2, .02), (.33, .22), (.3, .56), (.15, .36), (0, .64), (-.15, .36)], 2), .1, 2)
        pleine(d, [(-.035, -.1), (.035, -.1), (.045, -.7), (-.045, -.7)], .1, 3)
        for s in (-1, 1): pleine(d, courbef([(s * .08, -.64), (s * .3, -.5), (s * .5, -.12), (s * .22, -.26), (s * .08, -.46)], 3), .1, 4 + s)
    return d
def tampon(o, sorte, place, r, tour=0, g=0):
    """place(u, v) : le point sur le papier. L'encre manque par endroits, au bruit de Perlin."""
    d = dessin(sorte); c, s = math.cos(math.radians(tour)), math.sin(math.radians(tour)); V, F = [], []
    for f in d.bm.faces:
        m = f.calc_center_median()
        if perlin(Vector((m.x * 3.1 + g, m.y * 3.1, g * 1.3))) > .56: continue
        k = len(V); V += [place(r * (v.co.x * c - v.co.y * s), r * (v.co.x * s + v.co.y * c)) for v in f.verts]; F.append((ENCRE, tuple(range(k, len(V)))))
    maille(o, V, F)

def lettre(o, sorte, g=1):
    vrai = RL.renvoi
    def avec(g):
        f = vrai(g)
        def h(d, a, b): f(d, a, b); tampon(d, sorte, lambda u, v: Vector((-a * .7 + u, -b * .58 + v, .05)), TAILLE, -10, g)
        return h
    RL.renvoi = avec; RL.enveloppe(o, TR(0, 0, 0), g); RL.renvoi = vrai
def carte(o, sorte):
    EO.carte_(o, TR(0, 0, 0), .1, .14, EO.FONDS[0], 1, 9); tampon(o, sorte, lambda u, v: Vector((.028 + u, -.048 + v, .0018)), TAILLE, 8, 3)
def page(o, sorte):
    vrai = EN.PIECES["carnet"]
    def avec(q, U, V, t): vrai[0](q, U, V, t); P = EN.pose(U, V, t, .012, .24, .3, 9); tampon(q, sorte, lambda u, v: P(.094 + u, .084 + v, .0036), TAILLE / .6, 10, 5)
    EN.PIECES["carnet"] = (avec, *vrai[1:]); fusion(o, EN.couchee("carnet", .6)); EN.PIECES["carnet"] = vrai
def carnet(o, sorte):
    q = Objet("q"); carnetouvert(q); f = lambda u, v: Vector((u, v, .0072 + .009 * math.sin(math.pi * min(1, abs(u) / .126)) ** .7 + .001 * perlin(Vector((u * 30, v * 30, 2))) + .0011))
    pose_(o, q, TR(10.87, 1.79, .7505, 5).inverted()); tampon(o, sorte, lambda u, v: f(-.022 + u, -.0715 + v), TAILLE, 6, 8)
def table(o): mou(o, -.6, -.45, -.04, .6, .45, -.0005, .004, trio("BoisFonce"), 3, bosse=.0008, pas=.08)
