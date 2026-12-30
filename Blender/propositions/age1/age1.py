"""Agence, accueil : panneau, banquette, plante, décor des murs. Chaque fonction a deux versions, b=False pour A. Tout regarde vers -Y."""
from rez_technique import *
NUIT, BLC, BLEU, PALE = trio("AlteaNuit"), trio("AlteaBlanc"), trio("AlteaBleu"), trio("AlteaPale")
main.LETTRES.setdefault("k", (.8, [[(.1, 1.9), (.1, 0)], [(.62, 1), (.12, .45)], [(.28, .58), (.7, 0)]]))
def cadre_(d, a, b, e, m, z=0.004):
    for q in ((-a, b - e, a, b), (-a, -b, a, -b + e), (-a, -b + e, -a + e, b - e), (a - e, -b + e, a, b - e)): fo(d, R4(*q), m, z, 0.05, 3)
def clapets(d, s, x, y, l, h, z=0.01):
    """Chiffres à clapets, comme dans une vieille gare."""
    x0 = x - (len(s) - 1) * l * 0.55
    for k, c in enumerate(s):
        u = x0 + k * l * 1.1; fo(d, R4(u - l / 2, y - h / 2, u + l / 2, y + h / 2), trio("PlastiqueNoir"), z, 0.04, k); tx(d, c, u, y, h * 0.5, "PhotoBlanc", z + 0.004); fo(d, R4(u - l / 2, y - 0.0016, u + l / 2, y + 0.0016), "MetalFonce", z + 0.006, 1)
def tour_(d, x, y1, y2, w, m, fen, z, g=0):
    fo(d, R4(x - w, y1, x + w, y2), trio(m), z, 0.05, g); n = max(2, int(w * 2 / 0.045)); p = 2 * w / n
    for i in range(n):
        for j in range(int((y2 - y1 - 0.03) / 0.055)):
            if perlin(Vector((i * 1.7 + g, j * 1.3, g + 0.5))) > -0.12: fo(d, R4(x - w + p * (i + 0.25), y2 - 0.05 - j * 0.055, x - w + p * (i + 0.75), y2 - 0.022 - j * 0.055), fen, z + 0.002, 1)

# ---------- 1. Panneau de l'accueil : 1,6 x 0,3 x 2 m, plein jusqu'au sol ----------
def face_a(d, a, b):
    bout(d, a, b, NUIT, 3); fo(d, rondf(0, b - 0.29, 0.2, n=16), PALE, 0.004, 0.05, 2); fo(d, rondf(0, b - 0.29, 0.175, n=16), NUIT, 0.006, 0.05, 2); logo(d, 0, b - 0.29, 2.6, "AlteaBlanc", 0.01)
    tx(d, "ALTÉA", 0, b - 0.61, 0.13, "AlteaBlanc"); tx(d, "Vos plaintes, notre priorité", 0, b - 0.76, 0.05, "AlteaPale")
    fo(d, R4(-a + 0.12, b - 0.845, a - 0.12, b - 0.835), "AlteaPale", 0.005, 1)
    tx(d, "Plaintes résolues ce mois-ci", 0, b - 0.93, 0.044, "AlteaBlanc"); clapets(d, "100", -0.075, b - 1.1, 0.13, 0.2); tx(d, "%", 0.23, b - 1.1, 0.12, "AlteaBlanc")
def pub_b(d, a, b):
    y1 = -b + 0.21; masse(d, R4(-a, y1, a, b), lambda p: degrade(("AlteaPale", "AlteaPale", "PhotoCiel1", "PhotoCreme"), (b - p.y) / (b - y1), p, 1, 0.14, 6), 0.002, 0.05); fo(d, rondf(0.1, y1 + 0.14, 0.13, n=14), ("PhotoLueur2", "AfficheOrange", "PhotoLueur1"), 0.004, 0.04, 2)
    for x, h, w, m in ((-0.22, 0.32, 0.065, "AlteaBleu"), (-0.07, 0.47, 0.06, "AlteaNuit"), (0.08, 0.25, 0.065, "AlteaBleu"), (0.23, 0.37, 0.06, "AlteaNuit")): tour_(d, x, y1, y1 + h, w, m, "PhotoCreme", 0.008, int(x * 40))
    fo(d, R4(-a, -b, a, y1), NUIT, 0.012, 0.05, 1); tx(d, "TOUT VA BIEN", 0, y1 - 0.065, 0.058, "AlteaBlanc"); tx(d, "Altéa s'en occupe.", 0, y1 - 0.145, 0.034, "AlteaPale")
