"""Agence, bureaux : cloisons (cachettes), bureau des employés, armoire réseau, décor des murs. b=False pour A. Tout regarde vers -Y."""
import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "age1"))
from age1 import *
main.LETTRES.update({":": (.3, [[(.12, .85), (.14, .9)], [(.1, .12), (.12, .17)]]), "y": (.8, [[(.06, 1), (.36, .1)], [(.7, 1), (.3, -.75), (.02, -.7)]]), "z": (.75, [[(.06, .98), (.66, 1), (.04, .03), (.7, .02)]]), "N": (1.1, [[(.1, 0), (.12, 1.8), (.95, .02), (.98, 1.82)]]), "I": (.3, [[(.14, 1.8), (.12, 0)]]), "J": (.8, [[(.62, 1.8), (.6, .4), (.32, 0), (.04, .35)]]), "0": (.85, [[(.42, 1.7), (.06, 1), (.3, .02), (.74, .7), (.42, 1.7)]]), "1": (.45, [[(.04, 1.3), (.28, 1.75), (.26, 0)]]), "4": (.9, [[(.55, 1.75), (.05, .6), (.82, .64)], [(.58, 1.1), (.55, 0)]])})
CR = trio("CremeEmail")
def pile(o, x, y, z, n, l=.21, p=.29, g=0, tons=None):
    """Pile de dossiers, un peu de travers."""
    M_ = tons or ("AlteaBleu", "NoteJaune", "CartonClair", "CouetteRose", "PapierOmbre")
    for k in range(n):
        e = .012 + .01 * abs(perlin(Vector((k * 1.7, g, 3)))) * 2; dx, dy = (.012 * perlin(Vector((k * 1.3, g + j, 1))) * 2 for j in (0, 5)); t = 14 * perlin(Vector((k * .9, g, 7)))
        mou(o, x - l / 2 + dx, y - p / 2 + dy, z, x + l / 2 + dx, y + p / 2 + dy, z + e, .002, trio("Papier" if k % 3 == 1 else M_[(k * 2 + g) % 5]), k + g, bosse=.0015, tourne=t, axe="Z", pas=.1); z += e
    return z
def terminal(o, x, y, z, g=0, t=0, k=1.0):
    """Écran cathodique crème d'Altéa, éteint."""
    def f(q):
        loft(q, [(0, .12, .1), (.03, .1, .09), (.045, .05, .05)], CR, g, .002, .03, .06); mou(q, -.19, -.13, .045, .19, .08, .34, .02, CR, g + 1, bosse=.003, pas=.08); mou(q, -.13, .06, .08, .13, .19, .29, .03, CR, g + 2, bosse=.003, pas=.08)
        mou(q, -.155, -.137, .095, .155, -.12, .315, .008, ("AlteaNuit", "PhotoNuit3", "AlteaNuitClr"), g, bosse=.001, pas=.08); q.boite(.13, -.134, .064, .148, -.126, .074, "VoyantRouge", .001)
    sur(o, f, TR(x, y, z, t) @ Matrix.Scale(k, 4))
def clavier_(o, x, y, z, t=0):
    def f(q):
        mou(q, -.19, -.065, 0, .19, .065, .022, .006, CR, 3, bosse=.001, pas=.09)
        for j in range(4):
            for i in range(11): touche(q, -.165 + i * .033, .042 - j * .029, .021, .027, .023, .009, "AlteaPale" if i > 9 or j == 3 and i < 2 else "EmailBlanc", i + j)
    sur(o, f, TR(x, y, z, t))
def mug(o, x, y, z, m="AlteaBlanc", t=0):
    def f(q): tourne(q, [(0, .0005), (0, .036), (.045, .041), (.09, .04), (.09, .034), (.075, .033), (.075, .0005)], trio(m), 2, .02, 10); tuyau(q, courbe([(.038, 0, .07), (.066, 0, .062), (.064, 0, .03), (.038, 0, .022)], .02), .006, trio(m), 2, 5); fo_ = Objet("x"); q.rond(0, 0, .074, .0765, .033, .033, "Cafe" if "Cafe" in matieres else "CuirFonce", 10)
    sur(o, f, TR(x, y, z, t))
def etiq(o, s, l, h, x, z, y, haut, m="AlteaNuit", fond=None, g=0): aumur(o, lambda d, a, c: (bout(d, a, c, fond or BLC, g), tx(d, s, 0, 0, haut, m)), l, h, x, z, 0, 0, g, y)

