"""Tableau d'enquête d'Hélène, ses quatre pièces à trouver et le lecteur de cassette. Choisis par Arthur sur photos."""
from salon_objets import *
from tampon_helene import TAILLE, encrer
import main

main.LETTRES.update({"L": (1.0, [[(.12, 1.8), (.08, 0)], [(.06, .02), (.9, .08)]]), "é": (.8, [[(.08, .5), (.62, .6), (.4, 1), (.05, .5), (.35, 0), (.75, .2)], [(.3, 1.35), (.55, 1.65)]]),
    "œ": (1.35, [[(.4, 1), (.05, .5), (.35, 0), (.68, .5), (.4, 1)], [(.68, .5), (1.18, .6), (.95, 1), (.68, .5), (.95, 0), (1.3, .2)]]), "q": (.9, [[(.7, .85), (.4, 1), (.05, .5), (.35, .02), (.68, .4)], [(.72, 1), (.68, -.85)]])})
TOUR = {"t": 0, "pin": True}  # inclinaison du papier en cours ; punaises ou non
def epingle(o, p, mat="FilRouge"): return punaise(o, p, mat) if TOUR["pin"] else p
def pose(U, V, t=0, corne=0.0, l=0.2, h=0.2, g=0):
    pl = plan((FX, -U, V), "-X", t)
    def P(u, v, d=0): a = lisse((abs(u) * 2 / l - 0.35) / 0.65) * lisse((-v * 2 / h + 0.15) / 1.15); return pl(u, v) + Vector((-(0.004 + d + corne * a * (0.8 + 0.7 * perlin(Vector((u * 9 + g, g, 2))))), 0, 0))
    return P
def R(o, P, x1, y1, x2, y2, m, d): poly(o, P, [(x1, y1), (x2, y1), (x2, y2), (x1, y2)], m, d)
def rondp(x, y, r, n=12, a=0): return [(x + r * math.cos(a + 2 * math.pi * k / n), y + r * math.sin(a + 2 * math.pi * k / n)) for k in range(n)]
def anneau(o, P, x, y, r1, r2, m, d, n=14):
    a, b = rondp(x, y, r1, n), rondp(x, y, r2, n); maille(o, [P(*q, d) for q in a + b], [(m, (k, n + k, n + (k + 1) % n, (k + 1) % n)) for k in range(n)])
def clef(o, P, x, y, k, m, d):
    """Clé debout, anneau en haut."""
    anneau(o, P, x, y + 0.03 * k, 0.009 * k, 0.018 * k, m, d + 0.0022, 10); R(o, P, x - 0.004 * k, y - 0.036 * k, x + 0.004 * k, y + 0.0125 * k, m, d); R(o, P, x + 0.004 * k, y - 0.036 * k, x + 0.015 * k, y - 0.029 * k, m, d); R(o, P, x + 0.004 * k, y - 0.022 * k, x + 0.012 * k, y - 0.015 * k, m, d)
def mots(o, P, u, v, d, s, h, m, t=None):
    t = TOUR["t"] if t is None else t
    p = P(u, v, d); o.texte(s, p.x, p.y, p.z, h, m, "-X", t)
def bloc(o, P, l, h, e, mats, g, dec=0):
    """Plaque épaisse : dessus à facettes et tranches."""
    q = [(-l / 2, -h / 2), (l / 2, -h / 2), (l / 2, h / 2), (-l / 2, h / 2)]; pan4(o, P, q, mats, 6, 5, e, g)
    maille(o, [P(*x, dec) for x in q] + [P(*x, e) for x in q], [(mats[1], (k, (k + 1) % 4, 4 + (k + 1) % 4, 4 + k)) for k in range(4)])
