"""Agence, suite : la boîte 12 et ses cinq papiers (b=False pour A), prises et fils, cadenas de la porte ÉTAGES, phares éteints, horloges à 21 h 47.
Repère de l'agence : X et Y de Blender = X et Z d'Unity. Un papier = une fonction, posé à plat, centré en 0, lisible du dessus."""
import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "age10"))
from age10 import *
import age1, age2, age3, age7, tampon_helene
main.LETTRES.setdefault("û", (.9, [[(.08, 1), (.1, .25), (.35, 0), (.62, .4), (.65, 1)], [(.65, 1), (.65, .2), (.87, .02)], [(.14, 1.35), (.36, 1.7)], [(.36, 1.7), (.58, 1.35)]]))
main.LETTRES.setdefault("è", (.8, [[(.08, .5), (.62, .6), (.4, 1), (.05, .5), (.35, 0), (.75, .2)], [(.28, 1.65), (.55, 1.35)]]))
main.LETTRES.setdefault("?", (.7, [[(.05, 1.4), (.3, 1.82), (.62, 1.45), (.32, .95), (.3, .5)], [(.29, .02), (.32, .08)]]))
main.LETTRES.setdefault("V", (1.0, [[(.05, 1.8), (.45, 0)], [(.45, 0), (.95, 1.85)]]))
main.LETTRES.setdefault("-", (.55, [[(.08, .62), (.48, .68)]]))
main.LETTRES.setdefault(",", (.3, [[(.16, .12), (.06, -.3)]]))

print("LETTRES MANQUANTES (age11)", sorted(set("La passerelle nord vibre quand on marche. C'est ma troisième lettre. Cette fois, lisez-la. Hélène Morel Il pleut dans la laverie. Dehors, il fait beau. Le kiosque de la galerie penche. Mon mari dit que c'est moi. J'ai posé une bille par terre. C'est le kiosque. La porte de la salle de jeux ferme mal. Vous pouvez la réparer ? On fera attention. Les enfants du bâtiment C J'ai lu. Je n'aurais pas dû.") - set(main.LETTRES)))

# ---------- 1. Les cinq papiers ----------
def ligne(d, s, x, y, h, m, g=1, t=0, penche=.14, e=.14):
    """Une ligne à la main qui commence en x."""
    c, n = math.cos(math.radians(t)), math.sin(math.radians(t)); L = main.longueur(s) * h / 2
    main.ecrit(d, s, lambda u, v: Vector((x + (u + L) * c - v * n, y + (u + L) * n + v * c, .02)), h, h * e, m, g, penche)
def cachet(d, L, x, y, t, z=.03):
    """Tampon rouge. L : (texte, hauteur), de haut en bas."""
    q = Objet("q"); H = sum(h * 1.75 for _, h in L); y0 = H / 2; w = 0
    for s, h in L: y0 -= h * .875; tx(q, s, 0, y0, h, "RougeEmail", z); y0 -= h * .875
    w = max(v.co.x for v in q.bm.verts) + .0045; H = H / 2 + .001; e = .0011
    for a in ((-w, -H, w, -H + e), (-w, H - e, w, H), (-w, -H + e, -w + e, H - e), (w - e, -H + e, w, H - e)): fo(q, R4(*a), "RougeEmail", z, 1)
    pose_(d, q, TR(x, y, 0, t))
