"""Agence, fin : plafond. Outils d'Elias : téléphone et ordinateur. b=False pour A."""
import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "age10"))
from age10 import *

# ---------- 1. Plafond : X et Y de -0,1 à 17,1 et 10,1, dessous à 3,0 m. Les tubes, la ligne bleue et la caméra ne bougent pas ----------
CAM_ = (4.75, 5.2)
def plafond_altea(o, b=False):
    mou(o, -.1, -.1, 3.012, 17.1, 10.1, 3.1, .004, trio("AlteaPale") if not b else NUIT, 3, bosse=0, pas=2.5)
    for k, (nom, (x1, y1, x2, y2)) in enumerate(SOLS.items()):
        def piece(q):  # dessiné comme un sol, puis retourné : y change de signe
            r = (x1, -y2, x2, -y1); cx, cy = (x1 + x2) / 2, -(y1 + y2) / 2
            if not b:  # A : grandes dalles techniques, joints fins, bouches d'air
                def tons(i, j): return trio("AlteaPale") if (i * 3 + j * 5 + k) % 7 == 0 else BLCD if (i + j) % 2 else ("AlteaBlanc", "AlteaBlancOmb", "AlteaBlanc")
                dalles(q, r, .9, tons, "AlteaBleu", .009, .45)
                nx, ny = int((x2 - x1) / 1.8), int((y2 - y1) / 1.8)
                for i in range(-nx, nx):
                    for j in range(-ny, ny):
                        if (i * 2 + j * 3 + k) % 9 != 4: continue
                        a, c = cx + (i + .5) * .9, cy + (j + .5) * .9
                        if min(abs(a - u) + 2 * abs(c + v) for u, v in VEILLE + (CAM_,)) < .75: continue
                        mou(q, a - .3, c - .3, 0, a + .3, c + .3, .014, .005, trio("AlteaBleu"), i + j, bosse=.001, pas=.2)
                        for s in range(5): mou(q, a - .25, c - .235 + s * .1, .008, a + .25, c - .165 + s * .1, .022, .005, NUIT, s, bosse=.001, pas=.25)
            else:  # B : fond bleu nuit, longues lames blanches qui descendent de 6 cm
                nappe(q, *r, .004, NUIT, .6, k)
                n = int((y2 - y1 - .5) / .28); y0 = cy - n * .14
                for i in range(n + 1):
                    v = y0 + i * .28; bouts = [x1 + .22, x2 - .22]; morceaux = [(bouts[0], bouts[1])]
                    for ux, uy, w, h in [(x + s * .6, y, .06, .035) for x, y in VEILLE for s in (-1, 1)] + [(*CAM_, .2, .18)]:
                        if abs(v + uy) < h + .02: morceaux = [m for p, t in morceaux for m in (((p, ux - w), (ux + w, t)) if p < ux < t else ((p, t),)) if m[1] - m[0] > .1]
                    for p, t in morceaux: mou(q, p, v - .02, 0, t, v + .02, .06, .008, trio("AlteaBleu") if (i + k) % 5 == 2 else BLCD, i + k * 9, bosse=.004, pas=.6)
        sur(o, piece, TR(0, 0, 3) @ R3(180, "X"))

# ---------- Outils d'Elias : dessinés en points d'interface / 1000, x à droite, z en haut, y vers l'arrière. L'écran est à y = 0 ----------
ECH_TEL, ECH_ORDI = .0785 / .380, .36 / 1.108
ORG = ("OrangePlastique", "OrangePlastiqueSombre", "OrangePlastiqueClair"); NOIR_ = trio("PlastiqueNoir"); CREME = ("MokaClair", "MokaSale", "MokaClair"); FER = trio("MetalFonce")
def ecran_(q, l, h, z, dess):
    """Image plate. dess(d, P) : P(x, y) prend les points de l'écran, depuis le coin en haut à gauche."""
    d = Objet("d"); fo(d, R4(-l / 2, -h / 2, l / 2, h / 2), "UiNuit", 0, 1); dess(d, lambda x, y: (x / 1000 - l / 2, h / 2 - y / 1000)); pose_(q, d, TR(0, 0, z) @ R3(90, "X"))
