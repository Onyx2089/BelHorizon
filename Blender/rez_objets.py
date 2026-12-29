"""Objets du rez-de-chaussée choisis par Arthur sur photos. Toujours à facettes, au bruit de Perlin. Tout regarde vers -Y, rez.py les tourne."""
from entree_objets import *
import main
main.LETTRES.update({
 "b": (.82, [[(.1, 1.9), (.1, 0)], [(.1, .6), (.42, 1), (.72, .5), (.4, 0), (.1, .2)]]),
 "d": (.9, [[(.68, .85), (.4, 1), (.05, .5), (.35, 0), (.68, .3)], [(.72, 1.9), (.7, .2), (.9, .03)]]),
 "g": (.88, [[(.7, .85), (.4, 1), (.05, .5), (.35, .05), (.68, .4)], [(.7, 1), (.68, -.5), (.35, -.85), (.05, -.55)]]),
 "h": (.88, [[(.1, 1.9), (.1, 0)], [(.1, .55), (.38, 1), (.62, .75), (.62, .2), (.84, .02)]]),
 "m": (1.3, [[(.08, 1), (.1, 0)], [(.1, .55), (.34, 1), (.52, .75), (.52, 0)], [(.52, .55), (.78, 1), (1, .75), (1, .2), (1.24, .02)]]),
 "f": (.55, [[(.55, 1.8), (.3, 1.85), (.22, 1.2), (.2, 0)], [(.0, 1), (.48, 1.05)]]),
 "ê": (.8, [[(.08, .5), (.62, .6), (.4, 1), (.05, .5), (.35, 0), (.75, .2)], [(.18, 1.35), (.38, 1.65), (.58, 1.35)]]),
 "M": (1.4, [[(.08, 0), (.16, 1.8)], [(.16, 1.8), (.62, .7), (1.1, 1.8)], [(1.1, 1.8), (1.24, 0)]]),
 "B": (1.0, [[(.1, 1.8), (.08, 0)], [(.1, 1.8), (.7, 1.6), (.6, 1.05), (.12, .95)], [(.12, .95), (.85, .75), (.75, .1), (.08, 0)]]),
 "V": (1.0, [[(.05, 1.8), (.45, 0)], [(.45, 0), (.95, 1.85)]]),
 "P": (.92, [[(.1, 1.8), (.08, 0)], [(.1, 1.8), (.8, 1.6), (.7, .95), (.12, .85)]]),
 "S": (.9, [[(.85, 1.55), (.45, 1.8), (.15, 1.4), (.6, .95), (.8, .45), (.4, 0), (.05, .25)]]),
 "T": (1.0, [[(.02, 1.78), (1.0, 1.84)], [(.52, 1.8), (.48, 0)]]),
 "R": (1.0, [[(.1, 1.8), (.08, 0)], [(.1, 1.8), (.78, 1.6), (.68, 1), (.12, .9)], [(.35, .92), (.9, 0)]]),
 "?": (.7, [[(.05, 1.4), (.35, 1.85), (.62, 1.4), (.32, .9), (.3, .5)], [(.3, .1), (.32, .02)]]),
 "!": (.35, [[(.2, 1.8), (.14, .5)], [(.13, .1), (.15, .02)]]),
 "H": (1.05, [[(.1, 1.8), (.08, 0)], [(.9, 1.85), (.86, 0)], [(.1, .9), (.88, .98)]]), "D": (1.1, [[(.1, 1.8), (.08, 0)], [(.1, 1.8), (.8, 1.5), (.95, .8), (.65, .1), (.08, 0)]]), "O": (1.2, [[(.6, 1.8), (.1, 1.2), (.15, .3), (.6, 0), (1.05, .6), (1, 1.4), (.6, 1.8)]]),
 "q": (.9, [[(.7, .85), (.4, 1), (.05, .5), (.35, .02), (.68, .4)], [(.72, 1), (.68, -.85)]]),
 "é": (.8, [[(.08, .5), (.62, .6), (.4, 1), (.05, .5), (.35, 0), (.75, .2)], [(.3, 1.35), (.55, 1.65)]]),
 "x": (.75, [[(.05, 1), (.65, .02)], [(.62, 1.02), (.02, 0)]]),
 ",": (.3, [[(.15, .12), (.05, -.3)]])})
MURM = Matrix.Rotation(math.pi / 2, 4, "X")   # dessin (x, y, avant) vers le mur
I3 = lambda p: (p.x, p.y, p.z)
def tx(d, s, x, y, h, m, z=0.03, t=0): d.texte(s, x, y, z, h, m, "Z", t)
def mn(d, s, x, y, h, m, g=1, t=0, z=0.032, e=None):
    c, n = math.cos(math.radians(t)), math.sin(math.radians(t)); ecrit(d, s, lambda u, v: Vector((x + u * c - v * n, y + u * n + v * c, z)), h, e or h * 0.15, m, g)
def souple(o, dess, l, h, f, dos="PapierOmbre"):
    """Papier dessiné à plat, puis plié par f(u, v, d)."""
    d, e = Objet("d"), Objet("e"); dess(d, l / 2, h / 2); aplatir(e, d, I3, lambda q: f(q.x, q.y, 0)); e.bm.normal_update(); V = list(e.bm.verts); I = {v: k for k, v in enumerate(V)}
    dosv = [v.co - v.normal * 0.0011 for v in V]; F = list({frozenset(I[v] for v in q.verts): (dos, tuple(I[v] for v in reversed(q.verts))) for q in e.bm.faces}.values()); maille(e, dosv, F); fusion(o, e)
def aumur(o, dess, l, h, x, z, t=0, corne=0.012, g=0, y=0.0, dos="PapierOmbre", punaises=(), haut=0.0):
    """Papier fixé au mur ; les coins du bas se soulèvent."""
    M = TR(x, y, z) @ MURM @ Matrix.Rotation(math.radians(t), 4, "Z")
    def f(u, v, d): c = lisse((abs(u) * 2 / l - 0.35) / 0.65) * lisse((-v * 2 / h - 0.1) / 0.9); k = lisse((u * 2 / l - 0.5) / 0.5) * lisse((v * 2 / h - 0.6) / 0.4); return M @ Vector((u, v, 0.003 + d + corne * c * (0.8 + 0.9 * perlin(Vector((u * 9 + g, g * 1.3, 2)))) + haut * k))
    souple(o, dess, l, h, f, dos)
    for u, v, m in punaises: p = f(u, v, 0); sur(o, lambda q: tourne(q, [(0, 0.003), (0.003, 0.003), (0.004, 0.0068), (0.009, 0.006), (0.011, 0.0005)], trio(m), 2, 0.03, 8), TR(*p) @ MURM)
