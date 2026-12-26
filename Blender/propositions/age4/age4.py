"""Agence, bureau du chef et salle serveur : bureau, placard, serveur, murs. b=False pour A. Tout regarde vers -Y ; le chef est assis côté +Y."""
import os, sys, re as _re
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "age3"))
from age3 import *
for _v, _a in (("u", "û"), ("a", "â")): _l, _t = main.LETTRES[_v]; main.LETTRES[_a] = (_l, _t + [[(_l * .2, 1.3), (_l * .48, 1.62), (_l * .76, 1.3)]])
BLCD = ("AlteaBlanc", "AlteaBlanc", "AlteaBlancClr")
def dos(o, f): sur(o, f, R3(180))

def fauteuil(o, x, y, t, m, g=0):
    """Grand fauteuil de chef, plus haut que les chaises des employés."""
    def f(q):
        for k in range(5): a = 2 * math.pi * k / 5 + .3; tuyau(q, [(0, 0, .09), (.28 * math.cos(a), .28 * math.sin(a), .055)], .018, trio("Etain"), k, 5); sur(q, lambda w: tourne(w, [(-.012, .0005), (-.012, .026), (.012, .026), (.012, .0005)], trio("PlastiqueNoir"), k, .02, 8), TR(.28 * math.cos(a), .28 * math.sin(a), .028) @ R3(90, "X"))
        tuyau(q, [(0, 0, .08), (0, 0, .4)], .03, trio("Etain"), 2, 8); mou(q, -.27, -.25, .39, .27, .24, .5, .045, m, g, gonfle=(0, 0, .02), bosse=.005, pas=.08)
        mou(q, -.27, .19, .47, .27, .3, .92, .045, m, g + 3, gonfle=(0, .02, 0), bosse=.005, pas=.08); mou(q, -.24, .2, .93, .24, .3, 1.2, .045, m, g + 5, gonfle=(0, .02, 0), bosse=.005, pas=.08)
        for s in (-1, 1): tuyau(q, courbe([(s * .25, .1, .43), (s * .31, .1, .47), (s * .31, .08, .66)], .06), .015, trio("Etain"), 3, 6); mou(q, s * .31 - .035, -.17, .65, s * .31 + .035, .2, .69, .015, trio("CuirFonce"), 4, bosse=.002, pas=.08)
    sur(o, f, TR(x, y, 0, t))
def coupe(o, x, y, z, k=1.0, g=0, m="NoteJaune"):
    """Petite coupe à deux anses, sur un socle bleu nuit."""
    def f(q):
        mou(q, -.036, -.036, 0, .036, .036, .035, .004, NUIT, g, bosse=.001, pas=.05); tourne(q, [(.035, .0005), (.035, .024), (.045, .01), (.07, .009), (.085, .03), (.115, .044), (.15, .048), (.15, .041), (.11, .03), (.1, .0005)], trio("Laiton"), g, .02, 10)
        for s in (-1, 1): tuyau(q, courbe([(s * .042, 0, .135), (s * .072, 0, .13), (s * .066, 0, .1), (s * .034, 0, .092)], .015), .005, trio("Laiton"), g, 5)
    sur(o, f, TR(x, y, z) @ Matrix.Scale(k, 4))