def pav(d, P, x, y, l, h, m, z): a, c = P(x, y + h); fo(d, R4(a, c, a + l / 1000, c + h / 1000), m, z, 1)
def mot(d, P, s, x, y, h, m, z=.0012):
    """Texte aligné à gauche."""
    t = Objet("t"); t.texte(s, 0, 0, 0, h / 1000, m, "Z"); x0 = min(v.co.x for v in t.bm.verts); a, c = P(x, y); pose_(d, t, TR(a - x0, c, z))
def ligne(d, P, pts, r, m, z=.0008): trait(d, [P(*p) for p in pts], r / 1000, m, z)
def plan_(d, P, x, y, e):
    """Le plan de l'appartement, sans rien de secret."""
    for i in range(9): ligne(d, P, [(x - 1.2 * e + i * 2 * e, y - 1.2 * e), (x - 1.2 * e + i * 2 * e, y + 10.2 * e)], .5, "UiFiche", .0005)
    for i in range(6): ligne(d, P, [(x - 1.2 * e, y - .6 * e + i * 2 * e), (x + 14.8 * e, y - .6 * e + i * 2 * e)], .5, "UiFiche", .0005)
    for p in ([(0, 0), (13, 0), (13, 9), (6, 9)], [(5, 9), (0, 9), (0, 0)], [(4, 0), (4, 1.4)], [(4, 2.8), (4, 5)], [(4, 6), (4, 9)], [(0, 4.4), (4, 4.4)], [(9, 0), (9, 1.6)], [(9, 2.6), (9, 7.1)], [(9, 8.1), (9, 9)], [(9, 5), (13, 5)], [(4, 6.6), (5.4, 6.6)], [(7.6, 6.6), (9, 6.6)]): ligne(d, P, [(x + u * e, y + v * e) for u, v in p], 1.6, "UiTrait")
    for u, v in ((6.3, 4), (4.7, 8.5)): a, c = P(x + u * e, y + v * e); fo(d, rondf(a, c, .013, n=14), "UiVert", .001, 1); fo(d, rondf(a, c, .0105, n=14), "UiPlan", .0014, 1); fo(d, rondf(a, c, .004, n=8), "UiVert", .0018, 1)
    a, c = P(x + 7.2 * e, y + 1.8 * e); fo(d, rondf(a, c, .006, n=10), "UiTexte", .0018, 1)
def image_tel(d, P):
    mot(d, P, "21:47", 24, 22, 13, "UiTexte"); [pav(d, P, 306 + i * 7, 28 - i * 4, 5, 4 + i * 4, "UiTexte", .001) for i in range(4)]
    mot(d, P, "Réseau public", 18, 50, 16, "UiTexte"); mot(d, P, "Sans fil, 12 m", 18, 72, 11, "UiTrait")
    pav(d, P, 0, 90, 358, 330, "UiPlan", .0002); plan_(d, P, 42, 150, 21)
    pav(d, P, 0, 420, 358, 340, "UiFiche", .0002); mot(d, P, "Aucun appareil choisi", 18, 446, 16, "UiTexte"); mot(d, P, "bon signal", 18, 470, 11, "UiTrait")
    mot(d, P, "Touche un appareil sur le plan,", 18, 508, 11, "UiTrait"); mot(d, P, "ou lance un scan.", 18, 526, 11, "UiTrait"); pav(d, P, 18, 552, 322, 54, "UiOrange", .0006); mot(d, P, "Scanner", 142, 579, 16, "UiNuit")