# ---------- Les cinq pièces ----------
def badge(o, U, V, t):
    """Vieux badge d'Hélène."""
    P = pose(U, V, t); bloc(o, P, 0.17, 0.235, 0.007, trio("Papier")[:1] + ("PapierOmbre", "Email"), 3); d = 0.0075
    R(o, P, -0.085, 0.075, 0.085, 0.1175, "BleuSombre", d); clef(o, P, -0.06, 0.0905, 0.4, "Email", d + 0.0012); mots(o, P, 0.012, 0.0905, d + 0.0034, "ALTÉA", 0.0165, "Email", t); R(o, P, -0.022, 0.105 + 0.004, 0.022, 0.114, "Eclat", d + 0.0008)
    pan4(o, P, [(-0.05, -0.048), (0.05, -0.048), (0.05, 0.066), (-0.05, 0.066)], trio("PhotoBleue"), 4, 4, d + 0.001, 5); e = d + 0.0006
    poly(o, P, [(-0.043, -0.046), (0.043, -0.046), (0.034, -0.022), (0.012, -0.012), (-0.012, -0.012), (-0.034, -0.022)], "AfficheOrange", e)
    poly(o, P, [(-0.03, -0.014), (0.03, -0.014), (0.036, 0.022), (0.026, 0.052), (0, 0.062), (-0.026, 0.052), (-0.036, 0.022)], "Cheveux", e + 0.0006); poly(o, P, [(-0.009, -0.022), (0.009, -0.022), (0.009, 0), (-0.009, 0)], "Peau", e + 0.0012)
    poly(o, P, [(-0.011, -0.006), (0.011, -0.006), (0.021, 0.01), (0.022, 0.03), (0.012, 0.04), (-0.014, 0.036), (-0.022, 0.026), (-0.021, 0.01)], "Peau", e + 0.0018); poly(o, P, [(-0.023, 0.026), (0.0, 0.034), (0.024, 0.026), (0.02, 0.046), (0, 0.052), (-0.02, 0.046)], "Cheveux", e + 0.0024)
    for x in (-0.0095, 0.0095): poly(o, P, rondp(x, 0.0175, 0.0021, 6), "Encre", e + 0.003); anneau(o, P, x, 0.0175, 0.0058, 0.0074, "Encre", e + 0.0052, 9)
    poly(o, P, [(-0.0075, 0.0035), (0, 0.0005), (0.0075, 0.0035), (0, 0.0025)], "PhotoBouche", e + 0.003)
    mots(o, P, 0, -0.066, d + 0.002, "H. MOREL", 0.017, "Encre", t); mots(o, P, 0, -0.09, d + 0.002, "RÉSEAU DU QUARTIER", 0.0092, "BleuSombre", t); R(o, P, -0.06, -0.109, 0.06, -0.103, "BleuClair", d)
    return epingle(o, P(0, 0.112, 0.008))
def cassette(o, U, V, t):
    P = pose(U, V, t); bloc(o, P, 0.225, 0.145, 0.02, ("PlastiqueNoir", "PlastiqueNoir", "Eclat"), 6); d = 0.0205
    pan4(o, P, [(-0.1, -0.042), (0.1, -0.042), (0.1, 0.06), (-0.1, 0.06)], trio("PapierJauni")[:1] + ("PapierOmbre", "Papier"), 6, 3, d + 0.001, 3); R(o, P, -0.1, -0.042, 0.1, -0.03, "AfficheOrange", d + 0.0006); R(o, P, -0.1, -0.026, 0.1, -0.021, "FilRouge", d + 0.0006)
    R(o, P, -0.062, -0.016, 0.062, 0.022, "Eclat", d + 0.0008)
    for x in (-0.038, 0.038): anneau(o, P, x, 0.003, 0.0085, 0.0145, "Email", d + 0.0038, 10); [poly(o, P, [(x + 0.0088 * math.cos(a - .25), 0.003 + 0.0088 * math.sin(a - .25)), (x + 0.0088 * math.cos(a + .25), 0.003 + 0.0088 * math.sin(a + .25)), (x + 0.005 * math.cos(a), 0.003 + 0.005 * math.sin(a))][::1], "Email", d + 0.0018) for a in (0.4, 2.5, 4.6)]
    poly(o, P, [(-0.016, -0.008), (0.016, -0.008), (0.012, 0.014), (-0.012, 0.014)], "Cheveux", d + 0.0016)
    ecrit(o, "pour Elias", lambda u, v: P(u, v + 0.0405, d + 0.0034), 0.0125, 0.003, "Encre", 8); poly(o, P, [(-0.07, -0.0725), (0.07, -0.0725), (0.058, -0.05), (-0.058, -0.05)], "Eclat", d)
    for x in (-0.103, 0.103): poly(o, P, rondp(x, 0.0655, 0.0036, 6), "CarreauClair", d); poly(o, P, rondp(x, -0.0655, 0.0036, 6), "CarreauClair", d)
    for x in (-0.09, 0.09): papier(o, lambda u, v, dd=0: P(x + u, 0.07 + v, 0.0225 - 0.018 * lisse((v - 0.002) / 0.012)), 0.034, 0.06, trio("Plaid"), 2, 4, 3, double=False)
    return P(0, 0.0725, 0.012)
