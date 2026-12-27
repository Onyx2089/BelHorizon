"""Objets de la rue de l'agence. Chaque objet est posé sur Z = 0, centré. Les véhicules regardent vers -X ; le trottoir est du côté +Y."""
import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "age6"))
from age6 import *
from perlin import feuille as feuille_p
NOIR = ("PlastiqueNoir", "Fonte", "PlastiqueNoir"); VER = ("VitreAuto", "VitreAutoClr", "VitreAuto"); FER = trio("MetalFonce")

def carrosse(o, S, cotes, dessus, tons, g=0, pas=.17):
    """Carrosserie à facettes. S : (x, demi-largeur, bas, ceinture, demi-toit, toit). cotes, dessus : tranches vitrées. tons(tranche, x, z)."""
    xs = sorted({s[0] for s in S} | {v for c in cotes + dessus for v in c}); X = [xs[0]]
    for a, b in zip(xs, xs[1:]): n = max(1, round((b - a) / pas)); X += [a + (b - a) * k / n for k in range(1, n + 1)]
    def st(x):
        for a, b in zip(S, S[1:]):
            if a[0] <= x <= b[0] + 1e-6: t = (x - a[0]) / (b[0] - a[0]); return [p + (q - p) * t for p, q in zip(a, b)]
    R = []
    for x in X:
        _, w, bas, c, wr, h = st(x); d = [(w - .06, bas), (w, bas + .2), (w + .012, (c + bas + .2) / 2), (w - .01, c), (wr, h), (wr * .5, h + .025)]
        R.append([Vector((x, y, z)) + Vector((0, .006 * perlin(Vector((x * 4, y * 4, z * 4 + g))), .006 * perlin(Vector((x * 4, y * 5, z * 4 + g + 9))))) for y, z in d + [(0, h + .035)] + [(-y, z) for y, z in d[::-1]]])
    som, F, N = [p for r in R for p in r], [], 13
    def pousse(m, f, c):
        a = (som[f[1]] - som[f[0]]).cross(som[f[2]] - som[f[1]]); F.append((m, f if a.dot(sum((som[i] for i in f), Vector()) / len(f) - c) > 0 else f[::-1]))
    dans = lambda x, L: any(a < x < b for a, b in L)
    for i in range(len(R) - 1):
        xm = (X[i] + X[i + 1]) / 2; c = (sum(R[i], Vector()) + sum(R[i + 1], Vector())) / 26
        for k in range(12):
            j = min(k, 11 - k); a, b, e, f = i * N + k, i * N + k + 1, (i + 1) * N + k + 1, (i + 1) * N + k; T = VER if (j == 3 and dans(xm, cotes)) or (j > 3 and dans(xm, dessus)) else tons(j, xm)
            for t in (((a, b, e), (a, e, f)) if (i + k) % 2 else ((a, b, f), (b, e, f))): m = sum((som[q] for q in t), Vector()) / 3; pousse(ton(m, T, 2.6, g), t, c)
    for i in (0, len(R) - 1): pousse(tons(1, X[i])[0], tuple(range(i * N, i * N + N)), sum(R[1 if i == 0 else -2], Vector()) / 13)
    maille(o, som, F)
def cyl(o, x, y1, y2, z, r, tons, g=0, n=14, b=.01): sur(o, lambda d: tourne(d, [(0, .0005), (0, r * .93), ((y2 - y1) * .25, r), ((y2 - y1) * .75, r), (y2 - y1, r * .93), (y2 - y1, .0005)], tons, g, b, n), TR(x, y2, z) @ FACE)
def roues(o, xs, w, r=.3, jante="Etain"):
    for x in xs:
        for s in (-1, 1):
            a, b = sorted((s * (w - .2), s * (w + .048))); cyl(o, x, min(s * (w - .1), s * (w + .036)), max(s * (w - .1), s * (w + .036)), r + .02, r + .055, NOIR, 3, 16, 0); cyl(o, x, a, b, r, r, trio("PlastiqueNoir"), 4)
            y1, y2 = sorted((s * w, s * (w + .06))); cyl(o, x, y1, y2, r, r * .6, trio(jante), 5, 10); y1, y2 = sorted((s * w, s * (w + .075))); cyl(o, x, y1, y2, r, r * .18, trio("MetalFonce"), 6, 7)
def phare(o, x, y, z, r, avant=True, cadre="Etain"):
    s = -1 if avant else 1; M = TR(x, y, z) @ R3(-90 if avant else 90, "Y") @ R3(180, "X") if False else Matrix.Translation((x, y, z)) @ R3(90 * s, "Y")
    sur(o, lambda d: (tourne(d, [(0, r * 1.18), (.04, r * 1.1), (.041, r)], trio(cadre), 3, 0, 12), tourne(d, [(.03, r), (.05, r * .6), (.055, .0005)], ("LampeOmbre", "LampeClaire", "LampeClaire") if avant else trio("RougeEmail"), 4, .02, 12)), M)
def filet(o, x1, z1, x2, z2, y, e=.006, m="PlastiqueNoir"):
    for s in (-1, 1): a, b = sorted((s * (y - .02), s * (y + .017))); o.boite(min(x1, x2) - e / 2, a, min(z1, z2) - e / 2, max(x1, x2) + e / 2, b, max(z1, z2) + e / 2, m, 0)
def plaque(o, x, z, s, avant=True):
    a, b = sorted((x, x + (-.012 if avant else .012))); o.boite(a, -.22, z - .05, b, .22, z + .05, "AlteaBlanc", .003); o.texte(s, b + .002 if not avant else a - .002, 0, z, .066, "AlteaNuit", "+X" if not avant else "-X")
