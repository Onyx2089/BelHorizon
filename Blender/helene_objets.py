"""Objets de la chambre d'Hélène choisis par Arthur sur photos. Toujours à facettes, au bruit de Perlin. Les images sont à plat."""
from elias_objets import *


VERT = ("LivreVert", "LivreVertOmb", "LivreVertClr"); ROSE = ("CouetteRose", "CouetteRoseOmb", "CouetteRoseClair"); CREME = ("CremeEmail", "PapierJauni", "Papier"); OCRE = ("ManteauOcre", "ManteauOcreOmb", "ManteauOcreClr")
def sur(o, f, M, *a): d = Objet("t"); f(d, *a); pose_(o, d, M)
def use(tons, g, seuil=0.56): return lambda p: "BoisClair" if perlin(p * 14 + Vector((g, 0, 0))) > seuil else ton(p, tons, 5, g, 0.25)
def fleur(o, c, axe, r, n, tons, coeur, creux=0.35, large=0.42):
    """Fleur : pétales pointus autour d'un coeur. axe : vers où elle regarde."""
    a = Vector(axe).normalized(); u = a.orthogonal().normalized(); w = a.cross(u); c = Vector(c)
    for k in range(n):
        t = 2 * math.pi * k / n; e = u * math.cos(t) + w * math.sin(t); s = a.cross(e); L = [c, c + e * r * 0.55 + s * r * large + a * r * creux * 0.6, c + e * r + a * r * creux, c + e * r * 0.55 - s * r * large + a * r * creux * 0.6]; maille(o, L, [(tons[k % len(tons)], (0, 3, 2, 1))]); maille(o, [p - a * 0.0008 for p in L], [(tons[-1], (0, 1, 2, 3))])
    if coeur: d = Objet("t"); tourne(d, [(0, 0.0005), (0, r * 0.22), (r * 0.16, r * 0.17), (r * 0.2, 0.0005)], (coeur,) * 3, 1, 0.01, 7); pose_(o, d, Matrix.Translation(c) @ a.to_track_quat("Z", "Y").to_matrix().to_4x4())