def lignes(d, x, y, L, pas, m, r=0.0014, z=0.02):
    for k, w in enumerate(L): fo(d, R4(x, y - k * pas - r, x + w, y - k * pas + r), m, z, 1)
def griffe(d, x, y, l, m, g, r=0.0011, z=0.02):
    """Ligne écrite à la main, illisible."""
    n = max(5, int(l / 0.0042)); trait(d, [(x + l * k / n, y + (0.0026 if k % 2 else -0.0016) * (1 + 0.9 * perlin(Vector((k * 0.7, g, 1)))) + 0.002 * perlin(Vector((k * .2, g, 5)))) for k in range(n + 1)], r, m, z)

# ---------- Lettres ----------
def timbre(d, x, y, m, g):
    fo(d, R4(x - 0.0125, y - 0.015, x + 0.0125, y + 0.015), "PhotoBlanc", 0.012, 1); fo(d, R4(x - 0.01, y - 0.0125, x + 0.01, y + 0.0125), trio(m), 0.013, 0.01, g); fo(d, etoile(x, y, 0.0065, g), "PhotoBlanc", 0.014, 1)
    for k in range(3): trait(d, [(x - 0.036 + q * 0.008, y + 0.007 - k * 0.007 + 0.0018 * math.sin(q * 1.6)) for q in range(5)], 0.0007, "PhotoGrise", 0.0135)
def env(k, g=0):
    def f(d, a, b):
        fond = {0: ("Papier", "PapierOmbre", "PhotoBlanc"), 1: ("EmailBlanc", "EmailBlancOmb", "EmailBlanc"), 2: ("Carton", "CartonSombre", "CartonClair"), 3: ("PhotoBlanc", "Papier", "PhotoBlanc"), 4: ("NoteJaune", "NoteJauneOmb", "NoteJaune"), 5: ("AfficheOrange", "AfficheOrangeOmb", "AfficheOrangeClr"), 6: ("BleuEmail", "BleuSombre", "BleuClair"), 7: ("PapierJauni", "PapierOmbre", "Papier")}[k]
        fo(d, R4(-a, -b, a, b), fond, 0, 0.03, g, 16)
        if k in (0, 2, 3):
            if k == 2: fo(d, R4(-a * 0.55, -b * 0.6, a * 0.6, b * 0.35), "Papier", 0.004, 1)
            timbre(d, a - 0.021, b - 0.022, ("RougeEmail", "LivreVert", "BleuEmail")[(g + k) % 3], g)
            for i, w in enumerate((0.075, 0.062, 0.05)): griffe(d, -a * 0.38, b * 0.05 - i * 0.0165, w, "BleuSombre" if g % 2 else "Encre", g + i)
        if k == 3:
            n = 12
            for i in range(n): x = -a + 2 * a * i / n; w = a / n; m = ("RougeEmail", "BleuEmail")[i % 2]; [fo(d, [(x, y1), (x + w, y1), (x + w * 1.4, y2), (x + w * 0.4, y2)], m, 0.006, 1) for y1, y2 in ((-b, -b + 0.007), (b - 0.007, b)) if x + w * 1.4 <= a]
        if k == 1:
            fo(d, R4(-a, b - 0.03, -a + 0.085, b - 0.006), "BleuEmail", 0.006, 1); tx(d, "ALTÉA", -a + 0.043, b - 0.0182, 0.0125, "PhotoBlanc"); fo(d, R4(-0.004, -b * 0.62, a - 0.014, b * 0.12), ("CartePlan", "CartePlanOmb", "CartePlan"), 0.006, 0.03, g); lignes(d, 0.004, -0.002, (0.06, 0.05, 0.036), 0.012, "Encre", 0.0012)
        if k == 4: tx(d, "AVIS DE PASSAGE", 0, b - 0.022, 0.0125, "Encre"); lignes(d, -a + 0.015, b - 0.04, (2 * a - 0.03, 2 * a - 0.05), 0.012, "NoteJauneOmb", 0.0013); mn(d, "Morel", -0.02, -b * 0.45, 0.011, "BleuSombre", 3)
        if k == 5:
            fo(d, rondf(0, -0.012, min(a, b) * 0.68), ("Croute", "CrouteSombre", "CrouteClaire"), 0.005, 0.02, g); fo(d, rondf(0, -0.012, min(a, b) * 0.56), ("NoteJaune", "PhotoLueur2", "PhotoLueur1"), 0.006, 0.014, g); [fo(d, rondf(0.3 * a * math.cos(w * 1.26 + 0.4), -0.012 + 0.3 * a * math.sin(w * 1.26 + .4), 0.0085, n=7), "RougeEmail", 0.007, 1) for w in range(5)]; tx(d, "PIZZA", 0, b - 0.017, 0.02, "PhotoBlanc")
        if k == 6: tx(d, "SOLDES", 0, b - 0.03, 0.0205, "PhotoBlanc"); fo(d, etoile(0, -0.014, min(a, b) * 0.6, 0.3, 0.72), ("NoteJaune", "NoteJauneOmb", "NoteJaune"), 0.005, 0.02); tx(d, "-50", 0, -0.014, 0.024, "RougeEmail")
        if k == 7: trait(d, [(-a + 0.003, b - 0.003), (0, -0.008), (a - 0.003, b - 0.003)], 0.001, "CartonSombre", 0.004); fo(d, rondf(0, -0.008, 0.009, n=8), "RougeEmail", 0.006, 1)
    return f
TAILLE = {0: (0.18, 0.125), 1: (0.22, 0.11), 2: (0.23, 0.16), 3: (0.19, 0.12), 4: (0.15, 0.13), 5: (0.15, 0.2), 6: (0.14, 0.19), 7: (0.17, 0.12)}
DOS = {2: "CartonSombre", 4: "NoteJauneOmb", 5: "Papier", 6: "Papier"}
def sortie(o, k, x, z, av, a0, courbe_, biais=0.0, g=0, y0=-0.185):
    """Lettre qui sort d'une fente : av dehors, a0 pente au départ."""
    l, h = TAILLE[k]
    def f(u, v, d):
        s = av - h / 2 - v; w = a0 + courbe_ * max(s, 0) / 2 + 0.12 * perlin(Vector((u * 8, s * 7, g))) * (s > 0); s2 = max(s, 0); n = a0 + courbe_ * s2
        return Vector((x + u + s * biais, y0 - (s if s < 0 else s2 * math.cos(w)) - d * math.sin(n) * (s > 0) * -1 * -1, z - s2 * math.sin(w) + d * math.cos(n)))
    souple(o, env(k, g), l, h, f, DOS.get(k, "PapierOmbre"))