def recue(d, s, x, y, t): cachet(d, (("Reçue le " + s, .0062),), x, y, t)
def fermee(d, s, x, y, t): cachet(d, (("RÉSOLU", .0125), ("Fermée le " + s, .0066)), x, y, t)
def dessin_helene(d, a, b):
    """Papier à lettres ligné, encre bleue, écriture droite."""
    bout(d, a, b, ("PhotoBlanc", "PhotoCreme", "PhotoBlanc"), 3)
    for k in range(9): fo(d, R4(-a + .008, .052 - k * .0148, a - .008, .0526 - k * .0148), "AlteaPale", .003, 1)
    fo(d, R4(-a + .0135, -b, -a + .0141, b), "RoseSec", .004, 1)
    for k, s in enumerate(("La passerelle nord", "vibre quand on marche.", "C'est ma troisième lettre.", "Cette fois, lisez-la.")): ligne(d, s, -a + .018, .0585 - k * .0148, .0053, "BleuSombre", k + 2, 0, .1)
    ligne(d, "Hélène Morel", -.008, -.0175, .0062, "BleuSombre", 9, 3, .2); trait(d, [(-.004, -.0262), (.022, -.0238), (.0505, -.0225)], .0005, "BleuSombre", .021)
    recue(d, "3 mars", .032, b - .018, -3); fermee(d, "8 mars", -.02, -.07, 7); tampon_helene.encrer(d, lambda u, v: Vector((.05 + u, -.052 + v, .024)), tour=9, g=5)  # sa tulipe, comme sur tous ses papiers
def dessin_laverie(d, a, b):
    """Page de carnet à spirale, petits carreaux, gouttes d'eau séchées."""
    bout(d, a, b, ("Papier", "Papier", "PhotoBlanc"), 5); n = int(2 * a / .0085)
    for k in range(1, n + 1): fo(d, R4(-a + k * .0085, -b, -a + k * .0085 + .0004, b - .014), "AlteaPale", .002, 1)
    for k in range(int((2 * b - .014) / .0085)): fo(d, R4(-a, b - .014 - k * .0085, a, b - .0136 - k * .0085), "AlteaPale", .0022, 1)
    for x, y, r in ((-.036, -.004, .011), (.03, -.02, .0075), (.046, .001, .0045), (-.004, -.082, .009), (.05, -.075, .0055)): fo(d, rondf(x, y, r, r * .92, 13), "PapierOmbre", .004, .02); fo(d, rondf(x, y, r * .82, r * .75, 12), ("Papier", "PapierOmbre", "Papier"), .005, .02, 2)
    for k in range(9): fo(d, rondf(-a + .012 + k * (2 * a - .024) / 8, b - .007, .0026, n=8), "MetalFonce", .006, 1)
    for k, s in enumerate(("Il pleut dans", "la laverie.", "Dehors, il fait beau.")): ligne(d, s, -a + .011, (.049, .029, .001)[k], (.0084, .0084, .006)[k], "Encre", k + 4, 1.5, .02, .15)
    recue(d, "12 mars", .024, b - .029, 4); fermee(d, "15 mars", .006, -.052, -6)
def dessin_kiosque(d, a, b):
    """Carte ancienne bordée de prune. Tout y penche, comme le kiosque."""
    bout(d, a, b, ("PhotoCreme", "PapierJauni", "PhotoCreme"), 8)
    for i, e in ((.005, .0011), (.0075, .0005)):
        for q in ((-a + i, b - i - e, a - i, b - i), (-a + i, -b + i, a - i, -b + i + e), (-a + i, -b + i + e, -a + i + e, b - i - e), (a - i - e, -b + i + e, a - i, b - i - e)): fo(d, R4(*q), "LivrePrune", .003, 1)
    for k, s in enumerate(("Le kiosque de la galerie penche.", "Mon mari dit que c'est moi.", "J'ai posé une bille par terre.", "C'est le kiosque.")): ligne(d, s, -a + .015, .034 - k * .0175, .0057, "LivrePrune", k + 7, -2.6, .3, .12)
    recue(d, "20 mars", a - .046, b - .0185, 2); fermee(d, "21 mars", a - .051, -b + .0275, -5)