def etapes(d, a, b):
    bout(d, a, b, BLC, 4); fo(d, R4(-a, b - 0.09, a, b), trio("AlteaBleu"), 0.003, 0.04, 2); tx(d, "SE PLAINDRE", 0, b - 0.046, 0.036, "AlteaBlanc")
    for k, s in enumerate(("Prenez un ticket", "Asseyez-vous", "Attendez", "Attendez encore")): y = b - 0.145 - k * 0.076; fo(d, rondf(-a + 0.055, y, 0.028, n=10), NUIT, 0.004, 0.02, k); tx(d, str(k + 1), -a + 0.055, y, 0.026, "AlteaBlanc"); agauche(d, s, -a + 0.105, y, 0.034, "AlteaNuit")
def horaires(d, a, b):
    bout(d, a, b, ("PapierOmbre", "PapierJauni", "Papier"), 7); tx(d, "HORAIRES", 0, b - 0.045, 0.032, "AlteaNuit"); tx(d, "Mardi, 10 h à 10 h 15", 0, b - 0.105, 0.0235, "Encre"); tx(d, "sauf travaux", 0, b - 0.15, 0.0235, "RougeEmail"); mn(d, "sauf mardi", 0.01, -b + 0.035, 0.022, "BleuSombre", 4, 4)
def zero(d, a, b):
    bout(d, a, b, trio("NoteJaune"), 9); mn(d, "Et mon", 0, 0.045, 0.024, "Encre", 3, 3); mn(d, "ascenseur ?", 0.002, -0.028, 0.022, "Encre", 5, 2)
def panneau(o, b=False):
    if not b:  # A : totem bleu nuit, lumière froide en haut, compteur à clapets
        loft(o, [(0, .79, .145), (.05, .79, .145), (.08, .77, .13)], BLC, 1, 0.003, 0.05, 0.16); loft(o, [(.08, .755, .115), (.6, .755, .115), (1.2, .755, .115), (1.86, .755, .115)], NUIT, 2, 0.003, 0.05, 0.16)
        loft(o, [(1.86, .77, .13), (1.885, .77, .13)], ("LampeFroide",) * 3, 3, 0.001, 0.05, 0.2); loft(o, [(1.885, .785, .142), (1.97, .785, .142), (2.0, .75, .115)], BLC, 4, 0.003, 0.05, 0.16)
        for s in (-1, 1): mou(o, s * .765 - 0.02, -.125, .09, s * .765 + 0.02, .125, 1.86, 0.008, metal("MetalClair", 3, .5), 5, bosse=0.002, pas=0.2)
        aumur(o, face_a, 1.36, 1.7, 0, 1.0, 0, 0, 1, -0.121); aumur(o, zero, 0.27, 0.19, 0.5, 0.36, -5, 0.014, 3, -0.128, "NoteJauneOmb")
        def dos(q): aumur(q, lambda d, a, h: (bout(d, a, h, NUIT, 5), logo(d, 0, 0.3, 4.4, "AlteaBlanc", 0.01), tx(d, "Bonne journée,", 0, -0.2, 0.075, "AlteaBlanc"), tx(d, "et à jamais !", 0, -0.33, 0.075, "AlteaPale")), 1.36, 1.7, 0, 1.0, 0, 0, 1, -0.121)
        sur(o, dos, R3(180))
    else:  # B : panneau d'affichage à cadre de métal, papiers punaisés, tôle en bas
        F = metal("MetalClair", 4, .46)
        for s in (-1, 1): mou(o, s * .77 - 0.03, -.05, .03, s * .77 + 0.03, .05, 2.0, 0.012, F, 3 + s, bosse=0.003, pas=0.14); mou(o, s * .77 - 0.03, -.15, 0, s * .77 + 0.03, .15, .05, 0.01, F, 6 + s, bosse=0.002, pas=0.1)
        for z in (.08, .72, 1.94): mou(o, -.75, -.045, z, .75, .045, z + .055, 0.01, F, int(z * 9), bosse=0.003, pas=0.14)
        mou(o, -.75, -.03, .13, .75, .03, .72, 0.004, BLEU, 5, bosse=0.004, pas=0.1); mou(o, -.75, -.03, .77, .75, .03, 1.95, 0.006, ("TapisFond", "TapisFondOmb", "TapisFondClr"), 6, bosse=0.004, pas=0.08)
        for k in range(5): z = .22 + k * .09; mou(o, -.66, -.038, z, .66, -.028, z + .03, 0.004, NUIT, k, bosse=0.002, pas=0.14)
        P = lambda a, h, m="RougeEmail": ((-a + .018, h - .018, m), (a - .018, h - .018, m))
        for t in (0, 180):
            def feuilles(q): 
                aumur(q, pub_b, .66, .96, -.37, 1.36, -1, .012, 1, -.037, punaises=((-.3, .45, "Laiton"), (.3, .45, "Laiton"))); aumur(q, etapes, .58, .45, .37, 1.65, 1.5, .014, 2, -.037, punaises=P(.29, .225))
                aumur(q, horaires, .42, .25, .3, 1.22, -2.5, .012, 4, -.037, punaises=P(.2, .125, "AfficheOrange")); aumur(q, zero, .27, .19, .5, .96, 5, .016, 6, -.037, "NoteJauneOmb", P(.1, .095, "BleuEmail"))
            sur(o, feuilles, R3(t))