def posee(o, k, x, y, z, t, g=0, corne=0.012, pench=0.0):
    l, h = TAILLE[k]; M = TR(x, y, z, t) @ Matrix.Rotation(pench, 4, "X")
    def f(u, v, d): c = lisse((abs(u) * 2 / l - 0.3) / 0.7) * lisse((abs(v) * 2 / h - 0.2) / 0.8) * max(0, 0.45 + perlin(Vector((u * 9 + g, v * 9, g * 1.7)))); return M @ Vector((u, v, 0.0025 + d + corne * c))
    souple(o, env(k, g), l, h, f, DOS.get(k, "PapierOmbre"))
# ---------- Boîtes aux lettres : 2,96 x 0,35 x 0,89 m. Devant en y = -0,19 ----------
NOMS = ("Garnier", "Diallo", "Petit", "Lopez", "Roche", "Costa", "Vidal", "Nguyen", "Faure", "Simon", "Traoré", "Morel", "Bernard", "Haddad", "Martin", "Renaud")
def cases(): return [(i, j, 1.45 - i * 0.3635 - 0.345, 0.335 + j * 0.425, NOMS[i * 2 + j]) for i in range(8) for j in range(2)]
def boites(o):
    # Tôle crème écaillée, trois portes repeintes par les habitants
    peint = {"Costa": "OrangeEmail", "Haddad": "LivreVert", "Petit": "BleuEmail", "Morel": "CremeEmail"}
    for x in (-1.3, 0, 1.3): mou(o, x - 0.035, -0.12, 0, x + 0.035, 0.14, 0.32, 0.006, trio("MetalFonce"), int(x * 3) + 5, bosse=0.002, pas=0.12)
    mou(o, -1.48, -0.165, 0.3, 1.48, 0.185, 1.19, 0.012, ("MetalFonce", "Eclat", "MetalFonce"), 4, bosse=0.003, pas=0.16)
    for i, j, x, z, nom in cases():
        g = i * 2 + j; t = trio(peint.get(nom, "CremeEmail")) if nom in peint else ("CremeEmail", "PapierJauni", "CremeEmail")
        def c(p, t=t, g=g, z=z): b = perlin(p * 16 + Vector((g, 0, 0))) + 0.25 * lisse((z + 0.1 - p.z) / 0.1); return "MetalUse" if b > 0.5 else ton(p, t, 6, g, 0.2)
        creux = (((x + 0.1 + 0.05 * (g % 4), -0.19, z + 0.1), 0.06, 0.012),) if g % 3 == 0 else ()
        mou(o, x + 0.003, -0.192, z + 0.003, x + 0.342, -0.16, z + 0.402, 0.008, c, g, bosse=0.0022, pas=0.06, creux=creux)
        o.boite(x + 0.045, -0.197, z + 0.303, x + 0.3, -0.187, z + 0.339, "Eclat", 0); mou(o, x + 0.04, -0.206, z + 0.332, x + 0.305, -0.19, z + 0.352, 0.005, t, g + 3, bosse=0.001, pas=0.09)
        for k in range(3): o.boite(x + 0.1, -0.1975, z + 0.035 + k * 0.022, x + 0.245, -0.19, z + 0.042 + k * 0.022, "Eclat", 0)
        o.boite(x + 0.16, -0.199, z + 0.118, x + 0.305, -0.19, z + 0.17, "MetalClair", 0.002); o.boite(x + 0.166, -0.2002, z + 0.124, x + 0.299, -0.196, z + 0.164, "Papier" if g % 5 else "PapierJauni", 0)
        if nom == "Morel": ecrit(o, "Morel", plan((x + 0.2325, -0.2014, z + 0.144), "-Y", 2), 0.0125, 0.0026, "BleuSombre", 5)
        else: o.texte(nom, x + 0.2325, -0.2012, z + 0.143, 0.0195, "Encre", "-Y")
        bouton_y(o, x + 0.055, z + 0.17, -0.19, 0.012, 0.007, LAIT, 9); o.boite(x + 0.0535, -0.1985, z + 0.163, x + 0.0565, -0.1965, z + 0.177, "Eclat", 0)
XM, ZF = -0.7125, 0.76 + 0.322   # boîte des Morel
def courrier(o):
    P = {n: (x, z + 0.318) for i, j, x, z, n in cases()}
    def d(n, k, dx, av, a, c, b=0, g=0): x, z = P[n]; sortie(o, k, x + dx, z, av, a, c, b, g, -0.19)
    # Lettres : par avion, factures d'Altéa, kraft, timbres
    d("Petit", 1, 0.17, 0.05, 0.15, 3, 0.1, 1); d("Costa", 3, 0.16, 0.06, -0.1, 4, -0.15, 2); d("Faure", 0, 0.18, 0.045, 0.1, 5, 0.2, 3); d("Haddad", 2, 0.17, 0.07, 0.2, 2, 0, 4); d("Lopez", 1, 0.17, 0.035, 0.05, 2, -0.1, 5); d("Renaud", 7, 0.18, 0.05, 0.1, 3, 0.1, 6)
    for k in range(len(PILE)):
        if PILE[k][0] != 4: pile_morel(o, k)
    haut = ((2, -0.55, -0.03, 8), (1, -0.5, -0.02, -14), (0, -0.58, 0.0, 22), (3, -0.47, -0.04, -4), (7, -0.56, -0.03, 31), (1, -0.52, 0.0, 6), (0, -0.5, -0.05, -20))
    sol_ = ((1, -0.62, -0.36, 28), (3, -0.36, -0.44, -20), (0, -0.5, -0.56, 64), (7, -0.24, -0.33, 12), (2, -0.78, -0.55, -36), (0, -0.7, -0.44, 8))
    for k, (q, x, y, t) in enumerate(haut): posee(o, q, x, y, 1.19 + k * 0.0045, t, k + 2, 0.008)
    for k, (q, x, y, t) in enumerate(sol_): posee(o, q, x, y, 0.0085 + k * 0.003, t, k + 11, 0.016)