def lettre(o, U, V, t):
    """Lettre froide de l'agence Altéa."""
    P = pose(U, V, t, 0.02, 0.24, 0.32, 7); papier(o, P, 0.24, 0.32, trio("Email")[:1] + ("CarreauClair", "Email"), 6, 6, 7); e = 0.003
    R(o, P, -0.1, 0.098, 0.1, 0.145, "BleuSombre", e); clef(o, P, -0.075, 0.121, 0.5, "Email", e + 0.0014); mots(o, P, 0.022, 0.122, e + 0.0036, "AGENCE ALTÉA", 0.0155, "Email", t)
    mots(o, P, -0.045, 0.07, e + 0.001, "Madame Morel,", 0.0115, "Encre", t); 
    for i, w in enumerate((0.196, 0.18, 0.1)): R(o, P, -0.1, 0.042 - i * 0.017, -0.1 + w, 0.047 - i * 0.017, "PhotoGrise", e - 0.0014)
    mots(o, P, 0, -0.022, e + 0.001, "Cessez vos questions.", 0.0142, "Encre", t); R(o, P, -0.092, -0.038, 0.092, -0.0355, "FilRouge", e - 0.001)
    for i, w in enumerate((0.19, 0.12)): R(o, P, -0.1, -0.062 - i * 0.017, -0.1 + w, -0.057 - i * 0.017, "PhotoGrise", e - 0.0014)
    q = pose(U + 0.043, V - 0.112, t + 13); a = lambda u, v, d=0: q(u, v, d + 0.009); [R(o, a, *z, "FilRouge", 0) for z in ((-0.05, -0.017, 0.05, -0.0145), (-0.05, 0.0145, 0.05, 0.017), (-0.05, -0.0145, -0.0475, 0.0145), (0.0475, -0.0145, 0.05, 0.0145))]; mots(o, a, 0, 0, 0.002, "CLASSÉ", 0.0165, "FilRouge", t + 13)
    return epingle(o, P(0, 0.152, 0.001))
