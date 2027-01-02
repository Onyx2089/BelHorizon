"""Le hall de la galerie (plan B, X 9-14, Y 0-5, Y = le Z du plan), entre la rue et la place. Z la hauteur.
Le sol est la même cuvette : il descend vers la place. Murs, portes et lampes sont droits.
A : le vestibule (pierre, voûte, porte à deux battants). B : le tambour (bois, laiton, porte tournante).
Rien pour se cacher : le plan n'y prévoit pas de cachette. Tout est mince, contre les murs."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "place"))
import place as P_
from place import *
HALL = (9.0, 0.0, 14.0, 5.15); X1, X2 = 9.15, 14.0; PLAF = 2.62
TROUS = {0: ((10.6, 12.4, 2.0),), 1: ((9.8, 13.2, 1.55),), 2: ((1.4, 2.6, 1.7),), 3: ((1.4, 2.6, 1.7),)}
couleur("TapisRouge", "#8f3a36")
FACES = ("+Y", "-Y", "+X", "-X")
def W(k, u, d, h): return Vector(((u, d, h), (u, 5 - d, h), (X1 + d, u, h), (X2 - d, u, h))[k])
def B2(o, k, u1, u2, d1, d2, z1, z2, m, bi=.006):
    if u2 - u1 < .01: return
    a, b = W(k, u1, d1, z1), W(k, u2, d2, z2); o.boite(min(a.x, b.x), min(a.y, b.y), z1, max(a.x, b.x), max(a.y, b.y), z2, m, bi)
def morceaux_(k):
    a, b = (X1, X2) if k < 2 else (0, 5); r = []; p = a
    for u1, u2, h in TROUS[k]: r.append((p, u1)); p = u2
    return r + [(p, b)]
def ecrit(o, k, t, u, d, z, h, m): p = W(k, u, d, z); o.texte(t, p.x, p.y, p.z, h, m, FACES[k])
def porte_boutique(o, B=True):
    """La porte de chez Hélène, ouverte contre le mur du hall : le plan prévoit un passage. Elle est droite, le jour dessous s'agrandit."""
    z = s(9.2, 2.6) + .012; x = X1 + .085; o.boite(x, 2.62, z, x + .045, 3.84, 1.72, "BoisFonce", .006)
    for a, b, c, d in ((2.77, 3.17, z + .15, .4), (3.29, 3.69, z + .15, .4), (2.77, 3.17, .55, 1.5), (3.29, 3.69, .55, 1.5)): o.boite(x + .045, a, c, x + .06, b, d, "BoisFonceClr", .012)
    o.boite(x + .045, 3.7, .42, x + .095, 3.74, .58, "Laiton", .006)
def commun(o, B, cafe=False):
    # derrière la porte du café : du noir, tant que le café n'est pas posé
    for a in () if cafe else ((14.86, 1.0, -1.4, 14.9, 3.0, 2.0), (14, .98, -1.4, 14.9, 1.0, 2.0), (14, 3.0, -1.4, 14.9, 3.02, 2.0), (14, 1, 1.9, 14.9, 3, 1.94), (14, 1, -1.4, 14.9, 3, s(14.5, 2) - .02)): o.boite(*a, "VilleSol", 0)
    # épaisseur du mur vers la boutique
    for a in ((9.0, 1.3, -1.2, X1, 1.4, 1.8), (9.0, 2.6, -1.2, X1, 2.7, 1.8), (9.0, 1.3, 1.7, X1, 2.7, 1.8)): o.boite(*a, "BoisFonce", .004)
    # la rue, la nuit
    z = s(11.5, 0) - .02; o.boite(6, -9, z - .1, 17, -.12, z, "VilleSol", 0); o.boite(4, -9.1, z, 19, -9, 7, "VilleMur" if "VilleMur" in matieres else "VilleSol", 0)
    for x, h, m in ((7.6, 1.2, "LampePapier"), (9.4, 3.6, "VilleVitre"), (10.7, 1.2, "VilleVitre"), (12.3, 3.6, "LampePapier"), (13.6, 1.2, "LampePapier"), (15.2, 3.6, "VilleVitre")): o.boite(x, -9, h, x + .8, -8.96, h + 1.2, m, 0)
    o.tube([(12.6, -4, z), (12.6, -4, 3.0)], .05, "FerNuit", 6); couche(o, TR(12.6, -4, 3.0), [(0, .06), (.3, .16), (.42, .03), (.42, .001)], ("LampeClaire",) * 3, 1, 0, 6)