PILE = ((1, 0.2, 0.085, 0.75, 4, 0.1), (0, 0.17, 0.095, 0.5, 4, -0.2), (4, 0.23, 0.1, 0.32, 4.5, 0.12), (3, 0.19, 0.1, 0.12, 3.5, -0.1), (2, 0.2, 0.105, -0.06, 2.5, 0.14), (0, 0.18, 0.09, -0.25, 2, -0.22))
def pile_morel(o, k): q, dx, av, a, c, b = PILE[k]; sortie(o, q, XM + dx, ZF - 0.01 + k * 0.0042, av, a, c, b, k + 7, -0.19)
def avis(o):
    """L'avis de passage, à part : Elias le prend en main pour le lire."""
    pile_morel(o, 2)

# ---------- Affiche d'Altéa : 0,7 x 1 m ----------
def reponse(d, a, b):
    mn(d, "Qu'elle pense aussi", -0.03, -b + 0.113, 0.029, "LivreBleu", 3, 2.5, e=0.0044); mn(d, "à l'ascenseur.", 0.05, -b + 0.047, 0.029, "LivreBleu", 8, 3.5, e=0.0044); trait(d, [(-0.09, -b + 0.012), (0.02, -b + 0.014), (0.2, -b + 0.024)], 0.002, "LivreBleu", 0.03)
def affichea(d, a, b):  # La tour qui veille sur la ville, la nuit
    fo(d, R4(-a, -b, a, b), ("Papier", "PapierOmbre", "PhotoBlanc"), 0, 0.06, 2, 8); x, y1, y2 = a - 0.03, -b + 0.19, b - 0.03; masse(d, R4(-x, y1, x, y2), lambda p: degrade(("PhotoNuit3", "TapisFond", "BleuSombre", "BleuEmail", "BleuClair"), (y2 - p.y) / (y2 - y1), p, 1, 0.12, 6), 0.002, 0.045, 1)
    for r, m in ((0.21, "BleuEmail"), (0.15, "BleuClair"), (0.095, "CouetteBleueClair")): fo(d, rondf(0, 0.11, r, n=12), trio(m), 0.003 + (0.25 - r) * 0.002, 0.04, 3, 9)
    H = random.Random(8)
    for k in range(26):
        u, z, r = H.uniform(-x + 0.02, x - 0.02), H.uniform(0.18, y2 - 0.02), H.uniform(0.003, 0.007)
        if z < y2 - 0.165 or (abs(u) > 0.18 and z < y2 - 0.105): fo(d, etoile(u, z, r, k), "PhotoBlanc", 0.004, 1)  # Jamais sur les mots
    for i, (c, w, t, m) in enumerate(((-0.27, 0.05, -0.12, "BleuSombre"), (0.265, 0.055, -0.09, "BleuSombre"), (-0.17, 0.055, -0.05, "TapisFond"), (0.165, 0.05, -0.02, "TapisFond"), (-0.09, 0.035, -0.13, "PhotoNuit3"), (0.09, 0.04, -0.15, "PhotoNuit3"))):
        fo(d, R4(c - w, y1, c + w, t), trio(m), 0.006 + i * 0.0003, 0.04, i, 14)
        for q in range(int(w * 2 / 0.026)):
            for r in range(int((t - y1) / 0.03)):
                if H.random() < 0.62: u, z = c - w + 0.01 + q * 0.026, t - 0.026 - r * 0.03; fo(d, R4(u, z, u + 0.013, z + 0.016), ("PhotoLueur1", "PhotoLueur2", "AfficheOrange")[(q + r + i) % 3], 0.009, 1)
    fo(d, [(-0.052, y1), (0.052, y1), (0.036, 0.24), (-0.036, 0.24)], ("PhotoBlanc", "CarreauClair", "EmailBlanc"), 0.01, 0.03, 4); fo(d, [(0.012, y1), (0.052, y1), (0.036, 0.24), (0.012, 0.24)], ("CarreauClair", "CarreauBleu", "CarreauClair"), 0.011, 0.03, 5); fo(d, R4(-0.003, 0.24, 0.003, 0.3), "PhotoBlanc", 0.01, 1)
    fo(d, rondf(0, 0.14, 0.034, 0.02, n=8), "BleuSombre", 0.012, 1); fo(d, rondf(0, 0.14, 0.0125, n=8), "PhotoBlanc", 0.013, 1); [fo(d, R4(-0.03, 0.09 - k * 0.032, 0.03, 0.097 - k * 0.032), "BleuEmail", 0.012, 1) for k in range(11) if 0.09 - k * 0.032 > y1]
    tx(d, "BELHORIZON", -0.012, y2 - 0.055, 0.061, "PhotoBlanc"); tx(d, "pense à vous.", 0, y2 - 0.125, 0.043, "PhotoBlanc"); fo(d, R4(-x, y1, x, y1 + 0.042), "BleuSombre", 0.015, 1); tx(d, "ALTÉA", 0, y1 + 0.02, 0.026, "PhotoBlanc"); reponse(d, a, b)
def afficheh(o):
    aumur(o, affichea, 0.7, 1.0, 0, 0, -0.8, 0.03, 4, haut=0.045)
    for x, z, t in ((-0.33, 0.485, 42), (-0.33, -0.485, -38), (0.325, 0.44, -55)): sur(o, lambda q: q.boite(-0.05, -0.006, -0.014, 0.05, -0.0046, 0.014, "Plaid", 0), TR(x, 0 if z != 0.44 else -0.03, z) @ Matrix.Rotation(math.radians(t), 4, "Y"))