def carnet(o, U, V, t):
    """Page arrachée : la porte du Coeur et les quatre clés."""
    P = pose(U, V, t, 0.012, 0.24, 0.3, 9); papier(o, P, 0.24, 0.3, trio("PapierJauni")[:1] + ("PapierOmbre", "Papier"), 6, 7, 9); e = 0.0028
    for k in range(9): poly(o, P, rondp(-0.106, -0.13 + k * 0.032, 0.0045, 6), "LiegeSombre", e - 0.001)
    for k in range(9): R(o, P, -0.09, -0.128 + k * 0.026, 0.112, -0.1268 + k * 0.026, "CartePlan", e - 0.0018)
    ecrit(o, "Le Cœur", lambda u, v: P(u + 0.012, v + 0.121, e + 0.002), 0.0165, 0.0036, "Encre", 4)
    traits(o, [[(0.012 + r * (1 + 0.05 * math.sin(k * 1.7 + r * 50)) * math.cos(k * 0.45), 0.036 + r * (1 + 0.05 * math.cos(k * 1.3)) * math.sin(k * 0.45)) for k in range(15)] for r in (0.058, 0.044)], lambda u, v: P(u, v, e + 0.002), 0.0034, "Encre")
    for a in (45, 135, 225, 315): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); poly(o, P, rondp(0.012 + 0.026 * c, 0.036 + 0.026 * s, 0.0062, 7), "Encre", e + 0.0004)
    for k in range(4): x = -0.062 + k * 0.05; clef(o, P, x, -0.068, 0.95, "OrangeSombre" if k == 0 else "Encre", e)
    traits(o, [[(-0.062 + 0.024 * math.cos(k * .5 + 1), -0.066 + 0.044 * math.sin(k * .5 + 1) * (1 + .01 * k)) for k in range(14)]], lambda u, v: P(u, v, e + 0.004), 0.0034, "FilRouge")
    ecrit(o, "quatre clés", lambda u, v: P(u + 0.012, v - 0.128, e + 0.002), 0.0115, 0.0028, "Encre", 6)
    encrer(o, lambda u, v: P(0.094 + u, 0.084 + v, e + 0.0008), TAILLE / 0.6, 10, 5)  # la page est posée à 0,6 de cette taille
    return epingle(o, P(0.012, 0.143, 0.001), "LivreBleu")
PIECES = {"badge": (badge, 0.17, 0.235), "cassette": (cassette, 0.225, 0.145), "lettre": (lettre, 0.24, 0.32), "carnet": (carnet, 0.24, 0.3)}
def place_vide(o, nom, U, V, t):
    """Trace claire laissée sur le liège, contour à la craie, bout de papier déchiré sous la punaise."""
    f, l, h = PIECES[nom]; P = pose(U, V, t); a, b = l / 2, h / 2; pan4(o, P, [(-a, -b), (a, -b), (a, b), (-a, b)], ("CartonClair", "LiegeClair", "CartonClair"), 4, 4, 0.0012, len(nom)); H = random.Random(nom); tr = []
    for (x1, y1), (x2, y2) in (((-a, -b), (a, -b)), ((a, -b), (a, b)), ((a, b), (-a, b)), ((-a, b), (-a, -b))):
        L = math.hypot(x2 - x1, y2 - y1); n = round(L / 0.034)
        for k in range(n): s, q = (k + 0.12) / n, (k + 0.72) / n; w = lambda s: (x1 + (x2 - x1) * s + H.uniform(-1, 1) * .0015, y1 + (y2 - y1) * s + H.uniform(-1, 1) * .0015); tr.append([w(s), w((s + q) / 2), w(q)])
    traits(o, tr, lambda u, v: P(u, v, 0.0046), 0.0052, "Papier"); y = b - 0.008
    poly(o, P, [(-0.026, y + 0.008), (-0.021, y - 0.012), (-0.008, y - 0.006), (0.003, y - 0.019), (0.013, y - 0.007), (0.024, y - 0.013), (0.027, y + 0.008)], "Papier", 0.0034)
    return epingle(o, P(0, y, 0.0056))

# ---------- Les quatre zones et la porte du Coeur ----------
def fond(o, P, l, y1, y2, m, e, g): pan4(o, P, [(-l / 2, y1), (l / 2, y1), (l / 2, y2), (-l / 2, y2)], m, 6, 4, e, g)
def agence(o, P, l, e):
    fond(o, P, l, -.09, .15, ("BleuSombre", "TapisFond", "BleuSombre"), e, 1); R(o, P, -l / 2, -.09, l / 2, -.068, "PhotoGrise", e + .0004)
    R(o, P, -.125, -.068, .125, .1, "CarreauBleu", e + .001); R(o, P, -.135, .1, .135, .114, "PhotoGrise", e + .0014); R(o, P, -.115, .042, .115, .09, "BleuEmail", e + .002); clef(o, P, -.088, .067, .6, "Email", e + .003); mots(o, P, .016, .066, e + .0056, "ALTÉA", .031, "Email")
    for x1, x2 in ((-.115, -.035), (.035, .115)): R(o, P, x1, -.045, x2, .03, "Email", e + .002); R(o, P, (x1 + x2) / 2 - .003, -.045, (x1 + x2) / 2 + .003, .03, "CarreauBleu", e + .003)
    R(o, P, -.025, -.068, .025, .03, "PhotoBlanc", e + .002); R(o, P, -.002, -.068, .002, .03, "CarreauBleu", e + .003)