def dessin_enfants(d, a, b):
    """Feuille à dessin, gros crayons de couleur, une porte de travers."""
    bout(d, a, b, ("PhotoBlanc", "PhotoBlanc", "Papier"), 6); C = ("BleuEmail", "OrangeEmail", "VertSauge", "RoseSombre")
    for k, s in enumerate(("La porte de la salle", "de jeux ferme mal.", "Vous pouvez", "la réparer ?", "On fera attention.")): ligne(d, s, -a + .009 + .002 * (k % 2), .066 - k * .0172, (.0066, .0066, .0071, .0071, .0066)[k], C[k % 4], k * 3 + 1, (1, -1.5, 2, -1, 1)[k], -.02, .24)
    q = Objet("q"); trait(q, [(-.013, -.021), (-.013, .021), (.013, .021), (.013, -.021), (-.013, -.021)], .0011, "BleuEmail", .012); fo(q, [(-.0115, -.0195), (.007, -.024), (.007, .0165), (-.0115, .0195)], trio("AfficheOrange"), .008, .008, 2); fo(q, rondf(.003, -.003, .0016, n=7), "Encre", .013, 1); pose_(d, q, TR(.0555, .031) @ Matrix.Scale(.85, 4))
    for k, s in enumerate(("Les enfants", "du bâtiment C")): ligne(d, s, -a + .012, -.029 - k * .0145, .0062, "BleuEmail", k + 20, 1, .02, .22)
    recue(d, "2 avril", .034, b - .0165, 3); fermee(d, "2 avril", .012, -b + .0265, 5)
def dessin_chef(d, a, b):
    """Le même papier jaune que ses autres mots."""
    bout(d, a, b, ("NoteJaune", "NoteJaune", "PhotoLueur1"), 4)
    for k, s in enumerate(("J'ai lu.", "Je n'aurais", "pas dû.")): ligne(d, s, -a + .012, .021 - k * .0215, .0085, "Encre", k + 3, 2, .14, .15)
FORMATS = {"helene": (dessin_helene, .148, .21), "laverie": (dessin_laverie, .138, .195), "kiosque": (dessin_kiosque, .192, .128), "enfants": (dessin_enfants, .15, .21), "chef": (dessin_chef, .1, .085)}
def papier(o, nom): f, l, h = FORMATS[nom]; souple(o, f, l, h, lambda u, v, z: Vector((u, v, .0016 + .0004 * perlin(Vector((u * 9, v * 9, len(nom)))))), "PapierOmbre")
def lettre_helene(o): papier(o, "helene")
def lettre_laverie(o): papier(o, "laverie")
def lettre_kiosque(o): papier(o, "kiosque")
def lettre_enfants(o): papier(o, "enfants")
def mot_chef(o): papier(o, "chef")
PAPIERS = (lettre_helene, lettre_laverie, lettre_kiosque, lettre_enfants, mot_chef)

# ---------- 2. La boîte 12, sans ses papiers. Origine au sol, au centre du support ----------
def boite12_a(o):
    """A : la boîte en carton des archives, ouverte sur un petit classeur, sous les mots du chef. Le couvercle est contre le mur."""
    mou(o, -.29, -.21, 0, .29, .21, .05, .006, trio("PlastiqueNoir"), 1, bosse=.002, pas=.14); mou(o, -.3, -.22, .04, .3, .22, .6, .012, metal("AlteaBleu", 4, .56), 3, bosse=.004, pas=.12)
    for k in range(2): z = .075 + k * .255; mou(o, -.275, -.236, z, .275, -.2, z + .24, .008, BLEUD, k + 5, bosse=.003, pas=.1); mou(o, -.07, -.255, z + .15, .07, -.232, z + .172, .006, trio("Etain"), k, bosse=.001, pas=.05)
    K = ("Carton", "CartonSombre", "CartonClair"); q = Objet("q")
    mou(q, -.235, -.17, 0, .235, .17, .012, .003, K, 2, bosse=.001, pas=.1)
    for u, v, w, h in ((-.235, -.17, .235, -.16), (-.235, .16, .235, .17), (-.235, -.16, -.225, .16), (.225, -.16, .235, .16)): mou(q, u, v, .004, w, h, .15, .003, K, int(u * 20 + v * 30), bosse=.002, pas=.08)
    aumur(q, lambda d, a, c: (bout(d, a, c, ("Papier", "Papier", "PapierOmbre"), 4), tx(d, "Boîte 12", 0, .018, .034, "AlteaNuit"), tampon_(d, "RÉSOLU", .0, -.028, -5, .8)), .24, .105, 0, .076, 0, 0, 2, -.172); pose_(o, q, TR(0, -.02, .601, 3))
    def couv(w): mou(w, -.243, -.178, 0, .243, .178, .012, .005, K, 6, bosse=.002, pas=.1); [mou(w, *z, .005, K, i, bosse=.002, pas=.1) for i, z in enumerate(((-.243, -.178, .004, .243, -.166, .05), (-.243, .166, .004, .243, .178, .05), (-.243, -.166, .004, -.231, .166, .05), (.231, -.166, .004, .243, .166, .05)))]
    sur(o, couv, TR(.33, -.07, .03, 0) @ TR(0, 0, .16) @ R3(-78, "Y") @ R3(90))
