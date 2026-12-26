"""Agence, archives et pause : étagère, comptoir (cachette), machine à café, murs. b=False pour A. Tout regarde vers -Y."""
import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "age2"))
from age2 import *
main.LETTRES.update({"U": (1.1, [[(.1, 1.8), (.1, .5), (.45, 0), (.85, .4), (.92, 1.8)], [(.92, 1.8), (.94, .02)]]), "2": (.85, [[(.08, 1.45), (.4, 1.82), (.72, 1.4), (.45, .7), (.05, .03)], [(.05, .03), (.8, .06)]]),
    "î": (.42, [[(.18, 1), (.17, .25), (.38, .02)], [(.0, 1.35), (.2, 1.68)], [(.2, 1.68), (.42, 1.35)]])})
# Nuances douces, pour les grandes surfaces et les fonds de texte
BLEUD = ("AlteaBleu", "BleuEmail", "AlteaBleu"); ORANGED = ("AfficheOrange", "OrangeEmail", "OrangePlastiqueClair")
def tampon_(d, s, x, y, t=7, k=1.0):
    q = Objet("q"); l = .032 * len(s) * .36 * k + .022 * k; h = .024 * k; e = .005 * k
    for z in ((-l, -h, l, -h + e), (-l, h - e, l, h), (-l, -h + e, -l + e, h - e), (l - e, -h + e, l, h - e)): fo(q, R4(*z), "RougeEmail", .03, 1)
    tx(q, s, 0, 0, .021 * k, "RougeEmail", .034); pose_(d, q, TR(x, y, 0, t))
def boite_(o, x, y, z, l, p, h, s, g, t=0, m=("Carton", "CartonSombre", "CartonClair"), sceau=True):
    """Boîte d'archives : couvercle, étiquette, tampon."""
    def f(q):
        mou(q, -l / 2, -p / 2, 0, l / 2, p / 2, h - .045, .006, m, g, bosse=.003, pas=.1); mou(q, -l / 2 - .008, -p / 2 - .008, h - .06, l / 2 + .008, p / 2 + .008, h, .006, m, g + 4, bosse=.002, pas=.1)
        def e(d, a, c):
            bout(d, a, c, ("Papier", "Papier", "PapierOmbre"), g); tx(d, s, 0, c - .034, .026, "AlteaNuit")
            if sceau: tampon_(d, "RÉSOLU", 0, -.026, 5 - g % 3 * 5, .85)
        aumur(q, e, .24, .13, 0, h * .42, 0, 0, g, -p / 2 - .0045)
    sur(o, f, TR(x, y, z, t))
def classeur(o, x, y, z, h, m, g, w=.07, p=.29):
    mou(o, x - w / 2, y - p / 2, z, x + w / 2, y + p / 2, z + h, .006, trio(m), g, bosse=.001, pas=.13); mou(o, x - w * .32, y - p / 2 - .003, z + h * .52, x + w * .32, y - p / 2 + .004, z + h * .85, .002, trio("Papier"), g, bosse=.0005, pas=.08); o.rond(x, z + h * .22, y - p / 2 - .0025, y - p / 2 + .002, .014, .014, "PlastiqueNoir", 8, "Y")