# ---------- 1. Cloisons où se cacher : 1,8 x 0,8 x 1,1 m, pleines des deux côtés ----------
def cloison(o, b=False):
    if not b:  # A : poste de travail, cloison en tissu, dessous fermé
        T = ("TapisFond", "TapisFondOmb", "TapisFondClr"); A_ = metal("MetalClair", 3, .5)
        mou(o, -.88, .33, .06, .88, .385, 1.06, .01, BLEU, 2, bosse=.004, pas=.1); mou(o, -.9, .32, 1.05, .9, .395, 1.1, .01, A_, 3, bosse=.002, pas=.14)
        for s in (-1, 1): mou(o, s * .875 - .025, -.39, .0, s * .875 + .025, .31, .8, .01, BLC, 5 + s, bosse=.003, pas=.12); mou(o, s * .885 - .015, .1, .78, s * .885 + .015, .315, 1.075, .01, BLC, 7 + s, bosse=.003, pas=.1); mou(o, s * .88 - .025, .315, 0, s * .88 + .025, .4, 1.1, .008, A_, 9, bosse=.002, pas=.14)
        mou(o, -.86, -.385, .7, .86, .33, .745, .012, trio("BoisClair"), 4, bosse=.002, pas=.14); mou(o, -.86, -.3, .02, .86, -.26, .7, .008, BLC, 6, bosse=.003, pas=.12)
        for k in range(3): z = .06 + k * .21; mou(o, .3, -.37, z, .84, -.28, z + .2, .008, BLEU, k + 3, bosse=.002, pas=.1); mou(o, .49, -.385, z + .13, .65, -.365, z + .15, .005, trio("Etain"), k, bosse=.001, pas=.06)
        mou(o, .29, -.3, .02, .85, -.25, .7, .006, NUIT, 4, bosse=.002, pas=.14)
        terminal(o, -.32, .12, .745, 2, 8, .93); clavier_(o, -.3, -.2, .745, 4); pile(o, .5, .06, .745, 9, g=3); mug(o, .1, -.17, .745, "AfficheOrange", 40)
        aumur(o, lambda d, a, c: (bout(d, a, c, trio("NoteJaune"), 2), mn(d, "Classer", 0, .032, .021, "Encre", 3, 2), mn(d, "avant midi !", 0, -.03, .0175, "RougeEmail", 5, 2)), .26, .17, .13, .94, -3, .012, 2, .325, "NoteJauneOmb")
        def dos(q):
            encadre_ = lambda d, a, c: (bout(d, a, c, NUIT, 4), logo(d, -.38, 0, 2.2, "AlteaBlanc", .01), tx(d, "ALTÉA", .12, .045, .1, "AlteaBlanc"), tx(d, "à votre écoute", .12, -.075, .05, "AlteaPale")); aumur(q, encadre_, 1.2, .38, 0, .72, 0, 0, 1, -.392)
        sur(o, dos, R3(180))
    else:  # B : meuble à tiroirs, dossiers « résolu », piles dessus
        F = trio("AlteaPale"); mou(o, -.88, -.36, .0, .88, .36, .06, .006, NUIT, 1, bosse=.002, pas=.14); mou(o, -.9, -.37, .05, .9, .37, 1.02, .012, F, 2, bosse=.004, pas=.12); mou(o, -.9, -.4, 1.01, .9, .4, 1.06, .012, trio("BoisClair"), 3, bosse=.003, pas=.12)
        def faces(q, g):
            for i in range(3):
                for j in range(3):
                    x, z = -.59 + i * .59, .085 + j * .31; av = .06 if (i, j) == (2 - g, 2) else 0; mou(q, x - .275, -.392 - 0, z, x + .275, -.36, z + .295, .008, metal("AlteaBleu" if (i + j + g) % 4 else "AfficheOrange", i * 3 + j + g, .7), i + j * 3, bosse=.002, pas=.09); mou(q, x - .07, -.41, z + .06, x + .07, -.39, z + .085, .005, trio("Etain"), i, bosse=.001, pas=.05)
                    etiq(q, ("Résolu", "Résolu", "En retard")[0] if (i, j) != (1, 1) else "Perdu", .26, .075, x, z + .2, -.394, .037, "AlteaNuit" if (i, j) != (1, 1) else "RougeEmail", ("Papier", "PapierOmbre", "Papier"), i + j)
        faces(o, 0); sur(o, lambda q: faces(q, 1), R3(180))
        pile(o, -.6, 0, 1.06, 3, g=2); pile(o, .1, .06, 1.06, 2, g=6); mug(o, .55, -.12, 1.06, "AlteaBlanc", 200)