def retro(o, x, w, z, tons):
    for s in (-1, 1): a, b = sorted((s * (w - .03), s * (w + .11))); mou(o, x - .03, a, z, x + .04, b, z + .11, .02, tons, 3, bosse=.003, pas=.06)
OR = ("OrangeEmail", "OrangeEmailOmb", "OrangeEmail")

def voiture(o, b=False):
    if not b:  # A : la petite ronde
        S = [(-1.8, .58, .34, .62, .48, .66), (-1.7, .73, .27, .77, .6, .84), (-1.15, .775, .25, .9, .66, .97), (-.75, .78, .25, .95, .68, 1.0), (-.18, .785, .25, .97, .61, 1.5), (.55, .785, .25, .97, .61, 1.56), (1.15, .78, .25, .96, .59, 1.48), (1.6, .76, .26, .9, .62, 1.0), (1.8, .62, .33, .7, .5, .78)]
        carrosse(o, S, [(-.45, .3), (.4, 1.05)], [(-.72, -.2), (1.17, 1.56)], lambda j, x: OR, 3)
        for s in (-1, 1): phare(o, -1.76, s * .5, .72, .095); phare(o, 1.785, s * .5, .64, .06, False)
        for x1, x2 in ((-1.9, -1.72), (1.72, 1.9)): mou(o, x1, -.72, .36, x2, .72, .47, .05, trio("Etain"), 4, bosse=.004, pas=.12)
        filet(o, -.42, .4, -.42, .93, .79); filet(o, .36, .4, .36, .93, .79); filet(o, .16, .84, .28, .85, .793, .014, "Etain"); retro(o, -.36, .78, .97, trio("Etain")); roues(o, (-1.12, 1.12), .77)
        mou(o, -1.6, -.05, .99, -1.0, .05, 1.0, .004, trio("Etain"), 4, bosse=.001, pas=.12) if False else None
        plaque(o, -1.9, .42, "BH 204 EL"); plaque(o, 1.9, .42, "BH 204 EL", False)
    else:  # B : la carrée, avec sa galerie chargée
        S = [(-1.8, .7, .32, .74, .62, .78), (-1.74, .77, .27, .88, .7, .93), (-.9, .78, .25, .95, .72, 1.0), (-.52, .785, .25, .97, .67, 1.46), (-.35, .785, .25, .97, .68, 1.54), (1.55, .785, .25, .97, .68, 1.55), (1.72, .78, .26, .96, .68, 1.48), (1.8, .75, .3, .93, .68, 1.0)]
        T = ("AlteaBlanc", "AlteaBlancOmb", "PhotoCreme"); carrosse(o, S, [(-.55, .1), (.2, .78), (.88, 1.45)], [(-.86, -.5)], lambda j, x: OR if j < 3 or (j > 3 and x < -.86) else ("PhotoCreme", "PapierOmbre", "PhotoCreme"), 5)
        o.boite(1.7, -.52, 1.02, 1.79, .52, 1.38, "VitreAuto", .01)
        mou(o, -1.83, -.6, .58, -1.76, .6, .8, .012, NOIR, 4, bosse=.002, pas=.1); [o.boite(-1.84, -.36, z, -1.82, .36, z + .016, "Etain", 0) for z in (.62, .66, .7, .74)]
        for s in (-1, 1): phare(o, -1.8, s * .48, .69, .085); mou(o, 1.76, s * .66 - .05, .62, 1.82, s * .66 + .05, .84, .01, trio("RougeEmail"), 4, bosse=.002, pas=.08)
        for x1, x2 in ((-1.9, -1.78), (1.78, 1.9)): mou(o, x1, -.76, .36, x2, .76, .48, .02, FER, 4, bosse=.003, pas=.14)
        for x in (-.52, .16, .84): filet(o, x, .36, x, .95, .79)
        for x in (.0, .68): filet(o, x, .84, x + .11, .85, .793, .014, "Etain")
        filet(o, -1.6, .5, 1.6, .5, .79, .03, "OrangeSombre"); retro(o, -.5, .78, .98, NOIR); roues(o, (-1.15, 1.12), .77, .3, "AlteaBlanc")
        for y in (-.6, .6): tuyau(o, [(-.35, y, 1.66), (1.5, y, 1.66)], .013, FER, 2, 5)
        for x in (-.3, .3, .9, 1.45): tuyau(o, [(x, -.6, 1.56), (x, -.6, 1.66), (x, .6, 1.66), (x, .6, 1.56)], .012, FER, 2, 5)
        mou(o, -.2, -.42, 1.675, .55, .2, 1.87, .03, trio("CuirClair"), 6, bosse=.006, pas=.1); [mou(o, x, -.43, 1.672, x + .05, .21, 1.88, .008, trio("CuirFonce"), 6, bosse=.002, pas=.1) for x in (0, .32)]
        cyl(o, 1.02, -.5, .5, 1.8, .125, ("CouetteBleue", "BleuSombre", "CouetteBleue"), 5, 12, .06); [cyl(o, 1.02, y, y + .035, 1.8, .131, trio("CuirClair"), 5, 12, .03) for y in (-.3, .26)]
        plaque(o, -1.9, .42, "BH 204 EL"); plaque(o, 1.9, .42, "BH 204 EL", False)