PLACES_A = {lettre_enfants: (-.1, -.0, .614, 14), lettre_kiosque: (.085, .06, .618, -9), lettre_laverie: (.115, -.035, .622, -14), lettre_helene: (-.035, -.022, .627, 5), mot_chef: (.02, .095, .632, -6)}
def boite12_b(o):
    """B : le coffret Altéa en métal bleu nuit, couvercle relevé, lettres rangées debout, posé sur un marchepied."""
    for s in (-1, 1):
        for y, z in ((-.2, .25), (.0, .5), (.2, .5)): mou(o, s * .235 - .016, y - .016, 0, s * .235 + .016, y + .016, z, .005, BLCD, int(y * 9 + s), bosse=.002, pas=.12)
    for y1, y2, z in ((-.235, -.02, .25), (-.03, .235, .5)): mou(o, -.27, y1, z - .022, .27, y2, z + .012, .008, ORANGED, int(z * 9), bosse=.002, pas=.1)
    for z in (.1,): tuyau(o, [(-.235, .2, z), (.235, .2, z)], .011, trio("Etain"), 2, 6)
    N_ = metal("AlteaNuit", 3, .6); q = Objet("q"); a, p, e = .2, .15, .012
    mou(q, -a, -p, 0, a, p, .012, .004, N_, 2, bosse=.001, pas=.1); mou(q, -a, -p, 0, a, -p + e, .125, .004, N_, 3, bosse=.002, pas=.08); mou(q, -a, p - e, 0, a, p, .25, .004, N_, 4, bosse=.002, pas=.08)
    for s in (-1, 1): sur(q, lambda w: maille(w, [Vector((x, y, z)) for x in (min(s * a, s * (a - e)), max(s * a, s * (a - e))) for y, z in ((-p, 0), (p, 0), (p, .25), (.02, .25), (-p, .125))], [("AlteaNuit", (0, 4, 3, 2, 1)), ("AlteaNuit", (5, 6, 7, 8, 9)), ("AlteaNuit", (0, 1, 6, 5)), ("AlteaNuit", (1, 2, 7, 6)), ("AlteaNuitClr", (2, 3, 8, 7)), ("AlteaNuitClr", (3, 4, 9, 8)), ("AlteaNuit", (4, 0, 5, 9))]), TR(0, 0, 0))
    q.boite(-a + .004, -p - .002, .118, a - .004, -p + .003, .1225, "LigneAltea", 0)
    aumur(q, lambda d, u, v: (bout(d, u, v, BLCD, 3), tx(d, "Boîte 12", 0, 0, .046, "AlteaNuit")), .27, .07, 0, .066, 0, 0, 1, -p - .0025)
    def couv(w): mou(w, -a - .004, 0, -.012, a + .004, .29, .004, .005, N_, 6, bosse=.002, pas=.1); mou(w, -a + .02, .02, -.016, a - .02, .27, -.008, .003, BLEUD, 3, bosse=.002, pas=.1); mou(w, -.045, .28, -.03, .045, .296, .008, .004, trio("Etain"), 2, bosse=.001, pas=.05)
    sur(q, lambda w: couv(w), TR(0, p - .002, .254) @ R3(82, "X")); [tuyau(q, [(s * .12 - .03, p, .252), (s * .12 + .03, p, .252)], .007, trio("Etain"), 2, 6) for s in (-1, 1)]
    for k, m in enumerate(("AlteaBleu", "AfficheOrange", "AlteaPale", "AlteaBleu")):  # chemises entre les lettres
        sur(q, lambda w: (mou(w, -.17, 0, -.0012, .17, .2, .0012, .001, trio(m), k, bosse=.0006, pas=.1), mou(w, -.16 + k * .085, .198, -.0012, -.09 + k * .085, .22, .0012, .001, trio(m), k, bosse=.0004, pas=.05)), TR(0, .0 + k * .036, .014) @ R3(76, "X"))
    pose_(o, q, TR(0, .075, .513))