def telephone(o, x, y, z, t, m):
    def f(q):
        loft(q, [(0, .1, .085), (.03, .1, .085), (.055, .075, .055)], trio(m), 2, .002, .03, .05)
        for i in range(9): mou(q, -.04 + i % 3 * .032 - .011, -.058 + i // 3 * .024 - .008, .046 - .0, -.04 + i % 3 * .032 + .011, -.058 + i // 3 * .024 + .008, .062, .003, "EmailBlanc", i, bosse=.0005, pas=.04)
        tuyau(q, courbe([(-.1, .05, .078), (-.05, .05, .092), (.05, .05, .092), (.1, .05, .078)], .04), .015, trio(m), 3, 7); [sur(q, lambda w: tourne(w, [(0, .024), (.024, .026), (.03, .0005)], trio(m), 3, .02, 9), TR(s * .1, .05, .054)) for s in (-1, 1)]
    sur(o, f, TR(x, y, z, t))
def tiroir(q, x, z, l, h, m, g, plein=False, poignee="Etain"):
    """Façade de tiroir, côté -Y. Plein : entrouvert, des plaintes en débordent."""
    a = .07 if plein else 0; y = -.44 - a
    mou(q, x - l / 2, y, z, x + l / 2, y + .03, z + h, .007, m, g, bosse=.002, pas=.09); tuyau(q, [(x - .05, y + .004, z + h * .5), (x - .046, y - .022, z + h * .5), (x + .046, y - .022, z + h * .5), (x + .05, y + .004, z + h * .5)], .006, trio(poignee), g, 5)
    if plein:
        for s in (-1, 1): mou(q, x + s * (l / 2 - .02) - .006, y + .02, z + .01, x + s * (l / 2 - .02) + .006, -.3, z + h * .6, .002, m, g, bosse=.001, pas=.1)
        for k in range(6):
            u = x - l * .3 + k * l * .12; sur(q, lambda w: mou(w, -.1, -.002, 0, .1, .002, h * .55 + (.05 if z < .4 else .005) + .012 * (k % 3), .001, trio(("Papier", "NoteJaune", "Papier", "PapierOmbre", "CouetteRose", "Papier")[k]), k, bosse=.001, pas=.07), TR(x + (k % 3 - 1) * .035, y + .042 + k * .009, z + h * .5) @ R3((k * 37 % 17) - 8, "Y"))

# ---------- 1. Bureau du chef : 1,8 x 0,9 x 0,75 m. La place du code, (0 ; -0,2), reste libre ----------
def bureau_chef(o, b=False):
    if not b:  # A : grand bureau Altéa, façade avec le logo, tout est net devant et déborde derrière
        mou(o, -.9, -.45, .695, .9, .45, .75, .014, BLCD, 2, bosse=.002, pas=.14); mou(o, -.86, -.41, 0, .86, -.35, .7, .012, NUIT, 3, bosse=.004, pas=.12); mou(o, -.861, -.416, .1, .861, -.4, .125, .003, trio("AfficheOrange"), 3, bosse=.001, pas=.14)
        for s in (-1, 1): mou(o, s * .65 - .21, -.36, .02, s * .65 + .21, .41, .7, .01, NUIT, 5 + s, bosse=.004, pas=.13)
        aumur(o, lambda d, a, c: (fo(d, rondf(0, 0, .19, n=16), PALE, .001, .05, 2), fo(d, rondf(0, 0, .168, n=16), NUIT, .003, .05, 2), logo(d, 0, 0, 2.5, "AlteaBlanc", .007)), .4, .4, 0, .41, 0, 0, 1, -.4165)
        def t(q):
            for s in (-1, 1):
                for k in range(3): tiroir(q, s * .65, .05 + k * .212, .38, .2, BLEUD, k + s, plein=(s, k) in ((1, 2), (-1, 0)))
        dos(o, t); dos(o, lambda q: (terminal(q, .52, .12, .75, 4, -10), clavier_(q, .42, -.24, .75, -6)))
        mou(o, .36, -.37, .75, .8, -.33, .84, .006, trio("AfficheOrange"), 3, bosse=.001, pas=.09); etiq(o, "LE CHEF", .4, .07, .58, .796, -.3745, .042, "AlteaBlanc", NUIT, 2)
        coupe(o, .72, -.05, .75, 1.35, 2); telephone(o, .42, .08, .75, 165, "AlteaBleu"); mug(o, -.1, .3, .75, "AfficheOrange", 40); fauteuil(o, 0, .66, 4, NUIT, 3)
    else:  # B : vieux bureau massif en bois, sous-main, lampe, tampon géant, plaintes cachées dessous
        W, F = trio("BoisClair"), ("BoisFonce", "BoisFonce", "BoisRadio")
        mou(o, -.9, -.45, .69, .9, .45, .75, .016, bois(F, 3), 2, bosse=.003, pas=.12); mou(o, -.86, -.41, .0, .86, .42, .06, .008, bois(F, 6), 4, bosse=.002, pas=.14); mou(o, -.84, -.39, .05, .84, -.33, .7, .01, bois(F, 5), 3, bosse=.003, pas=.12)
        for k in range(3): x = -.55 + k * .55; mou(o, x - .23, -.412, .13, x + .23, -.38, .62, .012, bois(W, k + 2), k, bosse=.003, pas=.1)
        for s in (-1, 1): mou(o, s * .62 - .22, -.36, .05, s * .62 + .22, .41, .7, .01, bois(F, 7 + s), 5, bosse=.003, pas=.13)
        def t(q):
            for s in (-1, 1):
                for k in range(3): tiroir(q, s * .62, .075 + k * .204, .4, .19, bois(W, k * 3 + s), k + s, plein=(s, k) == (-1, 2), poignee="Laiton")
        dos(o, t)
        for k, (x, y, n) in enumerate(((-.23, .05, 22), (.02, .0, 28), (.25, .08, 17))): pile(o, x, y, .06, n, .21, .29, k * 3 + 1)
        mou(o, -.34, .06, .75, .34, .41, .757, .003, ("CuirFonce", "CuirFonce", "CuirFonceClr"), 3, bosse=.0005, pas=.12); dos(o, lambda q: feuille_(q, .02, -.23, .759, 4, "RÉSOLU", 3))
        sur(o, lambda q: tampon(q, 0, 0, 0), TR(.46, .12, .75, 10) @ Matrix.Scale(2.1, 4)); telephone(o, -.62, .2, .75, 200, "RougeEmail"); mou(o, .44, -.37, .75, .84, -.33, .83, .006, trio("Laiton"), 3, bosse=.001, pas=.09); etiq(o, "LE CHEF", .36, .06, .64, .791, -.3745, .036, "AlteaNuit", ("PhotoCreme",) * 3, 2)
        def lampe(q): tourne(q, [(0, .0005), (0, .085), (.02, .08), (.028, .015), (.3, .012), (.33, .0005)], trio("Laiton"), 2, .02, 12); tuyau(q, [(-.13, -.02, .32), (.13, -.02, .32)], .03, trio("LampeClaire"), 2, 7); mou(q, -.17, -.085, .31, .17, .055, .385, .034, trio("OrangeEmail"), 4, bosse=.003, pas=.06)
        sur(o, lampe, TR(-.52, -.12, .75, 10)); mug(o, .74, .28, .75, "AlteaBlanc", 120); fauteuil(o, 0, .68, -5, ("CuirFonce", "CuirFonce", "CuirFonceClr"), 3)

# ---------- 2. Placard du chef : 1,1 x 0,5 x 1,6 m, contre le mur ----------
def placard(o, b=False):
    if not b:  # A : placard Altéa trop plein, tenu fermé par une sangle
        mou(o, -.53, -.17, 0, .53, .24, .07, .006, trio("PlastiqueNoir"), 1, bosse=.002, pas=.14); mou(o, -.55, -.19, .06, .55, .25, 1.36, .012, BLCD, 2, bosse=.004, pas=.14); mou(o, -.51, -.194, .1, .51, -.185, 1.32, .002, "PlastiqueNoir", 2, bosse=0, pas=.2)
        for s in (-1, 1): mou(o, min(s * .055, s * .535), -.225, .085, max(s * .055, s * .535), -.192, 1.335, .01, BLEUD, 4 + s, bosse=.004, pas=.11); tuyau(o, [(s * .13, -.222, .82), (s * .13, -.243, .815), (s * .13, -.243, .665), (s * .13, -.222, .66)], .008, trio("Etain"), 2, 5)
        z = .1  # dossiers serrés, visibles entre les portes
        while z < 1.3: k = int(z * 100); z = pile(o, .012 * (k % 3 - 1), -.06, z, 4, .2, .3, k)
        for k, (z, u, t, m) in enumerate(((1.21, .02, 9, "Papier"), (1.068, -.03, -14, "NoteJaune"), (.56, .03, -8, "Papier"), (.4, -.02, 12, "CouetteRose"), (.24, .02, -5, "Papier"))):  # feuilles qui glissent dehors
            sur(o, lambda q: mou(q, -.075, -.0025, -.1, .075, .0025, .045, .001, trio(m) if m != "Papier" else ("Papier", "Papier", "PapierOmbre"), k, bosse=.004, pas=.05), TR(u, -.236, z) @ R3(t, "Y") @ R3(-5, "X"))
        mou(o, -.553, -.247, .88, .553, -.234, .94, .003, trio("AfficheOrange"), 3, bosse=.002, pas=.09); mou(o, -.05, -.25, .865, .05, -.238, .955, .006, trio("Etain"), 4, bosse=.001, pas=.05)
        etiq(o, "TOUT EST CLASSÉ", .37, .075, -.3, 1.24, -.2275, .027, "AlteaNuit", None, 3)
        for k, (x, l, s) in enumerate(((-.31, .42, "À lire"), (.2, .44, "Plus tard"))): boite_(o, x, .02, 1.36, l, .38, .235, s, k + 3, (-3, 4)[k])
    else:  # B : meuble à trophées, quatorze coupes « chef du mois », classeurs vides en bas
        F, W = ("BoisFonce", "BoisFonce", "BoisRadio"), trio("BoisClair")
        for u, v, w, h in ((-.55, 0, -.505, 1.6), (.505, 0, .55, 1.6), (-.55, 1.555, .55, 1.6), (-.55, 0, .55, .08), (-.53, .53, .53, .565), (-.53, .87, .53, .9), (-.53, 1.21, .53, 1.24)): mou(o, u, -.235, v, w, .25, h, .007, bois(F, int(u * 9 + v * 11)), int(v * 9), bosse=.002, pas=.13)
        mou(o, -.52, .225, .05, .52, .245, 1.58, .003, NUIT, 3, bosse=.003, pas=.13)
        for s in (-1, 1): mou(o, min(s * .006, s * .5), -.24, .09, max(s * .006, s * .5), -.21, .525, .009, bois(W, s + 4), 4 + s, bosse=.003, pas=.1); sur(o, lambda q: tourne(q, [(0, .012), (.012, .016), (.022, .0005)], trio("Laiton"), 2, .02, 8), TR(s * .06, -.24, .32) @ FACE)
        for k in range(14): i, j = k % 5, k // 5; coupe(o, -.4 + i * .2 + .008 * (k % 3 - 1), .02 + .02 * (k % 2), .565 + j * .336 - (.001 if j else 0) , 1.3, k)
        for j, s in enumerate(("CHEF DU MOIS", "CHEF DU MOIS", "ENCORE LUI")): etiq(o, s, .36, .04, 0, (.548, .885, 1.225)[j], -.2385, .027, "AlteaNuit", trio("Laiton"), j)
        aumur(o, note_(("Place libre",), "NoteJaune", 4), .2, .08, .39, 1.33, 3, .008, 3, .0, "NoteJauneOmb")

# ---------- 3. Serveur SRV-02, il garde la clé : 1,6 x 0,7 x 1,6 m, contre le mur. Vert = piratable, toujours avec l'icône ----------
def disque(o, x, y, z, r, e, m, g=0, n=20): sur(o, lambda q: tourne(q, [(0, r), (e * .7, r), (e, r * .94), (e, .0005)], trio(m) if isinstance(m, str) else m, g, .008, n), TR(x, y, z) @ FACE)
def bobine(o, x, z, y, r, plein, g):
    """Bande magnétique : la bande brune, puis le flasque clair à trois fenêtres."""
    disque(o, x, y, z, r * 1.06, .012, "PlastiqueNoir", g, 22); disque(o, x, y - .01, z, r * plein, .018, "CuirFonce", g + 1, 20)
    def d(q, a, c):
        fo(q, rondf(0, 0, r, n=18), "Etain", 0, .05, g); fo(q, rondf(0, 0, r * .9, n=18), "CuirFonce", .003, .05, g); fo(q, rondf(0, 0, r * .36, n=12), "AlteaBlanc", .009, .04, g)
        for k in range(3): t = 2 * math.pi * k / 3 + g; u, v = math.cos(t), math.sin(t); w = r * .13; fo(q, [(u * r * .2 - v * -w, v * r * .2 + u * -w), (u * r * .95 + v * w, v * r * .95 - u * w), (u * r * .95 - v * w, v * r * .95 + u * w), (u * r * .2 - v * w, v * r * .2 + u * w)], "AlteaBlanc", .006, .05, g)
        fo(q, rondf(0, 0, r * .12, n=8), "AfficheOrange", .013, .03, g)
    aumur(o, d, r * 2, r * 2, x, z, 0, 0, g, y - .03)
def serveur_a(o, b=False):
    if not b:  # A : coffre-fort d'Altéa, la clé derrière une porte ronde, une colonne de serveurs de chaque côté
        N_ = metal("AlteaNuit", 5, .6); mou(o, -.77, -.27, 0, .77, .33, .07, .006, trio("PlastiqueNoir"), 1, bosse=.002, pas=.16); mou(o, -.8, -.24, .06, .8, .35, 1.6, .014, N_, 2, bosse=.004, pas=.15)
        for u, v, w, h in ((-.8, 1.41, .8, 1.6), (-.8, .06, .8, .24), (-.8, .24, -.74, 1.41), (.74, .24, .8, 1.41)): mou(o, u, -.31, v, w, -.22, h, .01, BLCD, int(u * 20 + v * 9), bosse=.003, pas=.12)
        for s in (-1, 1):
            mou(o, min(s * .32, s * .74), -.25, .23, max(s * .32, s * .74), -.232, 1.42, .002, "PlastiqueNoir", 2, bosse=.001, pas=.2)
            for k in range(9): baie(o, s * .53, .2, .26 + k * .127, -.285, k, k * 5 + 2 + s)
        mou(o, -.325, -.33, .235, .325, -.2, 1.415, .012, BLCD, 6, bosse=.003, pas=.12); disque(o, 0, -.31, .9, .29, .03, "Etain", 3, 24); disque(o, 0, -.318, .9, .25, .03, NUIT, 5, 22)
        for k in range(8): a = math.pi * (k + .5) / 4; disque(o, .269 * math.cos(a), -.336, .9 + .269 * math.sin(a), .011, .009, "MetalFonce", k, 7)
        aumur(o, lambda d, a, c: (fo(d, rondf(0, 0, .2, n=20), "VoyantVert", 0, .05, 1), fo(d, rondf(0, 0, .182, n=20), NUIT, .002, .05, 2), logo(d, 0, .002, 2.7, "AlteaBlanc", .006)), .42, .42, 0, .9, 0, 0, 1, -.349)
        aumur(o, lambda d, a, c: (bout(d, a, c, NUIT, 3), prise_(d, 0, 0, 1.5)), .19, .17, 0, .42, 0, 0, 1, -.3335)
        aumur(o, lambda d, a, c: (bout(d, a, c, BLEUD, 2), tx(d, "SERVEUR", 0, 0, .078, "AlteaBlanc")), 1.0, .125, 0, 1.505, 0, 0, 1, -.3135)
        for k in range(3): mou(o, -.6, -.316, .105 + k * .04, .6, -.306, .12 + k * .04, .002, "PlastiqueNoir", k, bosse=.001, pas=.14)
    else:  # B : vieil ordinateur à bandes, encore en service
        C = ("MokaClair", "MokaClair", "PhotoCreme"); mou(o, -.77, -.27, 0, .77, .33, .07, .006, trio("PlastiqueNoir"), 1, bosse=.002, pas=.16); mou(o, -.8, -.29, .06, .8, .35, 1.6, .02, C, 2, bosse=.005, pas=.15)
        mou(o, -.8, -.305, 1.4, .8, -.27, 1.57, .008, BLEUD, 3, bosse=.002, pas=.13); aumur(o, lambda d, a, c: (tx(d, "SERVEUR", 0, 0, .08, "AlteaBlanc"),), 1.2, .13, 0, 1.485, 0, 0, 1, -.308)
        mou(o, -.75, -.302, .5, .09, -.28, 1.36, .008, trio("MetalFonce"), 4, bosse=.002, pas=.13)
        bobine(o, -.545, 1.13, -.302, .175, .86, 1); bobine(o, -.125, 1.13, -.302, .175, .62, 2)
        tuyau(o, courbe([(-.7, -.325, 1.03), (-.62, -.325, .72), (-.5, -.325, .63), (-.335, -.325, .68), (-.17, -.325, .63), (-.05, -.325, .72), (.02, -.325, 1.03)], .05), .006, trio("CuirFonce"), 2, 5)
        for x in (-.62, -.05): disque(o, x - .0, -.302, .7, .026, .03, "Etain", 3, 10)
        mou(o, -.43, -.335, .61, -.24, -.3, .75, .008, BLCD, 3, bosse=.002, pas=.07); mou(o, -.39, -.338, .7, -.28, -.333, .725, .002, "VoyantVert", 3, bosse=0, pas=.1)
        mou(o, .13, -.305, .88, .75, -.28, 1.36, .008, BLCD, 5, bosse=.002, pas=.12); r_ = random.Random(5)
        for j in range(4):
            for i in range(7): x, z = .19 + i * .083, 1.27 - j * .055; mou(o, x - .024, -.313, z - .014, x + .024, -.303, z + .014, .003, ("VoyantVert", "AlteaPale", "MetalFonce", "VoyantVert", "AlteaPale", "AfficheOrange")[r_.randrange(6)], 1, bosse=0, pas=.1)
        for i in range(4): disque(o, .225 + i * .143, -.303, .97, .036, .022, "PlastiqueNoir", i, 12); a = (-40, 25, 70, -10)[i]; sur(o, lambda q: mou(q, -.004, -.328, .006, .004, -.32, .03, .001, "AlteaBlanc", 1, bosse=0, pas=.05), TR(.225 + i * .143, 0, .97) @ R3(a, "Y"))
        mou(o, .13, -.305, .5, .75, -.28, .84, .008, NUIT, 6, bosse=.002, pas=.12)
        aumur(o, lambda d, a, c: (fo(d, rondf(-.14, 0, .115, n=18), "VoyantVert", 0, .05, 1), fo(d, rondf(-.14, 0, .103, n=18), NUIT, .002, .05, 2), logo(d, -.14, .001, 1.5, "AlteaBlanc", .006), prise_(d, .15, 0, 1.75)), .6, .3, .44, .67, 0, 0, 1, -.3085)
        for s in (-1, 1):
            mou(o, min(s * .02, s * .75), -.3, .11, max(s * .02, s * .75), -.28, .46, .008, C, 7 + s, bosse=.003, pas=.12)
            for k in range(5): mou(o, s * .385 - .27, -.306, .17 + k * .05, s * .385 + .27, -.296, .186 + k * .05, .002, "PlastiqueNoir", k, bosse=.001, pas=.14)
# ---------- 4. Murs du chef, derrière son bureau : 3,3 m de large. Le fauteuil monte à 1,2 m ----------
def avec(module, dess, a_, b_):
    """Reprend un dessin déjà choisi en changeant un mot."""
    def f(d, a, b):
        v = module.tx; module.tx = lambda d, s, *r, **k: v(d, s.replace(a_, b_), *r, **k)
        try: dess(d, a, b)
        finally: module.tx = v
    return f
def devise(d, a, b):
    bout(d, a, b, NUIT, 3); logo(d, 0, b - .15, 2.0, "AlteaBlanc", .01); tx(d, "UNE PLAINTE CLASSÉE", 0, -.03, .06, "AlteaBlanc"); fo(d, R4(-.2, -.092, .2, -.084), "AfficheOrange", .004, 1); tx(d, "est une plainte résolue.", 0, -.165, .053, "AlteaPale")
def courbes(d, a, b):
    bout(d, a, b, BLCD, 2); fo(d, R4(-a, b - .11, a, b), BLEUD, .003, .05, 2); tx(d, "NOS RÉSULTATS", 0, b - .057, .05, "AlteaBlanc"); x0, y0 = -a + .07, -b + .15
    trait(d, [(x0, b - .16), (x0, y0), (a - .06, y0)], .004, "AlteaNuit", .006)
    for k in range(6): fo(d, R4(x0 + .035 + k * .098, y0 + .006, x0 + .1 + k * .098, y0 + .05 + k * .043), trio("AfficheOrange"), .005, .03, k)
    trait(d, [(x0 + .012 + k * .1, y0 + .016) for k in range(7)], .006, "RougeEmail", .012)
    fo(d, R4(-a + .05, -b + .075, -a + .08, -b + .105), "AfficheOrange", .005, 1); agauche(d, "Plaintes classées", -a + .1, -b + .09, .033, "AlteaNuit"); fo(d, R4(-a + .05, -b + .03, -a + .08, -b + .042), "RougeEmail", .005, 1); agauche(d, "Plaintes lues", -a + .1, -b + .036, .033, "AlteaNuit")
def diplome(d, a, b):
    bout(d, a, b, ("PhotoCreme", "PapierJauni", "PhotoCreme"), 4); q = .018
    for z in (R4(-a + q, -b + q, a - q, -b + q + .007), R4(-a + q, b - q - .007, a - q, b - q), R4(-a + q, -b + q, -a + q + .007, b - q), R4(a - q - .007, -b + q, a - q, b - q)): fo(d, z, "Laiton", .004, 1)
    tx(d, "DIPLÔME", 0, b - .085, .062, "AlteaNuit"); tx(d, "du meilleur classeur", 0, .02, .037, "AlteaBleu"); tx(d, "Altéa", -.1, -b + .075, .032, "AlteaNuit")
    for s in (-1, 1): fo(d, [(a - .09 + s * .012, -b + .08), (a - .09 + s * .034, -b + .03), (a - .09 + s * .008, -b + .04)], trio("RougeEmail"), .005, .02)
    fo(d, rondf(a - .09, -b + .095, .034, n=12), trio("RougeEmail"), .008, .02, 2)
def murs_chef(o, b=False):
    import age1, age3
    if not b:  # A : le mur officiel. Devise, résultats, quatre fois le même chef du mois
        encadre(o, courbes, .74, .62, -1.06, 1.78, "AlteaBleu", .025); encadre(o, devise, .98, .62, 0, 1.78, "AlteaBlanc", .03)
        for k, n in enumerate(("11e", "12e", "13e", "14e")): encadre(o, avec(age1, mois, "14e", n), .32, .38, .86 + k % 2 * .42, 2.03 - k // 2 * .49, "Laiton", .02, (0, 1, -1, 3)[k])
    else:  # B : le mur de quelqu'un qui rêve d'ailleurs. Plage, diplôme, étagère de coupes, horloge
        encadre(o, avec(age3, plage, "refusées", "un jour"), .7, .9, -1.05, 1.78, "BoisClair", .03); encadre(o, diplome, .62, .42, .05, 2.08, "Laiton", .022)
        mou(o, -.5, -.2, 1.42, .6, 0, 1.45, .008, bois(trio("BoisClair"), 3), 2, bosse=.002, pas=.1); [mou(o, u - .012, -.17, 1.31, u + .012, 0, 1.42, .004, trio("MetalFonce"), 3, bosse=.001, pas=.08) for u in (-.38, .48)]
        for k in range(3): coupe(o, -.37 + k * .23, -.1, 1.45, 1.4, k)
        for k in range(4): classeur(o, .29 + k * .076, -.1, 1.45, .27, ("AlteaNuit", "AlteaBleu", "AfficheOrange", "AlteaNuit")[k], k, .07, .17)
        horloge(o, 1.12, 2.02, .2); aumur(o, note_(("Lire les plaintes", "demain."), "NoteJaune", 4), .36, .16, 1.1, 1.58, 3, .014, 3, 0, "NoteJauneOmb")

# ---------- 5. Murs de la salle serveur, 2,8 m ----------
def ordres(d, a, b):
    bout(d, a, b, BLCD, 3); fo(d, R4(-a, b - .13, a, b), NUIT, .003, .05, 2); tx(d, "MERCI DE", 0, b - .067, .056, "AlteaBlanc")
    for k, s in enumerate(("Ne pas toucher", "Ne pas éteindre", "Ne pas demander")): y = b - .225 - k * .125; fo(d, rondf(-a + .08, y, .04, n=12), trio("AlteaBleu"), .004, .02, k); [trait(d, [(-a + .08 - .015, y - e * .015), (-a + .08 + .015, y + e * .015)], .005, "AlteaBlanc", .01) for e in (-1, 1)]; agauche(d, s, -a + .145, y, .044, "AlteaNuit")
def calcule(d, a, b):
    bout(d, a, b, ORANGED, 4); fo(d, rondf(0, .08, .23, n=20), ("PhotoCreme", "PhotoBlanc", "PhotoCreme"), .003, .05); fo(d, R4(-.115, -.1, .115, .25), NUIT, .006, .04, 2); fo(d, R4(-.095, .075, .095, .23), PALE, .008, .03, 3)
    for s in (-1, 1): trait(d, [(s * .045 + .02 * math.cos(math.pi + t * math.pi / 5), .165 + .014 * math.sin(math.pi + t * math.pi / 5)) for t in range(6)], .0045, "AlteaNuit", .012); fo(d, rondf(s * .07, .13, .013, n=8), "PhotoJoue", .01, .02)
    fo(d, rondf(0, .117, .011, .013, 9), "AlteaNuit", .012, 1)
    for k in range(4): fo(d, R4(-.09, -.075 + k * .035, .04, -.06 + k * .035), "AlteaBleu", .009, 1); fo(d, rondf(.075, -.068 + k * .035, .008, n=7), "AlteaPale", .009, 1)
    for u, v, h in ((.145, .2, .035), (.18, .255, .046)): tx(d, "z", u, v, h, "AlteaNuit")
    tx(d, "CHUT !", 0, -b + .175, .09, "AlteaBlanc"); tx(d, "Il calcule.", 0, -b + .072, .056, "AlteaNuit")
def thermo(o, x, z):
    mou(o, x - .2, -.06, z - .13, x + .2, 0, z + .13, .014, NUIT, 3, bosse=.002, pas=.08); aumur(o, lambda d, a, c: (bout(d, a, c, ("PlastiqueNoir",) * 3, 2), tx(d, "18 °C", 0, 0, .082, "AlteaBlanc")), .33, .16, x, z + .015, 0, 0, 1, -.064); etiq(o, "ambiance", .2, .032, x, z - .096, -.0645, .022, "AlteaBlanc", NUIT, 2)
def chemin(o, x1, x2, z, desc):
    """Chemin de câbles : une gouttière en métal, les câbles dedans, quelques-uns descendent dans une goulotte."""
    for u, v, w, h in ((-.17, z - .015, 0, z), (-.175, z - .015, -.16, z + .06)): mou(o, x1, u, v, x2, w, h, .004, trio("Etain"), 3, bosse=.001, pas=.14)
    n = int((x2 - x1) / .55)
    for k in range(n + 1): u = x1 + .1 + k * (x2 - x1 - .2) / n; mou(o, u - .012, -.16, z - .09, u + .012, 0, z - .012, .004, trio("MetalFonce"), k, bosse=.001, pas=.08)
    C = ("AlteaBleu", "PlastiqueNoir", "AlteaPale", "NoteJaune", "BleuEmail", "AlteaBleu")
    for k, m in enumerate(C): y = -.135 + k * .022; tuyau(o, courbe([(x1 + .02 + (x2 - x1 - .04) * i / 7, y + .006 * math.sin(i * 2 + k), z + .022 + .02 * (k % 2) + .012 * math.sin(i * 1.7 + k * 2)) for i in range(8)], .12), .011, trio(m), k, 6)
    for x, zb in desc:
        for k in range(4): u = x - .045 + k * .03; tuyau(o, courbe([(u - .12, -.1, z + .05), (u - .02, -.185, z + .075), (u, -.195, z - .02), (u, -.05, z - .16), (u, -.035, z - .4), (u, -.035, zb)], .06), .0105, trio(C[k]), k, 6)
        for w in (z - .32, (z + zb) / 2, zb + .12): mou(o, x - .075, -.055, w - .016, x + .075, 0, w + .016, .005, trio("Etain"), 2, bosse=.001, pas=.06)
def murs_serveur(o, b=False):
    if not b:  # A : salle bien tenue. Enseigne, consignes, thermomètre
        mou(o, -1.02, -.05, 2.04, .62, 0, 2.3, .012, NUIT, 3, bosse=.003, pas=.12); etiq(o, "SALLE SERVEUR", 1.56, .2, -.2, 2.17, -.056, .13, "AlteaBlanc", NUIT, 2)
        encadre(o, ordres, .72, .6, -.62, 1.56, "AlteaBleu", .022); thermo(o, .24, 1.72)
        aumur(o, note_(("Il fait froid.", "Même en août."), "PapierOmbre", 7), .32, .16, .24, 1.42, -3, .014, 5, 0); aumur(o, note_(("Prends un pull !",), "NoteJaune", 4), .35, .11, .78, 1.6, 4, .012, 3, 0, "NoteJauneOmb")
    else:  # B : salle bricolée. Câbles au mur, affiche rétro, petit mot
        chemin(o, -1.4, 1.4, 2.32, ((.62, .1), (1.05, .1))); encadre(o, calcule, .66, .84, -.72, 1.62, "MetalFonce", .022)
        aumur(o, note_(("Ne pas tirer", "le câble bleu !"), "NoteJaune", 4), .32, .16, .08, 1.72, 3, .014, 3, 0, "NoteJauneOmb"); aumur(o, note_(("Lequel ?",), "PapierOmbre", 6), .21, .11, .1, 1.52, -4, .012, 5, 0)
_s = open(__file__, encoding="utf-8").read(); _t = set("".join(x for q in _re.findall(r'note_\(\((.*?)\), "', _s) for x in _re.findall(r'"([^"]*)"', q))); print("LETTRES MANQUANTES", sorted(_t - set(main.LETTRES)))