# ---------- 2. Banquette : 2 m x 0,8 x 0,8 ----------
def pieds_(o, xs, m="Etain"):
    for x in xs:
        for y in (-.27, .25): tuyau(o, [(x, y, .0), (x, y * .9, .2)], .018, trio(m), int(x * 9), 7); sur(o, lambda q: tourne(q, [(0, .034), (.012, .03), (.016, .0005)], trio("PlastiqueNoir"), 1, .02, 8), TR(x, y))
def banquette(o, b=False):
    if not b:  # A : coque blanche d'une pièce, coussins bleus, un trou réparé au ruban
        loft(o, [(.16, .93, .33), (.2, .98, .38), (.3, .99, .39), (.33, .97, .375)], BLC, 2, .005, .14, .12); pieds_(o, (-.8, 0, .8))
        som = []
        for x1, x2, k in ((-.955, -.325, 0), (-.315, .315, 1), (.325, .955, 2)):
            T = BLEU; mou(o, x1, -.36, .31, x2, .2, .45, .05, T, k + 2, gonfle=(0, .006, .022), bosse=.007, pli=.004, creux=(((x1 + x2) / 2, -.08, .46), .17, .022) and [(((x1 + x2) / 2, -.08, .46), .17, .022)], pas=.07); mou(o, x1, .14, .4, x2, .3, .78, .05, T, k + 7, gonfle=(0, .02, .01), bosse=.006, pli=.004, tourne=-7, axe="X", pas=.07)
        mou(o, -.98, .285, .2, .98, .39, .74, .04, BLC, 5, bosse=.004, pas=.12)
        for s in (-1, 1): mou(o, s * .975 - .025, -.34, .28, s * .975 + .025, .36, .6, .02, BLC, 8 + s, bosse=.004, pas=.1)
        for t, dx in ((28, 0), (-35, .01)): mou(o, .06 + dx - .085, -.2, .462, .06 + dx + .085, -.155, .4665, .002, ("Ruban", "Ruban", "RubanClair"), 3, bosse=.002, tourne=t, axe="Z", pas=.04)
    else:  # B : trois coques sur une poutre, tablette avec revues
        F = metal("MetalFonce", 4, .5); mou(o, -.98, -.04, .27, .98, .05, .34, .012, F, 2, bosse=.003, pas=.12)
        for x in (-.72, .72): mou(o, x - .035, -.03, .03, x + .035, .04, .28, .012, F, 4, bosse=.003, pas=.08); mou(o, x - .03, -.34, 0, x + .03, .34, .045, .014, F, 5, bosse=.003, pas=.1)
        for k, x in enumerate((-.7, -.17, .36)):
            C = BLEU if k != 1 else trio("AfficheOrange")
            def P(i, j, x=x):
                u, v = i / 8 * 2 - 1, j / 10; L = .235 * (1 - .22 * max(0, v - .6)) * (1 - .3 * max(0, abs(v * 2 - 1) - .82) / .18)
                if v < .55: y, z = -.33 + v / .55 * .46, .4 - .035 * math.sin(v / .55 * math.pi) + .012 * (1 - v / .55)
                else: t = (v - .55) / .45; y, z = .13 + .16 * t ** .7, .4 + .39 * t
                e = u * u; return Vector((x + u * L, y - (.05 * e if v > .55 else 0), z + (.045 * e if v <= .55 else 0) + .004 * perlin(Vector((u * 2, v * 4, k)))))
            grille(o, P, 8, 10, C, 5, k); grille(o, lambda i, j: P(i, j) + Vector((0, .012 if j > 5 else .002, -.014 if j < 6 else -.004)), 8, 10, (C[1],) * 3, 5, k)
            mou(o, x - .05, -.06, .335, x + .05, .06, .372, .008, F, k, bosse=.002, pas=.06)
        loft(o, [(.385, .19, .24), (.41, .195, .245)], trio("BoisClair"), 3, .002, .05, .08); 
        q = Objet("q"); fusion(o, q)
        def table_(w):
            mou(w, -.05, -.05, .335, .05, .05, .39, .008, F, 2, bosse=.002, pas=.06)
            for k, (x, y, t, m) in enumerate(((.0, -.05, 8, "AlteaBleu"), (.015, -.03, -14, "CouetteRose"), (-.01, .0, 22, "NoteJaune"))): mou(w, x - .085, y - .12, .412 + k * .009, x + .085, y + .12, .42 + k * .009, .002, trio(m), k, bosse=.002, tourne=t, axe="Z", pas=.05)
        for v in o.bm.verts:
            if v.co.z > .38 and v.co.z < .415 and abs(v.co.x) < .2 and v.link_faces and all(o.mats[f.material_index].startswith("BoisClair") for f in v.link_faces): v.co.x += .79
        sur(o, table_, TR(.79, 0, 0))