# ---------- 1. Étagère des archives : 3,6 x 0,5 x 2 m ----------
def etagere(o, b=False):
    if not b:  # A : rayonnage en métal, boîtes en carton toutes « résolu »
        F = metal("AlteaBleu", 4, .56); Z = (.08, .56, 1.04, 1.52)
        for x in (-1.775, -.59, .59, 1.775):
            for y in (-.225, .225): mou(o, x - .022, y - .022, 0, x + .022, y + .022, 2.0, .005, F, int(x * 7 + y * 20), bosse=.002, pas=.15)
        for z in Z + (1.955,): mou(o, -1.79, -.245, z - .035, 1.79, .245, z, .006, F, int(z * 9), bosse=.002, pas=.15)
        mou(o, -1.77, .232, .05, 1.77, .242, 1.95, .002, ("AlteaPale", "AlteaPaleOmb", "AlteaPale"), 3, bosse=.002, pas=.2)
        N = ("Fuites", "Ascenseurs", "Bruits", "Lumières", "Odeurs", "Chauffage", "Portes", "Divers", "Fuites", "Bruits", "Ascenseurs", "Voisins"); r = random.Random(3); k = 0
        for j, z in enumerate(Z):
            for i in range(3):
                x0 = -1.18 + i * 1.18
                if (i, j) == (1, 1): [classeur(o, x0 - .46 + q * .078, .04, z, .33, ("AlteaNuit", "AlteaBleu", "AlteaNuit", "AfficheOrange")[q % 4], q) for q in range(9)]; pile(o, x0 + .4, .02, z, 11, .23, .3, 4); continue
                if (i, j) == (2, 3): pile(o, x0 - .3, .02, z, 14, .23, .3, 7); boite_(o, x0 + .2, .0, z, .46, .38, .3, "En cours", 9, 3, trio("NoteJaune"), False); continue
                for u in (-.28, .28): boite_(o, x0 + u + .01 * r.uniform(-1, 1), -.01, z, .5, .4, .32 + .04 * r.random(), N[k % 12], k, r.uniform(-3, 3)); k += 1
    else:  # B : armoires d'archives qui roulent sur rails, grands volants
        for y in (-.17, .17): mou(o, -1.8, y - .02, 0, 1.8, y + .02, .03, .004, trio("Etain"), 2, bosse=.001, pas=.2)
        L = (("A à D", 0), ("E à K", 1), ("L à R", 2), ("S à Z", 3))
        for s, k in L:
            x = -1.345 + k * .897; M_ = NUIT if k % 2 == 0 else BLEU; mou(o, x - .43, -.215, .03, x + .43, .24, 1.99, .012, M_, k + 2, bosse=.004, pas=.16); mou(o, x - .39, -.228, .12, x + .39, -.2, 1.93, .008, BLC, k + 5, bosse=.003, pas=.16)
            etiq(o, s, .5, .16, x, 1.68, -.2325, .085, "AlteaBlanc", NUIT, k)
            def v(q):
                tuyau(q, [(.17 * math.cos(2 * math.pi * i / 16), .17 * math.sin(2 * math.pi * i / 16), .05) for i in range(16)], .014, trio("AfficheOrange"), k, 6, ferme=True)
                for i in range(3): a = 2 * math.pi * i / 3 + k * .7; tuyau(q, [(0, 0, .035), (.165 * math.cos(a), .165 * math.sin(a), .05)], .01, trio("Etain"), i, 5)
                tourne(q, [(0, .05), (.03, .045), (.05, .03), (.055, .0005)], trio("Etain"), 1, .02, 10)
            sur(o, v, TR(x, -.232, 1.12) @ FACE)
            def e(d, a, c, k=k): bout(d, a, c, ("Papier", "Papier", "PapierOmbre"), k); tx(d, ("Plaintes", "Plaintes", "Plaintes", "Merci")[k], 0, .05, .042, "AlteaNuit"); (tampon_(d, "RÉSOLU", 0, -.04, 6 - k * 5, 1.35) if k < 3 else tx(d, "(vide)", 0, -.04, .034, "RougeEmail"))
            aumur(o, e, .36, .22, x, .6, 0, 0, k, -.2325)

# ---------- 2. Murs des archives, 2,6 m ----------
def regles(d, a, b):
    bout(d, a, b, ("AlteaBlanc", "AlteaBlanc", "AlteaBlancClr"), 3); fo(d, R4(-a, b - .12, a, b), NUIT, .003, .05, 2); tx(d, "RÈGLEMENT", 0, b - .062, .05, "AlteaBlanc")
    for k, s in enumerate(("Ne pas lire", "Ne pas répondre", "Classer", "Oublier")): y = b - .2 - k * .105; fo(d, rondf(-a + .07, y, .034, n=10), trio("AlteaBleu"), .004, .02, k); tx(d, str(k + 1), -a + .07, y, .033, "AlteaBlanc"); agauche(d, s, -a + .125, y, .038, "AlteaNuit")
