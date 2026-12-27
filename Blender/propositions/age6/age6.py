"""Façade de l'agence, dans le repère de son plan. b=False pour A : Altéa neuve. b=True pour B : un ancien commerce repris par Altéa.
Sous 2,3 m, rien ne dépasse du mur de plus de 3 cm, sauf le boîtier : aucune collision ne change."""
import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "age5"))
from age5 import *; from age5 import prise_, logo_, sol_agence
import murs as _m; _m.H = 3.0
TROUS = ((1.2, 2.8, 0, 2.4), (2.8, 4.5, .5, 2.4), (9.8, 11, 0, 2.2))
Y = -.1  # côté rue du mur
def rec(x1, z1, x2, z2): return [(x1, z1), (x2, z1), (x2, z2), (x1, z2)]
def barre(o, x1, z1, x2, z2, tons, g=0, y1=-.128, y2=.1, r=.006): mou(o, x1, y1, z1, x2, y2, z2, r, tons, g, bosse=.002, pas=.16)
def tour2(o, x1, x2, z1, z2, tons, w=.07, g=0, bas=True):
    """Cadre d'une ouverture, dans l'épaisseur du mur."""
    barre(o, x1, z1, x1 + w, z2, tons, g); barre(o, x2 - w, z1, x2, z2, tons, g + 1); barre(o, x1 + w, z2 - w, x2 - w, z2, tons, g + 2)
    if bas: barre(o, x1 + w, z1, x2 - w, z1 + w, tons, g + 3)
def vantaux(o, tons, g=0):
    """Les deux battants de la porte automatique, en verre."""
    for x1, x2 in ((1.27, 1.99), (2.01, 2.73)):
        o.boite(x1 + .04, -.006, .1, x2 - .04, .006, 2.26, "Vitre", 0)
        for q in ((x1, .02, x1 + .05, 2.32), (x2 - .05, .02, x2, 2.32), (x1 + .05, .02, x2 - .05, .12), (x1 + .05, 2.25, x2 - .05, 2.32)): barre(o, *q, tons, g, -.025, .025, .004)
def poignee(o, x, z, tons):
    mou(o, x - .035, Y - .012, z - .1, x + .035, Y + .02, z + .1, .004, tons, 2, bosse=.001, pas=.08); tuyau(o, [(x, Y - .008, z + .03), (x, Y - .03, z + .03), (x - .11, Y - .03, z + .03)], .008, tons, 3, 6)
def boitier(o, tons, vis_, g=0):
    """Le boîtier où brancher l'ordinateur : prise verte dessinée en grand."""
    mou(o, 11.43, -.29, 1.0, 11.77, Y, 1.5, .012, tons, g, bosse=.003, pas=.1)
    peint(o, 11.6, -.29, 0, 1.27, lambda d: (fo(d, R4(-.135, -.13, .135, .19), NUIT, 0, .1, 2), prise_(d, 0, .035, 2.1, z=.002)), .004)
    if vis_: [o.boite(11.6 + s * .148 - .01, -.297, z, 11.6 + s * .148 + .01, -.288, z + .02, "MetalFonce", .002) for s in (-1, 1) for z in (1.03, 1.45)]

def porte_service(o, y=0, dos=.06):
    """Porte de service, à part : dans le jeu elle glisse. y : recul dans l'épaisseur du mur."""
    d = Objet("v"); mou(d, 9.86, Y - .012, .015, 10.94, dos, 2.14, .008, NUIT, 12, bosse=.002, pas=.2)
    for z in (.4, .5, .6): mou(d, 10.0, Y - .022, z, 10.8, Y, z + .035, .004, BLEU, 13, bosse=.001, pas=.2)
    peint(d, 10.4, Y, 0, 1.68, lambda e: e.texte("SERVICE", 0, 0, 0, .125, "AlteaBlanc", "Z"), .016); poignee(d, 10.82, 1.02, trio("Etain")); pose_(o, d, TR(0, y, 0))