# ---------- 3. Plante : 0,6 x 0,6 x 1,2 m ----------
def plante(o, b=False):
    if not b:  # A : grandes feuilles molles, pot blanc rond à bande bleue
        tourne(o, [(0, .0005), (0, .17), (.05, .19), (.14, .215)], BLC, 1, .02, 14); tourne(o, [(.14, .216), (.22, .23)], BLEU, 1, .02, 14); tourne(o, [(.22, .229), (.33, .245), (.36, .25), (.36, .225), (.31, .22), (.31, .0005)], BLC, 1, .02, 14)
        tourne(o, [(.312, .22), (.325, .12), (.33, .0005)], ("Terreau", "TerreauClair", "Terreau"), 3, .08, 12)
        r = random.Random(4)
        for k in range(17):
            a = k * 2.4; h = .42 + .5 * k / 17; c = Vector((math.cos(a), math.sin(a), 0)); p0 = c * .05; m = c * (.09 + .03 * (k % 3)); tuyau(o, courbe([(p0.x, p0.y, .31), (m.x * .8, m.y * .8, h * .75 + .08), (m.x * 1.3, m.y * 1.3, h + .05)], .1), .008, trio("Feuille1"), k, 5)
            feuille(o, (m.x * 1.3, m.y * 1.3, h + .05), c + Vector((0, 0, .5 + .5 * k / 17)), .21 + .03 * r.random(), .075, 1.25 - .4 * k / 17, ("Feuille1", "Feuille2", "FeuilleOlive") if k % 6 else ("FeuilleSeche", "FeuilleOlive", "FeuilleSecheClr"), k)
    else:  # B : bac carré bleu nuit, lames droites en plastique, étiquette
        loft(o, [(0, .2, .2), (.04, .2, .2), (.34, .25, .25), (.38, .26, .26)], NUIT, 2, .004, .04, .1, haut=False); loft(o, [(.33, .235, .235), (.345, .23, .23)], ("Etain", "MetalClair", "EtainClair"), 3, .01, .04, .05, f=20)
        r = random.Random(7)
        for k in range(24):
            a = k * 2.4; d = .035 + .15 * math.sqrt(k / 24); x, y = d * math.cos(a), d * math.sin(a); H_ = 1.18 - .95 * d * 2.2 - .08 * r.random(); H_ = max(.68, H_); T_ = a + r.uniform(-.6, .6); c = Vector((-math.sin(T_), math.cos(T_), 0)); n = Vector((math.cos(T_), math.sin(T_), 0)); av = Vector((x, y, 0)) * .55
            def P(i, j):
                t, s = i / 6, j / 4 * 2 - 1; w = .034 * (1 - .15 * t) * (1 - max(0, t - .72) / .28 * .97); q = Vector((x, y, .33)) + av * t * t + c * s * w * math.cos(t * .7) + n * (abs(s) * w * .5 + s * w * math.sin(t * .7) + .006 * perlin(Vector((t * 4, s, k)))); q.z = .33 + (H_ - .33) * t; return q
            grille(o, P, 6, 4, lambda i, j, m: "NoteJauneOmb" if j in (0, 3) else ton(m, ("CarreauVert", "Feuille1", "CarreauVertClr"), 11, k, .08))
        aumur(o, lambda d, a, h: (bout(d, a, h, BLC, 2), tx(d, "Ne pas arroser", 0, .017, .0205, "AlteaNuit"), tx(d, "(plastique)", 0, -.022, .019, "AlteaBleu")), .28, .1, 0, .19, 0, 0, 1, -.2375)

