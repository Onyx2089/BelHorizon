"""Agence, suite : porte du serveur et caméra de l'accueil. b=False pour A. Tout regarde vers -Y."""
import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "age9"))
from age9 import *
ROUGE = trio("RougeEmail"); from age2 import metal  # la couleur métal, pas le sol d'age5
def cadenas(d, x, y, k, m, trou, z=.004):
    """Cadenas fermé : il double la couleur rouge."""
    fo(d, R4(x - .5 * k, y - .55 * k, x + .5 * k, y + .15 * k), m, z, .05, 1); trait(d, [(x + .3 * k * math.cos(a), y + .2 * k + .34 * k * math.sin(a)) for a in [math.pi * i / 8 for i in range(9)]], .075 * k, m, z + .0004)
    for s in (-1, 1): trait(d, [(x + s * .3 * k, y + .05 * k), (x + s * .3 * k, y + .22 * k)], .075 * k, m, z + .0006)
    fo(d, rondf(x, y - .16 * k, .1 * k, n=8), trou, z + .0015, .05, 1); fo(d, R4(x - .04 * k, y - .4 * k, x + .04 * k, y - .16 * k), trou, z + .0015, .05, 1)

# ---------- 1. Porte du serveur : 1,2 x 2,2 x 0,2 m. Elle glisse dans le mur : aucun relief ne dépasse ----------
def porte_serveur(o, b=False):
    mou(o, -.6, -.072, 0, .6, .072, 2.2, .008, NUIT if not b else BLCD, 2, bosse=.002, pas=.2)
    def face(q):
        if not b:  # A : porte blindée bleu nuit, nervures, serrure sur le côté
            for u, v, w, h in ((-.6, 0, .6, .13), (-.6, 2.08, .6, 2.2), (-.6, .13, -.5, 2.08), (.5, .13, .6, 2.08)): mou(q, u, -.094, v, w, -.06, h, .008, BLEUD, int(u * 9 + v * 5), bosse=.002, pas=.14)
            for k in range(6): z = .2 + k * .31; mou(q, -.46, -.092, z, .2, -.06, z + .25, .016, NUIT, k + 4, bosse=.004, pas=.12)
            mou(q, .24, -.094, .2, .46, -.06, 2.0, .01, BLCD, 11, bosse=.003, pas=.12)
            aumur(q, lambda d, a, c: (bout(d, a, c, ROUGE, 2), cadenas(d, 0, .0, .1, "AlteaBlanc", "RougeEmail")), .17, .2, .35, 1.25, 0, 0, 1, -.0945)
            mou(q, .33, -.0975, 1.42, .37, -.09, 1.9, .002, "VoyantRouge", 1, bosse=0, pas=.3)
            mou(q, .31, -.0975, .72, .39, -.09, 1.05, .004, trio("Etain"), 3, bosse=.001, pas=.1)
        else:  # B : porte claire de coffre, grand verrou rond comme celui du serveur
            for u, v, w, h in ((-.6, 0, .6, .26), (-.6, 1.94, .6, 2.2)): mou(q, u, -.092, v, w, -.06, h, .008, NUIT, int(v * 5), bosse=.002, pas=.14)
            for s in (-1, 1): mou(q, min(s * .05, s * .58), -.088, .3, max(s * .05, s * .58), -.06, 1.9, .014, BLCD, 7 + s, bosse=.004, pas=.14)
            disque(q, 0, -.074, 1.12, .37, .016, "Etain", 3, 24); disque(q, 0, -.08, 1.12, .33, .014, NUIT, 5, 24)
            aumur(q, lambda d, a, c: (fo(d, rondf(0, 0, .25, n=24), "VoyantRouge", 0, .05, 1), fo(d, rondf(0, 0, .222, n=24), NUIT, .0012, .05, 2), cadenas(d, 0, .02, .19, "AlteaBlanc", "AlteaNuit", .002)), .6, .6, 0, 1.12, 0, 0, 1, -.0945)
            for k in range(8): a = math.pi * (k + .5) / 4; disque(q, .35 * math.cos(a), -.088, 1.12 + .35 * math.sin(a), .013, .007, "MetalFonce", k, 7)
            for z in (.24, 1.93): q.boite(-.58, -.0935, z, .58, -.09, z + .02, "LigneAltea", 0)
    face(o); sur(o, face, R3(180))

# ---------- 2. Caméra de l'accueil : le support est au plafond (0,4 m au-dessus), la tête tourne ----------
def camera_support(o, b=False):
    if not b:
        mou(o, -.075, -.075, .375, .075, .075, .4, .008, NUIT, 1, bosse=.002, pas=.06); tuyau(o, [(0, 0, .38), (0, 0, .1)], .018, BLCD, 2, 8)
        sur(o, lambda q: tourne(q, [(.085, .0005), (.09, .024), (.115, .032), (.14, .024), (.145, .0005)], NUIT, 3, .01, 10), TR(0, 0, 0))
    else:
        tourne(o, [(.4, .0005), (.4, .1), (.37, .1), (.33, .07), (.3, .034), (.13, .03), (.13, .0005)][::-1], NUIT, 3, .008, 14)