def facade_a(o, jeu=False):
    """jeu : sans les vitres ni les portes, qui bougent ou existent déjà dans Unity."""
    m = Mur(o, False, Y, -1, 0, 17, TROUS)
    m.fond(0, 3, BLCD, .55, f=.9); immeubles(m, 3, 1.5, .9, (.5, 1.1), .6, trio("AlteaPale"), .0111); immeubles(m, 4, 1.15, .55, (.45, .9), .25, trio("AlteaBleu"), .0116, "AlteaPaleClr"); immeubles(m, 5, .75, .35, (.4, .8), 0, NUIT, .0122, "AlteaBlancClr", True); m.fond(0, .12, NUIT, .4, d=.0131)
    # bandeau du haut, puis la ligne de lumière qui va d'une entrée à l'autre
    mou(o, -.05, -.2, 2.98, 17, .1, 3.5, .02, NUIT, 4, bosse=.004, pas=.4)
    mou(o, 0, -.15, 2.52, 17, Y, 2.57, .008, NUIT, 5, bosse=.001, pas=.5); mou(o, 0, -.158, 2.535, 17, -.148, 2.555, .002, ("LigneAltea",) * 3, 5, bosse=0, pas=1)
    peint(o, 1.05, -.2, 0, 3.235, lambda d: logo_(d, 0, .0, 3.7, "NeonFroid"), .008); o.texte("AGENCE ALTÉA", 3.0, -.21, 3.235, .3, "NeonFroid", "-Y")
    # entrée
    tour2(o, 1.2, 2.8, 0, 2.4, NUIT, .07, 1, False); tour2(o, 2.8, 4.5, .5, 2.4, NUIT, .07, 5)
    if not jeu: o.boite(2.87, -.006, .57, 4.43, .006, 2.33, "Vitre", 0); vantaux(o, BLCD, 3)
    mou(o, 1.0, -.95, 2.43, 3.0, Y, 2.5, .015, NUIT, 8, bosse=.003, pas=.2); mou(o, 1.15, -.85, 2.418, 2.85, -.7, 2.435, .003, ("NeonFroid",) * 3, 8, bosse=0, pas=.4)
    for x in (1.12, 2.88): tuyau(o, [(x, -.88, 2.49), (x, -.13, 2.95)], .01, trio("Etain"), 2, 5)
    peint(o, 7.1, Y, 0, 2.08, lambda d: (d.texte("ALTÉA", 0, .06, 0, .4, "AlteaNuit", "Z"), d.texte("veille sur Belhorizon", 0, -.27, 0, .17, "AlteaBleu", "Z")))
    # porte de service
    tour2(o, 9.8, 11, 0, 2.2, trio("AlteaBleu"), .06, 11, False)
    if not jeu: porte_service(o)
    mou(o, 10.1, -.24, 2.3, 10.7, Y, 2.4, .012, NUIT, 14, bosse=.002, pas=.15); mou(o, 10.14, -.23, 2.288, 10.66, -.12, 2.302, .003, ("NeonFroid",) * 3, 14, bosse=0, pas=.3)
    boitier(o, BLCD, False, 6); tuyau(o, [(11.6, -.12, 1.49), (11.6, -.12, 2.53)], .016, trio("AlteaBleu"), 2, 6)

def toile(o, x1, x2):
    """Store rayé bleu et blanc, un peu détendu, avec sa frange."""
    n = 18; w = (x2 - x1) / n; k = 5
    for i in range(n):
        a, b = x1 + i * w, x1 + (i + 1) * w; T = BLEUD if i % 2 else BLC
        def P(u, j):
            s = j / k; x = a + (b - a) * u / 2; return Vector((x, -.12 - .9 * s, 2.92 - .42 * s - .035 * math.sin(math.pi * s) + .012 * perlin(Vector((x * 3, s * 3, 1)))))
        grille(o, P, 2, k, T, 6, i); y = -1.02; z = 2.5
        maille(o, [Vector(p) for p in ((a, y, z), (b, y, z), (b, y + .012, z - .13), ((a + b) / 2, y + .015, z - .19), (a, y + .012, z - .13))], [(T[1], (4, 3, 2, 1, 0))])
    for x in (x1 + .03, x2 - .03): tuyau(o, [(x, -.12, 2.42), (x, -1.0, 2.49)], .014, trio("MetalFonce"), 2, 6)
def usure(m, g, n):
    """Morceaux d'enduit tombés : le béton se voit dessous."""
    al = random.Random(g); L = []
    for _ in range(n):
        x, z, r = al.uniform(.2, 16.8), al.choice((al.uniform(1.0, 1.5), al.uniform(2.4, 2.95))), al.uniform(.07, .2); q = al.randint(6, 8); L.append((("BetonNu", "BetonNuOmb", "BetonJoint"), [(x + r * al.uniform(.7, 1.5) * math.cos(6.283 * i / q), z + r * al.uniform(.5, .9) * math.sin(6.283 * i / q)) for i in range(q)]))
    m.motifs(L, .93, 3, d=.0114)
def col(o, x, z):
    """Lampe d'enseigne en col de cygne."""
    tuyau(o, [(x, -.12, z - .15), (x, -.13, z + .02), (x, -.3, z + .16), (x, -.5, z + .12), (x, -.56, z + .02)], .012, trio("MetalFonce"), 2, 6)
    sur(o, lambda d: (tourne(d, [(0, .09), (.05, .06), (.09, .02), (.1, .0005)], NUIT, 3, .02, 10), tourne(d, [(.004, .0005), (.005, .075)], ("LampeClaire",) * 3, 3, 0, 10)), TR(x, -.56, z - .07))