def image_ordi(d, P):
    mot(d, P, "Réseau privé", 18, 28, 19, "UiTexte"); mot(d, P, "câble branché", 170, 29, 12, "UiTrait"); mot(d, P, "Liaisons : 1 sur 3", 780, 29, 12, "UiTrait"); mot(d, P, "2 disponibles", 930, 29, 12, "UiVert")
    pav(d, P, 10, 54, 580, 460, "UiPlan", .0002); plan_(d, P, 70, 130, 35)
    pav(d, P, 600, 54, 438, 230, "UiFiche", .0002); pav(d, P, 600, 214, 438, 70, "UiPlan", .0004); pav(d, P, 690, 120, 70, 120, "UiTrait", .0006); pav(d, P, 830, 150, 130, 90, "UiGris", .0006); mot(d, P, "CAM-01, en direct", 616, 72, 12, "UiTexte")
    pav(d, P, 600, 294, 438, 220, "UiPlan", .0002)
    for i, (s, m) in enumerate((("› câble", "UiTexte"), ("branché, partie sauvegardée", "UiVert"), ("› link", "UiTexte"), ("liaison gardée, tu peux débrancher", "UiVert"))): mot(d, P, s, 616, 318 + i * 22, 12, m)
    pav(d, P, 10, 524, 1028, 106, "UiFiche", .0002); mot(d, P, "Câble branché", 28, 562, 19, "UiTexte"); mot(d, P, "sur le serveur", 28, 590, 12, "UiVert"); pav(d, P, 808, 548, 214, 56, "UiOrange", .0006); mot(d, P, "Garder la liaison", 846, 576, 16, "UiNuit")
def cadre__(q, x, z1, z2, e, bas, tons, g, y1=-.004, y2=.03):
    """Le tour de l'écran : e sur les côtés, bas en haut et en bas. Il ne couvre jamais l'écran."""
    for s in (-1, 1): mou(q, min(s * x, s * (x - e)), y1, z1, max(s * x, s * (x - e)), y2, z2, .004, tons, g + s, bosse=.0008, pas=.06)
    for a, c in ((z1, z1 + bas), (z2 - bas, z2)): mou(q, -x + e * .6, y1, a, x - e * .6, y2, c, .004, tons, g + a * 7, bosse=.0008, pas=.06)
def scotch(q, x, z, l, h, t, m, y, g=0):
    """Bande collée sur une face tournée vers -Y : bouts déchirés."""
    d = Objet("d"); n = 5; fo(d, [(-l / 2, -h / 2), (l / 2, -h / 2)] + [(l / 2 + (.006 if i % 2 else -.004), -h / 2 + h * i / n) for i in range(1, n)] + [(l / 2, h / 2), (-l / 2, h / 2)] + [(-l / 2 + (.006 if i % 2 else -.004), h / 2 - h * i / n) for i in range(1, n)], m, 0, .035, g, 16); pose_(q, d, TR(x, y, z) @ R3(90, "X") @ R3(t))
def visl(q, x, z, y, r=.009): disque(q, x, y, z, r, .005, "Laiton", 2, 8); q.boite(x - r * .7, y - .0062, z - .0015, x + r * .7, y - .0045, z + .0015, "MetalFonce", 0)
DOS = R3(180)