# ---------- 4. Décor des murs, 2,6 m de large. z = 0 au sol, mur en y = 0 ----------
def encadre(o, dess, l, h, x, z, m="AlteaBlanc", e=.03, t=0):
    M = TR(x, 0, z) @ R3(t, "Y")
    def f(q):
        q.boite(-l / 2, -.012, -h / 2, l / 2, 0, h / 2, "PapierOmbre", 0)
        for a in ((-l / 2 - e, -h / 2 - e, l / 2 + e, -h / 2), (-l / 2 - e, h / 2, l / 2 + e, h / 2 + e), (-l / 2 - e, -h / 2, -l / 2, h / 2), (l / 2, -h / 2, l / 2 + e, h / 2)): mou(q, a[0], -.03, a[1], a[2], 0, a[3], .006, trio(m), int(a[0] * 9 + a[1] * 5), bosse=.002, pas=.09)
        aumur(q, dess, l, h, 0, 0, 0, 0, 1, -.013)
    sur(o, f, M)
def regle_(d, a, b):
    masse(d, R4(-a, -b, a, b), lambda p: degrade(("AlteaNuit", "AlteaNuit", "AlteaBleu", "AlteaPale", "PhotoCreme"), (b - p.y) / (2 * b), p, 1, .1, 5), .002, .06); fo(d, rondf(0, -.09, .21, n=16), ("PhotoLueur2", "PhotoLueur1", "AfficheOrange"), .004, .05, 2)
    for x, h, w, m in ((-.33, .3, .08, "AlteaBleu"), (.34, .36, .08, "AlteaBleu"), (-.17, .42, .07, "AlteaNuit"), (.18, .34, .07, "AlteaNuit"), (0, .62, .085, "AlteaNuit")): tour_(d, x, -b + .02, -b + .1 + h, w, m, "PhotoCreme", .008 + h * .001, int(x * 50) + 3)
    logo(d, 0, .27, 1.7, "AlteaBlanc", .02); tx(d, "UN SOUCI ?", 0, b - .085, .085, "AlteaBlanc"); fo(d, R4(-a, -b, a, -b + .15), NUIT, .024, .05, 2); tx(d, "Déjà réglé.", 0, -b + .076, .068, "AlteaBlanc")
def distributeur(o, x, z):
    sur(o, lambda q: (loft(q, [(-.19, .1, .06), (-.17, .12, .075), (.13, .12, .075), (.17, .1, .06)], BLEU, 3, .003, .035, .06), mou(q, -.075, -.085, -.12, .075, -.07, -.08, .006, trio("PlastiqueNoir"), 2, bosse=.001, pas=.05), aumur(q, lambda d, a, h: (bout(d, a, h, BLC, 1), tx(d, "PRENEZ", 0, .028, .022, "AlteaNuit"), tx(d, "UN TICKET", 0, -.02, .022, "AlteaNuit")), .19, .13, 0, .05, 0, 0, 1, -.081), aumur(q, lambda d, a, h: (bout(d, a, h, trio("Papier"), 2), tx(d, "4817", 0, -.03, .024, "Encre")), .09, .13, 0, -.165, 2, .03, 2, -.088)), TR(x, -.075, z))
def appel(o, x, z):
    mou(o, x - .36, -.1, z - .19, x + .36, 0, z + .19, .02, NUIT, 3, bosse=.003, pas=.1); aumur(o, lambda d, a, h: (bout(d, a, h, NUIT, 1), tx(d, "NUMÉRO APPELÉ", 0, .115, .043, "AlteaBlanc"), clapets(d, "0012", 0, -.045, .11, .17)), .64, .33, x, z, 0, 0, 1, -.105)