def galerie(o, P, l, e):
    fond(o, P, l, -.09, .15, trio("LivrePrune"), e, 2); R(o, P, -l / 2, -.09, l / 2, -.066, "CouetteRose", e + .0004)
    R(o, P, -.145, -.066, .145, .075, "CouetteRoseClair", e + .001); poly(o, P, [(-.155, .075), (.155, .075), (0, .135)], "LivreOcre", e + .0014); poly(o, P, [(-.1, .082), (.1, .082), (0, .12)], "NoteJaune", e + .0022)
    for i, m in enumerate(("LivreVert", "OrangeSombre", "BleuEmail")):
        x = -.096 + i * .096; R(o, P, x - .036, -.066, x + .036, .032, "Eclat", e + .002); [R(o, P, x - .032, -.062 + j * .0175, x + .032, -.049 + j * .0175, "CarreauClair" if j % 2 else "PhotoGrise", e + .003) for j in range(5)]
        [poly(o, P, [(x - .042 + k * .021, .03), (x - .021 + k * .021, .03), (x - .023 + k * .02, .057), (x - .04 + k * .02, .057)], m if k % 2 == 0 else "Email", e + .004) for k in range(4)]
def soussols(o, P, l, e):
    fond(o, P, l, -.09, .15, ("Eclat", "PlastiqueNoir", "Eclat"), e, 3); R(o, P, -l / 2, .118, l / 2, .15, "PhotoGrise", e + .0008); poly(o, P, [(-l / 2, -.09), (l / 2, -.09), (.07, -.005), (-.07, -.005)], "PhotoGrise", e + .001)
    for s in (-1, 1): R(o, P, *sorted((s * .1, s * .125))[:1], -.05, sorted((s * .1, s * .125))[1], .118, "CarreauBleu", e + .002); R(o, P, sorted((s * .1, s * .125))[0], -.03, sorted((s * .1, s * .125))[1], -.005, "NoteJaune", e + .003); R(o, P, sorted((s * .052, s * .066))[0], -.012, sorted((s * .052, s * .066))[1], .118, "PhotoBleue", e + .0016)
    for y1, y2, w in ((-.082, -.058, .006), (-.046, -.03, .0045), (-.021, -.011, .003)): poly(o, P, [(-w, y1), (w, y1), (w * .8, y2), (-w * .8, y2)], "NoteJaune", e + .002)
    R(o, P, -.03, .1, .03, .108, "PhotoBlanc", e + .002); poly(o, P, [(-.03, .1), (-.062, -.004), (.062, -.004), (.03, .1)], "PhotoBleue", e + .0002)
    R(o, P, -.028, .03, .028, .082, "BleuClair", e + .003); mots(o, P, 0, .055, e + .006, "P", .042, "Email")
def tour(o, P, l, e):
    fond(o, P, l, -.09, .15, ("BleuSombre", "TapisFond", "BleuSombre"), e, 4); [R(o, P, x, -.09, x + w, h, "Eclat", e + .0008) for x, w, h in ((-.15, .06, .0), (-.085, .04, -.03), (.055, .05, -.015), (.11, .045, .02))]
    poly(o, P, [(-.046, -.09), (.046, -.09), (.04, .115), (-.04, .115)], "CarreauClair", e + .0016); poly(o, P, [(.012, -.09), (.046, -.09), (.04, .115), (.012, .115)], "CarreauBleu", e + .0022); R(o, P, -.002, .115, .002, .143, "CarreauClair", e + .002); poly(o, P, rondp(0, .143, .005, 6), "FilRouge", e + .003)
    for i in range(3):
        for j in range(7): R(o, P, -.034 + i * .025, -.075 + j * .02, -.018 + i * .025, -.064 + j * .02, "Email" if (i * 2 + j) % 4 else "BleuEmail", e + .003)
    R(o, P, -.03, .07, .03, .108, "BleuEmail", e + .004); clef(o, P, 0, .09, .5, "Email", e + .005)