def oubli(d, a, b):
    bout(d, a, b, BLEUD, 4); y = .06; fo(d, R4(-.17, y - .15, .17, y + .15), trio("CartonClair"), .004, .04, 2); fo(d, R4(-.185, y + .09, .185, y + .17), trio("Carton"), .006, .04, 3); fo(d, R4(-.06, y - .02, .06, y + .04), "Papier", .008, .03); trait(d, [(-.035, y + .01), (.035, y + .01)], .003, "AlteaNuit", .012)
    for s in (-1, 1): trait(d, [(s * .07 - .022, y - .075), (s * .07, y - .088), (s * .07 + .022, y - .075)], .005, "AlteaNuit", .012)
    trait(d, [(-.02, y - .12), (.02, y - .12)], .004, "AlteaNuit", .012)
    for k, (u, v, h) in enumerate(((.2, y + .2, .03), (.245, y + .255, .04))): tx(d, "z", u, v, h, "AlteaBlanc")
    tx(d, "BIEN CLASSÉ,", 0, -.2, .056, "AlteaBlanc"); tx(d, "bien oublié.", 0, -.29, .046, "AlteaBlanc")
def merci_(d, a, b): bout(d, a, b, ("Papier", "Papier", "PhotoCreme"), 4); tx(d, "LETTRES DE", 0, .035, .034, "AlteaNuit"); tx(d, "REMERCIEMENT", 0, -.025, .03, "AlteaNuit")
def mursarch(o, b=False):
    if not b:  # A : enseigne, règlement, petit mot
        mou(o, -1.12, -.05, 1.86, .12, 0, 2.12, .012, NUIT, 3, bosse=.003, pas=.12); etiq(o, "ARCHIVES", 1.18, .2, -.5, 1.99, -.056, .125, "AlteaBlanc", NUIT, 2); encadre(o, regles, .6, .62, -.72, 1.44, "AlteaBleu", .02)
        aumur(o, note_(("Boîte 12 :", "ne pas ouvrir.", "Le chef"), "NoteJaune", 4), .27, .2, .06, 1.58, 4, .014, 3, 0, "NoteJauneOmb")
        aumur(o, note_(("On l'a ouverte.", "Il y a encore", "des plaintes."), "PapierOmbre", 7), .3, .2, .1, 1.3, -3, .014, 5, 0)
    else:  # B : affiche rétro, boîte à remerciements vide, planchette
        encadre(o, oubli, .66, .84, -.72, 1.6, "MetalFonce", .02); mou(o, -.12, -.16, 1.25, .3, 0, 1.55, .01, trio("CartonClair"), 3, bosse=.004, pas=.09); o.boite(.0, -.03 - .11, 1.552, .18, -.05, 1.5535, "PlastiqueNoir", 0); mou(o, -.13, -.17, 1.51, .31, 0, 1.555, .008, trio("Carton"), 5, bosse=.003, pas=.09); aumur(o, merci_, .36, .16, .09, 1.385, 0, 0, 1, -.1655)
        aumur(o, note_(("Toujours vide.",), "NoteJaune", 4), .27, .1, .09, 1.7, 3, .012, 3, 0, "NoteJauneOmb"); horloge(o, .75, 1.75, .19)