# ---------- Tableau de liège : 1,4 x 0,8 m ----------
def bout(d, a, b, m, g=0): fo(d, R4(-a, -b, a, b), m, 0, 0.04, g, 16)
def chat(d, a, b):
    bout(d, a, b, ("Papier", "PapierOmbre", "PhotoBlanc"), 3); tx(d, "PERDU", 0, b - 0.032, 0.04, "RougeEmail"); fo(d, R4(-a + 0.02, -0.075, a - 0.02, 0.105), trio("CartePlan"), 0.002, 0.03, 2)
    K = ("AfficheOrange", "AfficheOrangeOmb", "AfficheOrangeClr"); fo(d, courbef([(-0.06, -0.075), (0.06, -0.075), (0.05, -0.02), (0.03, 0.01), (-0.03, 0.01), (-0.05, -0.02)], 2), K, 0.004, 0.018, 1); fo(d, rondf(0, 0.03, 0.05, 0.042), K, 0.006, 0.016, 2)
    for s in (-1, 1): fo(d, [(s * 0.047, 0.04), (s * 0.044, 0.092), (s * 0.014, 0.066)], K, 0.005, 0.02, 3); fo(d, [(s * 0.041, 0.052), (s * 0.04, 0.078), (s * 0.024, 0.065)], "PhotoJoue", 0.007, 1); fo(d, rondf(s * 0.019, 0.034, 0.009, n=8), "PoireClaire", 0.008, 1); fo(d, rondf(s * 0.019, 0.034, 0.003, 0.0085, n=7), "Encre", 0.009, 1); [trait(d, [(s * 0.02, 0.012 - k * 0.006), (s * 0.06, 0.018 - k * 0.012)], 0.0008, "Encre", 0.009) for k in range(2)]; [trait(d, [(s * 0.012 * k, 0.071), (s * 0.01 * k, 0.057)], 0.0024, "OrangeSombre", 0.0075) for k in (0, 1)]
    fo(d, [(-0.006, 0.021), (0.006, 0.021), (0, 0.014)], "PhotoBouche", 0.009, 1); fo(d, rondf(0, -0.045, 0.022, 0.03), "PhotoBlanc", 0.005, 1); mn(d, "Biscotte", 0, -0.107, 0.0185, "Encre", 4, 1); mn(d, "gentil, un peu gros", 0, -0.14, 0.0095, "Encre", 6, -0.5)
def fete(d, a, b):
    masse(d, R4(-a, -b, a, b), lambda p: degrade(("PhotoNuit3", "PhotoNuit2", "PhotoNuit1", "PhotoRose3"), (b - p.y) / (2 * b), p, 2, 0.15, 12), 0, 0.03); tx(d, "FÊTE", 0, b - 0.045, 0.05, "PhotoLueur1"); tx(d, "DES VOISINS", 0, b - 0.09, 0.026, "PhotoBlanc")
    for y, q in ((0.07, 0), (0.0, 1)): L = [(-a + 2 * a * k / 12, y - 0.028 * math.sin(math.pi * k / 12)) for k in range(13)]; trait(d, L, 0.0012, "PhotoBlanc", 0.004); [(fo(d, rondf(x, z - 0.016, 0.013, 0.015, n=8), trio(("AfficheOrange", "NoteJaune", "RougeEmail", "PhotoRose1")[(k + q) % 4]), 0.005, 0.012, k), fo(d, R4(x - 0.005, z - 0.003, x + 0.005, z), "Encre", 0.006, 1)) for k, (x, z) in enumerate(L) if k % 2 == 1]
    fo(d, R4(-a + 0.03, -0.1, a - 0.03, -0.088), "BoisClair", 0.006, 1); [fo(d, R4(x - 0.004, -0.14, x + 0.004, -0.1), "BoisFonce", 0.005, 1) for x in (-a + 0.05, a - 0.05)]
    for k, m in enumerate(("BleuEmail", "ManteauOcre", "LivreVert", "CouetteRose")): x = -0.084 + k * 0.056; fo(d, courbef([(x - 0.016, -0.09), (x + 0.016, -0.09), (x + 0.013, -0.055), (x - 0.013, -0.055)], 2), trio(m), 0.0045, 0.012, k); fo(d, rondf(x, -0.044, 0.0115, n=8), ("PhotoPeau2", "PhotoPeau4", "PhotoPeau1", "PhotoPeau3")[k], 0.0055, 1); fo(d, [(x - 0.012, -0.042), (x + 0.012, -0.042), (x + 0.008, -0.03), (x - 0.008, -0.03)], ("PhotoCheveu1", "PhotoCheveu3", "PhotoCheveu2", "LibelleGris")[k], 0.006, 1)
    tx(d, "samedi, dans la cour", 0, -b + 0.022, 0.0145, "PhotoBlanc")
def piano(d, a, b):
    bout(d, a, b, ("NoteJaune", "NoteJauneOmb", "NoteJaune"), 5); mn(d, "Cours", 0, b - 0.038, 0.0185, "Encre", 2, 1); mn(d, "de piano", 0, b - 0.069, 0.0165, "Encre", 5, 1); fo(d, R4(-a + 0.02, -0.035, a - 0.02, 0.02), "PhotoBlanc", 0.004, 1)
    for k in range(9): x = -a + 0.02 + k * (2 * a - 0.04) / 9; trait(d, [(x, -0.035), (x, 0.02)], 0.0006, "Encre", 0.006); (k % 7 not in (0, 3)) and fo(d, R4(x - 0.0045, -0.012, x + 0.0045, 0.02), "Encre", 0.007, 1)
    for k in range(7):
        x = -a + k * 2 * a / 7
        if k in (1, 4, 5): fo(d, R4(x, -b, x + 2 * a / 7, -b + 0.055), ("LiegeClair", "Liege", "LiegeClair"), 0.009, 1)
        else: trait(d, [(x, -b), (x, -b + 0.055)], 0.0007, "Encre", 0.008); fo(d, R4(x + 0.008, -b + 0.008, x + 0.012, -b + 0.047), "Encre", 0.008, 1)
def mer(d, a, b):
    bout(d, a, b, "PhotoBlanc"); x, y = a - 0.007, b - 0.007; masse(d, R4(-x, -y, x, y), lambda p: degrade(("PhotoCiel2", "PhotoCiel1", "PhotoCreme"), (y - p.y) / (2 * y) * 1.4, p, 1, 0.1, 20), 0.002, 0.018); fo(d, R4(-x, -y, x, 0.0), ("BleuClair", "BleuEmail", "CouetteBleueClair"), 0.003, 0.014, 2, 40); fo(d, courbef([(-x, -y), (x, -y), (x, -0.035), (0.0, -0.026), (-x, -0.036)], 1), ("PhotoCreme", "PhotoMur2" if "PhotoMur2" in matieres else "PapierJauni", "PhotoCreme"), 0.004, 0.014, 3); fo(d, rondf(0.04, 0.03, 0.012, n=9), "PhotoLueur1", 0.004, 1); fo(d, [(-0.03, -0.004), (0.004, -0.004), (-0.003, -0.012), (-0.024, -0.012)], "RougeEmail", 0.006, 1); fo(d, [(-0.012, -0.002), (-0.012, 0.03), (0.006, -0.002)], "PhotoBlanc", 0.006, 1)