def rang(o, x1, x2, z, g, C, haut=0.27, pench=False):
    H = random.Random(g); x = x1; k = 0
    while True:
        e = H.uniform(0.022, 0.05)
        if x + e > x2 - (0.075 if pench else 0): break
        d = Objet("t"); livre(d, 0, e, H.uniform(haut * 0.68, haut), 0.21, C[(k * 5 + k // 3 + g) % len(C)], g * 9 + k, 0, z, 0); pose_(o, d, TR(x + e / 2, -0.15, 0, -90)); x += e + 0.0015; k += 1
    if pench: d = Objet("t"); livre(d, 0, 0.032, haut * 0.86, 0.2, C[(g + 2) % len(C)], g + 70, 14, z, 0); pose_(o, d, TR(x + 0.05, -0.15, 0, -90))
def pileh(o, x, z, n, g, C):
    H = random.Random(g)
    for k in range(n): e, l = H.uniform(0.024, 0.038), H.uniform(0.2, 0.245); q = x + H.uniform(-0.008, 0.008); mou(o, q - l / 2, -0.13, z, q + l / 2, 0.04 + 0.01 * (k % 2), z + e, 0.005, trio(C[(k * 3 + g) % len(C)]), k + g, bosse=0.0012, pas=0.08); o.boite(q - l / 2 - 0.001, -0.12, z + 0.005, q - l / 2 + 0.004, 0.03, z + e - 0.005, "PapierOmbre", 0); o.boite(q - l * 0.25, 0.037 + 0.01 * (k % 2), z + e * 0.3, q + l * 0.2, 0.0425 + 0.01 * (k % 2), z + e * 0.7, ("Laiton", "Papier")[k % 2], 0); z += e + 0.001
def globe(o, x, z):
    tourne_ = Objet("t"); tourne(tourne_, [(0, 0.001), (0, 0.055), (0.012, 0.058), (0.022, 0.03), (0.035, 0.012), (0.05, 0.0005)], trio("BoisFonce"), 2, 0.02, 10); fusion(o, tourne_, x, 0.02, z); d = Objet("t"); R = 0.078; tourne(d, [(-R * math.cos(k * math.pi / 8), max(0.0005, R * math.sin(k * math.pi / 8))) for k in range(9)], lambda p: "LivreVertClr" if perlin(p * 24 + Vector((3, 1, 0))) > 0.1 else ("BleuEmail" if perlin(p * 40) > 0 else "BleuClair"), 3, 0.01, 12); pose_(o, d, TR(x, 0.02, z + 0.135) @ Matrix.Rotation(0.4, 4, "Y"))
    o.tube([(x + 0.09 * math.sin(a), 0.02, z + 0.135 - 0.09 * math.cos(a)) for a in [k * math.pi / 8 for k in range(9)]], 0.0045, "Laiton", 5)
def boitec(o, x, z, m, g): mou(o, x - 0.1, -0.12, z, x + 0.1, 0.09, z + 0.12, 0.005, trio(m), g, bosse=0.002, pas=0.06); mou(o, x - 0.106, -0.126, z + 0.1, x + 0.106, 0.096, z + 0.14, 0.005, trio(m), g + 2, bosse=0.002, pas=0.06); o.boite(x - 0.04, 0.0895, z + 0.03, x + 0.04, 0.0925, z + 0.075, "PhotoBlanc", 0)
def lierre(o, x, z, g):
    fusion(o, bol(0.058, 0.085, ("TerreCuite", "TerreSombre", "TerreClaire"), "Terreau", g, 10, 0.7), x, 0.0, z); H = random.Random(g)
    for k in range(9):
        a = H.uniform(0.2, 2.9) if k < 6 else H.uniform(0, 6.28); L = H.uniform(0.05, 0.2) if k < 6 else 0.05; P = [Vector((x, 0, z + 0.08)), Vector((x + 0.05 * math.cos(a), 0.05 * math.sin(a), z + 0.125)), Vector((x + 0.09 * math.cos(a), 0.095 * math.sin(a), z + 0.09)), Vector((x + 0.1 * math.cos(a), 0.11 * math.sin(a) + 0.01, z + 0.09 - L))]
        if P[3].y < 0.09 and k < 6: P[3] = Vector((x + 0.1 * math.cos(a), 0.11, z + 0.09 - L))
        if k >= 6: P = P[:3]
        c = courbe(P, 0.028); o.tube(c, 0.0018, "Feuille2", 4)
        for i, p in enumerate(c[1:]): s = Vector((math.cos(i * 2.4 + k), 0.5 + 0.5 * math.sin(i * 1.3), 0.15 - 0.5 * (i % 2))).normalized(); feuille(o, p, s, 0.038, 0.013, 0.008, ("Feuille2", "LivreVert", "Feuille2Clr"), k * 7 + i)
def biblio(o):
    C = ["LivreBleu", "LivreVert", "LivreRouge", "LivreOcre", "Plaid", "LivrePrune", "BleuEmail", "OrangeSombre", "ManteauOcre"]; bois = "BoisClair"
    # Bois, dos sombre, bien remplie, lierre qui tombe
    o.boite(-0.48, -0.19, 0.0, 0.48, -0.172, 1.88, "BoisFonce", 0)
    for s in (-1, 1): planche(o, min(s * 0.5, s * 0.468), -0.19, 0, max(s * 0.5, s * 0.468), 0.175, 1.87, bois, 4 + s, 0.005, 0.15)
    planche(o, -0.5, -0.19, 1.86, 0.5, 0.19, 1.9, bois, 8, 0.009, 0.13, 0.002); planche(o, -0.47, 0.13, 0, 0.47, 0.16, 0.06, "BoisFonce", 3, 0.004)
    for i in range(5): planche(o, -0.468, -0.175, 0.06 + i * 0.365, 0.468, 0.165, 0.085 + i * 0.365, bois, 10 + i, 0.004, 0.14)
    Z = [0.086 + i * 0.365 for i in range(5)]
    rang(o, -0.455, 0.45, Z[0], 3, C, 0.28); rang(o, -0.455, 0.12, Z[1], 5, C, 0.27, True); boitec(o, 0.31, Z[1], "Carton", 4); globe(o, -0.33, Z[2]); rang(o, -0.2, 0.455, Z[2], 7, C, 0.28); rang(o, -0.455, 0.0, Z[3], 9, C, 0.26, True); pileh(o, 0.16, Z[3], 4, 2, C); rang(o, 0.3, 0.458, Z[3], 14, C, 0.27); rang(o, -0.455, 0.2, Z[4], 11, C, 0.27, True); lierre(o, 0.33, Z[4], 5)

def rideauxh(o):
    metal = "BoisFonce"; o.tube([(-1.0, -0.17, 2.36), (1.0, -0.17, 2.36)], 0.012, metal, 8)
    for s in (-1, 1): d = Objet("t"); tourne(d, [(0, 0.0005), (0, 0.013), (0.014, 0.024), (0.03, 0.02), (0.046, 0.0005)], trio(metal), 2, 0.02, 8); pose_(o, d, TR(s * 1.0, -0.17, 2.36) @ Matrix.Rotation(s * math.pi / 2, 4, "Y")); o.tube([(s * 0.9, 0, 2.36), (s * 0.9, -0.17, 2.36)], 0.008, metal, 5)
    nu, nv = 24, 18
    for s in (-1, 1):
        g = 25 + 3 * s
        def P(i, j):
            u, t = i / nu, j / nv; z = 2.34 - 1.41 * t; serre = 0; l = (0.34 + 0.03 * lisse(t)) * (1 - 0.62 * serre); ph = (u * 4.4 + 0.5 * perlin(Vector((u * 3, z * 0.8, g))) * lisse(t * 3)) * 2 * math.pi; a = (0.027 + 0.012 * perlin(Vector((u * 2, z * 1.3, g + 5)))) * (1 - 0.45 * serre)
            return Vector((s * (0.965 - u * l - 0.01 * perlin(Vector((z * 2, u * 2, g + 2)))), min(-0.115, -0.165 + math.cos(ph) * a + 0.01 * perlin(Vector((u * 4, z * 3.5, g + 8)))), z + (0.012 * perlin(Vector((u * 5, 1, g))) if j == nv else 0)))
        def c(i, j, m):
            k = (m.y + 0.165) / 0.026 + 0.7 * perlin(m * 6)
            return ("LivreVert" if k < 0.3 else "LivreVertOmb") if j in (nv - 2, nv - 4) else "PapierOmbre" if k > 0.4 else "CremeEmail"
        grille(o, P, nu, nv, c)
        H = random.Random(g)
        for q in range(15): i, j = H.randint(3, nu - 4), 1 + (q * 7) % (nv - 6); p = P(i, j) + Vector((0, -0.006, 0)); m = ("CouetteRose", "ManteauOcre", "CouetteRoseClair")[q % 3]; feuille(o, p + Vector((0.004, 0, -0.008)), Vector((0.5 * (-1) ** q, -0.12, -1)), 0.035, 0.011, 0.0, ("LivreVert", "Feuille2", "LivreVertClr"), q); fleur(o, p + Vector((0, -0.004, 0)), (0, -1, 0), 0.026, 6, (m,), "NoteJaune", 0.1)
        for k in range(7): x = s * (0.955 - 0.31 * k / 6); boucle(o, [Vector((x, -0.17 + 0.021 * math.cos(q * math.pi / 4), 2.352 + 0.021 * math.sin(q * math.pi / 4))) for q in range(8)], 0.0035, metal, 5)

def lith(o):
    def drap(coul, y1, y2, z, g, tombe, nu=26, nv=20, ep=0, k=1.165): d = Objet("t"); couette(d, coul, y1, y2, z, g, tombe, nu, nv, ep); pose_(o, d, Matrix.Diagonal((k, 1, 1, 1)))
    haut = lambda x, y, g: 0.4925 + 0.0045 + (0.016 * perlin(Vector((x / 1.165 * 4, y * 3.2, g))) + 0.01 * perlin(Vector((x / 1.165 * 9, y * 8, g + 4))) - 0.006) * lisse(min(1, max(0, (0.6 - abs(x / 1.165)) / 0.12)))
    for x in (-0.68, 0.68):
        for y in (-0.85, 0.85): manche(o, (x, y, 0), (x, y, 0.1), 0.026, 0.036, "BoisClair", 2)
    # Cadre crème, couette vert sauge semée de fleurs, coussins ocre
    t = use(CREME, 3); mou(o, -0.748, -0.922, 0.08, 0.748, 0.922, 0.28, 0.01, t, 3, bosse=0.002, pas=0.15); mou(o, -0.695, -0.85, 0.26, 0.695, 0.905, 0.44, 0.05, trio("DrapBlanc"), 3, bosse=0.006, pas=0.18)
    drap(lambda i, j, m: ton(m, ("VertSauge", "VertSaugeOmb", "VertSaugeClr"), 5, 3, 0.2), -0.91, 0.28, 0.492, 6, 0.29); mou(o, -0.742, 0.1, 0.4, 0.742, 0.31, 0.506, 0.028, CREME, 5, bosse=0.008, pli=0.004, pas=0.1); H = random.Random(4); L = []
    while len(L) < 24:
        x, y = H.uniform(-0.66, 0.66), H.uniform(-0.84, 0.05)
        if any((x - a) ** 2 + (y - b) ** 2 < 0.02 for a, b in L): continue
        L.append((x, y)); q = len(L); z = haut(x, y, 6) + 0.002; m = (("CouetteRose", "CouetteRoseClair"), ("NoteJaune", "ManteauOcre"), ("Papier", "PhotoBlanc"))[q % 3]
        for s in (-1, 1): a = q * 1.1 + s * 0.7; feuille(o, Vector((x, y, z)), Vector((math.cos(a), math.sin(a), 0)), 0.055, 0.014, 0, ("LivreVert", "Feuille2", "LivreVertClr"), q)
        fleur(o, (x, y, z + 0.003), (0, 0, 1), 0.032 + 0.008 * (q % 2), 6, m, "OrangeEmail" if q % 3 else "BoisFonce", 0.08)
    for x in (-0.36, 0.36): oreiller(o, (x, 0.65, 0.497), 0.62, 0.42, 0.165, Matrix.Rotation(0.04 if x > 0 else -0.05, 3, "Z"), trio("DrapBlanc"), 7 + int(x * 9), "LivreVert")

def toileh(o, l, h):  # Maison sur la colline, champ de fleurs
    ciel(o, l, h, ("PhotoCreme", "PhotoCiel1", "PhotoCiel2", "PhotoCiel2"), -0.2, 1.0, 0.0, 0.05, 2)
    for i, (x, y, r) in enumerate(((-0.28, 0.17, 0.085), (-0.2, 0.19, 0.06), (0.12, 0.23, 0.08), (0.05, 0.21, 0.05))): fo(o, rondf(x, y, r, r * 0.4, 9), ("PhotoBlanc", "PhotoCiel1", "PhotoBlanc"), 0.004 + i * 0.0001, 0.03, i, 20)
    fo(o, courbef([(-0.45, 0.01), (-0.3, 0.09), (-0.12, 0.03), (0.08, 0.1), (0.27, 0.04), (0.45, 0.08)], 3)[:16] + [(0.45, -0.1), (-0.45, -0.1)], ("BleuClair", "BleuEmail", "PhotoCiel2"), 0.005, 0.045, 3, 11)
    fo(o, [(max(-0.45, min(0.45, p.x)), p.y) for p in courbef([(-0.45, -0.06), (-0.2, -0.045), (0.05, 0.02), (0.22, 0.045), (0.45, 0.0)], 4)[:17]] + [(0.45, -0.3), (-0.45, -0.3)], ("LivreVertClr", "LivreVert", "Poire"), 0.006, 0.045, 5, 11)
    fo(o, R4(0.12, 0.03, 0.24, 0.115), ("PhotoCreme", "PapierOmbre", "PhotoBlanc"), 0.007, 0.03); fo(o, [(0.1, 0.112), (0.26, 0.112), (0.215, 0.18), (0.145, 0.18)], ("RougeEmail", "RougeEmailOmb", "AfficheOrange"), 0.008, 0.028); fo(o, R4(0.2, 0.165, 0.217, 0.205), "RougeEmailOmb", 0.0075, 0.04); fo(o, R4(0.165, 0.03, 0.19, 0.075), "BoisFonce", 0.008, 0.04)
    for x in (0.13, 0.205): fo(o, R4(x, 0.065, x + 0.022, 0.092), "PhotoLueur1", 0.008, 0.04)
    trait(o, [(-0.22, -0.05), (-0.215, 0.02), (-0.23, 0.06)], 0.009, "BoisFonce", 0.007)
    for i, (x, y, r) in enumerate(((-0.22, 0.1, 0.075), (-0.27, 0.06, 0.05), (-0.17, 0.065, 0.055))): fo(o, rondf(x, y, r, n=9, t=i), ("LivreVert", "LivreVertOmb", "LivreVertClr"), 0.008 + i * 0.0002, 0.026, i, 24)
    fo(o, courbef([(0.17, 0.03), (0.19, 0.03), (0.13, -0.06), (0.17, -0.15), (0.1, -0.3), (-0.04, -0.3), (0.07, -0.15), (0.08, -0.06)], 3), ("PhotoLueur2", "PhotoCreme", "PhotoLueur1"), 0.0065, 0.035, 2); H = random.Random(3)
    for k in range(75):
        x, y = H.uniform(-0.43, 0.43), H.uniform(-0.285, -0.05); r = 0.006 + 0.012 * (-y / 0.29) ** 1.5
        if abs(x - 0.06) < 0.09: continue
        fo(o, etoile(x, y, r * 1.25, k, 0.62), ("CouetteRose", "NoteJaune", "PhotoBlanc", "RougeEmail")[k % 4], 0.009 + k * 0.00001, 0.05); fo(o, rondf(x, y, r * 0.35, n=6, k=1), "BoisFonce" if k % 4 in (1, 3) else "NoteJaune", 0.0105, 0.05)
def tableauh(o):
    d = Objet("t"); affiche(d, lambda p, l, h: toileh(p, 0.45, 0.3), 0.9, 0.6); M = Matrix.Diagonal((0.94, 1, 0.91, 1)); pose_(o, d, M @ Matrix.Translation((0, -0.006, 0))); m = "BoisClair"
    for a, b, c, e in ((-0.45, -0.3, 0.45, -0.268), (-0.45, 0.268, 0.45, 0.3), (-0.45, -0.27, -0.418, 0.27), (0.418, -0.27, 0.45, 0.27)): planche(o, a, -0.028, b, c, 0, e, m, int(a * 9 + b * 20) + 9, 0.006, 0.09, 0.002)

def chevet(o):
    # Peint crème, un tiroir vert, une niche avec un panier
    t = use(CREME, 5)
    for a, b, c, d, e, f in ((-0.38, -0.355, 0.06, -0.35, 0.365, 0.57), (0.35, -0.355, 0.06, 0.38, 0.365, 0.57), (-0.36, -0.35, 0.06, 0.36, 0.36, 0.09), (-0.36, -0.35, 0.335, 0.36, 0.36, 0.36), (-0.36, 0.34, 0.08, 0.36, 0.365, 0.57)): mou(o, a, b, c, d, e, f, 0.004, t, int(a * 9 + c * 20) + 9, bosse=0.0012, pas=0.13)
    planche(o, -0.4, -0.375, 0.562, 0.4, 0.375, 0.6, "BoisClair", 5, 0.01, 0.12, 0.002)
    for x in (-0.34, 0.34):
        for y in (-0.31, 0.32): manche(o, (x, y, 0), (x, y, 0.07), 0.019, 0.026, "BoisClair", 3)
    mou(o, -0.342, -0.372, 0.368, 0.342, -0.345, 0.555, 0.007, ("VertSauge", "VertSaugeOmb", "VertSaugeClr"), 6, bosse=0.0015, pas=0.1); bouton_y(o, 0, 0.462, -0.372, 0.019, 0.012, trio("Laiton"), 8)
    def osier(i, j, m): return ("LiegeClair", "LiegeSombre", "Carton")[(i + j) % 2 if perlin(m * 14) < 0.3 else 2]
    for j in range(4): z = 0.105 + j * 0.026; k = 1 + 0.02 * j; o.tube([(x * k, y * k - 0.02, z) for x, y in [(0.24 * (abs(math.cos(a)) ** 0.5) * (1 if math.cos(a) > 0 else -1), 0.2 * (abs(math.sin(a)) ** 0.5) * (1 if math.sin(a) > 0 else -1)) for a in [q * math.pi / 8 for q in range(17)]]], 0.0145, ("LiegeClair", "LiegeSombre")[j % 2], 6)
    for k, (x, m) in enumerate(((-0.13, "CouetteRose"), (0.0, "ManteauOcre"), (0.13, "BleuEmail"))): d = Objet("t"); R = 0.056; tourne(d, [(-R * math.cos(q * math.pi / 6), max(0.0005, R * math.sin(q * math.pi / 6))) for q in range(7)], trio(m), k, 0.06, 9); fusion(o, d, x, -0.08 + 0.03 * (k % 2), 0.243); [boucle(o, [Vector((x, -0.08 + 0.03 * (k % 2), 0.243)) + Matrix.Rotation(0.5 * w + k, 3, "Z") @ Vector((0.0575 * math.cos(q * math.pi / 6), 0.0, 0.0575 * math.sin(q * math.pi / 6))) for q in range(12)], 0.0025, m + "Clr", 4) for w in range(4)]
    o.boite(-0.22, -0.2, 0.1, 0.22, 0.16, 0.165, "LiegeSombre", 0)
def livresh(o):
    # Livre ouvert, crayon, et un livre fermé dessous
    cahier(o, 0.0, 0.0, 0, 0.18, 0.25, 0.03, 92, ("LivreBleu", "TapisFond", "PhotoBleue"), 4); d = Objet("t")
    for s in (-1, 1):
        mou(d, min(0, s * 0.135), -0.092, 0, max(0, s * 0.135), 0.092, 0.005, 0.002, ("CouetteRose", "CouetteRoseOmb", "CouetteRoseClair"), 3 + s, bosse=0.0008, pas=0.05)
        grille(d, lambda i, j: Vector((s * 0.128 * i / 6, (-0.086 + 0.172 * j / 6) * s, 0.0055 + 0.019 * math.sin(math.pi * min(1, (i / 6) ** 0.6)) * (1 - 0.35 * i / 6) + 0.002 * (1 - i / 6) + 0.0015 * perlin(Vector((i * 0.7, j * 0.7, s))))), 6, 6, ("Papier", "PapierOmbre", "PhotoBlanc"), 4 + s, 9)
        for y in (-1, 1): L = [(s * 0.128 * i / 6, y * 0.0862, 0.0055 + 0.019 * math.sin(math.pi * min(1, (i / 6) ** 0.6)) * (1 - 0.35 * i / 6)) for i in range(7)]; [maille(d, [Vector(a), Vector(b), Vector((b[0], b[1], 0.004)), Vector((a[0], a[1], 0.004))], [("PapierOmbre", (0, 1, 2, 3) if s * y < 0 else (3, 2, 1, 0))]) for a, b in zip(L, L[1:])]
        maille(d, [Vector((s * 0.128, y, h)) for y, h in ((-0.086, 0.004), (0.086, 0.004), (0.086, 0.0065), (-0.086, 0.0065))], [("PapierOmbre", (0, 1, 2, 3) if s > 0 else (3, 2, 1, 0))])
        for k in range(8):
            y = 0.066 - k * 0.0185; b = 0.112 if k % 3 != 2 else 0.08
            for q in range(4): a_, b_ = 0.028 + (b - 0.028) * q / 4, 0.028 + (b - 0.028) * (q + 1) / 4; hh = lambda x: 0.0085 + 0.019 * math.sin(math.pi * min(1, (x / 0.128) ** 0.6)) * (1 - 0.35 * x / 0.128); xs = [s * a_, s * b_]; maille(d, [Vector((xs[0], y, hh(a_))), Vector((xs[1], y, hh(b_))), Vector((xs[1], y + 0.0024, hh(b_))), Vector((xs[0], y + 0.0024, hh(a_)))], [("LibelleGris", (0, 1, 2, 3) if s > 0 else (3, 2, 1, 0))])
    pose_(o, d, TR(0.0, 0.0, 0.032, -8)); crayon(o, (-0.15, -0.115, 0.0055), (-0.02, -0.15, 0.0055), 0.0045, "FilRouge", True)

def lampeh(o):
    lum = lambda p: ton(p, ("LampePapier", "LampeOmbre", "LampeClaire"), 13, 3, 0.12)
    # Lampe à vitrail, pied de laiton
    tourne(o, [(0, 0.001), (0, 0.062), (0.007, 0.066), (0.014, 0.05), (0.022, 0.024), (0.04, 0.012), (0.07, 0.015), (0.085, 0.011), (0.13, 0.009), (0.2, 0.008), (0.2, 0.0005)], ("Laiton", "LaitonOmb", "LaitonClr"), 2, 0.02, 11); n = 14; Q = [(0.15, 0.125), (0.185, 0.122), (0.225, 0.104), (0.262, 0.072), (0.285, 0.036)]
    som = [Vector((r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n), z)) for z, r in Q for k in range(n)]; T = lambda j, k: ("LampeRose" if k % 2 else "LampeClaire") if j == 0 else ("LampeVerte" if (k + 1) % 4 == 0 else "LampePapier" if perlin(Vector((k, j, 1))) < 0.12 else "LampeOmbre") if j < 3 else "LampeClaire"
    maille(o, som, [(T(j, k), (j * n + k, j * n + (k + 1) % n, j * n + n + (k + 1) % n, j * n + n + k)) for j in range(4) for k in range(n)]); maille(o, [p * 0.985 + Vector((0, 0, 0.002)) for p in som], [("LampeClaire", (j * n + n + k, j * n + n + (k + 1) % n, j * n + (k + 1) % n, j * n + k)) for j in range(4) for k in range(n)])
    for j, (z, r) in enumerate(Q): boucle(o, [Vector((r * 1.004 * math.cos(2 * math.pi * k / n), r * 1.004 * math.sin(2 * math.pi * k / n), z)) for k in range(n)], 0.0022, "Fonte", 4)
    for k in range(n): o.tube([som[j * n + k] * 1.004 for j in range(5)], 0.0016, "Fonte", 4)
    d = Objet("t"); tourne(d, [(0.283, 0.036), (0.292, 0.024), (0.298, 0.009), (0.308, 0.011), (0.318, 0.006), (0.32, 0.0005)], trio("Laiton"), 1, 0.01, 9); fusion(o, d); o.tube([(0.05, 0, 0.158), (0.05, 0, 0.115)], 0.0012, "Laiton", 4); o.rond(0.05, 0, 0.105, 0.116, 0.004, 0.003, "Laiton", 6)

def commode(o):
    # Peinte vert sauge, usée, tiroirs crème et roses
    t = use(("VertSauge", "VertSaugeOmb", "VertSaugeClr"), 3); mou(o, -0.78, -0.26, 0.06, 0.78, 0.245, 0.865, 0.007, t, 3, bosse=0.002, pas=0.15); planche(o, -0.8, -0.275, 0.858, 0.8, 0.275, 0.9, "BoisClair", 5, 0.01, 0.13, 0.002)
    for x in (-0.72, 0.72):
        for y in (-0.21, 0.2): manche(o, (x, y, 0), (x, y, 0.07), 0.022, 0.032, "BoisClair", 3)
    for i in range(3):
        for q, (a, b) in enumerate(((-0.765, -0.006), (0.006, 0.765))):
            z = 0.085 + i * 0.258; mou(o, a, 0.238, z, b, 0.262, z + 0.246, 0.007, use(CREME if (i + q) % 2 else ROSE, 7 + i + q, 0.6), 7 + i + q, bosse=0.0015, pas=0.11); m = (a + b) / 2
            for x in (m - 0.2, m + 0.2): d = Objet("t"); tourne(d, [(0, 0.008), (0.005, 0.008), (0.008, 0.016), (0.012, 0.0005)], trio("Laiton"), 2, 0.02, 9); pose_(o, d, TR(x, 0.262, z + 0.13) @ Matrix.Rotation(-math.pi / 2, 4, "X"))

def fleursh(o):
    H = random.Random(6)
    # Bouquet fané, pétales tombés autour du vase
    c = lambda p: "BleuEmail" if perlin(p * 26) > 0.22 else ton(p, CREME, 14, 3); tourne(o, [(0, 0.001), (0, 0.034), (0.008, 0.04), (0.04, 0.057), (0.08, 0.06), (0.115, 0.044), (0.14, 0.03), (0.168, 0.034), (0.18, 0.043), (0.18, 0.039), (0.165, 0.029), (0.12, 0.026), (0.118, 0.0005)], c, 4, 0.03, 13); F = ("RoseSec", "RoseSecOmb", "RoseSecClr"); G = ("FeuilleSeche", "FeuilleSecheOmb", "FeuilleSecheClr")
    for k in range(8):
        a = k * 2.4 + 0.3; c, s = math.cos(a), math.sin(a); r = 0.075 + 0.035 * (k % 3) / 2; h = 0.33 + 0.035 * ((k * 5) % 3) - (0.0 if k % 2 else 0.02); K = courbe([(0.01 * c, 0.01 * s, 0.13), (0.022 * c, 0.022 * s, 0.21), (r * 0.6 * c, r * 0.6 * s, h), (r * 0.95 * c, r * 0.95 * s, h - 0.012), (r * 1.12 * c, r * 1.12 * s, h - 0.055)], 0.035); o.tube(K, 0.0021, "FeuilleSeche", 5); f = K[-1]
        fleur(o, f, (c * 0.35, s * 0.35, -0.95), 0.036, 5 if k % 3 else 4, F, "CartonSombre", 0.95, 0.5); fleur(o, f + Vector((0, 0, -0.004)), (c * 0.35, s * 0.35, -0.95), 0.026, 5, F, None, 1.4, 0.45)
        if k % 2: feuille(o, Vector(K[len(K) // 3]), Vector((math.cos(a + 0.8), math.sin(a + 0.8), 0.25)), 0.085, 0.013, 1.7, G, k)
    for k in range(11): a, r = H.uniform(0, 6.28), H.uniform(0.075, 0.17); x, y, t = r * math.cos(a) * 1.3, r * math.sin(a) * 0.9, H.uniform(0, 6.28); e = Vector((math.cos(t), math.sin(t), 0)); s = Vector((-e.y, e.x, 0)); p = Vector((x, y, 0.0015)); maille(o, [p - e * 0.016, p + s * 0.009 + Vector((0, 0, 0.005)), p + e * 0.014 + Vector((0, 0, 0.003)), p - s * 0.009 + Vector((0, 0, 0.004))], [((F + G)[k % 4], (0, 3, 2, 1))])

def boiteh(o):
    # Coffret en bois marqueté, fermoir de laiton
    planche(o, -0.125, -0.09, 0.006, 0.125, 0.09, 0.062, "BoisFonce", 3, 0.005, 0.05); mou(o, -0.129, -0.094, 0.064, 0.129, 0.094, 0.098, 0.012, trio("BoisFonce"), 5, gonfle=(0, 0, 0.004), bosse=0.001, pas=0.045); o.boite(-0.126, -0.091, 0.061, 0.126, 0.091, 0.0655, "Laiton", 0)
    for x in (-0.11, 0.11):
        for y in (-0.075, 0.075): o.rond(x, y, 0, 0.008, 0.011, 0.01, "Laiton", 7)
    d = Objet("t")
    for k in range(8): a = k * math.pi / 4; b = a + math.pi / 4; r = 0.05; m = (a + b) / 2; masse(d, [(0, 0), (0.02 * math.cos(a), 0.02 * math.sin(a)), (r * math.cos(m), r * math.sin(m)), (0.02 * math.cos(b), 0.02 * math.sin(b))], lambda p: ("BoisClair", "Laiton")[k % 2], 0, 0.02)
    for a, b, c, e in ((-0.105, -0.072, 0.105, -0.067), (-0.105, 0.067, 0.105, 0.072), (-0.105, -0.072, -0.1, 0.072), (0.1, -0.072, 0.105, 0.072)): masse(d, R4(a, b, c, e), lambda p: "BoisClair", 0.001, 0.04)
    aplatir(o, d, lambda p: (p.x, p.y, p.z), lambda q: Vector((q.x, q.y, 0.1034))); mou(o, -0.016, 0.09, 0.05, 0.016, 0.0985, 0.078, 0.003, trio("Laiton"), 3, bosse=0.0005, pas=0.012); o.boite(-0.003, 0.098, 0.054, 0.003, 0.0992, 0.064, "Encre", 0)

def photoh(o, l, h):  # De dos, main dans la main, devant les tours au couchant
    ciel(o, l, h, ("PhotoLueur1", "PhotoRose1", "PhotoRose2", "PhotoRose3"), -0.6, 1.05, 0, 0.015, 3); fo(o, rondf(0.03, 0.0, 0.021, n=9), "PhotoBlanc", 0.001, 0.012); H = random.Random(3)
    for i, (x, w, t) in enumerate(((-0.08, 0.021, 0.028), (-0.055, 0.016, 0.044), (-0.036, 0.022, 0.018), (0.04, 0.018, 0.036), (0.06, 0.021, 0.05))):
        fo(o, R4(x, -0.05, min(l, x + w), t), ("PhotoNuit1", "PhotoNuit2", "PhotoNuit1"), 0.002 + i * 0.0001, 0.02, i)
        for a in range(3):
            for b in range(7):
                if H.random() < 0.4: q, z = x + 0.003 + a * 0.0052, t - 0.007 - b * 0.0085; fo(o, R4(q, z, q + 0.0026, z + 0.0038), "PhotoLueur1", 0.003, 0.02)
    fo(o, courbef([(-l, -0.034), (-0.03, -0.022), (0.02, -0.024), (l, -0.038), (l, -h), (-l, -h)], 1), ("LivreVertOmb", "LivreVert", "PhotoNuit2"), 0.004, 0.014, 4, 40)
    # Hélène
    for x in (-0.027, -0.016): fo(o, R4(x, -0.06, x + 0.006, -0.036), "PhotoNuit3", 0.005, 0.02)
    fo(o, courbef([(-0.0335, -0.04), (-0.029, 0.004), (-0.025, 0.011), (-0.012, 0.011), (-0.008, 0.004), (-0.0045, -0.04)], 2), ("CouetteRose", "CouetteRoseOmb", "CouetteRoseClair"), 0.006, 0.01, 2, 70); fo(o, courbef([(-0.026, 0.022), (-0.0185, 0.033), (-0.011, 0.022), (-0.0095, 0.002), (-0.0275, 0.002)], 3), ("PhotoCheveu2", "PhotoCheveu3", "PhotoCheveu1"), 0.007, 0.008, 3, 80); trait(o, [(-0.0095, 0.004), (-0.003, -0.011), (0.0035, -0.023)], 0.0026, "CouetteRose", 0.0065)
    # Elias
    for x in (0.0085, 0.0165): fo(o, R4(x, -0.062, x + 0.0055, -0.044), "PhotoNuit3", 0.005, 0.02)
    fo(o, courbef([(0.006, -0.048), (0.0075, -0.021), (0.011, -0.016), (0.0195, -0.016), (0.0235, -0.021), (0.0245, -0.048)], 2), ("BleuEmail", "BleuSombre", "BleuClair"), 0.006, 0.01, 4, 70); fo(o, rondf(0.0153, -0.0065, 0.0088, n=8), ("PhotoCheveu1", "PhotoCheveu2", "PhotoCheveu1"), 0.007, 0.006, 5, 90); trait(o, [(0.0085, -0.02), (0.0045, -0.024)], 0.0022, "BleuEmail", 0.0065); trait(o, [(0.022, -0.02), (0.029, -0.029)], 0.0022, "BleuEmail", 0.0065); trait(o, [(0.03, -0.03), (0.034, 0.012)], 0.0005, "PhotoBlanc", 0.007); fo(o, rondf(0.0345, 0.02, 0.0075, 0.009, 8), ("RougeEmail", "RougeEmailOmb", "RougeEmail"), 0.008, 0.008)
def cadreh(o):
    d = Objet("t"); q = Objet("q"); affiche(q, photoh, 0.17, 0.148); pose_(d, q, TR(0, -0.0025, 0.09)); m = "Laiton"
    for a, b, c, e in ((-0.1, 0, 0.1, 0.019), (-0.1, 0.161, 0.1, 0.18), (-0.1, 0.017, -0.081, 0.163), (0.081, 0.017, 0.1, 0.163)): planche(d, a, -0.014, b, c, 0.0, e, m, int(a * 90 + b * 50) + 20, 0.004, 0.035, 0.0008)
    d.boite(-0.094, 0, 0.006, 0.094, 0.004, 0.174, "Carton", 0); pose_(o, d, Matrix.Rotation(-0.19, 4, "X")); o.tube([(0, 0.022, 0.115), (0, 0.075, 0.002)], 0.004, m, 5)

def miroirh(o):
    H = random.Random(12); L, h = 0.31, 0.41; T = ("Miroir", "MiroirOmb", "MiroirClr", "MiroirPale")
    cx, cy = 0.07, 0.09; bord = [(L, -h), (L, h), (-L, h), (-L, -h)]
    bord = [Vector(p) for p in bord]; C = Vector((cx, cy)); n = 13; ang = sorted((k + H.uniform(-0.3, 0.3)) * 2 * math.pi / n for k in range(n))
    def rayon(a):
        e = Vector((math.cos(a), math.sin(a)))
        for i, (p, q) in enumerate(zip(bord, bord[1:] + bord[:1])):
            d = q - p; w = e.cross(d)
            if abs(w) < 1e-9: continue
            t, s = (p - C).cross(d) / w, (p - C).cross(e) / w
            if t > 0 and -1e-9 <= s <= 1 + 1e-9: return t, i
    R = [rayon(a) for a in ang]; an = lambda p: math.atan2(p.y - cy, p.x - cx) % (2 * math.pi); pol = []
    pas_ = [[0, 0.045 + H.uniform(-0.012, 0.012), 0.13 + H.uniform(-0.03, 0.03), 0.62 + H.uniform(-0.1, 0.1), 1] for _ in range(n)]
    pt = lambda k, j: C + Vector((math.cos(ang[k]), math.sin(ang[k]))) * (R[k][0] if j == 4 else min(pas_[k][j], R[k][0] * 0.55) if j < 3 else R[k][0] * pas_[k][3])
    for k in range(n):
        m = (k + 1) % n; a, b = ang[k] % (2 * math.pi), ang[m] % (2 * math.pi); coins = sorted((((an(p) - a) % (2 * math.pi), p) for p in bord if 1e-6 < (an(p) - a) % (2 * math.pi) < (b - a) % (2 * math.pi) - 1e-6), key=lambda x: x[0]); large = H.random() < 0.45
        for j in range(4):
            if large and j == 3: continue
            haut = 4 if large and j == 2 else j + 1; q = ([pt(k, j)] if j == 0 else [pt(k, j)]) + [pt(k, haut)] + ([p for _, p in coins] if haut == 4 else []) + [pt(m, haut)] + ([] if j == 0 else [pt(m, j)]); pol.append((j, k, q))
    vide = {(0, 2), (0, 5), (0, 6), (1, 5), (1, 6), (2, 5), (0, 9), (1, 9)}
    # Fond de bois derrière la glace
    o.faces([Vector((p.x, -0.004, p.y)) for p in bord], [tuple(range(len(bord)))], "CartonSombre")
    for i, (j, k, q) in enumerate(pol):
        if (j, k) in vide: continue
        c = sum(q, Vector((0, 0))) / len(q); ta, tb = H.uniform(-0.05, 0.05), H.uniform(-0.05, 0.05); K = []
        for p in q: d = p - c; p = p - d.normalized() * min(0.0022, d.length * 0.2); K.append(Vector((p.x, -0.0105 + max(-0.0035, min(0.0035, ta * d.x + tb * d.y)), p.y)))
        m = T[(i * 3 + j + k // 2) % 4]; nn = len(K); maille(o, K + [Vector((p.x, p.y + 0.004, p.z)) for p in K], [(m, tuple(reversed(range(nn))))] + [("MiroirPale", (a, (a + 1) % nn, nn + (a + 1) % nn, nn + a)) for a in range(nn)])
        f = o.bm.faces
    # Cadre
    for a, b, c, e in ((-0.35, -0.45, 0.35, -0.4), (-0.35, 0.4, 0.35, 0.45), (-0.35, -0.405, -0.3, 0.405), (0.3, -0.405, 0.35, 0.405)): planche(o, a, -0.026, b, c, 0, e, "BoisClair", int(a * 9 + b * 20) + 19, 0.008, 0.08, 0.002)
    # Éclats tombés sur la commode, 65 cm plus bas
    for k in range(11):
        x, y, r, t = cx + H.uniform(-0.2, 0.2), H.uniform(-0.19, -0.045), H.uniform(0.012, 0.03) * (1), H.uniform(0, 6.28); m = H.choice((3, 3, 4)); K = [Vector((x + r * H.uniform(0.7, 1.3) * math.cos(t + 2 * math.pi * q / m), y + r * 0.8 * H.uniform(0.7, 1.3) * math.sin(t + 2 * math.pi * q / m), -0.6475 + 0.004 * H.random())) for q in range(m)]
        maille(o, K + [Vector((p.x, p.y, -0.6495)) for p in K], [(T[k % 4], tuple(range(m)))] + [("MiroirPale", (m + a, m + (a + 1) % m, (a + 1) % m, a)) for a in range(m)])