def facade_b(o):
    m = Mur(o, False, Y, -1, 0, 17, TROUS); C = ("RezCreme", "RezCremeOmb", "RezCreme")
    m.fond(0, 3, C, .5, f=1.1); usure(m, 5, 15); m.carreaux(0, 17, 0, .9, .15, lambda i, j: trio("BleuEmail") if j == 5 else (("CarreauBleu", "CarreauBleu", "CarreauBleu") if perlin(Vector((i * .7, j * .9, 3))) < .12 else ("CarreauBleuClr",) * 3), d=.0118); m.fond(.9, .95, BLEUD, .3, d=.02)
    mou(o, -.05, -.17, 3.0, 17, .1, 3.12, .015, trio("BetonClair"), 4, bosse=.006, pas=.35)
    # enseigne neuve posée sur le vieux mur
    mou(o, .95, -.2, 3.1, 4.75, -.06, 3.62, .02, NUIT, 4, bosse=.004, pas=.25); peint(o, 1.27, -.2, 0, 3.355, lambda d: logo_(d, 0, .0, 3.4, "AlteaBlanc"), .008); o.texte("AGENCE ALTÉA", 3.05, -.21, 3.355, .28, "AlteaBlanc", "-Y"); [col(o, x, 3.72) for x in (1.9, 3.8)]
    toile(o, 1.0, 4.7)
    B_ = trio("BleuEmail"); tour2(o, 1.2, 2.8, 0, 2.4, B_, .07, 1, False); tour2(o, 2.8, 4.5, .5, 2.4, B_, .07, 5); o.boite(2.87, -.006, .57, 4.43, .006, 2.33, "Vitre", 0); barre(o, 2.87, 1.93, 4.43, 1.97, B_, 4, -.05, .05); barre(o, 3.63, 1.97, 3.67, 2.33, B_, 4, -.05, .05); vantaux(o, B_, 3)
    # l'ancienne enseigne peinte, presque effacée, et la clé du quincaillier reprise par Altéa
    peint(o, 7.2, Y, 0, 2.3, lambda d: d.texte("QUINCAILLERIE", 0, 0, 0, .34, "OrangePasse", "Z"), .0125)
    peint(o, 7.2, Y, 0, 1.78, lambda d: d.texte("clés · serrures · outils", 0, 0, 0, .15, "OrangePasse", "Z"), .0125)
    tuyau(o, [(5.15, -.1, 2.92), (5.15, -.82, 2.92)], .014, trio("MetalFonce"), 2, 6); [tuyau(o, [(5.15, y, 2.92), (5.15, y, 2.84)], .007, trio("MetalFonce"), 2, 5) for y in (-.32, -.66)]
    for t, s in ((-90, -1), (90, 1)): sur(o, lambda d: (fo(d, rondf(0, 0, .27, n=24), trio("Laiton"), 0, .1, 2), fo(d, rondf(0, 0, .24, n=24), NUIT, .002, .1, 3), logo_(d, 0, 0, 3.4, "AlteaBlanc", .004)), TR(5.15 + s * .015, -.49, 2.57) @ R3(t) @ MURM)
    sur(o, lambda d: tourne(d, [(-.014, .272), (.014, .272)], trio("Laiton"), 2, 0, 24), TR(5.15, -.49, 2.57) @ R3(90, "Y"))
    # descente d'eau, à moitié prise dans le mur
    tuyau(o, [(9.4, -.1, 3.0), (9.4, -.1, .12)], .034, trio("Etain"), 4, 7); [mou(o, 9.35, -.138, z, 9.45, -.09, z + .035, .004, trio("MetalFonce"), 3, bosse=.001, pas=.06) for z in (.5, 1.6, 2.6)]
    # porte de service en tôle
    G = ("RezGris", "RezGrisOmb", "RezGrisClr"); tour2(o, 9.8, 11, 0, 2.2, trio("MetalFonce"), .06, 11, False); mou(o, 9.86, -.095, .015, 10.94, .06, 2.14, .006, G, 12, bosse=.003, pas=.14)
    for k in range(11): x = 9.93 + k * .09; mou(o, x, Y - .012, .1, x + .045, -.09, 2.06, .006, G, k, bosse=.002, pas=.2)
    mou(o, 10.08, Y - .02, 1.55, 10.72, Y, 1.77, .004, BLC, 5, bosse=.001, pas=.12); peint(o, 10.4, Y - .02, 0, 1.66, lambda d: d.texte("SERVICE", 0, 0, 0, .105, "AlteaNuit", "Z"), .003); poignee(o, 10.82, 1.02, trio("Laiton"))
    for z in (.35, 1.1, 1.85): mou(o, 9.84, Y - .02, z, 9.9, Y, z + .12, .004, trio("MetalFonce"), 3, bosse=.001, pas=.06)
    # lanterne
    tuyau(o, [(10.4, -.1, 2.62), (10.4, -.3, 2.66), (10.4, -.32, 2.58)], .011, trio("MetalFonce"), 2, 6); sur(o, lambda d: (tourne(d, [(0, .05), (.17, .075)], ("LampeClaire",) * 3, 3, 0, 6), tourne(d, [(.165, .1), (.22, .03), (.23, .0005)], trio("MetalFonce"), 3, 0, 6), tourne(d, [(-.02, .0005), (-.02, .06), (0, .06)], trio("MetalFonce"), 3, 0, 6)), TR(10.4, -.32, 2.35))
    boitier(o, trio("Etain"), True, 6); tuyau(o, [(11.6, -.118, 1.49), (11.6, -.118, 2.7), (11.2, -.118, 2.75), (10.45, -.118, 2.66)], .014, trio("MetalFonce"), 2, 6)
def facade(o, b=False): (facade_b if b else facade_a)(o)