def camera_tete(o, b=False):
    """Objectif vers -Y."""
    if not b:  # A : boîtier long avec casquette
        mou(o, -.075, -.15, -.07, .075, .17, .065, .014, BLCD, 2, bosse=.003, pas=.06); mou(o, -.088, -.215, .062, .088, .175, .08, .006, NUIT, 4, bosse=.002, pas=.07)
        for s in (-1, 1): mou(o, min(s * .078, s * .09), -.2, .03, max(s * .078, s * .09), .12, .072, .004, NUIT, 5 + s, bosse=.001, pas=.07); mou(o, min(s * .074, s * .079), -.12, -.03, max(s * .074, s * .079), .14, -.018, .001, "LigneAltea", 1, bosse=0, pas=.2)
        mou(o, -.066, -.158, -.06, .066, -.145, .055, .004, NUIT, 6, bosse=.001, pas=.06)
        disque(o, 0, -.15, 0, .05, .035, "MetalFonce", 2, 16); disque(o, 0, -.182, 0, .042, .006, "LigneAltea", 2, 16); disque(o, 0, -.186, 0, .034, .006, "VitreNuit", 3, 14); disque(o, .01, -.191, .012, .009, .003, "AlteaPale", 3, 7)
    else:  # B : œil rond
        n = 9; sur(o, lambda q: tourne(q, [(-.125 * math.cos(math.pi * i / n), max(.0005, .125 * math.sin(math.pi * i / n))) for i in range(n + 1)], BLCD, 3, .008, 16), TR(0, 0, 0))
        disque(o, 0, -.085, 0, .098, .03, NUIT, 2, 20); disque(o, 0, -.113, 0, .075, .008, "LigneAltea", 3, 20); disque(o, 0, -.118, 0, .064, .012, "MetalFonce", 2, 18); disque(o, 0, -.128, 0, .047, .008, "VitreNuit", 4, 16); disque(o, .014, -.135, .016, .012, .003, "AlteaPale", 3, 8)
        for s in (-1, 1): disque_ = lambda q: disque(q, 0, -.112, 0, .038, .018, NUIT, 5, 14); sur(o, disque_, R3(90 * s))
def camera_accueil(o, b=False):
    P = TR(4.75, 5.2, 2.6); sur(o, lambda q: camera_support(q, b), P); sur(o, lambda q: camera_tete(q, b), P @ TR(0, 0, 0, -215) @ R3(-20, "X") @ R3(180))

# ---------- 3. Les étages au-dessus de l'agence : du décor, sur ses 17 x 10 m ----------
def etages(o, b=False):
    if not b:  # A : l'agence continue vers le haut, panneaux clairs et longues vitres
        H = 6.2; al = random.Random(5); o.boite(0, .02, 3.1, 17, 10, 3.1 + H, "AlteaNuit", 0)
        def pan_(d, L, avant):
            for j in range(2):
                z = 3.5 + j * 2.9; n = round(L / 2.1); p = L / n
                for i in range(n):
                    mou(d, i * p + .015, -.02, z + .02, (i + 1) * p - .015, .07, z + .9, .012, BLCD, i + j * 9, bosse=.005, pas=.5)
                    lit = avant and al.random() < .2; d.boite(i * p + .03, -.02, z + .92, (i + 1) * p - .03, .0, z + 2.55, "NeonVeille" if lit else "VitreNuit", 0)
                    if lit: mou(d, i * p + .03, 0, z + 1.6, (i + 1) * p - .03, .01, z + 2.55, .002, trio("AlteaPale"), i, bosse=0, pas=.4)
                    else: d.boite(i * p + .03, -.02, z + .92, i * p + p * .45, .004, z + 2.55, "VitreNuitClr", 0)
                    mou(d, i * p - .04, -.02, z + .9, i * p + .04, .16, z + 2.6, .01, NUIT, i, bosse=.002, pas=.5)
                mou(d, 0, -.02, z + 2.56, L, .2, z + 2.9, .015, NUIT, j, bosse=.004, pas=.6); d.boite(0, .2, z + 2.68, L, .212, z + 2.72, "LigneAltea", 0)
        sur(o, lambda d: pan_(d, 17, True), TR(17, .02, 0, 180)); sur(o, lambda d: pan_(d, 10, False), TR(-.02, 0, 0, 90)); toit_altea(o, H + .05)
    else:  # B : un vieil immeuble de Paris, dont Altéa loue seulement le bas
        ICI_[0] = (17, .02, 180); sur(o, paris_(17, 10.4, 4, False, 2.7, 9.98), TR(17, .02, .4, 180)); T = trio("PierreParis2")
        def pignon(d):
            mur_(d, 9.95, 8.6, T, 7, 2.7); d.boite(3.2, -.02, 2.7, 4.4, .1, 9.6, T[1], 0); mou(d, 3.1, -1.2, 9.6, 4.5, .12, 11.2, .02, trio("BriqueParis"), 5, bosse=.012, pas=.35)
        sur(o, pignon, TR(-.03, .05, .4, 90)); toit_altea(o, 0, False)