def annuaire(o, k, u, z, fond, mots_, cadre):
    """Les boutiques, et l'heure de fermeture que Moka connaît."""
    B2(o, k, u - .42, u + .42, 0, .03, z - .56, z + .56, cadre, .012); B2(o, k, u - .37, u + .37, .03, .036, z - .51, z + .51, fond, 0)
    for i, t in enumerate(("FLEURS", "CAFÉ", "JOUETS", "LIVRES")): ecrit(o, k, t, u, .038, z + .37 - i * .17, .105, mots_)
    B2(o, k, u - .3, u + .3, .036, .039, z - .265, z - .255, mots_, 0); ecrit(o, k, "9 H - 19 H", u, .038, z - .38, .095, mots_)
def bac_(o, x, y, B, g): P_.bac(o, x, y, B, g)

# ---------- A : le vestibule ----------
def voute(x):
    """Voûte basse : naissance à 2,0 m contre les murs, 2,6 m au milieu."""
    c, r = (X1 + X2) / 2, (X2 - X1) / 2; return 1.98 + .62 * math.sqrt(max(0, 1 - ((x - c) / r) ** 2))
def hall_a(o):
    T3 = trio("PierreParis3")
    for k in range(4):
        for u1, u2 in morceaux_(k):
            paroi(o, lambda u, h: W(k, u, 0, h), u1, u2, -1.2, PLAF if k < 2 else 2.0, T3, .45, k * 3 + 20); B2(o, k, u1, u2, 0, .05, -1.2, .12, "PierreParis2", .004); B2(o, k, u1, u2, 0, .07, .12, .18, "PierreParis3Clr", .008)
        for u1, u2, h in TROUS[k]:
            paroi(o, lambda u, h_: W(k, u, 0, h_), u1, u2, h, PLAF if k < 2 else 2.0, T3, .45, k + 27)
            for u in (u1 - .106, u2 - .004): B2(o, k, u, u + .11, 0, .08, -1.2, h, "PierreParis3Clr", .008)
            B2(o, k, u1 - .14, u2 + .14, 0, .09, h, h + .1, "PierreParis3Clr", .008)
        if k > 1: B2(o, k, 0, 5, 0, .12, 1.92, 2.0, "PierreParis3Clr", .02)
    n = 14; X = lambda i: (X1 + X2) / 2 - (X2 - X1) / 2 * math.cos(math.pi * i / n); grille(o, lambda i, j: Vector((X(i), 5 * j / 9, voute(X(i)))), n, 9, trio("PierreParis1"), 1.4, 31)
    for y in (.12, 1.25, 2.85, 4.88):  # arcs de pierre, posés sur des pilastres
        for i in range(n):
            a, b = X(i), X(i + 1); L = [Vector((x, yy, voute(x) - e)) for yy in (y - .09, y + .09) for x, e in ((a, .07), (b, .07), (b, -.01), (a, -.01))]; maille(o, L, [("PierreParis3Clr", (0, 1, 2, 3)), ("PierreParis3Clr", (7, 6, 5, 4)), ("PierreParis3Clr", (4, 5, 1, 0))])
        for k in (2, 3): B2(o, k, y - .1, y + .1, 0, .1, -1.2, 1.92, "PierreParis1Clr", .012)
    # porte à deux battants : bois peint en bleu, vitres, laiton
    z = s(11.5, 0) + .01
    for a, b in ((10.61, 11.495), (11.505, 12.39)):
        o.boite(a, -.05, z, b, .0, .62, "BleuEmail", .008); o.boite(a, -.05, 1.86, b, .0, 1.99, "BleuEmail", .008); [o.boite(x, -.05, .6, x + .1, .0, 1.88, "BleuEmail", .008) for x in (a, b - .1)]; o.boite(a + .13, 0, z + .16, b - .13, .016, .48, "BleuEmailClr", .014)
        for h in (1.02, 1.44): o.boite(a + .1, -.04, h, b - .1, -.01, h + .035, "BleuEmail", .004)
        c = a + .42 if a < 11 else a + .42; o.boite(c, -.04, .62, c + .035, -.01, 1.86, "BleuEmail", .004); o.boite(a, 0, z, b, .012, z + .1, "Laiton", .004)
    for x in (11.42, 11.58): o.tube([(x, .0, .66), (x, .06, .7), (x, .06, 1.0), (x, .0, 1.04)], .013, "Laiton", 6)
    o.boite(10.7, .02, 2.1, 12.3, .03, 2.44, "VitreNuit", 0); [o.boite(x, .03, 2.1, x + .03, .045, 2.44, "BleuEmail", .003) for x in (10.7, 11.09, 11.485, 11.88, 12.27)]; [o.boite(10.68, .02, h, 12.32, .05, h + .03, "BleuEmail", .003) for h in (2.09, 2.44)]
    P_.sol_ronds(o, HALL)
    annuaire(o, 3, 3.86, 1.0, "BleuSombre", "LampePapier", "PierreParis1Clr"); lanterne_plafond(o, 11.57, 2.05, "FerNuit")
    # banc de fonte et de bois, de niveau : ses pieds sont calés par une brique
    for i in range(4): o.boite(13.5 + i * .09, 3.1, -.16, 13.58 + i * .09, 4.62, -.125, "BoisFonceClr" if i % 2 else "BoisFonce", .006)
    for y in (3.2, 4.52):
        for x in (13.53, 13.82): h = s(x, y); c = .065 if y > 4 else 0; o.boite(x - .02, y - .02, h + c, x + .02, y + .02, -.16, "FerNuit", .004); c and o.boite(x - .06, y - .1, h, x + .06, y + .1, h + c, "BriqueParis", .006)
    for x, y, g in ((9.5, .42, 2), (13.62, .42, 5)): bac_(o, x, y, False, g)