# ---------- 3. Comptoir de la pause (cachette) : 1,8 x 0,8 x 1,1 m ----------
def tasse_pile(o, x, y, z, L): [mug(o, x, y, z + k * .058, m, 40 * k) for k, m in enumerate(L)]
def comptoir(o, b=False):
    if not b:  # A : comptoir de cuisine, portes bleues, plateau en bois
        mou(o, -.86, -.34, 0, .86, .34, .08, .006, NUIT, 1, bosse=.002, pas=.14); mou(o, -.88, -.37, .07, .88, .37, 1.0, .012, BLC, 2, bosse=.004, pas=.14); mou(o, -.9, -.4, .99, .9, .4, 1.045, .014, trio("BoisClair"), 3, bosse=.003, pas=.12)
        def portes(q, g):
            for i in range(4):
                x = -.66 + i * .44; m = "AlteaBleu" if (i + g) % 4 else "AfficheOrange"; mou(q, x - .2, -.394, .12, x + .2, -.36, .96, .01, BLEUD if m == "AlteaBleu" else ORANGED, i + g * 3, bosse=.003, pas=.1); c = 1 if i % 2 == 0 else -1; tuyau(q, [(x + c * .14, -.392, .78), (x + c * .14, -.415, .775), (x + c * .14, -.415, .665), (x + c * .14, -.392, .66)], .008, trio("Etain"), i, 5)
        portes(o, 0); sur(o, lambda q: portes(q, 2), R3(180))
        tasse_pile(o, -.62, .1, 1.045, ("AlteaBlanc",)); mug(o, -.5, -.08, 1.045, "AfficheOrange", 60); mou(o, .2, -.12, 1.045, .56, .14, 1.058, .006, BLC, 3, bosse=.002, pas=.09)
        for k in range(7): a = k * 2.4; sur(o, lambda q: tourne(q, [(0, .0005), (0, .032), (.012, .03), (.014, .0005)], ("CrouteClaire", "Croute", "CrouteClaire"), k, .06, 9), TR(.38 + .1 * math.cos(a) * (k > 0), .01 + .07 * math.sin(a) * (k > 0), 1.058 + (.012 if k == 0 else 0)))
        etiq(o, "ALTÉA", .5, .05, 0, 1.017, -.4045, .031, "AlteaBlanc", NUIT, 2)
        aumur(o, note_(("Un seul", "biscuit !"), "NoteJaune", 4), .2, .14, .22, .74, -4, .012, 3, -.399, "NoteJauneOmb")
    else:  # B : canapé à haut dossier, dos plein, table d'appoint intégrée
        mou(o, -.9, .28, .04, .9, .4, 1.1, .035, NUIT, 2, bosse=.005, pas=.12); [mou(o, s * .84 - .06, -.38, .04, s * .84 + .06, .36, .66, .035, NUIT, 4 + s, bosse=.005, pas=.1) for s in (-1, 1)]; mou(o, -.8, -.36, .05, .8, .3, .27, .02, NUIT, 6, bosse=.004, pas=.12)
        for x1, x2, k in ((-.775, -.005, 0), (.005, .775, 1)): mou(o, x1, -.37, .25, x2, .2, .43, .05, ORANGED, k + 2, gonfle=(0, .006, .024), bosse=.007, pli=.004, pas=.07); mou(o, x1, .12, .4, x2, .3, 1.03, .05, ORANGED, k + 6, gonfle=(0, .025, .01), bosse=.007, pli=.004, tourne=-6, axe="X", pas=.07)
        mou(o, -.62, -.0, .47, -.3, .13, .78, .05, trio("AlteaPale"), 9, gonfle=(0, .03, 0), bosse=.006, tourne=-18, axe="X", pas=.06); mug(o, .84, -.18, .665, "AlteaBlanc", 60)
        sur(o, lambda q: aumur(q, lambda d, a, c: (bout(d, a, c, BLC, 3), logo(d, -.36, 0, 1.7, "AlteaNuit", .01), tx(d, "ESPACE DÉTENTE", .1, .035, .058, "AlteaNuit"), tx(d, "3 minutes, pas plus", .1, -.05, .036, "AlteaBleu")), 1.1, .26, 0, .78, 0, 0, 1, -.407), R3(180))

# ---------- 4. Machine à café CAF-01 : 0,95 x 0,65 x 1,5 m, signal vert ----------
def ondes(d, x, y, k, m="VoyantVert", z=.01):
    fo(d, rondf(x, y - .02 * k, .007 * k, n=8), m, z, .01)
    for r in (.022, .038, .054): trait(d, [(x + r * k * math.sin(t * .2), y - .02 * k + r * k * math.cos(t * .2)) for t in range(-4, 5)], .0032 * k, m, z)