# ---------- 2. Bureau des employés : 1,8 x 0,8 x 0,75 m, contre le mur du fond ----------
def tampon(o, x, y, z):
    sur(o, lambda q: (mou(q, -.045, -.02, 0, .045, .02, .022, .005, trio("CuirFonce"), 1, bosse=.001, pas=.04), tourne(q, [(.02, .012), (.045, .01), (.065, .02), (.08, .018), (.086, .0005)], trio("RougeEmail"), 2, .03, 8)), TR(x, y, z, 20))
def feuille_(o, x, y, z, t, s, g):
    """Plainte tamponnée, posée à plat."""
    def f(d, a, b):
        bout(d, a, b, trio("Papier"), g); [griffe(d, -a + .02, b - .03 - k * .02, w, "BleuSombre", k + g, .0012) for k, w in enumerate((.15, .13, .16, .09))]; q = Objet("q"); fo(q, R4(-.07, -.024, .07, .024), "RougeEmail", .03, 1); fo(q, R4(-.064, -.018, .064, .018), "Papier", .031, 1); tx(q, s, 0, 0, .021, "RougeEmail", .034); pose_(d, q, TR(.0, -b + .06, 0, 10))
    d = Objet("d"); f(d, .105, .145); e = Objet("e"); aplatir(e, d, I3, lambda q: Vector((q.x, q.y, .002 + .004 * lisse(abs(q.x) * 9)))); pose_(o, e, TR(x, y, z, t))
def chaise(o, x, y, t, m="AlteaBleu", g=0):
    def f(q):
        for k in range(5): a = 2 * math.pi * k / 5 + .3; tuyau(q, [(0, 0, .09), (.25 * math.cos(a), .25 * math.sin(a), .055)], .016, trio("MetalFonce"), k, 5); sur(q, lambda w: tourne(w, [(-.012, .0005), (-.012, .024), (.012, .024), (.012, .0005)], trio("PlastiqueNoir"), k, .02, 8), TR(.25 * math.cos(a), .25 * math.sin(a), .026) @ R3(90, "X"))
        tuyau(q, [(0, 0, .08), (0, 0, .4)], .025, trio("MetalFonce"), 2, 8); mou(q, -.22, -.21, .4, .22, .21, .47, .035, trio(m), g, gonfle=(0, 0, .012), bosse=.004, pas=.08); tuyau(q, courbe([(0, .1, .41), (0, .24, .44), (0, .25, .66)], .06), .016, trio("MetalFonce"), 3, 6); mou(q, -.19, .19, .58, .19, .245, .86, .03, trio(m), g + 3, gonfle=(0, .01, 0), bosse=.004, pas=.08)
    sur(o, f, TR(x, y, 0, t))
def bacs(o, x1, x2, y, n):
    """Bac « à lire » qui déborde, bac « lu » vide."""
    for x, s, k in ((x1, "À LIRE", n), (x2, "LU", 0)):
        for u, v, w, h in ((-.15, -.17, .15, -.155), (-.15, .155, .15, .17), (-.15, -.17, -.135, .17), (.135, -.17, .15, .17)): mou(o, x + u, y + v, .75, x + w, y + h, .83, .004, NUIT, int(u * 20), bosse=.001, pas=.09)
        mou(o, x - .14, y - .16, .75, x + .14, y + .16, .757, .002, NUIT, 2, bosse=.001, pas=.12); k and pile(o, x, y, .757, k, .2, .27, 4); etiq(o, s, .17, .058, x, .79, y - .172, .031)