def camionnette(o, b=False):
    if not b:  # A : le fourgon neuf d'Altéa
        S = [(-2.1, .76, .34, .82, .66, .87), (-1.98, .9, .29, .96, .8, 1.03), (-1.45, .925, .28, 1.08, .82, 1.17), (-.85, .93, .28, 1.12, .82, 1.95), (-.6, .93, .28, 1.12, .84, 2.03), (1.95, .93, .28, 1.12, .85, 2.05), (2.1, .9, .3, 1.1, .82, 1.96)]
        carrosse(o, S, [(-1.15, -.3)], [(-1.42, -.88)], lambda j, x: NUIT if j == 0 else BLCD, 3, .22)
        for s in (-1, 1): mou(o, -2.135, s * .6 - .13, .68, -1.96, s * .6 + .13, .8, .02, ("NeonVeille",) * 3, 4, bosse=.002, pas=.08); mou(o, 2.06, s * .8 - .05, .9, 2.12, s * .8 + .05, 1.4, .01, trio("RougeEmail"), 4, bosse=.002, pas=.1)
        for x1, x2 in ((-2.18, -1.98), (2.04, 2.16)): mou(o, x1, -.86, .3, x2, .86, .52, .03, NUIT, 4, bosse=.004, pas=.16)
        filet(o, -.22, .4, -.22, 1.9, .935); filet(o, .1, .74, 1.9, .74, .94, .05, "LigneAltea"); filet(o, -.42, 1.0, -.3, 1.0, .945, .018, "Etain"); retro(o, -1.12, .93, 1.12, NUIT); roues(o, (-1.35, 1.35), .92, .31)
        for s, t in ((1, 180), (-1, 0)): peint(o, .85, s * .9, t, 1.36, lambda d: (logo_(d, -.62, .02, 4.6, "AlteaNuit"), d.texte("ALTÉA", .14, .05, 0, .27, "AlteaNuit", "Z"), d.texte("s'en occupe.", .14, -.17, 0, .105, "AlteaBleu", "Z")), .034)
        plaque(o, -2.18, .42, "BH 012 AL"); plaque(o, 2.16, .42, "BH 012 AL", False)
    else:  # B : le vieux fourgon en tôle ondulée, repeint
        S = [(-2.1, .8, .34, 1.06, .72, 1.72), (-1.96, .9, .29, 1.1, .82, 1.93), (-1.75, .925, .28, 1.12, .85, 2.02), (1.95, .93, .28, 1.12, .86, 2.03), (2.1, .9, .3, 1.1, .82, 1.95)]
        carrosse(o, S, [(-1.7, -.95)], [], lambda j, x: BLEUD if j < 3 else BLC, 7, .2)
        for s in (-1, 1):
            a, c = sorted((s * .05, s * .68)); mou(o, -2.125, a, 1.18, -2.06, c, 1.62, .02, VER, 4, bosse=.002, pas=.16); phare(o, -2.1, s * .58, .78, .1)
            for k in range(15): x = -.72 + k * .185; a, c = sorted((s * .9, s * .953)); mou(o, x, a, .7 if .85 < x < 1.72 else .5, x + .075, c, 1.08, .012, BLEUD, k, bosse=.002, pas=.2)
            mou(o, 2.06, s * .74 - .05, .8, 2.12, s * .74 + .05, .95, .01, trio("RougeEmail"), 4, bosse=.002, pas=.08)
        for k in range(6): o.boite(-2.115, -.36, .62 + k * .065, -2.08, .36, .65 + k * .065, "Etain", .003)
        for x1, x2 in ((-2.2, -2.04), (2.04, 2.16)): mou(o, x1, -.86, .34, x2, .86, .46, .03, trio("Etain"), 4, bosse=.006, pas=.16)
        filet(o, -.84, .4, -.84, 1.9, .935); filet(o, -.8, 1.12, 2.0, 1.12, .93, .035, "Etain"); retro(o, -1.72, .92, 1.15, FER); roues(o, (-1.4, 1.3), .92, .31, "AlteaBlanc")
        for s, t in ((1, 180), (-1, 0)): peint(o, .65, s * .895, t, 1.5, lambda d: (logo_(d, -.68, 0, 4.6, "AlteaNuit"), d.texte("ALTÉA", .14, .05, 0, .27, "AlteaNuit", "Z"), d.texte("s'en occupe.", .14, -.17, 0, .105, "AlteaBleu", "Z")), .03)
        for x in (-.6, .3, 1.2): tuyau(o, [(x, -.7, 2.0), (x, -.7, 2.12), (x, .7, 2.12), (x, .7, 2.0)], .014, FER, 2, 5)
        for y in (-.25, .2): mou(o, -1.0, y - .025, 2.135, 1.6, y + .025, 2.19, .006, trio("Etain"), 3, bosse=.002, pas=.3)
        for k in range(8): cyl(o, -.85 + k * .32, -.25, .2, 2.163, .015, trio("Etain"), 3, 6)
        plaque(o, -2.2, .4, "BH 012 AL"); plaque(o, 2.16, .4, "BH 012 AL", False)