# ---------- 4. Porte vers l'étage : du décor, jamais ouverte. Mur du fond des bureaux, entre le coin et le bureau. Ni rouge ni vert : elle ne se pirate pas ----------
ETAGE = (5.545, 9.886)
def marches(d, x, y, k, m, z=.004):
    """Petit escalier qui monte."""
    for i in range(4): fo(d, R4(x + (-.5 + i * .25) * k, y - .4 * k, x + (-.25 + i * .25) * k, y + (-.2 + i * .2) * k), m, z + i * .0003, .05, 1)
def dessin(o, l, h, z, y, f): aumur(o, f, l, h, 0, z, 0, 0, 1, y)
def porte_etage(o, b=False):
    T = trio("AlteaBleu") if not b else trio("Etain")
    for u, v, w, h in ((-.405, 0, -.335, 2.16), (.335, 0, .405, 2.16), (-.335, 2.08, .335, 2.16)): mou(o, u, -.05, v, w, .012, h, .006, T, int(u * 9 + h), bosse=.002, pas=.14)
    if not b:  # A : porte de service, fermée la nuit
        mou(o, -.333, -.026, .01, .333, .012, 2.078, .006, NUIT, 3, bosse=.003, pas=.16)
        for v, h in ((.12, .92), (1.02, 1.3)): mou(o, -.25, -.034, v, .25, -.015, h, .008, BLEUD, int(h * 7), bosse=.003, pas=.13)
        dessin(o, .5, .52, 1.66, -.03, lambda d, a, c: (bout(d, a, c, BLCD, 3), marches(d, 0, .085, .27, "AlteaNuit"), tx(d, "ÉTAGES", 0, -.105, .075, "AlteaNuit"), tx(d, "fermés la nuit", 0, -.195, .05, "AlteaBleu")))
        mou(o, .235, -.032, .94, .3, -.024, 1.12, .004, trio("Etain"), 4, bosse=.001, pas=.06); tuyau(o, [(.268, -.03, 1.06), (.268, -.066, 1.06), (.165, -.066, 1.06)], .0095, trio("EtainClair"), 3, 6); disque(o, .268, -.033, .985, .011, .005, "PlastiqueNoir", 2, 8)
    else:  # B : porte claire toute simple, choisie par Arthur sans planches ni affiche
        mou(o, -.333, -.026, .01, .333, .012, 2.078, .006, BLCD, 3, bosse=.003, pas=.16)
        dessin(o, .5, .24, 1.86, -.03, lambda d, a, c: (bout(d, a, c, NUIT, 3), marches(d, -.17, 0, .11, "AlteaBlanc"), tx(d, "ÉTAGES", .065, 0, .058, "AlteaBlanc")))
        mou(o, .235, -.032, .94, .3, -.024, 1.12, .004, trio("MetalFonce"), 4, bosse=.001, pas=.06); tuyau(o, [(.268, -.03, 1.06), (.268, -.066, 1.06), (.165, -.066, 1.06)], .0095, trio("MetalFonce"), 3, 6); disque(o, .268, -.033, .985, .011, .005, "PlastiqueNoir", 2, 8)

# ---------- 5. Salle du serveur plus remplie. Le passage et le devant du serveur restent libres ----------
def rack(o, x, y, g, l=.78, h=1.55):
    """Baie de serveurs, tournée vers -Y, 0,5 m de profondeur."""
    def f(q):
        a = l / 2; mou(q, -a, -.2, 0, a, .25, .06, .006, trio("PlastiqueNoir"), 1, bosse=.002, pas=.14); mou(q, -a, -.18, .05, a, .25, h, .012, metal("AlteaNuit", 3 + g, .55), g, bosse=.004, pas=.14)
        for u, v, w, z in ((-a, .06, a, .2), (-a, h - .14, a, h), (-a, .2, -a + .05, h - .14), (a - .05, .2, a, h - .14)): mou(q, u, -.24, v, w, -.16, z, .008, BLCD, int(u * 20 + v * 9) + g, bosse=.003, pas=.1)
        mou(q, -a + .05, -.18, .2, a - .05, -.165, h - .14, .002, "PlastiqueNoir", 2, bosse=.001, pas=.2)
        for k in range(9): baie(q, 0, a - .07, .215 + k * .13, -.215, k + g, k * 3 + g * 7)
        dessin(q, l - .1, .1, h - .07, -.2435, lambda d, a, c: tx(d, "BAIE %d" % (g + 1), 0, 0, .06, "AlteaNuit"))
    sur(o, f, TR(x, y, 0))