def grain(d, x, y, k, m, z, t=0): q = Objet("q"); fo(q, rondf(0, 0, .03 * k, .042 * k, 12), m, z, .02, 1); trait(q, [(.004 * k, .036 * k), (-.007 * k, .012 * k), (.007 * k, -.012 * k), (-.004 * k, -.036 * k)], .0028 * k, "PhotoCreme", z + .003); pose_(d, q, TR(x, y, 0, t))
def gobelet(o, x, y, z): sur(o, lambda q: (tourne(q, [(0, .0005), (0, .026), (.08, .036), (.08, .031), (.066, .03), (.066, .0005)], BLC, 2, .02, 10), q.rond(0, 0, .065, .068, .03, .03, "CuirFonce", 10)), TR(x, y, z))
def cafe(o, b=False):
    if not b:  # A : grosse machine ronde bleu nuit, niche éclairée, gros boutons
        loft(o, [(0, .43, .27), (.06, .43, .27)], trio("PlastiqueNoir"), 1, .002, .08, .14); loft(o, [(.06, .455, .3), (.5, .465, .31), (1.0, .465, .31), (1.42, .455, .3), (1.5, .4, .25)], NUIT, 2, .004, .12, .13)
        mou(o, -.4, -.335, 1.17, .4, -.27, 1.42, .025, trio("AfficheOrange"), 3, bosse=.003, pas=.09); aumur(o, lambda d, a, c: (bout(d, a, c, trio("AfficheOrange"), 2), tx(d, "CAFÉ", -.06, -.004, .13, "AlteaBlanc"), grain(d, .24, 0, 1.6, "CuirFonce", .012, -20)), .72, .2, 0, 1.295, 0, 0, 1, -.342)
        for u, v, w, h in ((-.37, .5, -.31, 1.1), (.05, .5, .11, 1.1), (-.37, 1.04, .11, 1.1), (-.37, .5, .11, .56)): mou(o, u, -.35, v, w, -.29, h, .012, BLC, int(u * 20 + v * 9), bosse=.002, pas=.08)
        o.boite(-.31, -.318, .56, .05, -.312, 1.04, "PlastiqueNoir", 0); o.boite(-.27, -.322, 1.0, .01, -.317, 1.03, "LampeFroide", 0); mou(o, -.3, -.4, .55, .04, -.29, .575, .004, trio("Etain"), 2, bosse=.001, pas=.06); [mou(o, x - .012, -.345, .84, x + .012, -.31, .93, .004, trio("Etain"), 3, bosse=.001, pas=.04) for x in (-.16, -.1)]; gobelet(o, -.13, -.36, .576)
        for k, (s, m) in enumerate((("Court", "AlteaPale"), ("Long", "AlteaPale"), ("Tiède", "AfficheOrange"))): z = 1.03 - k * .105; sur(o, lambda q: tourne(q, [(0, .034), (.02, .032), (.026, .024), (.028, .0005)], trio(m), k, .02, 12), TR(.19, -.309, z) @ FACE); etiq(o, s, .15, .055, .32, z, -.318, .03, "AlteaNuit", None, k)
        aumur(o, lambda d, a, c: (bout(d, a, c, ("PlastiqueNoir",) * 3, 2), ondes(d, 0, -.012, 1.15)), .14, .1, .28, .69, 0, 0, 1, -.319)
        for k in range(4): mou(o, -.3, -.316, .16 + k * .055, .3, -.302, .182 + k * .055, .003, "PlastiqueNoir", k, bosse=.001, pas=.12)
    else:  # B : distributeur droit, vitre avec les gobelets, carte des boissons
        mou(o, -.43, -.28, 0, .43, .3, .07, .006, trio("PlastiqueNoir"), 1, bosse=.002, pas=.14); mou(o, -.475, -.27, .06, .475, .325, 1.5, .016, BLC, 2, bosse=.004, pas=.13); mou(o, -.45, -.315, .1, .45, -.26, 1.47, .012, BLEU, 3, bosse=.003, pas=.13)
        def carte(d, a, c):
            bout(d, a, c, ("PhotoCreme", "PapierJauni", "PhotoCreme"), 5); tx(d, "CAFÉ", 0, c - .075, .085, "AlteaNuit"); grain(d, -a + .09, c - .075, 1.05, "CuirFonce", .01, 15); grain(d, a - .09, c - .075, 1.05, "CuirFonce", .01, -15)
            for k, (s, p) in enumerate((("Café", "0,50"), ("Café long", "0,50"), ("Café froid", "0,80"), ("Eau chaude", "1,20"))): y = c - .19 - k * .068; agauche(d, s, -a + .05, y, .033, "AlteaNuit"); tx(d, p, a - .1, y, .033, "RougeEmail"); fo(d, R4(-a + .05, y - .031, a - .05, y - .029), "PhotoGrise", .004, 1)
        aumur(o, carte, .6, .5, -.12, 1.17, 0, 0, 1, -.3215)
        for k in range(4): mou(o, .24, -.33, 1.32 - k * .068 - .0, .4, -.31, 1.37 - k * .068, .006, trio("AlteaPale" if k != 2 else "AfficheOrange"), k, bosse=.001, pas=.05)
        for u, v, w, h in ((-.42, .38, -.36, .87), (.12, .38, .18, .87), (-.42, .82, .18, .87), (-.42, .38, .18, .43)): mou(o, u, -.345, v, w, -.29, h, .01, NUIT, int(u * 20 + v * 9), bosse=.002, pas=.08)
        o.boite(-.36, -.322, .43, .12, -.317, .82, "PlastiqueNoir", 0); o.boite(-.32, -.327, .78, .08, -.321, .81, "LampeFroide", 0); [gobelet(o, x, -.352 + .0, .43) for x in (-.24, -.12, .0)]; mou(o, -.355, -.375, .415, .115, -.3, .432, .004, trio("Etain"), 2, bosse=.001, pas=.07)
        aumur(o, lambda d, a, c: (bout(d, a, c, ("PlastiqueNoir",) * 3, 2), ondes(d, 0, .035, 1.25), tx(d, "CAF-01", 0, -.055, .026, "VoyantVert")), .17, .19, .32, .84, 0, 0, 1, -.3215); mou(o, .27, -.33, .56, .37, -.31, .66, .006, trio("Etain"), 2, bosse=.001, pas=.05); o.boite(.315, -.333, .58, .325, -.329, .64, "PlastiqueNoir", 0)