ZONES = (("AGENCE", agence), ("GALERIE", galerie), ("SOUS-SOLS", soussols), ("TOUR ALTÉA", tour))
def zone(o, k, U, V, t, l=.37):
    """Fiche d'une zone. La première garde sa marque à part : elle devient orange à la fin."""
    P = pose(U, V, t, .006, l, .4, k + 3); papier(o, P, l, .4, ("Papier", "PapierOmbre", "PhotoBlanc"), 7, 7, k); TOUR["t"] = t; ZONES[k][1](o, lambda u, v, d=0: P(u, v + .025, d), l - .04, .0028)
    mots(o, P, .012 if k == 3 else 0, -.132, .0038, ZONES[k][0], .0225, "Encre"); return P
def marque(o, k, P, t, c, l=.37):
    e = .0028; poly(o, P, rondp(-l / 2 + .045, -.133, .029, 12), c, e); mots(o, P, -l / 2 + .045, -.132, e + .003, str(k + 1), .034, "Email", t); clef(o, P, l / 2 - .036, -.132, 1.25, c, e)
    return punaise(o, P(0, .188, .001), "OrangeEmail" if c == "OrangeEmail" else "FilRouge")
def coeur(o, U, V, l, h, k, cy):
    P = pose(U, V, -1, .012, l, h, 5); papier(o, P, l, h, ("BleuSombre", "BleuSombre", "BleuEmail"), 8, 8, 5); e = .004; T = lambda L, w=.005, m="CartePlan": traits(o, L, lambda u, v: P(u, v, e), w, m); a, b = l / 2 - .025, h / 2 - .025
    T([[(-a, -b), (a, -b)], [(a, -b), (a, b)], [(a, b), (-a, b)], [(-a, b), (-a, -b)]], .004); mots(o, P, 0, b - .055, e, "LE CŒUR", .047, "Email", -1)
    for r1, r2, m in ((.22, .234, "Email"), (.176, .181, "CartePlan"), (.05, .059, "Email")): anneau(o, P, 0, cy, r1 * k, r2 * k, m, e, 28)
    for i in range(24): w = i * math.pi / 12; T([[(.187 * k * math.cos(w), cy + .187 * k * math.sin(w)), (.212 * k * math.cos(w), cy + .212 * k * math.sin(w))]], .004)
    for i in range(4): w = i * math.pi / 2; T([[(.061 * k * math.cos(w), cy + .061 * k * math.sin(w)), (.174 * k * math.cos(w), cy + .174 * k * math.sin(w))]], .005, "Email")
    for u, v in ((-1, 1), (1, 1), (-1, -1), (1, -1)): punaise(o, P(u * (l / 2 - .014), v * (h / 2 - .014), .001), "MetalClair")
    return P
def serrure(o, P, i, k, cy, m):
    e = .004; w = math.radians((135, 45, 225, 315)[i]); x, y = .118 * k * math.cos(w), cy + .118 * k * math.sin(w); anneau(o, P, x, y, .033 * k, .04 * k, m, e + .001, 12); poly(o, P, rondp(x, y + .007, .0095 * k, 8), m, e - .001); R(o, P, x - .005 * k, y - .019, x + .005 * k, y + .004, m, e + .0002); return P(x, y, e + .001)