def secteur(o, x, z, fiches=1):
    """Prise électrique blanche au mur, face à -Y."""
    mou(o, x - .055, -.018, z - .055, x + .055, 0, z + .055, .006, BLC, 2, bosse=.001, pas=.05); disque(o, x, -.017, z, .036, .003, "AlteaPale", 2, 12); mou(o, x - .024, -.05, z - .024, x + .024, -.018, z + .024, .008, trio("PlastiqueNoir"), 3, bosse=.001, pas=.04)
def carton(o, x, y, z, l, p, h, t, g):
    def f(q): mou(q, -l / 2, -p / 2, 0, l / 2, p / 2, h, .008, ("Carton", "CartonSombre", "CartonClair"), g, gonfle=(.005, .005, .004), bosse=.005, pas=.08); mou(q, -.028, -p / 2 - .005, h - .09, .028, p / 2 + .005, h + .006, .002, trio("PapierOmbre"), g, bosse=.001, pas=.09)
    sur(o, f, TR(x, y, z, t))
def touret(o, x, y, z, r, h, m, g, t=0):
    """Touret de câble, posé à plat."""
    sur(o, lambda q: (tourne(q, [(0, .0005), (0, r), (.02, r), (.02, r * .75), (h - .02, r * .75), (h - .02, r), (h, r), (h, .0005)], lambda p: ton(p, trio("BoisClair"), 9, g) if p.z < .022 or p.z > h - .022 else ton(p, trio(m), 30, g), g, .01, 14)), TR(x, y, z, t))
def salle_serveur(o, b=False):
    MURN = 5.386
    if not b:  # A : une vraie salle des machines
        for k, x in enumerate((13.75, 14.6, 15.45)): rack(o, x, 5.13, k)
        sur(o, lambda q: chemin(q, -1.55, 1.75, 2.6, ((-.85, 1.56), (.85, 1.56))), TR(14.6, MURN, 0))
        sur(o, lambda q: secteur(q, 16.1, .3), TR(0, MURN, 0)); tuyau(o, courbe([(16.1, MURN - .05, .3), (16.1, MURN - .09, .2), (16.02, MURN - .1, .03), (15.9, MURN - .1, .02), (15.82, MURN - .1, .1)], .04), .009, trio("PlastiqueNoir"), 3, 6)
        sur(o, lambda q: climat(q), TR(16.886, 4.3, 2.3, -90))
        touret(o, 16.45, .5, 0, .24, .3, "AlteaBleu", 3); touret(o, 16.47, .48, .3, .17, .2, "NoteJaune", 5); carton(o, 15.85, .42, 0, .46, .36, .32, 6, 4)
    else:  # B : le coin du technicien, pièces de rechange et cartons
        def etagere_(q):
            F = trio("Etain")
            for x in (-.88, .88):
                for y in (-.2, .2): mou(q, x - .02, y - .02, 0, x + .02, y + .02, 1.55, .005, F, int(x * 9 + y * 20), bosse=.002, pas=.14)
            for z in (.12, .58, 1.04, 1.5): mou(q, -.9, -.22, z, .9, .22, z + .03, .005, F, int(z * 9), bosse=.002, pas=.14)
            carton(q, -.6, 0, .15, .48, .36, .3, 2, 1); carton(q, -.06, .01, .15, .46, .34, .26, -4, 5); touret(q, .55, 0, .15, .17, .22, "AlteaBleu", 3)
            terminal(q, -.6, 0, .61, 2, 6, .95); terminal(q, -.12, .01, .61, 5, -9, .95); [clavier_(q, .5, -.02, .61 + k * .028, 4 - 5 * k) for k in range(4)]
            for k in range(4): baie(q, -.45, .36, 1.075 + k * .092, -.19, k, k * 5); mou(q, -.81, -.14, 1.075 + k * .092, -.09, .18, 1.16 + k * .092, .004, metal("MetalFonce", k, .5), k, bosse=.002, pas=.14)
            pile(q, .22, 0, 1.07, 9, g=4); carton(q, .62, 0, 1.07, .4, .34, .28, 5, 8); carton(q, .3, 0, 1.53, .42, .34, .2, 3, 2)
        sur(o, etagere_, TR(14.6, 5.13, 0))
        def escabeau(q):
            for s in (-1, 1): mou(q, s * .2 - .016, -.03, 0, s * .2 + .016, .03, 1.7, .005, BLEUD, 5 + s, bosse=.002, pas=.12)
            for k in range(6): mou(q, -.19, -.045, .22 + k * .26, .19, .035, .25 + k * .26, .005, trio("Etain"), k, bosse=.002, pas=.1)
        sur(o, escabeau, TR(16.0, 5.02, 0) @ R3(-10, "X"))
        carton(o, 16.4, .45, 0, .6, .48, .42, 5, 4); carton(o, 16.42, .43, .42, .46, .38, .32, -9, 7); carton(o, 15.75, .4, 0, .44, .36, .3, -6, 2); touret(o, 16.5, 4.95, 0, .24, .3, "AlteaBleu", 3)
