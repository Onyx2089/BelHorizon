"""Places de stationnement de la rue de l'agence, comme à Paris, dans le repère de l'agence (Y = Z de Unity).
b=False pour A : marques blanches en pointillés et T entre les places. b=True pour B : places en pavés, avancées de trottoir.
Rien n'entre dans la zone de marche : le trottoir du joueur finit à Y = -5."""
import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "age7"))
from age7 import *
BORD_RUE, FIN_PLACE, EN_FACE, H_ROUTE = -5.0, -7.3, -13.3, -.15   # trottoir, fin des places, trottoir d'en face, hauteur de la route
L_PLACE = 5.5; DEBUTS = (-3.35, 11.95)                  # deux places de chaque côté du portail
PEINT = trio("PeintureRoute"); GRANIT = trio("Granit")
VOITURES = ((-.6, -6.1, lambda o: voitures(o, False, 0)), (4.9, -6.02, lambda o: voiture(o, True)), (14.7, -6.12, lambda o: voitures(o, False, 1)), (20.2, -6.17, lambda o: voitures(o, False, 2)))

def trait_(o, x1, y1, x2, y2, z=H_ROUTE + .006, g=0): nappe(o, x1, y1, x2, y2, z, PEINT, .25, g, 3)
def bordure(o, x1, x2, y1, y2, haut=0, long=1.0, g=0):
    """Pierres de granit posées bout à bout, d'une longueur un peu différente."""
    al = random.Random(g); x = x1
    while x < x2 - .02:
        f = min(x + long * al.uniform(.8, 1.15), x2); f = x2 if x2 - f < .3 else f
        mou(o, x + .004, y1, H_ROUTE - .05, f - .004, y2, haut + al.uniform(-.004, .003), .018, GRANIT, al.randrange(40), bosse=.004, pas=.3); x = f
def paves(o, x1, y1, x2, y2, z, tons, g=0, l=.23, h=.155):
    """Pavés en rangs décalés, chacun d'un ton, un peu de travers."""
    al = random.Random(g); nappe(o, x1, y1, x2, y2, z, ("JointPave",) * 3, .8); n = max(1, round((y2 - y1) / h)); h = (y2 - y1) / n
    for j in range(n):
        x = x1 - (j % 2) * l / 2
        while x < x2 - .02:
            a, b = max(x, x1) + .008, min(x + l, x2) - .008; c, d = y1 + j * h + .008, y1 + (j + 1) * h - .008; x += l
            if b - a < .04: continue
            e = lambda: al.uniform(-.006, .006); P = [Vector((u + e(), v + e(), z + .012 + al.uniform(0, .008))) for u, v in ((a, c), (b, c), (b, d), (a, d))]
            m = ton(Vector(((a + b) / 2, (c + d) / 2, g)), tons, 2.2, g, .1); maille(o, P, [(m, (0, 1, 2)), (m, (0, 2, 3))])
def grille_eau(o, x, y):
    """Bouche d'égout en fonte, dans le caniveau."""
    mou(o, x - .3, y, H_ROUTE - .02, x + .3, y + .3, H_ROUTE + .012, .008, trio("Fonte"), 3, bosse=.002, pas=.15)
    for k in range(6): o.boite(x - .24 + k * .084, y + .05, H_ROUTE + .012, x - .2 + k * .084, y + .25, H_ROUTE + .0145, "PlastiqueNoir", 0)
def places(o, b=False):
    nappe(o, -30, EN_FACE, 48, BORD_RUE, H_ROUTE, trio("Bitume"), .9, 4, .9)
    m = (FIN_PLACE + EN_FACE) / 2
    for k in range(26): trait_(o, -29 + 3 * k, m - .06, -27.5 + 3 * k, m + .06, g=k)
    bordure(o, -14, 34, BORD_RUE, BORD_RUE + .28, 0, g=2); bordure(o, -14, 34, EN_FACE - .28, EN_FACE, 0, 1.3, 7)
    if not b:  # A : peinture en pointillés, un T entre deux places
        paves(o, -14, BORD_RUE - .17, 34, BORD_RUE, H_ROUTE + .001, GRANIT, 5, .24, .17)
        for d in DEBUTS:
            f = d + 2 * L_PLACE; x = d + .25
            while x < f - .3: trait_(o, x, FIN_PLACE, x + .5, FIN_PLACE + .1, g=int(x)); x += 1.0
            for i, x in enumerate((d, d + L_PLACE, f)):
                trait_(o, x - .45 * (i > 0), FIN_PLACE, x + .45 * (i < 2), FIN_PLACE + .1, H_ROUTE + .0075, i); trait_(o, x - .05, FIN_PLACE + .1, x + .05, FIN_PLACE + .75, g=i); trait_(o, x - .05, BORD_RUE - .65, x + .05, BORD_RUE - .19, g=i + 3)
        grille_eau(o, 9.2, BORD_RUE - .32)
    else: places_b(o)
def places_b(o):
    """Choix d'Arthur : places en pavés, avec une avancée de trottoir au bout. Exporté par rue.py."""
    for d in DEBUTS:
        f = d + 2 * L_PLACE; paves(o, d, FIN_PLACE + .16, f, BORD_RUE, H_ROUTE + .006, trio("Pave"), 8); bordure(o, d, f, FIN_PLACE, FIN_PLACE + .16, H_ROUTE + .022, .8, 3)
        for x in (d + L_PLACE,): paves(o, x - .08, FIN_PLACE + .16, x + .08, BORD_RUE, H_ROUTE + .012, ("PaveBlanc", "PaveBlancOmb", "PaveBlanc"), 4, .16, .2)
    for x1, x2 in ((-4.6, -3.35), (7.65, 8.35), (11.3, 11.95), (22.95, 24.2)):
        nappe(o, x1 + .15, FIN_PLACE + .2, x2 - .15, BORD_RUE, -.008, trio("BetonSombre"), .5, 3); bordure(o, x1, x2, FIN_PLACE, FIN_PLACE + .2, 0, .7, int(x2))
        for a in (x1, x2 - .15): mou(o, a, FIN_PLACE + .2, H_ROUTE - .05, a + .15, BORD_RUE, 0, .015, GRANIT, 6, bosse=.004, pas=.35)
    for x in (-3.98, 8.0, 11.62, 23.58):  # potelet de Paris, bleu nuit d'Altéa
        for y in (-6.75, -5.7): sur(o, lambda d: tourne(d, [(0, .0005), (0, .05), (.06, .05), (.08, .035), (.82, .03), (.86, .045), (.92, .05), (.98, .035), (1, .0005)], NUIT, 3, .01, 8), TR(x, y, -.01))
    grille_eau(o, 9.8, BORD_RUE - .32)