def polar(d, a, b):
    bout(d, a, b, "PhotoBlanc"); x = a - 0.009; fo(d, R4(-x, -b + 0.036, x, b - 0.009), trio("PhotoCiel2"), 0.002, 0.02, 1); fo(d, R4(-x, -b + 0.036, x, -b + 0.055), "LivreVert", 0.003, 1)
    for k, (c, h, m) in enumerate(((-0.03, 0.06, "OrangeEmail"), (0.002, 0.052, "BleuEmail"), (0.032, 0.064, "LivrePrune"))): z = -b + 0.036; fo(d, courbef([(c - 0.016, z), (c + 0.016, z), (c + 0.013, z + h * 0.6), (c - 0.013, z + h * 0.6)], 2), trio(m), 0.005 + k * 0.0005, 0.012, k); fo(d, rondf(c, z + h * 0.8, 0.011, n=8), ("PhotoPeau1", "PhotoPeau4", "PhotoPeau2")[k], 0.007, 1); fo(d, [(c - 0.012, z + h * 0.82), (c + 0.012, z + h * 0.82), (c + 0.007, z + h * 1.02), (c - 0.007, z + h * 1.02)], ("PhotoCheveu1", "PhotoCheveu3", "LibelleGris")[k], 0.008, 1)
    mn(d, "le toit", 0, -b + 0.019, 0.0105, "Encre", 3, 2)
def entete(d, a, b, t, k=0.055): bout(d, a, b, ("EmailBlanc", "EmailBlancOmb", "EmailBlanc"), 6); fo(d, R4(-a, b - k, a, b), trio("BleuEmail"), 0.003, 0.04, 2); tx(d, "ALTÉA", 0, b - k * 0.52, k * 0.55, "PhotoBlanc")
def merci(d, a, b): bout(d, a, b, trio("CouetteRoseClair"), 4); mn(d, "Merci", 0, 0.024, 0.0165, "Encre", 6, 3); mn(d, "pour", 0, -0.005, 0.0135, "Encre", 7, 2); mn(d, "la soupe !", 0, -0.035, 0.0135, "Encre", 8, 3)

# Histoire d'Altéa sur le liège
def logo(d, x, y, k, m, z=0.02):
    """Clé verticale dont le haut forme un A."""
    r = 0.0042 * k; trait(d, [(x - 0.024 * k, y - 0.002 * k), (x, y + 0.05 * k), (x + 0.024 * k, y - 0.002 * k)], r, m, z); trait(d, [(x - 0.017 * k, y + 0.013 * k), (x + 0.017 * k, y + 0.013 * k)], r, m, z); trait(d, [(x, y + 0.013 * k), (x, y - 0.052 * k)], r, m, z); [trait(d, [(x, y - q * k), (x + 0.016 * k, y - q * k)], r, m, z) for q in (0.036, 0.05)]
def agauche(d, s, x, y, h, m, z=0.03):
    q = Objet("q"); q.texte(s, 0, y, z, h, m, "Z"); x0 = min(w.co.x for w in q.bm.verts); pose_(d, q, TR(x - x0, 0))
def fermes(d, a, b):
    entete(d, a, b, 0, 0.055); tx(d, "FERMÉ POUR TRAVAUX", 0, b - 0.079, 0.0152, "Encre")
    for k, s in enumerate(("Ascenseur", "Passerelle", "Place", "Local à vélos")): y = b - 0.114 - k * 0.036; fo(d, R4(-a + 0.02, y - 0.007, -a + 0.034, y + 0.007), "RougeEmail", 0.004, 1); agauche(d, s, -a + 0.046, y - 0.001, 0.0145, "Encre"); fo(d, R4(-a + 0.02, y - 0.0185, a - 0.02, y - 0.0175), "PhotoGrise", 0.004, 1)
    tx(d, "Merci de votre patience.", 0, -b + 0.08, 0.0108, "BleuEmail"); mn(d, "Et la suite,", -0.005, -b + 0.052, 0.0135, "RougeEmail", 4, 3); mn(d, "c'est quoi ?", 0.012, -b + 0.027, 0.0135, "RougeEmail", 7, 3)
def plainte(d, a, b):
    bout(d, a, b, ("PapierJauni", "PapierOmbre", "Papier"), 12); mn(d, "Des bruits sous la dalle,", 0, b - 0.03, 0.0105, "BleuSombre", 3, 0.5); mn(d, "toutes les nuits.", -0.02, b - 0.054, 0.0105, "BleuSombre", 5, 0.5)
    for k, w in enumerate((0.19, 0.17, 0.12)): griffe(d, -a + 0.022, b - 0.082 - k * 0.017, w, "BleuSombre", k + 4)
    q = Objet("q"); [fo(q, R4(*z), "RougeEmail", 0.03, 1) for z in ((-0.094, -0.03, 0.094, -0.0265), (-0.094, 0.0265, 0.094, 0.03), (-0.094, -0.0265, -0.0905, 0.0265), (0.0905, -0.0265, 0.094, 0.0265))]; tx(q, "CLASSÉ", 0, 0.0095, 0.0205, "RougeEmail", 0.035); tx(q, "SANS SUITE", 0, -0.0135, 0.0165, "RougeEmail", 0.035); fusion(q, Objet("z")); pose_(d, q, TR(0.008, -b + 0.05, 0, 7))