def climat(q):
    """Climatiseur fixé en haut du mur."""
    mou(q, -.5, -.22, -.17, .5, 0, .17, .03, BLCD, 3, bosse=.003, pas=.12); [mou(q, -.42, -.228, -.12 + k * .035, .42, -.215, -.103 + k * .035, .002, NUIT, k, bosse=.001, pas=.14) for k in range(3)]; q.boite(-.42, -.226, .1, .42, -.217, .112, "LigneAltea", 0)
def chaise_chef(o, b=False):
    """Chaise du visiteur, en face du chef. Exprès plus petite que son fauteuil."""
    if not b: chaise(o, 15.1, 7.62, 172, "AlteaBleu", 4)
    else:
        def f(q):
            M = trio("MetalFonce")
            for s in (-1, 1): tuyau(q, courbe([(s * .2, -.19, .012), (s * .2, -.19, .4), (s * .2, .17, .41), (s * .19, .23, .82)], .05), .0125, M, 3, 6); tuyau(q, [(s * .2, .15, .4), (s * .2, .22, .012)], .0125, M, 4, 6)
            mou(q, -.215, -.21, .4, .215, .2, .445, .02, trio("AfficheOrange"), 2, gonfle=(0, 0, .008), bosse=.004, pas=.08); mou(q, -.2, .19, .58, .2, .235, .84, .02, trio("AfficheOrange"), 5, gonfle=(0, .008, 0), bosse=.004, pas=.08)
        sur(o, f, TR(15.1, 7.62, 0, 172))

# Demande d'Arthur : une vraie salle serveur, remplie au milieu et sur les côtés. Allées de 0,8 m au moins, devant du serveur libre
def onduleur(q, g):
    """Armoire basse de batteries."""
    mou(q, -.36, -.2, 0, .36, .25, .05, .006, trio("PlastiqueNoir"), 1, bosse=.002, pas=.14); mou(q, -.37, -.22, .05, .37, .25, .95, .014, BLCD, g, bosse=.004, pas=.14); mou(q, -.31, -.234, .12, .31, -.21, .62, .006, NUIT, g + 1, bosse=.002, pas=.12)
    for k in range(6): mou(q, -.26, -.242, .17 + k * .07, .26, -.23, .195 + k * .07, .002, "PlastiqueNoir", k, bosse=.001, pas=.14)
    mou(q, -.13, -.23, .7, .13, -.215, .84, .004, "PlastiqueNoir", 3, bosse=.001, pas=.1); [q.boite(-.1 + k * .045, -.234, .73, -.07 + k * .045, -.229, .73 + .03 + .014 * k, "VoyantVert", 0) for k in range(4 - g % 2)]
def echelle_cables(o, a, b, g):
    """Chemin de câbles suspendu au plafond, de a à b (x, y, z)."""
    A, B = Vector(a), Vector(b); u = (B - A).normalized(); n = Vector((-u.y, u.x, 0)); L = (B - A).length
    for s in (-1, 1): p, q = A + n * .14 * s, B + n * .14 * s; mou(o, min(p.x, q.x) - .012, min(p.y, q.y) - .012, a[2] - .02, max(p.x, q.x) + .012, max(p.y, q.y) + .012, a[2] + .035, .004, trio("Etain"), g, bosse=.001, pas=.2)
    m = int(L / .4)
    for k in range(m + 1):
        c = A + u * (.06 + k * (L - .12) / m); tuyau(o, [tuple(c - n * .14), tuple(c + n * .14)], .008, trio("Etain"), k, 5)
        if k % 4 == 1: [tuyau(o, [tuple(c + n * .14 * s), tuple(c + n * .14 * s + Vector((0, 0, 3 - a[2])))], .005, trio("MetalFonce"), k, 4) for s in (-1, 1)]
    for k, t in enumerate(("AlteaBleu", "PlastiqueNoir", "AlteaPale", "NoteJaune", "BleuEmail")): tuyau(o, courbe([tuple(A + u * (.03 + (L - .06) * i / 7) + n * (-.09 + k * .045 + .01 * math.sin(i * 2 + k)) + Vector((0, 0, .022 + .008 * math.sin(i * 1.7 + k * 2)))) for i in range(8)], .12), .011, trio(t), k, 5)