PLACES = ((-.53, 1.68, 2), (.53, 1.68, -2), (-.53, 1.13, -2), (.53, 1.13, 2)); COEUR = (0, 1.375, .6, .98, 1.12, .03)
TROUS = {"badge": (-.93, 1.7, 4), "carnet": (-.93, 1.15, -4), "lettre": (.95, 1.68, 3), "cassette": (.95, 1.2, -5)}
def lien(o, a, b, m): fil(o, a + Vector((-.012, 0, 0)), b + Vector((-.012, 0, 0)), .01, m)
def enquete(o):
    """Le tableau, sans ce qui change pendant le jeu."""
    tableau(o, 2); P = coeur(o, *COEUR); mots(o, P, 0, -.33, .004, "QUATRE CLÉS", .034, "Email", -1); mots(o, P, 0, -.385, .004, "QUATRE ZONES", .034, "Email", -1)
    for k, q in enumerate(PLACES):
        Q = zone(o, k, *q)
        if k: lien(o, marque(o, k, Q, q[2], "BleuSombre"), serrure(o, P, k, *COEUR[4:], "CartePlan"), "FilRouge")
def premiere(o, fini):
    """La première zone et sa serrure : bleues, puis orange quand le tableau est complet."""
    q = PLACES[0]; P = pose(0, 1.375, -1, .012, .6, .98, 5); lien(o, marque(o, 0, pose(*q, .006, .37, .4, 3), q[2], "OrangeEmail" if fini else "BleuSombre"), serrure(o, P, 0, *COEUR[4:], "OrangeEmail" if fini else "CartePlan"), "OrangeEmail" if fini else "FilRouge")
def deuxieme(o):
    """La galerie et sa serrure en orange, posées juste devant les bleues : après la mission 1."""
    k, q, d = 1, PLACES[1], .004; P = pose(0, 1.375, -1, .012 + d, .6, .98, 5); lien(o, marque(o, k, pose(*q, .006 + d, .37, .4, k + 3), q[2], "OrangeEmail"), serrure(o, P, k, *COEUR[4:], "OrangeEmail"), "OrangeEmail")
def couchee(nom, k):
    """Une pièce à plat, à sa vraie taille, sans punaise ni scotch. Le haut est vers +Y."""
    global papier
    d = Objet("t"); TOUR["pin"] = False; garde = papier
    if nom == "cassette": papier = lambda *a, **b: None
    PIECES[nom][0](d, 0, 0, 0); papier = garde; TOUR["pin"] = True
    for v in d.bm.verts: v.co = Vector((-v.co.y * k, v.co.z * k, (FX - v.co.x) * k))
    return d

# ---------- Lecteur ----------
def lecteur(o):
    """Petit magnétophone posé à gauche de Moka, relié à lui."""
    c = lambda p: ton(p, ("OrangeEmail", "OrangeSombre", "OrangePlastiqueClair"), 11, 2); mou(o, -.1, -.15, .004, .1, .13, .058, .012, c, 3, bosse=.0014, pas=.07); mou(o, -.09, -.142, 0, .09, .122, .012, .004, lambda p: "PlastiqueNoir", 1, bosse=0, pas=.2)
    o.boite(-.078, -.095, .056, .078, .012, .0595, "PlastiqueNoir", .002)
    for i in range(6): o.boite(-.075, .03 + i * .013, .057, .035, .036 + i * .013, .0605, "PlastiqueNoir", 0)
    o.rond(.062, .07, .057, .068, .016, .013, "CremeEmail", 9); o.rond(.062, .034, .057, .061, .006, .006, "FilRouge", 7)
    for i in range(5): o.boite(-.08 + i * .033, -.172 if i != 1 else -.168, .02, -.051 + i * .033, -.144, .046 if i != 1 else .036, "FilRouge" if i == 0 else "CremeEmail", .003)
    o.tube(courbe([(-.095, .11, .04), (-.09, .165, .05), (0, .178, .055), (.09, .165, .05), (.095, .11, .04)], .03), .007, "PlastiqueNoir", 5); o.tube(courbe([(.06, .128, .03), (.075, .175, .008), (.12, .2, .006), (.17, .23, .008), (.225, .24, .03)], .025), .004, "PlastiqueNoir", 5)