# ---------- 2. Téléphone : coque 380 x 782 points, écran 358 x 760 au milieu ----------
def tel_(q, b):
    ecran_(q, .358, .760, 0, image_tel)
    if not b:  # A : grosse coque orange usée, coins renforcés, fente tenue par du scotch
        mou(q, -.187, .008, -.388, .187, .034, .388, .012, ORG, 2, bosse=.002, pas=.05); cadre__(q, .19, -.391, .391, .011, .011, ORG, 3)
        for s in (-1, 1):
            for z in (-1, 1): mou(q, min(s * .19, s * .1795), -.006, min(z * .391, z * .315), max(s * .19, s * .1795), .046, max(z * .391, z * .315), .004, NOIR_, 5, bosse=.0008, pas=.05); mou(q, min(s * .19, s * .115), -.006, min(z * .391, z * .3805), max(s * .19, s * .115), .046, max(z * .391, z * .3805), .004, NOIR_, 6, bosse=.0008, pas=.05); mou(q, min(s * .188, s * .12), .026, min(z * .389, z * .32), max(s * .188, s * .12), .046, max(z * .389, z * .32), .008, NOIR_, 7, bosse=.001, pas=.04)
        def dos(p):
            mou(p, -.155, -.047, .18, .02, -.03, .305, .01, NOIR_, 4, bosse=.001, pas=.05)
            for x in (-.112, -.03): disque(p, x, -.045, .243, .034, .008, "MetalFonce", 3, 12); disque(p, x, -.051, .243, .02, .005, "EcranBleu", 4, 10)
            disque(p, .075, -.034, .243, .014, .005, "Papier", 3, 8)
            for k in range(5): mou(p, -.11, -.041, -.29 + k * .035, .11, -.03, -.273 + k * .035, .004, ("OrangePlastiqueSombre",) * 3, k, bosse=.001, pas=.08)
            fo_ = Objet("d"); trait(fo_, [(-.185, .02), (-.12, .045), (-.07, .0), (-.01, .05), (.06, .015), (.11, .06), (.185, .04)], .0022, "Eclat", 0); pose_(p, fo_, TR(0, -.0365, 0) @ R3(90, "X"))
            scotch(p, -.075, .02, .12, .05, 72, trio("RubanClair"), -.0385, 1); scotch(p, .065, .035, .13, .05, 100, trio("RubanClair"), -.0385, 2)
        sur(q, dos, DOS)
    else:  # B : vieux plastique crème comme Moka, plaque de métal vissée, antenne de cuivre repliée au dos
        mou(q, -.187, .008, -.388, .187, .03, .388, .012, CREME, 2, bosse=.002, pas=.05); cadre__(q, .19, -.391, .391, .011, .011, CREME, 3)
        for s in (-1, 1): mou(q, min(s * .19, s * .179), -.0055, -.06 + s * .12, max(s * .19, s * .179), .034, .06 + s * .12, .003, ORG, 4, bosse=.0008, pas=.05)
        def dos(p):
            mou(p, -.15, -.04, -.12, .15, -.024, .3, .004, trio("Etain"), 4, bosse=.0015, pas=.07)
            for x in (-.13, .13):
                for z in (-.1, .28): visl(p, x, z, -.039, .011)
            disque(p, -.07, -.038, .2, .045, .012, "Laiton", 3, 14); disque(p, -.07, -.048, .2, .03, .005, "EcranBleu", 4, 12)
            tuyau(p, [(.09, -.044, -.3), (.09, -.046, -.16), (.088, -.052, -.1), (.09, -.052, 0), (.088, -.052, .15), (.09, -.052, .24), (.07, -.05, .262), (.045, -.05, .25), (.04, -.05, .2)], .007, trio("Cuivre"), 3, 7)
            mou(p, .055, -.05, -.345, .125, -.026, -.28, .006, NOIR_, 5, bosse=.001, pas=.04)
            scotch(p, .09, .1, .1, .045, 3, ORG, -.0605, 3); scotch(p, .09, -.06, .1, .045, -4, ORG, -.0605, 5)
            for k in range(5): disque(p, -.1 + k * .028, -.029, -.31, .006, .003, "MetalFonce", k, 7)
        sur(q, dos, DOS)
def telephone_elias(o, b=False): sur(o, lambda q: tel_(q, b), Matrix.Scale(ECH_TEL, 4))

# ---------- 3. Ordinateur : 1108 x 698 points de face, écran 1048 x 640 centré 10 points plus haut, clavier de 230 points ----------
def prise_ordi(q, tons, tour):
    """Prise réseau en boîtier, derrière le socle, tournée vers la droite (+X). Bouche au centre (0,554 ; 0,048 ; -0,332)."""
    mou(q, .33, .016, -.359, .538, .084, -.303, .006, tons, 7, bosse=.0015, pas=.05)
    for y1, z1, y2, z2 in ((.016, -.359, .084, -.35), (.016, -.313, .084, -.303), (.016, -.352, .028, -.311), (.069, -.352, .084, -.311)): mou(q, .534, y1, z1, .554, y2, z2, .003, tour, 3, bosse=.0006, pas=.04)
    q.boite(.536, .027, -.351, .5395, .07, -.312, "Eclat", 0)
    for k in range(6): q.boite(.539, .032 + k * .006, -.34, .5415, .035 + k * .006, -.318, "Laiton", 0)