def reclame(d, a, b):
    bout(d, a, b, ("PhotoCreme", "PapierJauni", "PhotoCreme"), 6); x = a - 0.014; y1, y2 = -b + 0.075, b - 0.014; masse(d, R4(-x, y1, x, y2), lambda p: degrade(("CouetteBleueClair", "CartePlan", "PhotoCiel1", "PhotoCreme"), (y2 - p.y) / (y2 - y1), p, 1, 0.12, 10), 0.002, 0.03)
    fo(d, rondf(0.03, 0.02, 0.058, n=12), ("PhotoLueur2", "AfficheOrange", "PhotoLueur1"), 0.004, 0.02, 2)
    for c, w, h, m in ((-0.075, 0.022, 0.02, "BleuEmail"), (-0.03, 0.02, 0.055, "BleuClair"), (0.02, 0.024, 0.0, "BleuEmail"), (0.072, 0.022, 0.04, "BleuClair")): fo(d, R4(c - w, y1, c + w, h), trio(m), 0.006, 0.025, 3); [fo(d, R4(c - w + 0.007 + i * 0.014, h - 0.017 - j * 0.017, c - w + 0.0145 + i * 0.014, h - 0.008 - j * 0.017), "PhotoCreme", 0.008, 1) for i in range(int(w * 2 / 0.0145)) for j in range(int((h - y1) / 0.0175))]
    fo(d, rondf(0, y2 - 0.045, 0.036, n=12), ("BleuSombre", "TapisFond", "BleuSombre"), 0.01, 0.02); logo(d, 0, y2 - 0.0455, 0.5, "PhotoBlanc"); tx(d, "ALTÉA", 0, -b + 0.055, 0.0275, "BleuSombre"); tx(d, "la clé de votre quartier", 0, -b + 0.031, 0.0108, "BleuSombre"); tx(d, "depuis 40 ans", 0, -b + 0.014, 0.0095, "TerreCuite")
    for L in ([(-a, 0.05), (-0.02, 0.043), (a, 0.052)], [(-0.012, b), (-0.008, 0.0), (-0.011, -b)]): trait(d, L, 0.0006, "PapierOmbre", 0.05)
def petition(d, a, b):
    bout(d, a, b, ("Papier", "PapierOmbre", "PhotoBlanc"), 14); mn(d, "On veut la vérité", 0, b - 0.03, 0.0145, "RougeEmail", 6, 0.5); mn(d, "sur les travaux !", 0.004, b - 0.057, 0.0135, "RougeEmail", 9, 0.5)
    for k, (s, m) in enumerate((("A. Costa", "BleuSombre"), ("M. Haddad", "Encre"), ("P. Simon", "BleuSombre"), ("H. Morel", "OrangeSombre"), ("T. Roche", "Encre"))): y = b - 0.094 - k * 0.0345; fo(d, R4(-a + 0.016, y - 0.0145, a - 0.016, y - 0.0135), "BleuClair", 0.004, 1); mn(d, s, -0.05, y, 0.0115, m, k + 3, 1); griffe(d, 0.03, y, 0.05, m, k + 9, 0.0011)
def liege(o):
    for q in ((-0.7, -0.4, 0.7, -0.352), (-0.7, 0.352, 0.7, 0.4), (-0.7, -0.36, -0.655, 0.36), (0.655, -0.36, 0.7, 0.36)): planche(o, q[0], -0.035, q[1], q[2], 0, q[3], "BoisFonce", int(q[0] * 20 + q[1] * 30) + 40, 0.007, 0.12, 0.002)
    grille(o, lambda i, j: Vector((-0.665 + 1.33 * i / 30, -0.014 - 0.002 * perlin(Vector((i * 0.9, j * 0.9, 3))), -0.36 + 0.72 * j / 16)), 30, 16, ("Liege", "LiegeSombre", "LiegeClair"), 13, 4, double=False)
    Y = -0.0165
    L = ((chat, 0.26, 0.34, -0.51, 0.165, 2, "RougeEmail"), (merci, 0.15, 0.13, -0.565, -0.2, 3, "BleuEmail"), (polar, 0.12, 0.145, -0.405, -0.225, -6, "OrangeEmail"), (fete, 0.3, 0.4, -0.205, 0.137, -1, "NoteJaune"), (plainte, 0.25, 0.225, -0.19, -0.215, 2, "RougeEmail"), (reclame, 0.24, 0.34, 0.095, 0.165, 1.5, "OrangeEmail"),
         (fermes, 0.25, 0.36, 0.365, 0.157, -1, "MetalClair"), (mer, 0.13, 0.1, 0.572, 0.27, -5, "RougeEmail"), (petition, 0.25, 0.29, 0.165, -0.195, -2, "LivreVert"), (piano, 0.2, 0.26, 0.445, -0.2, 3, "BleuEmail"))
    for k, (f, l, h, x, z, t, m) in enumerate(L): aumur(o, f, l, h, x, z, t, 0.014, k * 2 + 1, Y, punaises=((0, h / 2 - 0.0065, m),) if l < 0.23 else ((-l / 2 + 0.01, h / 2 - 0.01, m), (l / 2 - 0.01, h / 2 - 0.01, m)))

# ---------- Ascenseur en panne : 1,4 x 0,78 x 2,4 m. Façade en y = -0,385 ----------
def travaux(d, a, b):
    entete(d, a, b, 0, 0.085); fo(d, R4(-a + 0.02, 0.03, a - 0.02, 0.085), trio("NoteJaune"), 0.003, 0.04); tx(d, "FERMÉ", 0, 0.056, 0.038, "Encre"); tx(d, "POUR TRAVAUX", 0, -0.005, 0.027, "Encre"); lignes(d, -a + 0.03, -0.045, (0.25, 0.22, 0.24, 0.14), 0.018, "PhotoGrise", 0.0024); tx(d, "Reprise : bientôt", 0, -b + 0.05, 0.022, "Encre")
def sport(d, a, b):
    bout(d, a, b, ("NoteJaune", "NoteJauneOmb", "NoteJaune"), 5); mn(d, "Merci à Altéa", 0, 0.084, 0.0195, "Encre", 2, 2); mn(d, "pour la salle", 0, 0.036, 0.0195, "Encre", 4, 1); mn(d, "de sport !", 0.005, -0.012, 0.0195, "Encre", 5, 2)
    for k in range(5): trait(d, [(-0.09 + k * 0.034, -0.11 + k * 0.0125), (-0.056 + k * 0.034, -0.11 + k * 0.0125), (-0.056 + k * 0.034, -0.0975 + k * 0.0125)], 0.002, "RougeEmail", 0.02)
main.LETTRES["A"] = (1.05, [[(.02, 0), (.5, 1.85), (.98, 0)], [(.2, .65), (.82, .7)]])
def encore(d, a, b):
    bout(d, a, b, trio("CouetteRoseClair"), 5); mn(d, "Encore", 0, 0.03, 0.028, "Encre", 2, 2); mn(d, "en panne...", 0, -0.03, 0.021, "Encre", 4, 1)