def lanterne_plafond(o, x, y, m, z=1.72):
    o.tube([(x, y, PLAF - .03), (x, y, z + .42)], .01, m, 5); couche(o, TR(x, y, z), [(-.03, .001), (-.02, .08), (0, .09)], (m,) * 3, 1, 0, 6); couche(o, TR(x, y, z), [(0, .085), (.26, .15), (.26, .001)], ("LampeClaire", "LampePapier", "LampeClaire"), 1, 0, 6); couche(o, TR(x, y, z), [(.26, .17), (.36, .07), (.42, .015), (.42, .001)], (m,) * 3, 1, 0, 6)

# ---------- B : le tambour ----------
def hall_b(o):
    BR = ("BriqueParis", "BriqueParis", "BriqueParisClr"); tr0 = TROUS[0]; TROUS[0] = ((10.5, 12.5, 2.1),)
    for k in range(4):
        for u1, u2 in morceaux_(k):
            paroi(o, lambda u, h: W(k, u, 0, h), u1, u2, .9, PLAF, trio("PapierJauni"), .45, k * 3 + 40); B2(o, k, u1, u2, 0, .03, -1.2, .9, "BoisFonce", .004); n = max(1, round((u2 - u1) / .5))
            for i in range(n):
                a, b = u1 + (u2 - u1) * i / n + .05, u1 + (u2 - u1) * (i + 1) / n - .05
                B2(o, k, a, b, .03, .048, -1.15, -.28, "BoisFonceClr", .012); B2(o, k, a, b, .03, .048, -.18, .78, "BoisFonceClr", .012)
            B2(o, k, u1, u2, 0, .075, .88, .94, "BoisFonceClr", .01)
        for u1, u2, h in TROUS[k]:
            paroi(o, lambda u, h_: W(k, u, 0, h_), u1, u2, h, PLAF, trio("PapierJauni"), .45, k + 47)
            for u in (u1 - .116, u2 - .004): B2(o, k, u, u + .12, 0, .09, -1.2, h, "BoisFonce", .01)
            B2(o, k, u1 - .15, u2 + .15, 0, .1, h, h + .13, "BoisFonce", .01)
        a, b = (X1, X2) if k < 2 else (0, 5); B2(o, k, a, b, 0, .1, 2.5, PLAF, "BoisFonce", .02)
    TROUS[0] = tr0
    grille(o, lambda i, j: Vector((X1 + (X2 - X1) * i / 8, 5 * j / 8, PLAF)), 8, 8, trio("BoisClair"), 1.4, 51)
    for i in range(1, 5): x = X1 + (X2 - X1) * i / 5; o.boite(x - .05, 0, PLAF - .1, x + .05, 5, PLAF, "BoisFonce", .01)
    for y in (1.25, 2.5, 3.75): o.boite(X1, y - .05, PLAF - .088, X2, y + .05, PLAF, "BoisFonce", .01)
    # porte tournante : tambour de bois et de verre, quatre ailes
    c = Vector((11.5, 0, 0)); r = .95; z = s(11.5, .5) - .12; Q = lambda a, h, e=0: Vector((c.x + (r + e) * math.cos(a), c.y + (r + e) * math.sin(a), h)); n = 20
    for j in range(n):
        a, b = 2 * math.pi * j / n, 2 * math.pi * (j + 1) / n
        for z1, z2, e in ((2.02, 2.32, .06), (2.28, 2.36, .1)): maille(o, [Q(a, z1, e), Q(b, z1, e), Q(b, z2, e), Q(a, z2, e), Vector((c.x, c.y, z1)), Vector((c.x, c.y, z2))], [("BoisFonce" if e < .1 else "Laiton", (0, 1, 2, 3)), ("BoisFonceOmb", (4, 1, 0)), ("BoisFonce", (5, 3, 2))])
    for cote in (0, math.pi):  # deux parois courbes
        A = [cote - .62 + 1.24 * i / 6 for i in range(7)]
        for a, b in zip(A, A[1:]):
            for z1, z2 in ((z, .25), (.25, 2.04)):
                if z1 == z: maille(o, [Q(a, z1), Q(b, z1), Q(b, z2), Q(a, z2)], [("BoisFonce", (0, 1, 2, 3))]); maille(o, [Q(a, z1, -.03), Q(b, z1, -.03), Q(b, z2, -.03), Q(a, z2, -.03)], [("BoisFonceOmb", (3, 2, 1, 0))])
            o.tube([Q(a, .25), Q(b, .25)], .025, "Laiton", 5)
        for a in (A[0], A[3], A[6]): o.tube([Q(a, z), Q(a, 2.04)], .032, "BoisFonce", 6)
    for i in range(4):
        a = .42 + i * math.pi / 2; d = Objet("t"); d.boite(.03, -.02, z + .01, .88, .02, .3, "BoisFonceClr", .008); d.boite(.03, -.02, 1.86, .88, .02, 2.02, "BoisFonceClr", .008); [d.boite(x, -.02, .3, x + .08, .02, 1.86, "BoisFonceClr", .008) for x in (.03, .8)]
        d.tube([(.1, .05, .85), (.8, .05, .85)], .014, "Laiton", 6); d.boite(.03, -.024, z + .01, .88, .024, z + .1, "Laiton", .004); pose_(o, d, TR(c.x, c.y, 0) @ Matrix.Rotation(a, 4, "Z"))
    o.tube([(c.x, c.y, z), (c.x, c.y, 2.04)], .04, "Laiton", 8)
    # parquet en longueur, tapis rouge qui descend tout droit vers la place
    lit(o, "BoisSombreOmb" if "BoisSombre" in matieres else "BoisFonceOmb", R_=HALL); n = 26
    for i in range(n):
        x1, x2 = 9 + 5 * i / n, 9 + 5 * (i + 1) / n; y = -.8 * ((i * 7) % 5) / 5
        while y < 5.15:
            L = [(x1 + .004, y + .004), (x2 - .004, y + .004), (x2 - .004, y + .796), (x1 + .004, y + .796)]; dalle(o, L, ("BoisClair", "BoisClairOmb", "BoisClairClr", "BoisClair")[(i * 5 + int(y * 3)) % 4], HALL); y += .8
    m = 24
    for e, w, C in ((.012, .74, "Laiton"), (.016, .68, "TapisRouge"), (.019, .5, "TapisRougeClr"), (.022, .46, "TapisRouge")):
        L = [Vector((11.5 + sx * w, 1.02 + 4.1 * j / m, s(11.5 + sx * w, 1.02 + 4.1 * j / m) + e)) for j in range(m + 1) for sx in (-1, -.33, .33, 1)]; maille(o, L, [(C, (j * 4 + i, j * 4 + i + 1, j * 4 + i + 5, j * 4 + i + 4)) for j in range(m) for i in range(3)])
    annuaire(o, 2, 4.36, 1.42, "BoisFonceOmb", "LampePapier", "Laiton")
    # vitrine plate au mur : un vase, une tasse, un ballon et des livres, une chose par boutique
    B2(o, 3, 2.95, 4.7, 0, .24, .12, .2, "BoisFonce"); B2(o, 3, 2.95, 4.7, 0, .24, 1.7, 1.78, "BoisFonce"); B2(o, 3, 2.99, 4.66, .0, .082, .2, 1.7, "BleuSombre", 0); [B2(o, 3, u, u + .05, 0, .24, .2, 1.7, "BoisFonce") for u in (2.95, 4.65)]; B2(o, 3, 3.0, 4.65, .08, .22, .92, .95, "BoisFonceClr", .003)
    d = Objet("t"); [tulipe_vase(d, y) for y in (0,)]; pose_(o, d, Matrix.Translation(W(3, 3.3, .16, .95)))
    for u, z_, h, T in ((3.3, .2, .34, "LivreVert"), (3.36, .2, .3, "RougeEmail"), (3.42, .2, .36, "BleuEmail"), (3.48, .2, .31, "NoteJaune")): B2(o, 3, u, u + .05, .09, .22, z_, z_ + h, T, .004)
    P_.F_.couche(o, Matrix.Translation(W(3, 4.15, .215, .33)), [(-.13, .001)] + [(-.13 * math.cos(math.pi * i / 7), .13 * math.sin(math.pi * i / 7)) for i in range(1, 7)] + [(.13, .001)], trio("RougeEmail"), 1, .01, 12)
    q = Matrix.Translation(W(3, 4.15, .16, .95)); couche(o, q, [(0, .001), (0, .045), (.02, .05), (.05, .03), (.1, .06), (.2, .07), (.2, .001)], trio("CremeEmail"), 1, 0, 12)
    globe(o, 11.57, 1.85); globe(o, 11.57, 3.75)
    for x, y, g in ((9.5, .42, 2), (13.62, .42, 5)): bac_(o, x, y, True, g)