def ordi_(q, b):
    ecran_(q, 1.048, .640, .010, image_ordi); T = NOIR_ if not b else CREME
    mou(q, -.538, .009, -.327, .538, .032, .347, .012, T, 2, bosse=.002, pas=.07); cadre__(q, .54, -.329, .349, .016, .019, T, 3)
    mou(q, -.554, -.006, -.349, .554, .018, -.329, .005, FER if not b else trio("Laiton"), 4, bosse=.001, pas=.07); mou(q, -.554, -.215, -.359, .554, .015, -.345, .005, T, 5, bosse=.001, pas=.07)
    TO = (("MetalFonce", "MetalFonce", "MetalFonceClr"), ("OrangePlastique",)) if not b else (("ToucheClaire", "ToucheClaire", "MokaSale"), ("OrangePlastique", "BoisRadioClair"))
    RARE = (0, 14, 25, 35) if not b else (0, 5, 16, 23, 28, 34)
    for i in range(36): touche(q, (i % 12 - 5.5) * .084, -.048 - (i // 12) * .042, -.346, .074, .033, .0075, TO[1][i % len(TO[1])] if i in RARE else TO[0][i * 7 % 3], i)
    for x, l, m in ((-.36, .15, 0), (0, .4, 1), (.36, .15, 0)): touche(q, x, -.176, -.346, l, .03, .0075, TO[m][0], 3)
    if not b:  # A : portable sombre et épais, coins orange en caoutchouc, scotch
        for s in (-1, 1):
            for z, h in ((-1, .329), (1, .349)): mou(q, min(s * .554, s * .5255), -.007, min(z * h, z * (h - .085)), max(s * .554, s * .5255), .044, max(z * h, z * (h - .085)), .005, ORG, 5, bosse=.001, pas=.05); mou(q, min(s * .55, s * .455), -.007, min(z * h, z * (h - .0175)), max(s * .55, s * .455), .044, max(z * h, z * (h - .0175)), .005, ORG, 6, bosse=.001, pas=.05); mou(q, min(s * .552, s * .46), .024, min(z * h, z * (h - .08)), max(s * .552, s * .46), .044, max(z * h, z * (h - .08)), .008, ORG, 7, bosse=.0015, pas=.05)
        scotch(q, .33, .3395, .13, .0165, 0, trio("RubanClair"), -.0052, 2)
        def dos(p):
            for k in range(3): mou(p, -.4, -.042, .17 - k * .035, .4, -.028, .192 - k * .035, .005, FER, k, bosse=.0015, pas=.09)
            mou(p, -.4, -.04, -.1, -.13, -.028, .04, .005, ORG, 8, bosse=.0015, pas=.07)
            for k in range(6): mou(p, .02 + k * .055, -.036, -.2, .045 + k * .055, -.028, .02, .004, ("Eclat",) * 3, k, bosse=.0005, pas=.1)
            scotch(p, -.2, -.2, .34, .06, 8, trio("RubanClair"), -.0355, 3); scotch(p, -.44, .1, .16, .06, 80, trio("RubanClair"), -.0355, 4)
        sur(q, dos, DOS); prise_ordi(q, NOIR_, ORG)
    else:  # B : bricolé en vieux plastique crème, plaque d'étain rivetée, charnières et vis en laiton
        for x, z in ((-.5, .3395), (.5, .3395), (-.5, -.3195), (.5, -.3195), (0, .3395)): visl(q, x, z, -.0035, .0075)
        scotch(q, -.532, .12, .11, .0145, 90, ORG, -.0052, 2)
        def dos(p):
            mou(p, -.42, -.041, -.17, .12, -.028, .2, .005, trio("Etain"), 4, bosse=.002, pas=.09)
            for x in (-.395, -.15, .095):
                for z in (-.145, .175): visl(p, x, z, -.04, .012)
            for k in range(7): mou(p, .19 + k * .042, -.0345, -.17, .212 + k * .042, -.028, .06, .004, ("MokaOmbre",) * 3, k, bosse=.0005, pas=.1)
            for x in (-.4, .4): mou(p, x - .06, -.046, -.329, x + .06, -.028, -.25, .006, trio("Laiton"), 5, bosse=.0015, pas=.05); [visl(p, x + s * .035, -.285, -.045, .01) for s in (-1, 1)]
            scotch(p, .33, .2, .3, .06, -14, ORG, -.0355, 3)
        sur(q, dos, DOS); prise_ordi(q, trio("Etain"), trio("Laiton"))
def ordinateur_elias(o, b=False): sur(o, lambda q: ordi_(q, b), Matrix.Scale(ECH_ORDI, 4))