# ---------- 5. Murs de la pause, 2,6 m ----------
def pause_(d, a, b):
    bout(d, a, b, ("AfficheOrange", "AfficheOrange", "OrangeEmail"), 3); fo(d, rondf(0, .09, .17, n=18), ("PhotoCreme", "PhotoCreme", "PhotoBlanc"), .004, .04); fo(d, courbef([(-.075, .13), (.055, .13), (.045, .01), (-.065, .01)], 2), NUIT, .008, .03, 1); trait(d, [(.055, .11), (.095, .1), (.09, .05), (.05, .04)], .008, "AlteaNuit", .008); [trait(d, [(x, .15), (x + .012, .175), (x - .006, .195), (x + .006, .22)], .004, "AlteaBleu", .01) for x in (-.045, -.005, .035)]
    tx(d, "LA PAUSE :", 0, -.18, .06, "AlteaBlanc"); tx(d, "3 minutes.", 0, -.275, .056, "AlteaNuit")
def plage(d, a, b):
    masse(d, R4(-a, -.02, a, b), lambda p: degrade(("AlteaBleu", "AlteaPale", "PhotoCiel1", "PhotoCreme"), (b - p.y) / (b + .02), p, 1, .1, 6), .002, .05); fo(d, rondf(.13, .13, .075, n=14), ("PhotoLueur1", "PhotoLueur2", "PhotoLueur1"), .005, .03); fo(d, R4(-a, -.14, a, -.02), trio("AlteaBleu"), .006, .04, 2); fo(d, courbef([(-a, -.12), (-.1, -.09), (.1, -.13), (a, -.1), (a, -b + .001), (-a, -b + .001)], 1), trio("PhotoCreme"), .008, .04, 3)
    trait(d, [(-.17, -.13), (-.15, .02), (-.11, .12)], .011, "CuirClair", .012)
    for t in (-160, -120, -60, -15, 25, 200): c, s = math.cos(math.radians(t)), math.sin(math.radians(t)); fo(d, courbef([(-.11, .12), (-.11 + .07 * c - .02 * s, .13 + .07 * s + .035), (-.11 + .15 * c, .12 + .12 * s - .01), (-.11 + .07 * c + .01 * s, .12 + .07 * s)], 2), trio("Feuille1"), .014, .03, t)
    fo(d, R4(-a, -b, a, -b + .15), NUIT, .02, .05, 1); tx(d, "VACANCES", 0, -b + .102, .05, "AlteaBlanc"); tx(d, "refusées", 0, -b + .04, .036, "AlteaPale")