PLACES_B = {}
for _k, (_f, _x, _z) in enumerate(((lettre_helene, -.045, .0), (lettre_laverie, .06, .022), (lettre_kiosque, -.05, .075), (lettre_enfants, .055, .062))): PLACES_B[_f] = TR(_x, .075 - .014 + _k * .036, .513 + .016 + _z) @ R3(76, "X") @ TR(0, {lettre_kiosque: .064, lettre_laverie: .0975}.get(_f, .105), 0)
PLACES_B[mot_chef] = TR(.108, .075, .527) @ R3(76, "X") @ TR(0, .135, .006, -5)
PLACES_A = {f: TR(x, y, z, t) for f, (x, y, z, t) in PLACES_A.items()}
BOITE_A, BOITE_B = (.35, 7.47, 90), (4.54, 9.62, 0)   # x, y, angle, au sol
def boite12(o, b=False):
    x, y, t = BOITE_B if b else BOITE_A; M = TR(x, y, 0, t); sur(o, boite12_b if b else boite12_a, M)
    for f, P in (PLACES_B if b else PLACES_A).items(): sur(o, f, M @ P)
def cinq(o, b=False):
    """Les cinq papiers côte à côte, pour les lire."""
    for f, x, y, t in ((lettre_helene, -.195, .115, 0), (lettre_laverie, -.02, .115, 0), (lettre_enfants, .155, .115, 0), (lettre_kiosque, -.11, -.085, 0), (mot_chef, .09, -.085, 0)): sur(o, f, TR(x, y, .001, t))

# ---------- 3. Prises et fils de l'agence : modèle A de prises.py, recopié sans lancer le fichier ----------
_p = open(os.path.join(os.path.dirname(os.path.abspath(main.__file__)), "prises.py"), encoding="utf-8").read()
exec(_p[_p.index("CREME ="):_p.index("def salon_lampe")])
def passe(o, x1, y1, x2, y2):
    """Passe-câble plat au sol, 1,4 cm de haut : le fil traverse la pièce dedans. Aucune collision."""
    v = abs(y2 - y1) > abs(x2 - x1); L = abs(y2 - y1) if v else abs(x2 - x1); n = max(1, round(L / .5))
    for k in range(n):
        def f(d):
            for s in (-1, 1): mou(d, -.055, .003, 0, .055, L / n - .003, .008, .003, NUIT, k + s, bosse=.001, pas=.12)
            mou(d, -.028, .003, 0, .028, L / n - .003, .015, .004, BLEUD, k + 7, bosse=.001, pas=.12)
        t = (0 if y2 > y1 else 180) if v else (-90 if x2 > x1 else 90); u = k / n; sur(o, f, TR(x1 + (x2 - x1) * u, y1 + (y2 - y1) * u, 0, t))