def reverbere(o, b=False):
    """La tête éclaire vers +Y, à 4,1 m."""
    if not b:  # A : le mât d'Altéa
        mou(o, -.13, -.13, 0, .13, .13, .5, .02, NUIT, 2, bosse=.004, pas=.12); mou(o, -.07, -.07, .48, .07, .07, 4.2, .015, NUIT, 3, bosse=.003, pas=.25); mou(o, -.075, -.075, .52, .075, .075, .56, .004, ("LigneAltea",) * 3, 3, bosse=0, pas=.1)
        mou(o, -.09, -.12, 4.13, .09, .68, 4.23, .02, NUIT, 4, bosse=.003, pas=.14); mou(o, -.07, .16, 4.115, .07, .62, 4.14, .004, ("LampeClaire",) * 3, 5, bosse=0, pas=.2)
        for t in (0, 90, -90): sur(o, lambda d: logo_(d, 0, 0, 1.9, "AlteaBlanc"), TR(0, 0, .28) @ R3(t + 180) @ TR(0, -.134, 0) @ MURM)
    else:  # B : l'ancien, en fonte, avec sa lanterne
        F = trio("Fonte"); G_ = ("MetalFonce", "Fonte", "MetalFonceClr"); tourne(o, [(0, .0005), (0, .19), (.1, .19), (.14, .14), (.45, .12), (.5, .15), (.55, .15), (.6, .08), (1.4, .068), (1.45, .09), (1.5, .09), (1.55, .062), (3.7, .048), (3.74, .075), (3.8, .075), (3.86, .04), (4.2, .035), (4.22, .0005)], G_, 3, .03, 10)
        tuyau(o, [(0, 0, 4.12), (0, .1, 4.34), (0, .3, 4.42), (0, .45, 4.36), (0, .47, 4.24)], .02, G_, 3, 6); tuyau(o, [(0, .03, 3.85), (0, .14, 3.9), (0, .2, 4.05), (0, .14, 4.18), (0, .07, 4.12)], .012, G_, 3, 5)
        sur(o, lambda d: (tourne(d, [(-.36, .0005), (-.36, .09), (-.33, .1), (-.31, .09)], G_, 3, 0, 6), tourne(d, [(-.31, .085), (-.05, .15)], ("LampeClaire", "LampeOmbre", "LampeClaire"), 3, 0, 6), tourne(d, [(-.05, .2), (.03, .13), (.07, .05), (.13, .03), (.14, .0005)], G_, 3, .02, 6), tourne(d, [(-.049, .0005), (-.05, .2)], G_, 3, 0, 6)), TR(0, .47, 4.13))
        for k in range(6): a = math.pi / 3 * k; tuyau(o, [(.09 * math.cos(a), .47 + .09 * math.sin(a), 3.82), (.155 * math.cos(a), .47 + .155 * math.sin(a), 4.08)], .008, G_, 3, 4)

def bac(o, x, tons, couv, sig, g):
    """Poubelle à roulettes, ouverte vers -Y."""
    loft(o, [(.06, .2, .24), (.1, .22, .26), (.92, .275, .33)], tons, g, .006, .05, .12, haut=False) if False else sur(o, lambda d: loft(d, [(.06, .2, .24), (.1, .22, .26), (.92, .275, .33)], tons, g, .006, .05, .12), TR(x, 0))
    mou(o, x - .295, -.37, .91, x + .295, .35, .98, .025, couv, g, bosse=.005, pas=.11); mou(o, x - .24, .3, .96, x + .24, .37, 1.03, .015, couv, g + 1, bosse=.003, pas=.1)
    for s in (-1, 1): sur(o, lambda d: tourne(d, [(-.03, .0005), (-.03, .095), (.03, .095), (.03, .0005)], NOIR, 3, .01, 12), TR(x + s * .22, .27, .1) @ R3(90, "Y"))
    sur(o, sig, TR(x, -.318, .6) @ R3(5, "X") @ MURM)
def sac(o, x, y, r, g, z=0):
    n = 11; sur(o, lambda d: (tourne(d, [(0, .0005), (0, r * .75), (r * .3, r), (r * .8, r * .93), (r * 1.25, r * .5), (r * 1.4, r * .13), (r * 1.55, r * .24), (r * 1.6, .0005)], ("PlastiqueNoir", "Fonte", "FonteClr"), g, .3, n), tourne(d, [(r * 1.37, r * .16), (r * 1.43, r * .16)], trio("AfficheOrange"), g, .02, 8)), TR(x, y, z, 40 * g))
def signe_(s): return lambda d: (fo(d, R4(-.14, -.15, .14, .15), BLC, 0, .1, 2), logo_(d, 0, .045, 1.9, "AlteaNuit", .002), d.texte(s, 0, -.105, .002, .052, "AlteaNuit", "Z"))
def poubelles(o, b=False):
    if not b:  # A : trois bacs d'Altéa, bien rangés
        for x, c, s, g in ((-.62, BLEUD, "VERRE", 2), (0, ("NoteJaune", "NoteJauneOmb", "NoteJaune"), "PAPIER", 5), (.62, BLC, "RESTE", 8)): bac(o, x, NUIT, c, signe_(s), g)
    else:  # B : le vieux conteneur qui déborde
        T = trio("VertSauge"); sur(o, lambda d: loft(d, [(.14, .5, .28), (.2, .56, .33), (.8, .64, .4), (.84, .67, .42), (.88, .67, .42)], T, 3, .014, .05, .12), TR(-.28, 0))
        for k in range(5): x = -.76 + k * .24; mou(o, x - .025, -.42, .24, x + .025, -.36, .8, .01, T, k, bosse=.004, pas=.12)
        mou(o, -.95, -.06, .9, .39, .44, .95, .015, T, 6, bosse=.01, pas=.12, tourne=14, axe="X"); sac(o, -.55, -.16, .19, 2, .84); sac(o, -.12, -.17, .17, 5, .85); sac(o, .62, -.12, .25, 3); sac(o, .8, .2, .2, 7)
        for x in (-.76, .2):
            for y in (-.24, .24): cyl(o, x, y - .025, y + .025, .075, .075, NOIR, 2, 10)
        mou(o, .42, .1, 0, .72, .42, .34, .006, trio("Carton"), 3, bosse=.006, pas=.1, tourne=8)