def mois(d, a, b):
    bout(d, a, b, BLC, 2); tx(d, "CHEF DU MOIS", 0, b - .045, .03, "AlteaNuit"); y = -.01; fo(d, R4(-a + .035, y - .115, a - .035, y + .125), PALE, .004, .03, 3); fo(d, courbef([(-.1, y - .114), (-.085, y - .04), (0, y - .02), (.085, y - .04), (.1, y - .114)], 3), NUIT, .006, .02, 1); fo(d, rondf(0, y + .035, .042, .052, 12), ("PhotoPeau2", "PhotoPeau3", "PhotoPeau1"), .008, .015, 4); fo(d, courbef([(-.044, y + .045), (-.035, y + .09), (.01, y + .1), (.044, y + .075), (.043, y + .045), (.02, y + .068), (-.02, y + .07)], 3), trio("PhotoCheveu2"), .01, .012, 2); trait(d, [(-.018, y + .012), (0, y + .004), (.018, y + .012)], .002, "PhotoBouche", .012); [fo(d, rondf(s * .016, y + .038, .0045, n=6), "Encre", .012, 1) for s in (-1, 1)]; fo(d, [(-.008, y - .03), (.008, y - .03), (.012, y - .1), (0, y - .113), (-.012, y - .1)], trio("AfficheOrange"), .012, .02); tx(d, "pour la 14e fois", 0, -b + .032, .024, "AlteaBleu")
def horloge(o, x, z, r=.17):
    sur(o, lambda q: tourne(q, [(0, r), (.035, r), (.045, r * .93), (.03, r * .88), (.03, .0005)], BLC, 2, .01, 20), TR(x, 0, z) @ FACE)
    def cad(d, a, b):
        fo(d, rondf(0, 0, r * .87, n=20), ("PhotoBlanc", "EmailBlanc", "PhotoBlanc"), 0, .04); [trait(d, [(r * .68 * math.sin(k * math.pi / 6), r * .68 * math.cos(k * math.pi / 6)), (r * .79 * math.sin(k * math.pi / 6), r * .79 * math.cos(k * math.pi / 6))], .004 if k % 3 else .006, "AlteaNuit", .004) for k in range(12)]
        trait(d, [(0, 0), (-r * .4, r * .174)], .0075, "AlteaNuit", .006); trait(d, [(0, 0), (-r * .7, r * .149)], .004, "AlteaNuit", .007); trait(d, [(0, -.02), (.02, -r * .6)], .002, "AfficheOrange", .008); fo(d, rondf(0, 0, .011, n=8), "AfficheOrange", .009, 1)
    aumur(o, cad, 2 * r, 2 * r, x, z, 0, 0, 1, -.034)
def sour(d, a, b):
    bout(d, a, b, trio("AfficheOrange"), 3); fo(d, rondf(0, .07, .15, n=18), ("PhotoCreme", "PhotoBlanc", "PhotoCreme"), .004, .04); [fo(d, rondf(s * .05, .11, .016, .024, 8), "AlteaNuit", .006, 1) for s in (-1, 1)]; trait(d, [(.085 * math.sin(t * .2), .06 - .085 * math.cos(t * .2) + .03) for t in range(-5, 6)], .008, "AlteaNuit", .006); tx(d, "SOURIEZ,", 0, -.16, .05, "PhotoBlanc"); tx(d, "vous attendez.", 0, -.235, .037, "PhotoBlanc")
def clef(d, a, b): bout(d, a, b, NUIT, 3); fo(d, rondf(0, .07, .15, n=18), BLEU, .004, .04, 2); logo(d, 0, .07, 2.3, "AlteaBlanc", .01); tx(d, "UNE CLÉ,", 0, -.16, .05, "AlteaBlanc"); tx(d, "un quartier.", 0, -.235, .037, "AlteaPale")
def lampe_d(d, a, b):
    bout(d, a, b, PALE, 4); fo(d, R4(-.13, -.09, .13, .22), NUIT, .004, .04, 2)
    for i in range(4):
        for j in range(5): fo(d, R4(-.108 + i * .057, -.062 + j * .055, -.072 + i * .057, -.024 + j * .055), "NoteJaune" if (i * 3 + j * 5) % 7 == 0 else "AlteaBleu", .006, 1)
    tx(d, "ÉTEIGNEZ,", 0, -.16, .05, "AlteaNuit"); tx(d, "on s'occupe du reste.", 0, -.235, .028, "AlteaNuit")
def decor(o, b=False):
    if not b:  # A : grande affiche, numéro à clapets, tickets, chef du mois
        encadre(o, regle_, .92, 1.2, -.72, 1.6); appel(o, .52, 1.98); distributeur(o, .28, 1.35); encadre(o, mois, .34, .4, .8, 1.38, "Laiton", .02, 2)
    else:  # B : trois affiches rétro, horloge en retard, tickets
        for k, f in enumerate((clef, sour, lampe_d)): encadre(o, f, .46, .6, -.98 + k * .57, 1.6, "MetalFonce", .018)
        horloge(o, .78, 1.98); distributeur(o, .78, 1.38)