def descente(o, x, y, z1, z2, d=(1, 0)):
    for k, t in enumerate(("AlteaBleu", "PlastiqueNoir", "NoteJaune")): v = (k - 1) * .035; tuyau(o, courbe([(x + v * d[0], y + v * d[1], z1), (x + v * d[0] + .02 * d[1], y + v * d[1] + .02 * d[0], (z1 + z2) / 2), (x + v * d[0], y + v * d[1], z2)], .08), .011, trio(t), k, 5)
def salle_pleine(o, b=False):
    N = 5.386; R = [(x, 5.13, 0) for x in (13.6, 14.4, 15.2, 16.0)] + [(12.37, y, 90) for y in (2.95, 2.15, 1.35, .55)] + [(13.8, 2.35, 0), (14.6, 2.35, 0), (14.6, 2.85, 180), (13.8, 2.85, 180)] + [(16.63, 4.1, -90), (16.63, 1.25, -90)]
    for k, (x, y, t) in enumerate(R): sur(o, lambda q: rack(q, 0, 0, k), TR(x, y, 0, t))
    for k, x in enumerate((14.35, 15.12, 15.89)): sur(o, lambda q: onduleur(q, k), TR(x, .37, 0, 180))
    Z = 2.62
    echelle_cables(o, (13.2, .12, Z), (13.2, 5.38, Z), 3); echelle_cables(o, (13.35, 5.13, Z), (16.88, 5.13, Z), 5)
    for x in (13.75, 15.35): descente(o, x, 5.13, Z, 1.54)
    for x, y in ((12.4, 2.5), (12.4, .95)): [tuyau(o, courbe([(13.12, y + v, Z + .02), (12.75, y + v, Z + .05), (12.42, y + v, Z - .12), (12.4, y + v, 1.54)], .1), .011, trio(t), 2, 5) for v, t in ((-.035, "AlteaBleu"), (0, "PlastiqueNoir"), (.035, "NoteJaune"))]
    for v, t in ((-.05, "AlteaBleu"), (0, "PlastiqueNoir"), (.05, "AlteaPale")): tuyau(o, courbe([(13.28, 2.6 + v, Z + .02), (13.55, 2.6 + v, Z + .05), (13.78, 2.6 + v, Z - .15), (13.8, 2.6 + v, 1.54)], .1), .011, trio(t), 2, 5)
    sur(o, climat, TR(16.886, 4.1, 2.25, -90)); touret(o, 16.5, .4, 0, .22, .28, "AlteaBleu", 3); touret(o, 16.52, .38, .28, .16, .2, "NoteJaune", 5)
    carton(o, 14.15, .36, .95, .42, .32, .24, 4, 4); carton(o, 14.66, 2.6, 1.55, .5, .36, .26, 8, 6)

# ---------- Espace café privé du chef, coin sud-est de son bureau ----------
def expresso(q, m="AfficheOrange"):
    """Petite machine à expresso, 0,34 x 0,32 x 0,4 m, face à -Y."""
    mou(q, -.17, -.17, 0, .17, .16, .05, .01, trio("Etain"), 1, bosse=.002, pas=.07); mou(q, -.16, .0, .04, .16, .15, .3, .015, trio(m), 2, bosse=.003, pas=.07); mou(q, -.17, -.15, .27, .17, .16, .37, .02, trio(m), 3, bosse=.003, pas=.07); mou(q, -.15, -.12, .368, .15, .14, .385, .005, trio("Etain"), 4, bosse=.001, pas=.07)
    tuyau(q, [(0, -.08, .28), (0, -.08, .22)], .032, trio("MetalFonce"), 2, 8); tuyau(q, [(0, -.1, .235), (0, -.24, .225)], .013, trio("CuirFonce"), 3, 6); tuyau(q, courbe([(.13, -.12, .3), (.15, -.16, .25), (.145, -.17, .12)], .03), .007, trio("Etain"), 4, 5)
    disque(q, -.09, -.15, .32, .026, .008, "AlteaBlanc", 2, 12); [disque(q, .02 + k * .06, -.15, .32, .015, .012, "PlastiqueNoir", k, 9) for k in range(2)]; [mug(q, -.09 + k * .09, .02, .385, ("AlteaBlanc", "AlteaBleu", "AlteaBlanc")[k], 40 * k) for k in range(3)]