def bureau(o, b=False):
    if not b:  # A : bureau à deux postes, plateau blanc, montagne de plaintes et tampon
        mou(o, -.9, -.4, .7, .9, .4, .75, .014, BLC, 2, bosse=.002, pas=.13); mou(o, -.86, .3, .2, .86, .34, .7, .006, BLEU, 3, bosse=.003, pas=.12)
        for x in (-.84, .84): mou(o, x - .025, -.36, 0, x + .025, .37, .7, .01, NUIT, 4, bosse=.003, pas=.12)
        terminal(o, -.5, .14, .75, 4, -8); clavier_(o, -.5, -.2, .75, -3); bacs(o, .67, .3, .2, 22); feuille_(o, .27, -.2, .752, -6, "RÉSOLU", 3); feuille_(o, .7, -.2, .752, 9, "RÉSOLU", 6); tampon(o, .485, -.18, .752); mug(o, -.16, -.12, .75, "AlteaBleu", 30); chaise(o, -.45, -.36, 190, "AlteaBleu", 3)
    else:  # B : vieux bureau en bois à caissons, corbeilles « à lire » et « lu », lampe
        W = trio("BoisClair"); mou(o, -.9, -.4, .69, .9, .4, .75, .014, bois(W, 3), 2, bosse=.003, pas=.12)
        for s in (-1, 1):
            mou(o, s * .62 - .24, -.36, .04, s * .62 + .24, .36, .7, .01, bois(trio("BoisFonce"), 4 + s), 3, bosse=.003, pas=.12)
            for k in range(3): z = .07 + k * .205; mou(o, s * .62 - .21, -.378, z, s * .62 + .21, -.35, z + .185, .008, bois(W, k * 3 + s), k, bosse=.002, pas=.1); tuyau(o, [(s * .62 - .05, -.375, z + .11), (s * .62 - .045, -.4, z + .11), (s * .62 + .045, -.4, z + .11), (s * .62 + .05, -.375, z + .11)], .006, trio("Laiton"), k, 5)
        mou(o, -.4, .28, .2, .4, .31, .7, .006, bois(trio("BoisFonce"), 9), 3, bosse=.003, pas=.12)
        terminal(o, -.05, .14, .75, 6, 0); clavier_(o, -.05, -.2, .75, 2)
        bacs(o, -.62, .62, .1, 17)
        feuille_(o, .32, -.18, .752, 12, "RÉSOLU", 8); tampon(o, .52, -.2, .752); mug(o, -.4, -.22, .75, "AfficheOrange", 160); chaise(o, 0, -.36, 172, "MetalFonce", 3)

# ---------- 3. Armoire réseau : 0,9 x 0,5 x 1,6 m, vert et icône de prise ----------
def prise_(d, x, y, k, m="VoyantVert", z=.01): fo(d, rondf(x, y, .05 * k, n=12), m, z, .02, 1); fo(d, rondf(x, y, .041 * k, n=12), "AlteaNuit", z + .002, .02, 1); fo(d, R4(x - .02 * k, y - .012 * k, x + .02 * k, y + .012 * k), m, z + .004, 1); [fo(d, R4(x + s * .011 * k - .004 * k, y + .012 * k, x + s * .011 * k + .004 * k, y + .025 * k), m, z + .004, 1) for s in (-1, 1)]; fo(d, R4(x - .004 * k, y - .028 * k, x + .004 * k, y - .012 * k), m, z + .004, 1)
def armoire(o, b=False):
    if not b:  # A : armoire bleu nuit, porte vitrée, étages éclairés de vert
        N_ = metal("AlteaNuit", 3, .55); mou(o, -.43, -.2, 0, .43, .24, .06, .006, trio("PlastiqueNoir"), 1, bosse=.002, pas=.14); mou(o, -.45, -.16, .05, .45, .25, 1.6, .014, N_, 2, bosse=.004, pas=.14)
        for u, v, w, h in ((-.44, .07, .44, .3), (-.44, 1.42, .44, 1.585), (-.44, .3, -.37, 1.42), (.37, .3, .44, 1.42)): mou(o, u, -.24, v, w, -.15, h, .008, BLC, int(u * 20 + v * 9), bosse=.003, pas=.1)
        mou(o, -.38, -.18, .29, .38, -.155, 1.43, .002, "PlastiqueNoir", 2, bosse=.001, pas=.2)
        for k in range(9): baie(o, 0, .36, .315 + k * .121, -.215, k, k * 3 + 1)
        aumur(o, lambda d, a, c: (bout(d, a, c, NUIT, 2), prise_(d, -.27, 0, 1.15), tx(d, "RÉSEAU", .07, 0, .066, "AlteaBlanc")), .74, .13, 0, 1.503, 0, 0, 1, -.2435)
        for k in range(4): mou(o, -.3, -.246, .12 + k * .04, .3, -.236, .135 + k * .04, .002, "PlastiqueNoir", k, bosse=.001, pas=.12)
        mou(o, .345, -.265, .8, .365, -.236, .95, .005, trio("Etain"), 2, bosse=.001, pas=.05)
    else:  # B : baie ouverte en métal, câbles en paquets, prises en façade
        F = metal("MetalClair", 5, .46)
        for x in (-.42, .42):
            for y in (-.21, .21): mou(o, x - .03, y - .03, 0, x + .03, y + .03, 1.6, .008, F, int(x * 9 + y * 20), bosse=.003, pas=.13)
        for z in (.03, 1.55): mou(o, -.45, -.24, z, .45, .24, z + .05, .008, F, 4, bosse=.003, pas=.13)
        mou(o, -.4, .19, .06, .4, .22, 1.56, .003, NUIT, 3, bosse=.003, pas=.12)
        for k in range(7): z = .14 + k * .155; baie(o, 0, .385, z, -.2, k, k * 3 + 2); mou(o, -.385, -.14, z, .385, .16, z + .088, .005, trio("MetalFonce"), k, bosse=.002, pas=.16)
        C_ = ("BleuEmail", "NoteJaune", "AlteaBlanc", "VertSauge", "AlteaPale")
        for k in range(15):
            r_ = random.Random(k); x1, x2 = -.33 + .066 * r_.randrange(10), -.33 + .066 * r_.randrange(10); z1 = .17 + .155 * r_.randrange(7); z2 = .17 + .155 * r_.randrange(7); tuyau(o, courbe([(x1, -.2, z1), (x1, -.235, z1 - .02), ((x1 + x2) / 2 + .05, -.245 - .01 * (k % 3), min(z1, z2) - .045 - .012 * (k % 4)), (x2, -.235, z2 - .02), (x2, -.2, z2)], .05), .006, trio(C_[k % 5]), k, 5)
        aumur(o, lambda d, a, c: (bout(d, a, c, BLC, 2), prise_(d, -.27, 0, 1.15), tx(d, "RÉSEAU", .07, 0, .064, "AlteaNuit")), .74, .13, 0, 1.36, 0, 0, 1, -.248); mou(o, -.385, -.24, 1.29, .385, -.2, 1.435, .006, F, 4, bosse=.002, pas=.12)

