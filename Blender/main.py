"""Écriture à la main : chaque lettre est tracée d'un ou plusieurs traits, un peu différents à chaque fois."""
import math, random
from mathutils import Vector

# Hauteur d'une petite lettre = 1. (largeur, traits)
LETTRES = {
    "a": (.95, [[(.72, .85), (.4, 1), (.05, .55), (.3, .02), (.65, .35), (.74, .95), (.72, .25), (.95, .05)]]),
    "c": (.8, [[(.7, .85), (.4, 1), (.05, .5), (.35, 0), (.75, .2)]]),
    "e": (.8, [[(.08, .5), (.62, .6), (.4, 1), (.05, .5), (.35, 0), (.75, .2)]]),
    "i": (.36, [[(.12, 1), (.12, .25), (.32, .02)], [(.15, 1.42), (.18, 1.5)]]),
    "j": (.45, [[(.3, 1), (.3, -.4), (.1, -.8), (-.12, -.5)], [(.32, 1.42), (.35, 1.5)]]),
    "l": (.5, [[(.08, .35), (.36, 1.4), (.24, 1.9), (.1, 1.4), (.15, .3), (.3, 0), (.5, .15)]]),
    "n": (.88, [[(.08, 1), (.1, 0)], [(.1, .55), (.38, 1), (.62, .75), (.62, .2), (.84, .02)]]),
    "o": (.82, [[(.45, 1), (.06, .6), (.3, 0), (.7, .4), (.45, 1), (.6, .95)]]),
    "p": (.86, [[(.1, 1), (.06, -.8)], [(.1, .7), (.42, 1), (.74, .5), (.4, 0), (.1, .2)]]),
    "r": (.62, [[(.08, 1), (.1, 0)], [(.1, .55), (.3, .95), (.56, .9)]]),
    "s": (.68, [[(.6, .85), (.3, 1), (.14, .75), (.45, .5), (.55, .2), (.25, 0), (.02, .15)]]),
    "t": (.56, [[(.25, 1.6), (.22, .25), (.5, .02)], [(0, 1.05), (.5, 1.12)]]),
    "u": (.9, [[(.08, 1), (.1, .25), (.35, 0), (.62, .4), (.65, 1)], [(.65, 1), (.65, .2), (.87, .02)]]),
    "v": (.72, [[(.05, 1), (.32, 0)], [(.32, 0), (.68, 1.05)]]),
    "à": (.95, [[(.72, .85), (.4, 1), (.05, .55), (.3, .02), (.65, .35), (.74, .95), (.72, .25), (.95, .05)], [(.25, 1.65), (.5, 1.32)]]),
    "C": (1.12, [[(1, 1.5), (.6, 1.8), (.1, .9), (.5, 0), (1.05, .3)]]),
    "E": (.98, [[(.1, 1.75), (.08, 0)], [(.06, 1.75), (.82, 1.82)], [(.1, .9), (.65, .96)], [(.06, 0), (.88, .06)]]),
    "Q": (1.35, [[(.7, 1.78), (.2, 1.5), (.08, .7), (.6, 0), (1.1, .6), (1.05, 1.5), (.62, 1.8)], [(.7, .5), (1.28, -.2)]]),
    "'": (.26, [[(.18, 1.95), (.08, 1.5)]]),
    ".": (.3, [[(.1, 0), (.13, .06)]]),
    " ": (.55, []),
}
ESPACE = .16


def _doux(p):
    if len(p) < 3: return [Vector(q) for q in p]
    p = [Vector(q) for q in p]; r = []
    for i in range(len(p) - 1):
        a, b, c, d = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, len(p) - 1)]
        for j in range(4):
            t = j / 4; r.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return r + [p[-1]]


def longueur(mots): return sum(LETTRES[c][0] + ESPACE for c in mots) - ESPACE


def traits(o, lignes, place, trait, mat):
    """Traits plats. lignes : listes de (u, v). place(u, v) : le point dans le décor, sur le papier, vu avec u vers la droite et v vers le haut."""
    for points in lignes:
        p = [Vector(q) for q in points]; cotes = []
        for i in range(len(p)):
            d = p[min(i + 1, len(p) - 1)] - p[max(i - 1, 0)]
            d = d.normalized() if d.length else Vector((1, 0))
            e = trait / 2 * (0.75 if i in (0, len(p) - 1) else 1)
            cotes.append((p[i] - d * e * 0.5 * (i == 0) + Vector((-d.y, d.x)) * e, p[i] - Vector((-d.y, d.x)) * e))
        som = [place(*q) for c in cotes for q in c]
        o.faces(som, [(i * 2 + 1, i * 2 + 3, i * 2 + 2, i * 2) for i in range(len(p) - 1)], mat)


def ecrit(o, mots, place, haut, trait, mat, graine=1, penche=0.14):
    """Une ligne centrée sur (0, 0). haut : hauteur d'une petite lettre, en mètres."""
    h = random.Random(graine); x = -longueur(mots) / 2; lignes = []
    for c in mots:
        l, tr = LETTRES[c]
        k, saut, tour = h.uniform(.9, 1.12), h.uniform(-.09, .09), h.uniform(-.07, .07)
        for t in tr:
            pts = [Vector((a * k + h.uniform(-.025, .025), b * k + h.uniform(-.03, .03))) for a, b in t]
            lignes.append([((x + q.x + (penche + tour) * q.y) * haut, (q.y - .5 + saut) * haut) for q in _doux(pts)])
        x += l * k + ESPACE * h.uniform(.7, 1.3)
    traits(o, lignes, place, trait, mat)


def plan(centre, face, tourne=0):
    """Papier plat. face : côté d'où on le lit, comme pour Objet.texte."""
    c = Vector(centre); a = math.radians(tourne)
    droite = Vector({"+Y": (-1, 0, 0), "-Y": (1, 0, 0), "-X": (0, -1, 0), "+X": (0, 1, 0), "Z": (1, 0, 0)}[face])
    haute = Vector((0, 1, 0) if face == "Z" else (0, 0, 1))
    d, e = droite * math.cos(a) + haute * math.sin(a), haute * math.cos(a) - droite * math.sin(a)
    return lambda u, v: c + d * u + e * v


def feuille(o, place, l, h, mat, n=8, trous=()):
    """Feuille qui suit place(u, v), centrée. trous : cases absentes, (colonne, rangée), pour un bord abîmé."""
    som = [place(-l / 2 + l * i / n, -h / 2 + h * j / n) for j in range(n + 1) for i in range(n + 1)]
    o.faces(som, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n) if (i, j) not in trous], mat, True)