def bocal(q, x, y, z, m, g): sur(q, lambda w: tourne(w, [(0, .0005), (0, .045), (.12, .048), (.125, .04), (.127, .05), (.15, .05), (.155, .0005)], lambda p: ton(p, trio("BoisClair"), 20, g) if p.z > .126 else ton(p, trio(m), 40, g), g, .01, 11), TR(x, y, z))
def frigo(q, x, h=.8):
    """Petit réfrigérateur sous le plateau, porte vers -Y."""
    mou(q, x - .24, -.44, .04, x + .24, -.02, h, .015, BLCD, 4, bosse=.003, pas=.1); mou(q, x - .235, -.47, .07, x + .235, -.435, h - .02, .012, BLC, 6, bosse=.003, pas=.1); tuyau(q, [(x - .18, -.468, h - .12), (x - .18, -.495, h - .13), (x - .18, -.495, h - .33), (x - .18, -.468, h - .34)], .008, trio("Etain"), 3, 5)
def branche(q, x, z, a):
    """Prise au mur et câble jusqu'au point a."""
    secteur(q, x, z); tuyau(q, courbe([(x, -.045, z), (x + (a[0] - x) * .3, -.07, min(z, a[2]) - .035), a], .04), .007, trio("PlastiqueNoir"), 3, 5)
def club(o, x, y, t, m, g):
    """Fauteuil bas et rond, 0,72 m."""
    def f(q):
        [tuyau(q, [(u, v, 0), (u * .92, v * .92, .14)], .018, trio("BoisClair"), 3, 6) for u in (-.27, .27) for v in (-.25, .27)]
        mou(q, -.34, -.3, .12, .34, .34, .27, .04, m, g, bosse=.005, pas=.09); mou(q, -.23, -.32, .26, .23, .2, .42, .05, m, g + 2, gonfle=(0, .006, .02), bosse=.006, pas=.08); mou(q, -.34, .18, .24, .34, .36, .82, .06, m, g + 4, gonfle=(0, .02, 0), bosse=.006, pas=.08)
        for s in (-1, 1): mou(q, s * .29 - .065, -.3, .24, s * .29 + .065, .24, .58, .05, m, g + 6 + s, bosse=.005, pas=.08)
    sur(o, f, TR(x, y, 0, t))