# ---------- 4. Décor des murs, 2,6 m de large ----------
def tableau_blanc(d, a, b):
    bout(d, a, b, ("PhotoBlanc", "PhotoBlanc", "PhotoBlanc"), 3); mn(d, "Objectif : 0 plainte", 0, b - .1, .046, "BleuSombre", 4, .5)
    trait(d, [(-a + .1, -b + .32), (-a + .1, -b + .08), (.02, -b + .08)], .004, "Encre", .01); trait(d, [(-a + .12, -b + .29), (-a + .2, -b + .27), (-a + .28, -b + .285), (-a + .33, -b + .11), (-.02, -b + .095)], .006, "RougeEmail", .012)
    mn(d, "poubelle", -a + .47, -b + .235, .024, "RougeEmail", 6, 4); trait(d, [(-a + .4, -b + .215), (-a + .345, -b + .15)], .003, "RougeEmail", .012); trait(d, [(-a + .375, -b + .165), (-a + .345, -b + .15), (-a + .35, -b + .185)], .003, "RougeEmail", .012)
    mn(d, "Bravo tous !", .33, -.03, .034, "OrangeEmail", 7, 4); mn(d, "Le chef", .4, -.12, .028, "OrangeEmail", 8, 3)
def note_(s, m, g): return lambda d, a, c: (bout(d, a, c, (m, m, {"NoteJaune": "PhotoLueur1", "PapierOmbre": "PapierJauni"}.get(m, m)), g), [mn(d, t, 0, (len(s) - 1) * .026 - k * .052, .0185, "Encre", g + k, 2, e=.0042) for k, t in enumerate(s)])
def planning(d, a, b):
    bout(d, a, b, BLC, 4); fo(d, R4(-a, b - .075, a, b), trio("AlteaBleu"), .003, .04, 2); tx(d, "PLANNING", 0, b - .039, .032, "AlteaBlanc")
    for k, s in enumerate(("Lun", "Mar", "Mer", "Jeu", "Ven")):
        x = -a + .055 + k * (2 * a - .11) / 4; tx(d, s, x, b - .105, .021, "AlteaNuit")
        for j in range(4): fo(d, R4(x - .036, b - .172 - j * .052, x + .036, b - .129 - j * .052), trio("AfficheOrange") if (k + j) % 3 else PALE, .004, .03, k + j)
    fo(d, R4(-a + .03, -b + .03, -a + .055, -b + .055), "AfficheOrange", .004, 1); agauche(d, "pause", -a + .065, -b + .042, .022, "AlteaNuit"); fo(d, R4(.03, -b + .03, .055, -b + .055), "AlteaPale", .004, 1); agauche(d, "travail", .065, -b + .042, .022, "AlteaNuit")