def prise_bureau(o):
    """Bureau des employés : écran et lampe."""
    f = pose_prise(o, (8.02, 9.886), (-1, 1), 0)
    fil(o, [(6.43, 9.66, .92), (6.45, 9.73, .86), (6.5, 9.79, .7), (6.6, 9.82, .3), (6.9, 9.83, .03), (7.3, 9.82, SOL), (7.7, 9.8, SOL), (7.87, 9.72, SOL), (7.95, 9.76, .05)] + f[-1][::-1], RA, BRUN)
    fil(o, [(7.03, 9.67, .765), (7.05, 9.74, .762), (7.08, 9.79, .7), (7.2, 9.815, .2), (7.35, 9.79, .03), (7.6, 9.72, SOL), (7.9, 9.62, SOL), (8.1, 9.64, SOL), (8.1, 9.75, .04)] + f[1][::-1], RA, BRUN, 3)
def prise_cloisons(o):
    """Les trois postes au milieu : le fil sort sous la cloison, puis passe au sol jusqu'au mur."""
    f = pose_prise(o, (6.92, 3.614), (1,), 180); x = 6.864
    fil(o, [(6.92, 5.4, .88), (6.96, 5.395, .8), (6.97, 5.41, .7), (6.92, 5.41, .2), (x, 5.38, .03), (x, 5.32, SOL), (x, 5.24, .012)], RA, BRUN); passe(o, x, 5.25, x, 3.78); fil(o, [(x, 3.8, .012), (x, 3.74, SOL), (x - .003, 3.715, .06)] + f[1][::-1], RA, BRUN)
    f = pose_prise(o, (10.35, 3.614), (1,), 180); x = 10.294
    fil(o, [(9.92, 5.4, .88), (9.96, 5.395, .8), (9.97, 5.41, .7), (10.05, 5.41, .1), (10.2, 5.4, .03), (x, 5.36, SOL), (x, 5.24, .012)], RA, BRUN); passe(o, x, 5.25, x, 3.78); fil(o, [(x, 3.8, .012), (x, 3.74, SOL), (x - .003, 3.715, .06)] + f[1][::-1], RA, BRUN)
    f = pose_prise(o, (11.886, 7.75), (1,), -90); y = 7.694
    fil(o, [(10.91, 8.52, .88), (10.905, 8.48, .8), (10.9, 8.4, .7), (10.9, 7.9, .1), (10.92, 7.74, .03), (10.98, y, SOL), (11.06, y, .012)], RA, BRUN); passe(o, 11.05, y, 11.72, y); fil(o, [(11.7, y, .012), (11.76, y, SOL), (11.785, y - .003, .06)] + f[1][::-1], RA, BRUN)
def prise_chef(o):
    """Bureau du chef : écran et lampe à gauche du fauteuil, téléphone à droite."""
    f = pose_prise(o, (14.0, 9.886), (-1, 1), 0)
    fil(o, [(14.55, 8.36, .88), (14.45, 8.31, .775), (14.3, 8.34, .757), (14.205, 8.42, .757), (14.185, 8.45, .74), (14.18, 8.48, .4), (14.16, 8.56, .04), (14.08, 8.8, SOL), (13.9, 9.2, SOL), (13.96, 9.6, SOL), (13.94, 9.75, .05)] + f[-1][::-1], RA, BRUN)
    fil(o, [(15.35, 9.05, .765), (15.4, 9.1, .757), (15.45, 9.118, .74), (15.48, 9.12, .4), (15.49, 9.16, .04), (15.52, 9.45, SOL), (15.3, 9.74, SOL), (14.7, 9.8, SOL), (14.25, 9.7, SOL), (14.09, 9.75, .05)] + f[1][::-1], RA, BRUN, 3)
    f = pose_prise(o, (16.25, 9.886), (-1,), 0)
    fil(o, [(15.55, 8.81, .775), (15.62, 8.9, .757), (15.64, 9.06, .757), (15.65, 9.122, .74), (15.66, 9.13, .4), (15.7, 9.2, .04), (15.85, 9.45, SOL), (16.1, 9.55, SOL), (16.2, 9.65, SOL), (16.19, 9.76, .05)] + f[-1][::-1], RA, BRUN, 5)