def soucoupe(o, x, y, z, t=0): sur(o, lambda q: (tourne(q, [(0, .0005), (0, .03), (.012, .062), (.006, .03), (.007, .0005)], BLC, 2, .01, 12), mug(q, 0, 0, .008, "AlteaBlanc", t)), TR(x, y, z))
def cafe_chef(o, b=False):
    import age3
    if not b:  # A : petit salon. Buffet, machine, deux fauteuils et une table ronde
        def buffet(q):
            mou(q, -.78, -.42, 0, .78, -.03, .07, .006, trio("PlastiqueNoir"), 1, bosse=.002, pas=.14); mou(q, -.8, -.44, .06, .29, 0, .82, .012, NUIT, 2, bosse=.004, pas=.12); frigo(q, .55, .8); mou(q, -.83, -.48, .81, .83, 0, .855, .012, bois(trio("BoisClair"), 3), 3, bosse=.003, pas=.11)
            for k in range(2): x = -.53 + k * .54; mou(q, x - .255, -.462, .1, x + .255, -.43, .79, .01, BLEUD, k + 3, bosse=.003, pas=.1); tuyau(q, [(x + (.19 if k == 0 else -.19), -.46, .66), (x + (.19 if k == 0 else -.19), -.485, .65), (x + (.19 if k == 0 else -.19), -.485, .52), (x + (.19 if k == 0 else -.19), -.46, .51)], .007, trio("Laiton"), k, 5)
            sur(q, expresso, TR(-.3, -.22, .855)); branche(q, .02, 1.02, (-.2, -.07, .9)); [bocal(q, .3 + k * .13, -.14, .855, ("CuirFonce", "Croute")[k], k) for k in range(2)]; soucoupe(q, .1, -.34, .855, 40)
            secteur(q, .95, .3); tuyau(q, courbe([(.95, -.045, .3), (.95, -.08, .12), (.77, -.06, .1)], .04), .007, trio("PlastiqueNoir"), 3, 5); encadre(q, avec(age3, pause_, "3 minutes.", "sans limite."), .56, .76, 0, 1.72, "Laiton", .024)
            mou(q, .46, -.2, 1.42, 1.0, 0, 1.445, .006, bois(trio("BoisClair"), 5), 2, bosse=.002, pas=.1); [mou(q, u - .01, -.17, 1.32, u + .01, 0, 1.42, .004, trio("MetalFonce"), 3, bosse=.001, pas=.08) for u in (.54, .92)]; [mug(q, .56 + k * .17, -.1, 1.445, ("AlteaBlanc", "AfficheOrange", "AlteaBleu")[k], 50 * k) for k in range(3)]
        sur(o, buffet, TR(14.35, 5.612, 0, 180))
        club(o, 15.8, 6.06, 165, ORANGED, 2); club(o, 16.45, 7.12, -80, ORANGED, 9)
        sur(o, lambda q: (tourne(q, [(0, .0005), (0, .17), (.02, .16), (.03, .03), (.42, .03), (.425, .24), (.455, .24), (.457, .0005)], lambda p: ton(p, trio("MetalFonce"), 9, 3) if p.z < .421 else ton(p, trio("BoisClair"), 9, 4), 3, .006, 16)), TR(16.56, 6.22, 0)); soucoupe(o, 16.48, 6.3, .457, 20); soucoupe(o, 16.64, 6.14, .457, 200)
    else:  # B : comptoir haut contre le mur, deux tabourets, grand panneau
        def bar(q):
            mou(q, -.82, -.36, 0, .82, -.03, .07, .006, trio("PlastiqueNoir"), 1, bosse=.002, pas=.14); mou(q, -.84, -.34, .06, .84, 0, 1.02, .012, BLCD, 2, bosse=.004, pas=.12); q.boite(-.82, -.346, .93, .82, -.339, .945, "LigneAltea", 0)
            for k in range(6): mou(q, -.81 + k * .273, -.356, .1, -.56 + k * .273, -.33, .88, .008, NUIT if k % 2 else BLEUD, k + 3, bosse=.003, pas=.1)
            mou(q, -.88, -.5, 1.01, .88, 0, 1.055, .012, bois(trio("BoisClair"), 3), 3, bosse=.003, pas=.11)
            sur(q, lambda w: expresso(w, "AlteaBleu"), TR(.5, -.2, 1.055)); branche(q, .2, 1.2, (.42, -.06, 1.1)); [bocal(q, -.05 - k * .13, -.12, 1.055, ("CuirFonce", "Croute", "NoteJaune")[k], k) for k in range(3)]; soucoupe(q, -.2, -.38, 1.055, 20); soucoupe(q, -.62, -.36, 1.055, 120)
            aumur(q, lambda d, a, c: (bout(d, a, c, NUIT, 3), grain(d, -.52, 0, 2.0, "CuirFonce", .01, 15), tx(d, "CAFÉ DU CHEF", .1, .055, .098, "AlteaBlanc"), tx(d, "Réservé au chef", .1, -.07, .058, "AfficheOrange")), 1.36, .32, 0, 2.02, 0, 0, 2, -.02); mou(q, -.7, -.02, 1.84, .7, 0, 2.2, .006, trio("Etain"), 2, bosse=.001, pas=.14)
            mugs_(q, -.35, 1.56, ("AlteaBlanc", "AfficheOrange", None, "AlteaBleu", "AlteaBlanc"))
        sur(o, bar, TR(16.888, 6.62, 0, -90))
        def tabouret(q):
            for k in range(4): a = math.pi * (k + .5) / 2; tuyau(q, [(.2 * math.cos(a), .2 * math.sin(a), 0), (.12 * math.cos(a), .12 * math.sin(a), .7)], .013, trio("MetalFonce"), k, 6)
            tuyau(q, [(.172 * math.cos(math.pi * k / 6), .172 * math.sin(math.pi * k / 6), .25) for k in range(13)], .009, trio("Laiton"), 3, 5); sur(q, lambda w: tourne(w, [(0, .0005), (0, .16), (.03, .18), (.06, .17), (.075, .0005)], ORANGED, 4, .02, 14), TR(0, 0, .69))
        sur(o, tabouret, TR(16.12, 6.25, 0, 12)); sur(o, tabouret, TR(16.1, 6.98, 0, 40))
        def cafebar(q): frigo(q, 0, .82); mou(q, -.25, -.45, .8, .25, -.01, .83, .008, trio("BoisClair"), 3, bosse=.002, pas=.1); secteur(q, .36, .3); tuyau(q, courbe([(.36, -.045, .3), (.36, -.08, .12), (.22, -.06, .1)], .04), .007, trio("PlastiqueNoir"), 3, 5); mou(q, -.16, -.32, .83, .14, -.1, .845, .006, BLC, 3, bosse=.002, pas=.07); [mou(q, -.1 + k * .07, -.26 + .05 * (k % 2), .845, -.04 + k * .07, -.18 + .05 * (k % 2), .875, .012, ("CrouteClaire", "Croute", "CrouteClaire"), k, bosse=.003, pas=.04) for k in range(3)]
        sur(o, cafebar, TR(15.2, 5.612, 0, 180))
def chef_cafe(o, b=False): cafe_chef(o, b); chaise_chef(o, True)