def equipe(d, a, b):
    bout(d, a, b, PALE, 3); fo(d, R4(-a, -b, a, -b + .1), trio("AlteaBleu"), .003, .04, 1)
    for k, (x, p, c, v) in enumerate(((-.13, "PhotoPeau2", "PhotoCheveu3", "AlteaNuit"), (-.045, "PhotoPeau4", "PhotoCheveu3", "AfficheOrange"), (.045, "PhotoPeau1", "PhotoLueur3", "AlteaNuit"), (.13, "PhotoPeau3", "PhotoCheveu2", "CouetteRose"))):
        y = -.02 + .012 * (k % 2); fo(d, courbef([(x - .05, -b + .03), (x - .04, y - .02), (x, y - .01), (x + .04, y - .02), (x + .05, -b + .03)], 3), trio(v), .006 + k * .001, .02, k); fo(d, rondf(x, y + .025, .027, .033, 10), p, .012, .02); fo(d, courbef([(x - .029, y + .03), (x - .024, y + .06), (x + .01, y + .066), (x + .029, y + .045), (x + .02, y + .04), (x - .01, y + .046)], 2), c, .014, .02); trait(d, [(x - .01, y + .012), (x, y + .007), (x + .01, y + .012)], .0016, "PhotoBouche", .015)
def fanion(o, x, z):
    def f(d, a, c): fo(d, [(-a, c), (a, c), (0, -c)], NUIT, 0, .04, 2); logo(d, 0, .05, 1.0, "AlteaBlanc", .01); fo(d, R4(-a, c - .016, a, c), trio("AfficheOrange"), .006, .03)
    aumur(o, f, .24, .34, x, z, 0, 0, 1, -.012); mou(o, x - .135, -.024, z + .165, x + .135, -.004, z + .185, .004, trio("Laiton"), 2, bosse=.001, pas=.08)
def murs_(o, b=False):
    if not b:  # A : tableau blanc du chef, planning, post-its
        encadre(o, tableau_blanc, 1.2, .74, -.55, 1.6, "MetalClair", .025); mou(o, -1.1, -.06, 1.18, 0, 0, 1.2, .004, trio("MetalClair"), 2, bosse=.001, pas=.12)
        for k, m in enumerate(("RougeEmail", "BleuEmail", "PlastiqueNoir")): tuyau(o, [(-.9 + k * .16, -.035, 1.212), (-.78 + k * .16, -.03, 1.212)], .009, trio(m), k, 6)
        aumur(o, planning, .46, .44, .5, 1.68, 1, .01, 2, 0, punaises=((-.21, .2, "RougeEmail"), (.21, .2, "RougeEmail")))
        aumur(o, note_(("Qui a pris", "mon yaourt ?"), "NoteJaune", 3), .24, .15, 1.0, 1.78, -4, .014, 3, 0, "NoteJauneOmb"); aumur(o, note_(("Pas moi !",), "CouetteRoseClair", 6), .2, .11, 1.03, 1.58, 5, .014, 5, 0, "CouetteRose")
    else:  # B : liège des employés, photo d'équipe, fanion, horloge
        def fond(d, a, c): bout(d, a, c, ("Liege", "LiegeSombre", "LiegeClair"), 5)
        encadre(o, fond, 1.2, .74, -.55, 1.6, "BoisClair", .03)
        P = lambda a, h, m: ((-a + .016, h - .016, m), (a - .016, h - .016, m)); Y = -.02
        aumur(o, planning, .44, .42, -.88, 1.68, -1.5, .01, 2, Y, punaises=P(.22, .21, "BleuEmail")); aumur(o, equipe, .4, .27, -.32, 1.78, 2, .008, 4, Y, punaises=P(.2, .135, "RougeEmail"))
        aumur(o, note_(("Qui a pris", "mon yaourt ?"), "NoteJaune", 3), .24, .15, -.42, 1.51, -4, .014, 3, Y, "NoteJauneOmb", ((0, .062, "RougeEmail"),)); aumur(o, note_(("Pas moi !",), "CouetteRoseClair", 6), .2, .12, -.14, 1.49, 5, .014, 5, Y, "CouetteRose", ((0, .046, "BleuEmail"),)); aumur(o, note_(("On classe,", "on ne lit pas."), "PapierOmbre", 8), .27, .14, -.88, 1.37, 2, .012, 6, Y, punaises=((-.115, .055, "Laiton"),))
        fanion(o, .4, 1.72); horloge(o, .88, 1.78)