def sante(d, a, b):
    """Affichette d'Altéa pour ceux qui montent à pied."""
    entete(d, a, b, 0, 0.085); tx(d, "L'ESCALIER,", 0, 0.085, 0.029, "Encre"); tx(d, "C'EST BON", 0, 0.045, 0.029, "Encre"); tx(d, "POUR VOUS", 0, 0.005, 0.029, "Encre")
    for k in range(6): fo(d, R4(-0.105 + k * 0.035, -0.175, -0.07 + k * 0.035, -0.155 + k * 0.021), trio("BleuEmail"), 0.003, 0.05, k)
    trait(d, [(-0.09, -0.115), (0.03, -0.043)], 0.004, "RougeEmail", 0.02); trait(d, [(0.005, -0.04), (0.03, -0.043), (0.024, -0.068)], 0.004, "RougeEmail", 0.02)
FEUILLES_BAS = ((travaux, 0.32, 0.44, 0.31, 1.58, -1.2), (sport, 0.26, 0.29, -0.33, 1.5, 3))
FEUILLES_HAUT = ((encore, 0.25, 0.19, 0.3, 1.42, 4), (sante, 0.31, 0.42, -0.33, 1.6, -2))
def feuille_scotchee(o, k, feuille, F=-0.46):
    """Une feuille et ses deux bouts de scotch, sur la porte de l'ascenseur."""
    f, l, h, x, v, a = feuille
    aumur(o, f, l, h, x, v, a, 0.02, 3 + k * 3, F - 0.002)
    for s in (-1, 1): sur(o, lambda q: q.boite(-0.03, -0.006, -0.011, 0.03, -0.0046, 0.011, "Plaid", 0), TR(x + s * (l / 2 - 0.012), F - 0.002, v + h / 2 - 0.006) @ Matrix.Rotation(math.radians(-42 * s), 4, "Y"))
def ascenseur(o, haut=2.695, feuilles=FEUILLES_BAS, grand=False):
    """La gaine monte jusqu'au plafond : l'ascenseur continue à l'étage du dessus. grand : plus large, bouton d'appel sur la façade."""
    F, L, D, HP = (-0.5, 0.95, 0.73, 2.25) if grand else (-0.46, 0.8, 0.62, 2.2)  # avant, demi-largeur, demi-ouverture, haut des portes
    # Gaine : montants, linteau jusqu'au plafond, corniche, fond noir
    t = trio("MetalFonce"); pl = lambda *q, g: mou(o, *q, 0.01, t, g, bosse=0.003, pas=0.14)
    pl(-L, F, 0, -D, 0.4, haut, g=2); pl(D, F, 0, L, 0.4, haut, g=5); pl(-D - 0.01, F, HP, D + 0.01, 0.4, haut, g=8); pl(-L - 0.02, F - 0.025, haut - 0.07, L + 0.02, 0.4, haut, g=11); o.boite(-D - 0.01, F + 0.26, 0, D + 0.01, 0.392, HP + 0.02, "PlastiqueNoir", 0); o.boite(-D, F - 0.025, 0, D, F + 0.26, 0.02, "NezMarche", 0.003)
    # Deux battants d'acier cabossés, restés entrouverts
    def c(p): b = perlin(p * 7) + 0.3 * lisse((0.35 - p.z) / 0.35); return "MetalUse" if b > 0.42 else ton(p, ("MetalClair", "MetalOmbre", "MetalClair"), 3.2, 2, 0.16)
    for x1, x2, cr in ((-D, -0.055, (((-0.34, F + 0.005, 0.7), 0.13, 0.03), ((-0.47, F + 0.005, 1.1), 0.07, 0.014))), (0.035, D, (((0.23, F + 0.005, 0.45), 0.1, 0.022),))): mou(o, x1, F + 0.005, 0.025, x2, F + 0.06, HP, 0.008, c, int(x1 * 9) + 8, bosse=0.003, pas=0.09, creux=cr); x3, x4 = (x1 + 0.06, x2 - 0.06); [o.boite(x3, F - 0.002, z, x4, F + 0.008, z + 0.012, "MetalOmbre", 0) for z in (2.04, 0.16)]
    for x in (-0.075, 0.045): o.boite(x, F - 0.002, 0.03, x + 0.022, F + 0.06, HP - 0.02, "PlastiqueNoir", 0.003)
    # Cadran à aiguille, entre deux flèches
    z = (HP + haut - 0.07) / 2; sur(o, lambda q: tourne(q, [(0, 0.125), (0.012, 0.123), (0.016, 0.11), (0.017, 0.0005)], lambda p: "CremeEmail" if math.hypot(p.x, p.y) < 0.109 else ton(p, LAIT, 20, 2), 3, 0.01, 20), TR(0, F, z) @ MURM)
    for k in range(5): a = math.radians(160 - k * 35); o.texte(str(k), 0.084 * math.cos(a), F - 0.0185, z + 0.084 * math.sin(a) - 0.004, 0.022, "Encre", "-Y")
    o.tube([(0, F - 0.021, z), (0.066 * math.cos(0.75), F - 0.021, z + 0.066 * math.sin(0.75))], 0.0035, "RougeEmail", 4); bouton_y(o, 0, z, F - 0.017, 0.009, 0.007, LAIT, 8)
    for x, s in ((-0.27, 1), (0.27, -1)): mou(o, x - 0.07, F - 0.014, z - 0.07, x + 0.07, F + 0.004, z + 0.07, 0.005, trio("PlastiqueNoir"), 3, bosse=0.001, pas=0.06); sur(o, lambda q: fo(q, [(0, 0.04 * s), (-0.042 * s, -0.032 * s), (0.042 * s, -0.032 * s)], trio("MetalClair"), 0.003, 0.04, 2), TR(x, F - 0.0165, z) @ MURM)
    # Feuilles scotchées, différentes à chaque étage
    for k, q in enumerate(feuilles): feuille_scotchee(o, k, q, F)
    # Bouton d'appel : sur le montant de droite, ou sur le mur du fond
    bx, by = ((D + L) / 2 + 0.005, F - 0.018) if grand else (-0.9225, 0.375)
    mou(o, bx - 0.0425, by, 1.0, bx + 0.0425, by + 0.021, 1.22, 0.005, trio("MetalClair"), 3, bosse=0.001, pas=0.05); [bouton_y(o, bx, v, by + 0.001, 0.017, 0.009, trio("PlastiqueNoir"), 10) for v in (1.07, 1.15)]