def prise_cafe(o):
    """Machine à café CAF-01, dans la pause."""
    f = pose_prise(o, (6.6, .114), (1,), 180); fil(o, [(6.2, .3, .22), (6.3, .26, .17), (6.36, .25, .06), (6.42, .3, SOL), (6.52, .34, SOL), (6.55, .26, .04)] + f[1][::-1], RA * 1.3, BRUN)
def prise_armoire(o):
    """Armoire réseau."""
    f = pose_prise(o, (10.5, 9.886), (1,), 0); fil(o, [(10.83, 9.72, .16), (10.76, 9.73, .13), (10.72, 9.72, .04), (10.66, 9.66, SOL), (10.58, 9.66, SOL), (10.565, 9.75, .05)] + f[1][::-1], RA * 1.3, BRUN)
def prise_accueil(o):
    """Panneau lumineux et numéro appelé, à l'accueil."""
    f = pose_prise(o, (4.886, 3.0), (1,), -90); y = 2.944
    fil(o, [(3.7, 3.03, .06), (3.76, 2.98, .03), (3.8, y, SOL), (3.88, y, .012)], RA, BRUN); passe(o, 3.87, y, 4.72, y); fil(o, [(4.7, y, .012), (4.76, y, SOL), (4.785, y - .003, .06)] + f[1][::-1], RA, BRUN)
    f = pose_prise(o, (4.886, 1.35), (1,), -90); mou(o, 4.866, 1.274, .5, 4.886, 1.314, 1.8, .004, BLCD, 3, bosse=.001, pas=.2)
    fil(o, [(4.872, 1.294, .52), (4.868, 1.294, .46), (4.84, 1.285, .38), (4.79, 1.27, .3), (4.775, 1.275, .22), (4.785, 1.288, .19)] + f[1][::-1], RA, BRUN)
def prises(o, b=False): [f(o) for f in (prise_bureau, prise_cloisons, prise_chef, prise_cafe, prise_armoire, prise_accueil)]

# ---------- 4. Porte ÉTAGES : plaque rouge avec un cadenas, au-dessus de la serrure ----------
def cadenas_etage(o): dessin(o, .105, .125, 1.245, -.03, lambda d, a, c: (bout(d, a, c, ROUGE, 2), cadenas(d, 0, .009, .062, "AlteaBlanc", "RougeEmail")))
def dessin(o, l, h, z, y, f, x=.2475): aumur(o, f, l, h, x, z, 0, 0, 1, y)
def porte_etage_cadenas(o, b=False): sur(o, lambda q: (porte_etage(q, True), cadenas_etage(q)), TR(*ETAGE, 0))

# ---------- 5. Phares éteints et horloges à 21 h 47 : redéfinis ici pour la photo ----------
ETEINT = ("MiroirPale", "EtainClair", "MiroirPale")
def phare_eteint(o, x, y, z, r, avant=True, cadre="Etain"):
    s = -1 if avant else 1
    sur(o, lambda d: (tourne(d, [(0, r * 1.18), (.04, r * 1.1), (.041, r)], trio(cadre), 3, 0, 12), tourne(d, [(.03, r), (.05, r * .6), (.055, .0005)], ETEINT if avant else trio("RougeEmail"), 4, .02, 12)), Matrix.Translation((x, y, z)) @ R3(90 * s, "Y"))
_h = open(age1.__file__, encoding="utf-8").read(); _h = _h[_h.index("def horloge("):_h.index("def sour(")]
_h = _h.replace("(-r * .3, r * .28)], .006", "(-r * .4, r * .174)], .0075").replace("(r * .52, r * .3)], .0045", "(-r * .7, r * .149)], .004").replace("(-.02, -r * .6)", "(.02, -r * .6)")
exec(_h.replace("def horloge(", "def horloge_2147("))
def corrige(): age7.phare = phare_eteint; age1.horloge = age2.horloge = age3.horloge = horloge_2147