def mugs_(o, x, z, L, g=0):
    mou(o, x - .42, -.028, z, x + .42, 0, z + .09, .008, bois(trio("BoisClair"), g), 2, bosse=.002, pas=.1)
    for k, m in enumerate(L):
        u = x - .33 + k * .165; tuyau(o, courbe([(u, -.02, z + .05), (u, -.07, z + .035), (u, -.075, z + .06)], .02), .005, trio("Laiton"), k, 5)
        if m: sur(o, lambda q: mug(q, 0, 0, 0, m), TR(u, -.07, z - .03) @ R3(90, "Z") @ R3(-82, "Y") @ TR(-.066, 0, -.045))
def etag(o, x, z, l): mou(o, x - l / 2, -.2, z, x + l / 2, 0, z + .025, .006, bois(trio("BoisClair"), 3), 2, bosse=.002, pas=.1); [mou(o, x + s * l * .38 - .01, -.17, z - .1, x + s * l * .38 + .01, 0, z, .004, trio("MetalFonce"), 3, bosse=.001, pas=.08) for s in (-1, 1)]
def murspause(o, b=False):
    if not b:  # A : affiche « 3 minutes », horloge, étagère de tasses
        encadre(o, pause_, .62, .84, -.78, 1.62, "AlteaBlanc", .025); horloge(o, .08, 1.9, .18); etag(o, .2, 1.36, .95)
        for k, (m, u) in enumerate((("AlteaBlanc", -.13), ("AlteaBleu", .03), ("AfficheOrange", .2), ("NoteJaune", .37), ("CouetteRose", .54))): mug(o, u, -.1, 1.385, m, 250 + 20 * k)
        aumur(o, note_(("Lave ta tasse !",), "NoteJaune", 4), .29, .11, .55, 1.72, 3, .012, 3, 0, "NoteJauneOmb"); aumur(o, note_(("Laquelle ?",), "PapierOmbre", 6), .22, .1, .6, 1.57, -4, .012, 5, 0)
    else:  # B : affiche de plage, tasses pendues, menu
        encadre(o, plage, .62, .8, -.78, 1.6, "BoisClair", .025); mugs_(o, .16, 1.82, ("AlteaBlanc", "AlteaBleu", None, "AfficheOrange", "NoteJaune"), 3)
        def menu(d, a, c): bout(d, a, c, NUIT, 3); mn(d, "Menu du jour", 0, c - .06, .026, "PhotoCreme", 4, 1); mn(d, "Soupe", 0, .02, .022, "PhotoCreme", 5, 1); mn(d, "ou soupe", 0, -.045, .022, "PhotoCreme", 7, 1); mn(d, "froide", 0, -.105, .022, "AfficheOrange", 9, 1)
        encadre(o, menu, .42, .4, .16, 1.42, "BoisClair", .02); aumur(o, note_(("Lave ta tasse !",), "NoteJaune", 4), .29, .11, .72, 1.6, 3, .012, 3, 0, "NoteJauneOmb")
import re as _re
_s = open(__file__, encoding="utf-8").read(); _t = set("".join(_re.findall(r'mn\(d, "([^"]*)"', _s)) + "".join(x for q in _re.findall(r'note_\(\((.*?)\), "', _s) for x in _re.findall(r'"([^"]*)"', q))); print("LETTRES MANQUANTES", sorted(_t - set(main.LETTRES)))