def tulipe_vase(d, g):
    couche(d, Matrix(), [(0, .001), (0, .05), (.1, .07), (.18, .04), (.18, .001)], trio("BleuEmail"), 1, .01, 10)
    for i in range(3): a = i * 2.1; e = Vector((math.cos(a) * .06, math.sin(a) * .06, 0)); d.tube([Vector((0, 0, .15)), e + Vector((0, 0, .36))], .006, "VertSauge", 4); couche(d, Matrix.Translation(e + Vector((0, 0, .36))), [(0, .001), (.03, .03), (.08, .025), (.1, .001)], trio("RougeEmail"), i, .01, 7)
def globe(o, x, y, z=1.98):
    o.tube([(x, y, PLAF - .02), (x, y, z + .13)], .012, "Laiton", 6); couche(o, TR(x, y, z), [(.1, .05), (.15, .05), (.16, .001)], ("Laiton",) * 3, 1, 0, 10); couche(o, TR(x, y, z), [(-.13, .001), (-.11, .07), (-.04, .125), (.04, .125), (.11, .06), (.11, .001)], ("LampeClaire", "LampePapier", "LampeClaire"), 1, 0, 12)

def le_hall(o, B, cafe=False): commun(o, B, cafe); (hall_b if B else hall_a)(o)