def velo(o, x, y, tons):
    """Vélo appuyé, vu de côté (longueur selon X)."""
    A, B, P, T, G = Vector((-.5, 0, .33)), Vector((.5, 0, .33)), Vector((.05, 0, .3)), Vector((.17, 0, .78)), Vector((-.35, 0, .82)); d = Objet("v")
    for c in (A, B):
        an = [(c.x + .31 * math.cos(6.2832 * k / 20), 0, c.z + .31 * math.sin(6.2832 * k / 20)) for k in range(21)]; tuyau(d, an, .017, trio("PlastiqueNoir"), 2, 5)
        for k in range(5): a = math.pi * k / 5; tuyau(d, [(c.x - .3 * math.cos(a), 0, c.z - .3 * math.sin(a)), (c.x + .3 * math.cos(a), 0, c.z + .3 * math.sin(a))], .0035, trio("Etain"), 2, 3)
    for p, q in ((G, P), (P, T), (G, T), (P, B), (T, B), (G, A)): tuyau(d, [tuple(p), tuple(q)], .017, tons, 3, 6)
    tuyau(d, [tuple(T), (.2, 0, .9)], .012, trio("Etain"), 2, 5); mou(d, .08, -.06, .89, .34, .06, .94, .02, trio("CuirClair"), 3, bosse=.004, pas=.06); tuyau(d, [tuple(G), (-.38, 0, .95)], .013, trio("Etain"), 2, 5); tuyau(d, [(-.3, -.27, .97), (-.4, -.2, .97), (-.38, 0, .95), (-.4, .2, .97), (-.3, .27, .97)], .013, trio("Etain"), 2, 5)
    cyl(d, .05, -.03, -.015, .3, .08, trio("Etain"), 2, 10); mou(d, -.7, -.14, .74, -.44, .14, .93, .01, trio("CartonClair"), 4, bosse=.006, pas=.06); pose_(o, d, TR(x, y, 0) @ R3(-7, "X"))
