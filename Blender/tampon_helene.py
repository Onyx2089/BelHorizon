"""Le tampon d'Hélène, choix B d'Arthur : l'encre (une tulipe dans un rond) sur ses papiers, et le vrai tampon en liège avec sa boîte."""
from cuisine_objets import *

ENCRE = "EncreFleur"
TAILLE = 0.0145  # rayon : un seul vrai tampon, donc une seule taille sur tous les papiers


def tulipe():
    """Tulipe dans une bague de rayon 1."""
    d = Objet("f"); n = 30
    a, b = [[(r * (1 + 0.012 * perlin(Vector((k * 0.9, r, 3)))) * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n)] for r in (0.9, 1.0)]
    maille(d, [Vector((*p, 0)) for p in a + b], [(ENCRE, (k, n + k, n + (k + 1) % n, (k + 1) % n)) for k in range(n)])
    pleine = lambda P, g: masse(d, P, lambda p: ENCRE, 0, 0.1, g)
    pleine(courbef([(-0.3, 0.56), (-0.33, 0.22), (-0.2, 0.02), (0, -0.04), (0.2, 0.02), (0.33, 0.22), (0.3, 0.56), (0.15, 0.36), (0, 0.64), (-0.15, 0.36)], 2), 2)
    pleine([(-0.035, -0.1), (0.035, -0.1), (0.045, -0.7), (-0.045, -0.7)], 3)
    for s in (-1, 1): pleine(courbef([(s * 0.08, -0.64), (s * 0.3, -0.5), (s * 0.5, -0.12), (s * 0.22, -0.26), (s * 0.08, -0.46)], 3), 4 + s)
    return d
def encrer(o, place, r=TAILLE, tour=0, g=0):
    """place(u, v) : le point sur le papier. L'encre manque par endroits, au bruit de Perlin."""
    d = tulipe(); c, s = math.cos(math.radians(tour)), math.sin(math.radians(tour)); V, F = [], []  # d reste nommé : sinon Blender efface le dessin pendant sa lecture
    for f in d.bm.faces:
        m = f.calc_center_median()
        if perlin(Vector((m.x * 3.1 + g, m.y * 3.1, g * 1.3))) > 0.56: continue
        k = len(V); V += [place(r * (v.co.x * c - v.co.y * s), r * (v.co.x * s + v.co.y * c)) for v in f.verts]; F.append((ENCRE, tuple(range(k, len(V)))))
    maille(o, V, F)