def fleurs(o, x1, x2, y, z, n, g, M=("OrangePlastiqueClair", "PetalePale", "NoteJaune")):
    al = random.Random(g)
    for k in range(n):
        x = x1 + (x2 - x1) * (k + .5) / n; Y_ = y + al.uniform(-.07, .07)
        for q in range(5): a = al.uniform(0, 6.28); feuille_p(o, Vector((x, Y_, z)), Vector((math.cos(a) * .6, math.sin(a) * .6, 1)), al.uniform(.16, .3), .035, .08, trio("FeuilleOlive"), g + q)
        if k % 2 == 0: h = al.uniform(.24, .36); tuyau(o, [(x, Y_, z), (x + .02, Y_, z + h)], .005, trio("FeuilleOlive"), 2, 4); m = M[k // 2 % 3]; sur(o, lambda d: tourne(d, [(0, .008), (.03, .05), (.045, .035), (.035, .0005)], (m,) * 3, k, .25, 9), TR(x + .02, Y_, z + h))
def jardiniere(o, x, l, y):
    for k in range(3): planche(o, x - l / 2, y - .2, .05 + k * .125, x + l / 2, y - .17, .165 + k * .125, "BoisClair", k, tourne_=(-1, .6, 0)[k]); planche(o, x - l / 2, y + .17, .05 + k * .125, x + l / 2, y + .2, .165 + k * .125, "BoisClair", k + 5)
    for s in (-1, 1): mou(o, x + s * (l / 2 - .02) - .02, y - .21, 0, x + s * (l / 2 - .02) + .02, y + .21, .44, .006, bois(trio("BoisFonce"), 3), 3, bosse=.002, pas=.12)
    o.boite(x - l / 2 + .03, y - .17, .3, x + l / 2 - .03, y + .17, .37, "Terreau", .01); fleurs(o, x - l / 2 + .08, x + l / 2 - .08, y, .37, 9, 4)
def coin(o, b=False):
    """Un coin de trottoir contre le mur, à Y = 0, longueur 3,4 m."""
    if not b:  # A : la vie des habitants
        jardiniere(o, -1.0, 1.15, -.24); velo(o, .45, -.17, trio("AfficheOrange"))
        mou(o, 1.16, -.05, .95, 1.84, 0, 1.75, .01, bois(trio("BoisClair"), 4), 4, bosse=.003, pas=.14); mou(o, 1.2, -.056, .99, 1.8, -.04, 1.71, .002, trio("Liege"), 4, bosse=.001, pas=.1)
        for x, z, w, h, m, t, g in ((1.36, 1.5, .24, .3, "PhotoCreme", -4, 3), (1.63, 1.53, .22, .22, "NoteJaune", 5, 5), (1.36, 1.17, .22, .22, "AfficheOrange", 3, 7), (1.62, 1.2, .24, .32, "Papier", -3, 9)):
            sur(o, lambda d: (fo(d, R4(-w / 2, -h / 2, w / 2, h / 2), (m,) * 3, 0, .1, g), [d.boite(-w * .34, h * (.3 - .16 * k) - .006, .001, w * (.34 - .12 * ((k + g) % 3)), h * (.3 - .16 * k) + .006, .002, "AlteaNuit", 0) for k in range(4)], sur(d, lambda e: tourne(e, [(0, .012), (.012, .008), (.013, .0005)], trio("RougeEmail"), 2, 0, 7), TR(0, h * .44, .001))), TR(x, -.058, z) @ R3(t, "Y") @ MURM)
        jardiniere(o, 1.68, .7, -.24)
    else:  # B : le mobilier propre d'Altéa
        for x in (-1.15, -.05): mou(o, x - .04, -.55, 0, x + .04, -.1, .42, .01, NUIT, 3, bosse=.003, pas=.12)
        for k in range(4): mou(o, -1.35, -.56 + k * .115, .42, .15, -.46 + k * .115, .46, .01, BLEUD, k, bosse=.003, pas=.16)
        for k in range(2): mou(o, -1.35, -.09, .58 + k * .14, .15, -.05, .69 + k * .14, .01, BLEUD, k + 5, bosse=.003, pas=.16)
        for x in (-1.15, -.05): mou(o, x - .025, -.1, .4, x + .025, -.03, .84, .008, NUIT, 4, bosse=.002, pas=.12)
        mou(o, .5, -.22, 0, 1.2, -.08, 1.95, .02, NUIT, 5, bosse=.003, pas=.18); peint(o, .85, -.22, 0, 1.2, lambda d: (fo(d, R4(-.29, -.62, .29, .66), BLCD, 0, .2, 2), logo_(d, 0, .4, 4.4, "AlteaNuit", .002), d.texte("TOUT VA", 0, .07, .002, .08, "AlteaNuit", "Z"), d.texte("BIEN", 0, -.06, .002, .08, "AlteaNuit", "Z"), immeubles_(d)), .004); mou(o, .53, -.235, 1.89, 1.17, -.215, 1.92, .003, ("NeonFroid",) * 3, 5, bosse=0, pas=.3)
        mou(o, 1.45, -.27, 0, 1.63, -.09, .8, .02, NUIT, 6, bosse=.003, pas=.12); mou(o, 1.442, -.278, .66, 1.638, -.082, .71, .003, ("LigneAltea",) * 3, 6, bosse=0, pas=.2)
def immeubles_(d):
    al = random.Random(4); x = -.29
    while x < .28: w = min(al.uniform(.06, .12), .29 - x); h = al.uniform(.1, .36); fo(d, R4(x, -.62, x + w, -.62 + h), trio(al.choice(("AlteaBleu", "AlteaNuit", "AlteaPale"))), .002, .2, 3); x += w

def garee(o, S, w, cotes, dessus, C, H=None, xr=(-1.5, 1.5), portes=(), poign=(), bm=1.0, plaque_="BH 000", rond=True, jante="Etain", pc=("Etain", "Etain"), zf=.7, wr=.5, arr=True):
    """Voiture garée, avant vers -X. C : bas de caisse ; H : habitacle, s'il a une autre couleur."""
    H = H or C; g = len(plaque_) + int(w * 100); a, z = S[0][0], S[-1][0]; carrosse(o, S, cotes, dessus, lambda j, x: C if j < 3 or (H is not C and x < dessus[0][0]) else H, g, .19)
    for s in (-1, 1):
        if rond: phare(o, a - .005, s * wr, zf, .085, True, pc[0])
        else: mou(o, a - .035, s * wr - .13, zf - .055, a + .1, s * wr + .13, zf + .055, .012, ("LampeOmbre", "LampeClaire", "LampeClaire"), 4, bosse=.002, pas=.08)
        if arr: mou(o, z - .08, s * wr - .1, zf - .05, z + .03, s * wr + .1, zf + .07, .012, trio("RougeEmail"), 4, bosse=.002, pas=.08)
    for x1, x2 in ((a - .1, a + .06), (z - .06, z + .1)): mou(o, x1, -w + .04, .34, x2, w - .04, .48, .03, trio(pc[1]), 4, bosse=.004, pas=.15)
    for k in range(3): o.boite(a - .02, -.3, zf - .05 + k * .045, a + .05, .3, zf - .03 + k * .045, "PlastiqueNoir", 0)
    for x in portes: filet(o, x, .36, x, .94, w + .005)
    for x in poign: filet(o, x, .82, x + .12, .83, w + .008, .016, "Etain")
    retro(o, cotes[0][0] + .1, w, .98, trio(pc[1])); roues(o, xr, w - .015, .3, jante); plaque(o, a - .1, .41, plaque_); plaque(o, z + .1, .41, plaque_, False)
def en(o, x, f): d = Objet("v"); f(d); pose_(o, d, TR(x, 0, 0))
def bennes(o, tons, bois_):
    """Benne ouverte derrière la cabine : X 0,3 à 2,3."""
    for y in (-.9, .84): mou(o, .3, y, .62, 2.28, y + .06, 1.08, .012, tons, 3, bosse=.004, pas=.2)
    for x in (.3, 2.22): mou(o, x, -.88, .62, x + .06, .88, 1.08, .012, tons, 4, bosse=.004, pas=.2)
    mou(o, .32, -.86, .6, 2.26, .86, .67, .01, bois_, 5, bosse=.004, pas=.25)
def voitures(o, b=False, seule=None):
    """Les trois autres voitures : break, berline, à benne. Une tous les 5,3 m."""
    BR = [(-2.2, .72, .34, .7, .6, .74), (-2.1, .84, .28, .84, .7, .88), (-1.0, .865, .26, .93, .74, .98), (-.35, .87, .26, .95, .67, 1.4), (1.7, .87, .26, .95, .68, 1.42), (2.1, .84, .27, .92, .7, 1.02), (2.2, .76, .33, .84, .66, .9)]
    BE = [(-2.2, .78, .34, .68, .66, .71), (-2.08, .88, .27, .8, .74, .83), (-.95, .89, .25, .88, .78, .92), (-.3, .895, .25, .9, .66, 1.33), (.85, .895, .25, .91, .66, 1.34), (1.4, .89, .25, .92, .78, .97), (2.1, .87, .27, .88, .74, .92), (2.2, .78, .34, .78, .68, .82)]
    BN = [(-2.2, .82, .4, .98, .72, 1.02), (-2.08, .92, .32, 1.05, .78, 1.1), (-1.35, .94, .3, 1.1, .82, 1.14), (-1.0, .945, .3, 1.12, .78, 1.7), (.1, .945, .3, 1.12, .78, 1.75), (.28, .93, .3, 1.1, .76, 1.68), (.34, .9, .3, .62, .8, .64), (2.2, .88, .34, .62, .8, .64)]
    V = [(-.6, .2), (.3, 1.0), (1.1, 1.62)]; VB = [(-.55, .25), (.35, 1.0)]; VN = [(-1.1, -.1)]
    if not b:  # A : vieilles voitures rondes, couleurs passées, chacune avec sa vie
        def f1(d):
            garee(d, BR, .865, V, [(-.95, -.35), (1.72, 2.05)], trio("VertSauge"), xr=(-1.42, 1.4), portes=(-.62, .25, 1.05), poign=(.05, .85), plaque_="BH 731 KM", zf=.63)
            for s in (-1, 1): a, c = sorted((s * .86, s * .892)); mou(d, -.55, a, .5, 1.02, c, .74, .006, bois(trio("BoisFonce"), 4), 4, bosse=.002, pas=.3)
        def f2(d): garee(d, BE, .89, VB, [(-.92, -.32), (.87, 1.36)], trio("LivrePrune"), xr=(-1.4, 1.42), portes=(-.58, .3, 1.05), poign=(.08, .84), plaque_="BH 418 RD", zf=.6, jante="AlteaBlanc")
        def f3(d):
            garee(d, BN, .94, VN, [(-1.33, -1.0)], ("CremeEmail", "PapierOmbre", "CremeEmail"), xr=(-1.4, 1.35), portes=(-1.12, .02), poign=(-.2,), plaque_="BH 096 TZ", zf=.8, arr=False); bennes(d, ("CremeEmail", "PapierOmbre", "CremeEmail"), bois(trio("BoisFonce"), 2))
            for k in range(4): planche(d, .4, -.7 + k * .17, .7 + .03 * (k % 2), 2.5, -.56 + k * .17, .75 + .03 * (k % 2), "BoisClair", k, tourne_=(-1, 1, 0, -1)[k])
            for x, y, g in ((.75, .35, 3), (1.35, .4, 6)): mou(d, x - .24, y - .22, .67, x + .24, y + .22, 1.12, .012, trio("Carton"), g, bosse=.006, pas=.12, tourne=5 * g - 20)
            for s in (-1, 1): mou(d, 2.27, s * .78 - .05, .7, 2.31, s * .78 + .05, .9, .008, trio("RougeEmail"), 4, bosse=.002, pas=.08)
    else:  # B : voitures plus récentes, anguleuses, couleurs froides
        an = lambda S, k: [(x, w, b_, c, wr + k * .02, h) for x, w, b_, c, wr, h in S]
        def f1(d):
            garee(d, an(BR, 2), .865, V, [(-.95, -.35)], trio("PhotoBleue"), xr=(-1.42, 1.4), portes=(-.62, .25, 1.05), poign=(.05, .85), plaque_="BH 731 KM", zf=.63, rond=False, pc=("Etain", "PlastiqueNoir") if False else ("Etain", "MetalFonce"))
            for y in (-.56, .56): tuyau(d, [(-.2, y, 1.43), (-.1, y, 1.5), (1.4, y, 1.51), (1.55, y, 1.44)], .016, FER, 2, 5)
        def f2(d): garee(d, an(BE, 1), .89, VB, [(-.92, -.32), (.87, 1.36)], trio("MetalFonce"), xr=(-1.4, 1.42), portes=(-.58, .3, 1.05), poign=(.08, .84), plaque_="BH 418 RD", zf=.6, rond=False)
        def f3(d):
            garee(d, an(BN, 1), .94, VN, [(-1.33, -1.0)], ("CarreauClair", "CarreauClairOmb", "CarreauClair"), xr=(-1.4, 1.35), portes=(-1.12, .02), poign=(-.2,), plaque_="BH 096 TZ", zf=.8, rond=False, arr=False, pc=("Etain", "MetalFonce")); bennes(d, ("CarreauClair", "CarreauClairOmb", "CarreauClair"), FER)
            mou(d, .34, -.86, 1.0, 2.24, .86, 1.2, .06, trio("CouetteBleue") if False else ("CouetteBleue", "BleuSombre", "CouetteBleue"), 5, bosse=.05, pas=.22)
            for x in (.8, 1.35, 1.9): tuyau(d, [(x, -.93, .95), (x, -.8, 1.215), (x, .0, 1.25), (x, .8, 1.215), (x, .93, .95)], .01, trio("Etain"), 2, 4)
            for s in (-1, 1): mou(d, 2.27, s * .78 - .05, .7, 2.31, s * .78 + .05, .9, .008, trio("RougeEmail"), 4, bosse=.002, pas=.08)
    if seule is not None: return (f1, f2, f3)[seule](o)
    en(o, -5.3, f1); en(o, 0, f2); en(o, 5.3, f3)

def cadenas(o, x, y, z):
    """Gros cadenas rouge : fermé."""
    mou(o, x - .075, y - .03, z - .07, x + .075, y + .035, z + .06, .015, trio("RougeEmail"), 3, bosse=.002, pas=.05); tuyau(o, [(x - .045, y, z + .05), (x - .045, y, z + .11), (x, y, z + .145), (x + .045, y, z + .11), (x + .045, y, z + .05)], .012, trio("Etain"), 2, 6); o.boite(x - .008, y + .034, z - .035, x + .008, y + .04, z + .01, "PlastiqueNoir", 0)
def cloture(o, b=False):
    """Portail fermé X -4,25 à -1,35 et mur X -1,35 à 4,25, sur Y = 0. La cour, donc le joueur, est du côté +Y."""
    if not b:  # A : Altéa
        mou(o, -1.35, -.17, 0, 4.25, .17, 2.5, .02, BLCD, 3, bosse=.008, pas=.4); mou(o, -1.35, -.19, 0, 4.25, .19, .3, .015, NUIT, 4, bosse=.004, pas=.35); mou(o, -1.38, -.2, 2.48, 4.25, .2, 2.6, .015, NUIT, 5, bosse=.004, pas=.35)
        mou(o, -1.3, .165, 2.36, 4.2, .19, 2.4, .003, ("LigneAltea",) * 3, 5, bosse=0, pas=.8)
        for x in (.5, 2.4): mou(o, x - .012, .16, .32, x + .012, .178, 2.34, .002, trio("AlteaBleu"), 5, bosse=0, pas=.5)
        for x in (-4.19, -1.47): mou(o, x - .06, -.1, 0, x + .06, .1, 2.2, .012, NUIT, 6, bosse=.003, pas=.25)
        for x1, x2 in ((-4.11, -2.85), (-2.81, -1.55)):
            for x in (x1, x2 - .06): mou(o, x, -.035, .08, x + .06, .035, 2.12, .008, NUIT, 7, bosse=.002, pas=.3)
            for k in range(11): mou(o, x1 + .04, -.02, .12 + k * .182, x2 - .04, .02, .265 + k * .182, .006, NUIT if k not in (5, 6) else BLEUD, k, bosse=.003, pas=.25)
        cadenas(o, -2.83, .07, 1.05)
    else:  # B : l'ancienne cour
        mou(o, -1.33, -.13, 0, 4.25, .13, 2.45, .01, trio("BetonSombreJoint") if False else ("BetonSombreJoint", "BetonSombre", "BetonSombreJoint"), 3, bosse=.004, pas=.4); al = random.Random(5)
        for k in range(15):
            z = .02 + k * .161; x = -1.33 - (k % 2) * .2
            while x < 4.25:
                a, c = max(x, -1.33), min(x + .39, 4.25); x += .41
                if c - a > .05 and al.random() > .04: t = trio(al.choice(("TerreCuite", "TerreCuite", "PorteEntree", "BoisRadio"))) if False else trio(al.choice(("TerreCuite", "TerreCuite", "RoseSec"))); o.boite(a, -.15, z, c, .15 + al.uniform(0, .014), z + .145, t[al.randrange(3)], .006)
        for k in range(8): x = -1.35 + k * .7; mou(o, x, -.21, 2.43, x + .69, .21, 2.58, .02, ("BetonClair", "BetonJoint", "BetonClair"), k, bosse=.008, pas=.16)
        for k in range(70): x = 4.2 - abs(al.gauss(0, .75)); z = 2.6 - abs(al.gauss(0, .65)); feuille_p(o, Vector((x, .165, z)), Vector((al.uniform(-.7, .7), .5, al.uniform(-.8, .3))), al.uniform(.12, .2), .05, .5, trio(al.choice(("Feuille2", "FeuilleOlive"))) if True else None, k)
        F = ("MetalFonce", "MetalFonceOmb", "MetalFonce")
        for x in (-4.19, -1.47): mou(o, x - .06, -.08, 0, x + .06, .08, 2.2, .012, F, 6, bosse=.004, pas=.25); sur(o, lambda d: tourne(d, [(0, .06), (.05, .075), (.1, .05), (.12, .0005)], F, 3, .03, 9), TR(x, 0, 2.2))
        for x1, x2 in ((-4.11, -2.85), (-2.81, -1.55)):
            for z in (.18, 1.05, 1.85): mou(o, x1, -.02, z, x2, .02, z + .05, .005, F, 7, bosse=.002, pas=.3)
            for k in range(9): x = x1 + .02 + k * (x2 - x1 - .04) / 8; h = 1.95 + .15 * math.sin(math.pi * (k / 8 if x1 < -3 else 1 - k / 8) / 2); tuyau(o, [(x, 0, .08), (x, 0, h)], .013, F, k, 6); sur(o, lambda d: tourne(d, [(0, .012), (.02, .028), (.1, .0005)], F, 3, 0, 5), TR(x, 0, h))
        for k in range(9): a = -.24 + .06 * k; sur(o, lambda d: tuyau(d, [(.028 * math.cos(q * 1.0472), 0, .018 * math.sin(q * 1.0472)) for q in range(7)], .006, trio("Etain"), k, 4), TR(-2.83 + a, .045, 1.17 - .06 * math.cos(a * 6)) @ R3(90 * (k % 2), "X"))
        cadenas(o, -2.83, .07, 1.0)
