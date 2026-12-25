"""Objets du salon choisis par Arthur sur photos : Moka et son bureau, table basse, boîtier réseau, lampe, mur d'enquête."""
from formes import *


LETTRES_MOKA = [[(0, 0), (0.05, 1), (0.42, 0.25), (0.85, 1.05), (0.95, 0)], [(1.5, 0.55), (1.25, 0.4), (1.25, 0.1), (1.5, 0), (1.72, 0.2), (1.68, 0.5), (1.48, 0.56)], [(2.0, 1.08), (2.05, 0)], [(2.45, 0.62), (2.06, 0.28), (2.5, -0.03)],
    [(3.2, 0.5), (2.95, 0.58), (2.75, 0.3), (2.88, 0.03), (3.15, 0.2), (3.22, 0.52), (3.22, 0.1), (3.36, 0.0)]]
def etiquette(o, x, z, y, k=1.0):
    """Morceau de papier scotché, écrit à la main."""
    def P(u, v, d=0): c = lisse((u - 0.09) / 0.07) * lisse((0.02 - v) / 0.08); return Vector((x + u * k + 0.004 * perlin(Vector((v * 30, 1, u * 5))), y - 0.0015 - d - 0.014 * c, z + v * k - 0.04 * u * k + 0.006 * c))
    papier(o, P, 0.315, 0.128, ("PapierJauni", "PapierOmbre", "Papier"), 8, 4, 2, double=False)
    for l in LETTRES_MOKA: o.tube([P(-0.122 + a * 0.072, -0.036 + b * 0.068, 0.0028) for a, b in l], 0.0042 * k, "Encre", 4)
    for u, t in ((-0.15, 40), (0.135, -38)): o.boite(x + u * k - 0.026, y - 0.004, z + 0.056 * k - 0.04 * u * k - 0.009, x + u * k + 0.026, y - 0.0015, z + 0.056 * k - 0.04 * u * k + 0.009, "Plaid", 0, t, "Y")
def ecran(o, prof, mats):
    """Tour de l'écran : il avance, puis redescend vers la vitre. La vitre ne bouge pas : Unity y pose l'image."""
    r = [octo(-0.265 - e, 0.28 - e, 0.125 + e, 0.58 + e, y, c) for e, y, c in ((0.045, -0.292, 0.03), (0.038, -0.3 - prof, 0.026), (0.018, -0.3 - prof, 0.016), (0.0, -0.3012, 0.004))]
    anneaux(o, r, mats); o.boite(-0.267, -0.3025, 0.278, 0.127, -0.2965, 0.582, "PlastiqueNoir", 0)
def disquette(o, x, z, l=0.145):
    o.boite(x, -0.3035, z, x + l, -0.294, z + 0.055, "MokaOmbre", 0.004); o.boite(x + 0.012, -0.3045, z + 0.03, x + l - 0.012, -0.302, z + 0.039, "PlastiqueNoir", 0); o.boite(x + l * 0.36, -0.3055, z + 0.025, x + l * 0.64, -0.303, z + 0.044, "PlastiqueNoir", 0.001); o.boite(x + l - 0.034, -0.309, z + 0.009, x + l - 0.013, -0.302, z + 0.019, "MokaSale", 0.002)
def bouton(o, x, z, r, h=0.012):
    anneaux(o, [[(x + rr * math.cos(2 * math.pi * k / 10), y, z + rr * math.sin(2 * math.pi * k / 10)) for k in range(10)] for rr, y in ((r * 1.35, -0.296), (r * 1.3, -0.301), (r, -0.302), (r * 0.94, -0.302 - h), (0.0005, -0.303 - h))], ["MokaTache", "MokaTache", "MokaOmbre", "MokaClair"])
def moka(o):
    for x in (-0.28, 0.28):
        for y in (-0.22, 0.22): o.rond(x, y, 0, 0.022, 0.028, 0.024, "PlastiqueNoir", 8)
    # Plus jaune vers le haut et les bords, comme un vieux plastique au soleil
    def jauni(p): b = perlin(p * 5.5) + 0.5 * perlin(p * 13) + (p.z - 0.35) * 0.35; return "MokaSale" if b > 0.2 else "MokaClair" if b < -0.24 else "MokaCreme"
    mou(o, -0.35, -0.27, 0.015, 0.35, 0.3, 0.65, 0.035, jauni, 1, bosse=0.004, pas=0.1); mou(o, -0.342, -0.296, 0.028, 0.342, -0.2, 0.638, 0.02, jauni, 2, bosse=0.0006, pas=0.12)
    ecran(o, 0.02, ["MokaTache", "MokaOmbre", "MokaCadre"])
    for i in range(2): disquette(o, 0.178, 0.52 - i * 0.078)
    bouton(o, 0.215, 0.375, 0.02)
    for i in range(6): z = 0.068 + i * 0.026; volume(o, rect(-0.29, -0.2985, -0.05, -0.294, z), [(-0.286, -0.306, z + 0.013), (-0.054, -0.306, z + 0.013), (-0.05, -0.294, z + 0.016), (-0.29, -0.294, z + 0.016)], "MokaOmbre"); o.boite(-0.288, -0.299, z + 0.0155, -0.052, -0.294, z + 0.0245, "PlastiqueNoir", 0)
    etiquette(o, 0.157, 0.142, -0.2975)
    for s in (-1, 1):
        for i in range(8): y = -0.08 + i * 0.038; o.boite(s * 0.3555 - 0.003, y, 0.3 + 0.012 * (i % 2), s * 0.3555 + 0.003, y + 0.018, 0.55 - 0.012 * (i % 2), "PlastiqueNoir", 0.002)
    # Deux autocollants sur le côté gauche
    for y, z, m, t in ((-0.17, 0.2, "AfficheOrange", 14), (-0.09, 0.145, "LivreBleu", -10)): o.boite(-0.3575, y - 0.028, z - 0.028, -0.3535, y + 0.028, z + 0.028, m, 0, t, "X")
    o.boite(0.343, -0.02, 0.09, 0.366, 0.06, 0.15, "PlastiqueNoir", 0.004)
def clavier(o):
    x0, y0 = -0.55, -0.4
    volume(o, rect(x0, y0, 0.02, -0.2, 0.0), rect(x0 + 0.004, y0 + 0.004, 0.016, -0.204, 0.012), "MokaTache"); h = [(x0 + 0.004, y0 + 0.004, 0.017), (0.016, y0 + 0.004, 0.017), (0.016, -0.204, 0.032), (x0 + 0.004, -0.204, 0.032)]; volume(o, rect(x0 + 0.002, y0 + 0.002, 0.018, -0.202, 0.011), h, "MokaCreme", "MokaSale")
    volume(o, [(x0 + 0.014, y0 + 0.014, 0.0165), (0.006, y0 + 0.014, 0.0165), (0.006, -0.216, 0.029), (x0 + 0.014, -0.216, 0.029)], [(x0 + 0.014, y0 + 0.014, 0.0188), (0.006, y0 + 0.014, 0.0188), (0.006, -0.216, 0.0322), (x0 + 0.014, -0.216, 0.0322)], "MokaCadre")
    rangs = [[1.4, 1.2, 5.2, 1.2, 1.2, 1.4], [1.8] + [1] * 8 + [1.8], [1.4] + [1] * 8 + [2.2], [1] * 11 + [0.6], [0.8] + [0.9] * 12]
    for l, r in enumerate(rangs):
        y = y0 + 0.031 + l * 0.0335; z = 0.0185 + (y - y0) * 0.066; u = 0.54 / sum(r); x = x0 + 0.015
        for k, w in enumerate(r):
            m = "AfficheOrange" if (l, k) in ((2, 9), (4, 0)) else "MokaOmbre" if k in (0, len(r) - 1) or l == 0 and k != 2 else "ToucheClaire" if perlin(Vector((k * 0.7, l * 0.9, 4))) > -0.12 else "Papier"
            touche(o, x + w * u / 2, y, z, w * u - 0.005, 0.0285, 0.0135 if l < 4 else 0.01, m, 1); x += w * u
    o.tube(courbe([(-0.12, -0.203, 0.02), (-0.11, -0.17, 0.008), (-0.06, -0.13, 0.006), (0.02, -0.14, 0.006), (0.04, -0.09, 0.006), (0.03, -0.02, 0.008)], 0.02), 0.0045, "MokaTache", 5)
def cahiers(o):
    z = 0
    for i, (l, p, h, t, m) in enumerate(((0.31, 0.225, 0.034, 4, ("LivrePrune", "LivrePrune", "LivreRouge")), (0.29, 0.21, 0.028, -5, ("LivreBleu", "TapisFond", "PhotoBleue")))): cahier(o, -1.0, 0.125, z, l, p, h, t, m, i * 4 + 11, 0.003); z += h + 0.0035
    # Cahier à spirale ouvert, avec un crayon
    M = Matrix.Translation((-1.0, 0.125, z)) @ Matrix.Rotation(math.radians(9), 4, "Z")
    for s in (-1, 1):
        def P(i, j): u, w = i / 6, j / 5 * 2 - 1; return M @ Vector((s * (0.006 + 0.142 * u), w * 0.095 + 0.002 * perlin(Vector((u * 3, w, s))), 0.006 + 0.014 * math.sin(math.pi * min(1, u * 1.05)) ** 0.8 * (1 - 0.35 * u) + 0.012 * lisse((u - 0.7) / 0.3) * lisse((-w - 0.2) / 0.8)))
        grille(o, (lambda i, j: P(i, j)) if s > 0 else (lambda i, j: P(6 - i, j)), 6, 5, ("Papier", "PapierOmbre", "Papier"), 20, s);
        volume(o, [M @ Vector(q) for q in rect(min(s * 0.004, s * 0.15), -0.1, max(s * 0.004, s * 0.15), 0.1, 0.0)], [M @ Vector(q) for q in rect(min(s * 0.004, s * 0.15), -0.1, max(s * 0.004, s * 0.15), 0.1, 0.004)], "LivreOcre")
        H = random.Random(4 + s)
        for k in range(6):
            w = 0.07 - k * 0.026; L = H.uniform(0.06, 0.1); traits(o, [[(0.022 + L * t / 6, w + 0.003 * H.uniform(-1, 1)) for t in range(7)]], lambda a, b: M @ Vector((s * a if s > 0 else -0.145 + a - 0.01, b, 0.0085 + 0.014 * math.sin(math.pi * min(1, ((a - 0.006) if s > 0 else (0.149 - a)) / 0.142 * 1.05)) ** 0.8 * (1 - 0.35 * ((a - 0.006) if s > 0 else (0.149 - a)) / 0.142))), 0.003, "Encre")
    for k in range(12): y = -0.085 + k * 0.0155; boucle(o, [M @ Vector((0.009 * math.cos(q * math.pi / 3), y, 0.007 + 0.009 * math.sin(q * math.pi / 3))) for q in range(6)], 0.0013, "Etain", 3)
    crayon(o, M @ Vector((0.03, -0.075, 0.029)), M @ Vector((0.115, 0.065, 0.027)), 0.0042, "OrangeEmail", True)
def crayons(o):
    d = Objet("t")
    tourne(d, [(0, 0.001), (0, 0.04), (0.012, 0.045), (0.045, 0.05), (0.08, 0.049), (0.095, 0.052), (0.103, 0.052), (0.105, 0.046), (0.08, 0.043), (0.012, 0.038), (0.012, 0.001)], lambda p: "CremeEmail" if 0.05 + 0.012 * perlin(p * 40) < p.z < 0.074 + 0.008 * perlin(p * 40 + Vector((3, 0, 0))) and math.hypot(p.x, p.y) > 0.044 else ton(p, ("TerreCuite", "TerreSombre", "TerreClaire"), 18, 2), 3, 0.06, 11)
    L = [((0.02, 0.012), 1, 0.175, "NoteJaune"), ((-0.018, 0.018), 2, 0.165, "LivreBleu"), ((0.0, -0.024), 3, 0.18, "FilRouge"), ((0.027, -0.012), 4, 0.15, "LivreVert"), ((-0.027, -0.01), 5, 0.17, "AfficheOrange")]
    for (x, y), g, h, m in L: crayon(d, (-x * 0.7, -y * 0.7, 0.014), (x * 2.1, y * 2.1, h), 0.0048, m)
    d.boite(-0.012, 0.022, 0.014, 0.012, 0.0255, 0.19, "CrayonBois", 0.0005, 7, "Y")
    for i in range(8): d.boite(-0.0115 + 0.012, 0.0212, 0.115 + i * 0.008, -0.003 + 0.012 + 0.004 * (i % 2 == 0), 0.0222, 0.1158 + i * 0.008, "Encre", 0, 7, "Y")
    fusion(o, d, 1.05, 0.15)
def tasse(o):
    d = Objet("t")
    # Émail bleu, bord blanc ébréché
    def c(p):
        if p.z > 0.082 or math.hypot(p.x, p.y) < 0.0375 and p.z > 0.01: return "CremeEmail"
        if perlin(p * 52 + Vector((2, 1, 0))) > 0.36: return "Eclat"
        return ton(p, ("BleuEmail", "BleuSombre", "BleuClair"), 24, 1)
    tourne(d, [(0, 0.001), (0, 0.034), (0.005, 0.0385), (0.03, 0.0405), (0.06, 0.0405), (0.083, 0.041), (0.09, 0.0435), (0.0915, 0.041), (0.086, 0.037), (0.012, 0.034), (0.012, 0.001)], c, 3, 0.035, 12)
    d.tube(courbe([(0.039, 0, 0.074), (0.06, 0, 0.076), (0.073, 0, 0.056), (0.064, 0, 0.032), (0.039, 0, 0.022)], 0.012), 0.0052, "BleuEmail", 6); h = 0.07
    n = 10; som = [Vector((0, 0, h))] + [Vector((0.036 * math.cos(k * 2 * math.pi / n), 0.036 * math.sin(k * 2 * math.pi / n), h + 0.0006 * perlin(Vector((k * 0.9, 1, 2))))) for k in range(n)]
    maille(d, som, [(("Terreau", "CuirFonce", "BoisFonce")[k % 3], (0, k + 1, (k + 1) % n + 1)) for k in range(n)])
    # Rond de café sur la table
    for k in range(15):
        a, b = k * 0.37, (k + 1) * 0.37; w = 0.0022; q = [(-0.055 + (0.041 + e) * math.cos(t), -0.05 + (0.041 + e) * math.sin(t), 0.0008) for t, e in ((a, -w), (a, w), (b, w), (b, -w))]; d.faces(q, [(0, 1, 2, 3)], "BoisClairOmb")
    fusion(o, d, 0.34, 0.25)
def bouton_y(o, x, z, y, r, h, mats, n=10):
    anneaux(o, [[(x + rr * math.cos(2 * math.pi * k / n), yy, z + rr * math.sin(2 * math.pi * k / n)) for k in range(n)] for rr, yy in ((r * 1.18, y), (r * 1.12, y - h * 0.25), (r * 0.92, y - h * 0.4), (r * 0.86, y - h), (0.0004, y - h * 1.08))], [mats[1], mats[0], mats[1], mats[2]])
def radio(o):
    # Poste en bois arrondi, tissu et boutons en laiton
    mou(o, -0.25, -0.165, 0.012, 0.25, 0.165, 0.207, 0.035, veines(("BoisRadio", "BoisRadioSombre", "BoisRadioClair"), 0, 3, 2.5, 20), 2, bosse=0.0018, pas=0.075)
    for x in (-0.18, 0.18):
        for y in (-0.1, 0.1): o.rond(x, y, 0, 0.018, 0.014, 0.018, "PlastiqueNoir", 7)
    mou(o, -0.225, -0.175, 0.034, 0.028, -0.155, 0.186, 0.008, lambda p: ton(p, trio("Plaid"), 26, 4), 4, bosse=0.002, pas=0.032)
    for i in range(5): planche(o, -0.2 + i * 0.045, -0.183, 0.03, -0.19 + i * 0.045, -0.17, 0.19, "BoisClair", i, 0.002, 0.06, 0.0008)
    o.boite(0.045, -0.176, 0.112, 0.23, -0.16, 0.187, "Laiton", 0.004); o.boite(0.053, -0.1785, 0.12, 0.222, -0.17, 0.179, "RadioCadran", 0.002)
    for i in range(9): o.boite(0.063 + i * 0.018, -0.1797, 0.128, 0.0645 + i * 0.018, -0.178, 0.14 + 0.012 * (i % 2 == 0), "BoisFonce", 0)
    o.boite(0.128, -0.1808, 0.123, 0.1315, -0.178, 0.176, "FilRouge", 0)
    for x in (0.09, 0.185): bouton_y(o, x, 0.07, -0.163, 0.026, 0.026, trio("Laiton")); o.boite(x - 0.0018, -0.1915, 0.074, x + 0.0018, -0.1885, 0.092, "BoisFonce", 0)
    for x in (-0.17, 0.17): o.rond(x, 0, 0.2, 0.216, 0.015, 0.011, "Laiton", 8)
    o.tube(courbe([(-0.17, 0, 0.212), (-0.155, 0, 0.237), (0, 0, 0.243), (0.155, 0, 0.237), (0.17, 0, 0.212)], 0.05), 0.009, "CuirClair", 6)
def prise(o, x, z, y, led, k=1.0):
    a = 0.029 * k; anneaux(o, [[(x - a - e, yy, z - a * 0.85 - e), (x + a + e, yy, z - a * 0.85 - e), (x + a + e, yy, z + a * 0.85 + e), (x - a - e, yy, z + a * 0.85 + e)] for e, yy in ((0.007, y + 0.002), (0.005, y - 0.006), (0, y - 0.006), (-0.004, y + 0.006))], ["EtainSombre", "EtainClair", "MetalFonce"])
    o.boite(x - a + 0.002, y + 0.001, z - a * 0.85 + 0.002, x + a - 0.002, y + 0.004, z + a * 0.85 - 0.002, "PlastiqueNoir", 0); o.boite(x - a * 0.3, y - 0.001, z + a * 0.45, x + a * 0.3, y + 0.003, z + a * 0.85, "MetalFonce", 0)
    for i in range(4): o.boite(x - a * 0.62 + i * a * 0.36, y - 0.0015, z - a * 0.72, x - a * 0.46 + i * a * 0.36, y + 0.002, z - a * 0.2, "Laiton", 0)
    o.rond(x, z + a * 0.85 + 0.018, y - 0.005, y + 0.002, 0.005, 0.0065, led, 6, "Y")
def boitier(o):
    use = lambda p: "MetalUse" if perlin(p * 9 + Vector((3, 0, 1))) > 0.5 else ton(p, ("MetalClair", "MetalOmbre", "EtainClair"), 6, 2)
    o.boite(-0.235, -0.2, 0, 0.235, 0.22, 0.035, "MetalFonce", 0.006)
    # Boîtier de récupération : capot penché, deux rangées, câbles branchés
    def bord(x, k=0): return [(x, -0.225 + k, 0.03 + k), (x, 0.245 - k, 0.03 + k), (x, 0.245 - k, 0.5 - k), (x, -0.13 + k, 0.5 - k), (x, -0.225 + k, 0.4 - k * 0.4)]
    X = [-0.262, -0.255] + [-0.255 + 0.51 * i / 5 for i in range(1, 5)] + [0.255, 0.262]; K = [0.008] + [0] * 6 + [0.008]
    for a in range(5):  # peau en triangles, une bande par côté du profil
        def P(i, j): p, q = Vector(bord(X[i], K[i])[a]), Vector(bord(X[i], K[i])[(a + 1) % 5]); w = p.lerp(q, j / 4); n = 0.0035 * perlin(w * 5 + Vector((2, 7, 0))) * (0 < j < 4) * (0 < i < 7); return w + Vector((0, -n if a in (4, 3) else n, n))
        grille(o, P, 7, 4, lambda i, j, m: use(m))
    for s in (0, 7): b = [Vector(p) for p in bord(X[s], K[s])]; maille(o, b, [("MetalOmbre", (0, 1, 2, 3, 4) if s else (4, 3, 2, 1, 0))])
    o.boite(-0.2, -0.2325, 0.215, 0.115, -0.222, 0.392, "OrangeSombre", 0.005)
    for l in range(2):
        for i in range(3): prise(o, -0.142 + i * 0.09, 0.342 - l * 0.083, -0.2325, "VoyantVert" if l == 0 else "MetalFonce", 0.82)
    for i, (x, z, m) in enumerate(((-0.142, 0.259, "BleuEmail"), (-0.052, 0.259, "NoteJaune"))):
        o.boite(x - 0.017, -0.262, z - 0.015, x + 0.017, -0.231, z + 0.013, "ToucheClaire", 0.004); o.tube(courbe([(x, -0.26, z - 0.002), (x - 0.01, -0.292, z - 0.03), (x - 0.02 - 0.015 * i, -0.285, 0.12), (x - 0.03, -0.265, 0.04), (x - 0.03, -0.235, 0.014), (x - 0.03, -0.16, 0.012)], 0.03), 0.0062, m, 6)
    for i in range(8): x = -0.17 + i * 0.043; o.boite(x, -0.2315, 0.075, x + 0.022, -0.222, 0.165, "PlastiqueNoir", 0.003, 14, "Y")
    for x in (-0.225, 0.225):
        for z in (0.06, 0.375): vis(o, x, -0.2275, z, 0.009)
    o.boite(-0.09, -0.175, 0.44, 0.09, -0.167, 0.475, "NoteJaune", 0.001, -43, "X")
    for h, l in ((0.007, 0.07), (-0.007, 0.045)): y, z = -0.171 + 0.682 * h - 0.0033, 0.4575 + 0.731 * h + 0.0031; o.boite(-0.075, y - 0.0005, z - 0.0018, -0.075 + 2 * l, y + 0.0005, z + 0.0018, "Encre", 0, -43, "X")
    o.boite(0.137, -0.264, 0.296, 0.168, -0.236, 0.384, "MetalFonce", 0.005); o.boite(0.145, -0.269, 0.31, 0.16, -0.26, 0.37, "EtainClair", 0.003)
def lampe(o):
    N = 14
    lum = lambda g: (lambda p: ton(p, ("LampePapier", "LampeOmbre", "LampeClaire"), 11, g, 0.1))
    # Pied en terre cuite émaillée, abat-jour de tissu à pans
    def c(p): return ton(p, ("OrangeEmail", "OrangeSombre", "OrangePlastiqueClair"), 13, 2) if p.z > 0.13 + 0.05 * perlin(Vector((math.atan2(p.y, p.x) * 1.5, 1, 6))) else ton(p, ("TerreCuite", "TerreSombre", "TerreClaire"), 13, 2)
    tourne(o, [(0, 0.001), (0, 0.075), (0.012, 0.082), (0.05, 0.103), (0.1, 0.11), (0.15, 0.096), (0.195, 0.064), (0.225, 0.034), (0.25, 0.028), (0.262, 0.036), (0.27, 0.014)], c, 4, 0.08, 12); o.rond(0, 0, 0.265, 0.33, 0.011, 0.011, "Laiton", 8)
    n = 16
    def P(i, j): a = 2 * math.pi * i / n; t = j / 4; r = (0.185 - 0.085 * t) * (1 + (0.035 if i % 2 else -0.02)) * (1 + 0.03 * perlin(Vector((math.cos(a) * 2, math.sin(a) * 2, t * 3)))); return Vector((r * math.cos(a), r * math.sin(a), 0.3 + 0.265 * t))
    grille(o, P, n, 4, lambda i, j, m: lum(6)(m))
    for z, j in ((0.3, 0), (0.565, 4)): boucle(o, [P(i, j) for i in range(n)], 0.005, "AfficheOrange", 4)
    for k in range(3): a = k * 2.094; o.tube([(0, 0, 0.555), (0.098 * math.cos(a), 0.098 * math.sin(a), 0.563)], 0.003, "Laiton", 4)
    o.tube([(0, 0, 0.32), (0, 0, 0.575)], 0.005, "Laiton", 6); o.rond(0, 0, 0.572, 0.594, 0.012, 0.005, "Laiton", 7)
FX = 0.044
def fiche(o, y, z, l, h, mats, t=0, g=0, corne=0.012, d0=0.0035, n=5):
    """Papier épinglé : les coins du bas se décollent. Rend place(u, v, d)."""
    pl = plan((FX, y, z), "-X", t)
    def P(u, v, d=0): a = lisse((abs(u) * 2 / l - 0.35) / 0.65) * lisse((-v * 2 / h + 0.15) / 1.15); return pl(u, v) + Vector((-(d0 + d + corne * a * (0.7 + 0.9 * perlin(Vector((u * 9 + g, g * 1.3, 2)))) + 0.0012 * (1 + perlin(Vector((u * 14, v * 14, g))))), 0, 0))
    papier(o, P, l, h, mats, n, n, g); return P
def punaise(o, p, mat="FilRouge", r=0.009):
    c = lambda k, x: [Vector((p.x - x, p.y + r * k * math.cos(q * math.pi / 3.5), p.z + r * k * math.sin(q * math.pi / 3.5))) for q in range(7)]
    volume(o, c(0.7, 0.001), c(1.0, 0.006), mat); volume(o, c(1.0, 0.006), c(0.72, 0.013), mat, dessus=trio(mat)[2]); return p + Vector((-0.008, 0, 0))
def pan4(o, P, q, mats, nu, nv, d, g=0):
    """Quatre coins, en facettes, posés sur un papier."""
    def f(i, j): a, b = Vector(q[0]).lerp(Vector(q[1]), i / nu), Vector(q[3]).lerp(Vector(q[2]), i / nu); w = a.lerp(b, j / nv); return P(w.x, w.y, d)
    grille(o, f, nu, nv, mats, 15, g, double=False)
def poly(o, P, pts, mat, d): maille(o, [P(u, v, d + 0.0022) for u, v in pts], [(mat, tuple(range(len(pts))))])
def photo(o, y, z, t, sujet, g, l=0.2, h=0.25, scotch=False):
    P = fiche(o, y, z, l, h, ("Papier", "PapierOmbre", "Papier"), t, g, 0.01); a, b, c = l * 0.42, -h * 0.28, h * 0.42; R = lambda x1, y1, x2, y2, m, d=0.0026: poly(o, P, [(x1, y1), (x2, y1), (x2, y2), (x1, y2)], m, d)
    ciel = trio("PhotoBleue" if g % 2 else "PhotoGrise"); pan4(o, P, [(-a, b), (a, b), (a, c), (-a, c)], ciel, 4, 4, 0.0014, g); s = "TapisFond" if g % 2 else "MokaCadre"
    if sujet == "tour":  # La tour, fenêtres allumées
        poly(o, P, [(-0.034, b), (0.03, b), (0.026, 0.082), (-0.012, 0.094), (-0.03, 0.08)], s, 0.0026); R(-a, b, -0.045, -0.02, s); R(0.04, b, a, -0.035, s)
        for i in range(5):
            for j in range(3):
                if (i * 3 + j * 5 + g) % 4: R(-0.024 + j * 0.017, -0.045 + i * 0.023, -0.014 + j * 0.017, -0.033 + i * 0.023, "CarreauClair", 0.0036)
    elif sujet == "camera":  # Une caméra au mur
        R(0.045, 0.0, a, 0.035, s); poly(o, P, [(0.05, 0.01), (0.05, 0.028), (0.01, 0.045), (0.004, 0.03)], s, 0.003); poly(o, P, [(-0.055, 0.002), (0.012, 0.028), (0.0, 0.062), (-0.068, 0.036)], "CarreauClair", 0.0036); poly(o, P, [(-0.074, 0.0), (-0.055, 0.002), (-0.068, 0.036), (-0.084, 0.03)], "Eclat", 0.0042); R(0.02, 0.05, 0.027, 0.057, "FilRouge", 0.0046)
    elif sujet == "grille":  # Rideau de fer baissé
        R(-0.062, b, 0.062, 0.062, s)
        for i in range(8): R(-0.054, b + 0.004 + i * 0.0155, 0.054, b + 0.013 + i * 0.0155, "CarreauClair" if i % 2 else "MetalOmbre", 0.0052)
        R(-0.07, 0.062, 0.07, 0.08, "OrangeSombre", 0.0036)
    else:  # Passerelle entre deux immeubles
        R(-a, b, -0.045, 0.07, s); R(0.042, b, a, 0.05, s); poly(o, P, [(-0.045, 0.0), (0.042, -0.006), (0.042, 0.012), (-0.045, 0.02)], "CarreauClair", 0.0034)
        for k in range(5): u = -0.04 + k * 0.019; R(u, 0.018, u + 0.003, 0.036, "CarreauClair", 0.0034)
        for u, w in ((-0.07, 0.03), (-0.062, -0.02), (0.06, 0.02), (0.068, -0.03)): R(u, w, u + 0.009, w + 0.011, "NoteJaune", 0.0038)
    traits(o, [[(-0.05 + k * 0.02, -h * 0.4 + 0.004 * perlin(Vector((k * 0.9, g, 1)))) for k in range(5 if g % 2 else 4)]], lambda u, v: P(u, v, 0.003), 0.0032, "Encre")
    if scotch: papier(o, lambda u, v, d=0: P(u * 0.9 + v * 0.3, v + h * 0.47 - u * 0.25, 0.004), 0.07, 0.024, trio("Plaid"), 3, 1, g, double=False)
    return punaise(o, P(0.0, h * (0.44 if not scotch else 0.38), 0.001)) if not scotch else P(0, h * 0.42, 0.007)
def lignes(o, P, l, h, n, g):
    H = random.Random(g)
    for i in range(n):
        w = l * (0.38 if i < n - 1 else 0.02); v = h * 0.26 - i * h * 0.115; traits(o, [[(-l * 0.38 + (w + l * 0.38) * k / 7, v + 0.0025 * H.uniform(-1, 1)) for k in range(8)]], lambda u, v: P(u, v, 0.003), 0.0042, "Encre")
def fil(o, a, b, mou_=0.02, mat="FilRouge"):
    a, b = Vector(a), Vector(b); L = (b - a).length; o.tube([a.lerp(b, t / 7) + Vector((-0.004 - 0.008 * math.sin(math.pi * t / 7), 0, -4 * mou_ * L * t / 7 * (1 - t / 7))) for t in range(8)], 0.0026, mat, 4)
    for p in (a, b): boucle(o, [p + Vector((-0.001, 0.0095 * math.cos(k * math.pi / 3), 0.0095 * math.sin(k * math.pi / 3))) for k in range(6)], 0.0022, mat, 3)
def tableau(o, g):
    def P(i, j): return Vector((0.0445 + 0.0022 * perlin(Vector((i * 0.7, j * 0.9, g))), 1.17 - 2.34 * i / 24, 0.78 + 1.19 * j / 12))
    grille(o, P, 24, 12, ("Liege", "LiegeSombre", "LiegeClair"), 7, g, double=False); o.boite(0.052, -1.17, 0.78, 0.092, 1.17, 1.97, "Liege", 0)
    for y1, z1, y2, z2, k in ((-1.2, 0.75, 1.2, 0.793, 1), (-1.2, 1.957, 1.2, 2.0, 2), (-1.2, 0.78, -1.157, 1.97, 3), (1.157, 0.78, 1.2, 1.97, 4)): planche(o, 0.024, y1, z1, 0.1, y2, z2, "BoisFonce", k, 0.007, 0.16, 0.002)
BLOCS = (("TOUR ALTÉA", [(-0.42, 0.06), (-0.17, 0.09), (-0.17, 0.29), (-0.42, 0.29)], "CarreauBleu", (-0.295, 0.255)), ("LA PLACE", [(-0.14, 0.09), (0.13, 0.07), (0.13, 0.29), (-0.14, 0.29)], "Poire", (-0.005, 0.255)), ("PASSERELLE", [(0.16, 0.07), (0.42, 0.04), (0.42, 0.29), (0.16, 0.29)], "CartePlan", (0.29, 0.255)),
    ("CHEZ NOUS", [(-0.42, -0.32), (-0.2, -0.32), (-0.17, 0.06), (-0.42, 0.03)], "AfficheOrange", (-0.305, -0.29)), ("GALERIE", [(-0.17, -0.32), (0.1, -0.32), (0.13, 0.04), (-0.14, 0.06)], "CouetteRoseClair", (-0.035, -0.29)), ("PARKING", [(0.13, -0.32), (0.42, -0.32), (0.42, 0.01), (0.16, 0.04)], "CarreauVert", (0.275, -0.29)))
def carte(o):
    """Plan du quartier : un bloc de couleur par endroit, avec son nom ; les endroits fermés par Altéa sont barrés de rouge."""
    pl = plan((FX, 0.03, 1.455), "-X", 1); P = lambda u, v, d=0: pl(u, v) + Vector((-(0.004 + d + (0.011 * lisse((abs(u) - 0.42) / 0.05) * lisse((-v - 0.1) / 0.25))), 0, 0))
    papier(o, lambda u, v, d=0: P(u, v + 0.015, d), 0.94, 0.76, ("Papier", "PapierOmbre", "Papier"), 12, 10, 3); e = 0.0035
    for i, (nom, q, m, (u, v)) in enumerate(BLOCS):
        pan4(o, P, q, trio(m), 5, 5, e, i)
        p = P(u, v, e + 0.0026); o.texte(nom, p.x, p.y, p.z, 0.021, "Encre", "-X", 1)
    pan4(o, P, [(-0.31, 0.105), (-0.27, 0.105), (-0.274, 0.225), (-0.306, 0.225)], trio("CarreauClair"), 2, 4, e + 0.0016, 2)
    for i in range(3): pan4(o, P, [(-0.13 + i * 0.075, -0.17), (-0.075 + i * 0.075, -0.17), (-0.07 + i * 0.075, -0.09), (-0.125 + i * 0.075, -0.09)], trio("CouetteRose"), 2, 2, e + 0.0016, i)
    h = 0.0032
    for q, m in (([(-0.34, -0.2), (-0.26, -0.2), (-0.26, -0.1), (-0.34, -0.1)], "Papier"), ([(-0.364, -0.1), (-0.236, -0.1), (-0.3, -0.04)], "LivreRouge")):  # la maison
        poly(o, P, q, m, e + 0.002)
    poly(o, P, [(-0.31, -0.2), (-0.288, -0.2), (-0.288, -0.155), (-0.31, -0.155)], "BoisFonce", e + h + 0.001)
    # Rues au crayon et croix rouges
    rouge = lambda u, v: P(u, v, e + 0.0045)
    for u, v in ((-0.005, 0.158), (0.29, 0.146), (0.275, -0.13)):
        traits(o, [[(u - 0.09, v - 0.06), (u - 0.04, v - 0.02), (u, v + 0.003), (u + 0.092, v + 0.062)]], rouge, 0.013, "FilRouge"); traits(o, [[(u - 0.088, v + 0.06), (u + 0.004, v - 0.004), (u + 0.09, v - 0.062)]], lambda a, b: P(a, b, e + 0.0052), 0.013, "FilRouge")
        traits(o, [[(u + 0.118 * math.cos(t * 0.42 + 0.3) * (1 + t * 0.004), v + 0.072 * math.sin(t * 0.42 + 0.3) * (1 + t * 0.004)) for t in range(17)]], lambda a, b: P(a, b, e + 0.006), 0.006, "FilRouge")
    for u, v in ((-0.455, 0.375), (0.455, 0.375), (-0.455, -0.345), (0.455, -0.345)): punaise(o, P(u, v, 0.001), "MetalClair")
    return punaise(o, P(0.0, 0.33, 0.001)), punaise(o, P(0.09, -0.25, e))
def note(o, y, z, t):
    P = fiche(o, y, z, 0.3, 0.17, trio("NoteJaune"), t, 9, 0.006)
    ecrit(o, "Ce n'est pas", lambda u, v: P(u, v + 0.026, 0.0035), 0.021, 0.0036, "Encre", 2); ecrit(o, "une panne.", lambda u, v: P(u + 0.01, v - 0.034, 0.0035), 0.021, 0.0036, "Encre", 5); return punaise(o, P(0, 0.073, 0.001))
def enquete(o):
    tableau(o, 2); jaune, blanc = trio("NoteJaune"), ("Papier", "PapierOmbre", "Papier"); c = carte(o)
    # Bien rangé : photos épinglées, fils rouges
    e = [photo(o, -0.9, 1.72, 5, "tour", 1), photo(o, -0.64, 1.46, -4, "camera", 2), photo(o, 0.66, 1.74, -3, "grille", 4), photo(o, 0.96, 1.56, 6, "passerelle", 3)]
    for y, z, t, g in ((-0.94, 1.17, -6, 5), (0.7, 1.22, 4, 6)): P = fiche(o, y, z, 0.17, 0.17, jaune, t, g, 0.018, n=4); lignes(o, P, 0.17, 0.17, 4, g); e.append(punaise(o, P(0, 0.07, 0.001)))
    for y, z, t, g in ((1.0, 1.05, -3, 7), (-0.62, 1.0, 3, 8)): P = fiche(o, y, z, 0.24, 0.31, blanc, t, g, 0.02); lignes(o, P, 0.24, 0.31, 6, g); punaise(o, P(0, 0.137, 0.001))
    n = note(o, 0.02, 0.925, -3)
    for a, b in ((e[0], e[1]), (e[1], c[0]), (e[4], c[0]), (c[0], e[2]), (e[2], e[3]), (c[1], e[5]), (n, c[1])): fil(o, a, b)
TISSUS = ["LivreBleu", "LivreVert", "LivreRouge", "LivreOcre", "LivrePrune", "Plaid", "BleuEmail", "OrangeSombre"]
def livre(o, y, l, h, p, m, g, penche=0, z=0.042, x=0.076):
    """Livre debout, tranche vers la pièce."""
    t = trio(m); d = Objet("t"); mou(d, -p, -l / 2, 0, 0, l / 2, h, min(0.006, l * 0.3), lambda q: ton(q, t, 13, g), g, bosse=0.0016, pas=0.13); d.boite(-p + 0.008, -l / 2 + 0.005, h - 0.004, -0.003, l / 2 - 0.005, h + 0.0015, "PapierOmbre", 0)
    H = random.Random(g); b = H.choice(["Laiton", "Papier", "CremeEmail"])
    for zz, e in (((0.12, 0.012), (0.86, 0.012)) if g % 3 else ((0.62, 0.05),)): d.boite(-p - 0.0024, -l / 2 + 0.004, h * zz, -p + 0.004, l / 2 - 0.004, h * zz + e, b, 0)
    if not g % 3: d.boite(-p - 0.0032, -0.0022, h * 0.62 + 0.008, -p, 0.0022, h * 0.62 + 0.042, "Encre", 0)
    a = math.radians(penche)
    for w in d.bm.verts: yy, zz = w.co.y, w.co.z; w.co.y, w.co.z = yy * math.cos(a) - zz * math.sin(a), yy * math.sin(a) + zz * math.cos(a) + abs(math.sin(a)) * l / 2
    fusion(o, d, x, y, z)
def pile(o, y, n, g, z=0.042):
    """Livres couchés, l'un sur l'autre."""
    H = random.Random(g)
    for i in range(n):
        l, e, p = H.uniform(0.2, 0.26), H.uniform(0.028, 0.045), H.uniform(0.125, 0.145); t = trio(H.choice(TISSUS)); dy = H.uniform(-0.015, 0.015); mou(o, 0.076 - p, y + dy - l / 2, z, 0.076, y + dy + l / 2, z + e, 0.006, lambda q: ton(q, t, 13, g + i), g + i, bosse=0.0014, pas=0.13)
        o.boite(0.079 - p, y + dy + l / 2 - 0.004, z + 0.006, 0.07, y + dy + l / 2 + 0.0015, z + e - 0.006, "PapierOmbre", 0); o.boite(0.0738 - p, y + dy - l * 0.3, z + e * 0.3, 0.079 - p, y + dy + l * 0.15, z + e * 0.7, H.choice(["Laiton", "Papier"]), 0); z += e + 0.001
    return z
def rangee(o, y, fin, g, dernier=True):
    H = random.Random(g); k = 0
    while True:
        l = H.uniform(0.03, 0.062)
        if y + l > fin: break
        livre(o, y + l / 2, l, H.uniform(0.3, 0.45), H.uniform(0.125, 0.148), TISSUS[(g * 3 + k * 5) % 8], g * 11 + k); y += l + 0.002; k += 1
    return y
def etagere(o):
    planche(o, -0.105, -1.2, 0.56, 0.1, 1.2, 0.6, "BoisClair", 3, 0.007, 0.17, 0.002); planche(o, -0.09, -1.18, 0, 0.1, 1.18, 0.04, "BoisClair", 5, 0.005, 0.24)
    o.boite(0.084, -1.18, 0.035, 0.1, 1.18, 0.575, "BoisFonce", 0)
    for i, y in enumerate((-1.2, -0.41, 0.38, 1.17)): planche(o, -0.095, y, 0, 0.1, y + 0.03, 0.565, "BoisClair", 7 + i, 0.005, 0.18)
def bibliotheque(o):
    etagere(o)
    # Vivante : piles, boîte en carton, classeurs
    z = pile(o, -1.02, 6, 3); y = rangee(o, -0.86, -0.56, 4); livre(o, y + 0.09, 0.034, 0.37, 0.13, "BleuEmail", 64, 12)
    c = ("Carton", "CartonSombre", "CartonClair"); mou(o, -0.075, -0.35, 0.042, 0.076, 0.02, 0.27, 0.008, lambda p: ton(p, c, 7, 2), 4, bosse=0.004, pas=0.1); mou(o, -0.084, -0.36, 0.235, 0.08, 0.03, 0.285, 0.008, lambda p: ton(p, c, 7, 6), 6, bosse=0.003, pas=0.12); o.boite(-0.081, -0.23, 0.12, -0.074, -0.1, 0.185, "Papier", 0); lignes_ = [[(-0.05 + k * 0.02, 0.012 * (1 - 2 * s) + 0.003 * perlin(Vector((k * 0.8, s, 1)))) for k in range(6 - s)] for s in range(2)]; traits(o, lignes_, plan((-0.0822, -0.165, 0.152), "-X"), 0.0042, "Encre"); o.boite(-0.088, -0.19, 0.236, -0.08, -0.14, 0.25, "CartonSombre", 0)
    rangee(o, 0.05, 0.36, 5); y = 0.42
    for k, m in enumerate(("OrangeSombre", "BleuEmail", "LivreVert")): livre(o, y + 0.035, 0.068, 0.43, 0.15, m, 30 + 3 * k); y += 0.071
    pile(o, 0.78, 5, 9); y = rangee(o, 0.935, 1.09, 6); livre(o, y + 0.075, 0.03, 0.33, 0.13, "LivrePrune", 67, 9)
def poignee(o, x, z, y):
    o.tube(courbe([(x - 0.055, y, z), (x - 0.05, y - 0.02, z), (x + 0.05, y - 0.02, z), (x + 0.055, y, z)], 0.03), 0.0055, "Laiton", 6)
def meuble(o):
    """Bureau de Moka. Même place, même hauteur : 0,75 m."""
    # Plateau de lames usées, trois tiroirs, pieds droits
    for i in range(5): y = -0.45 + i * 0.18; planche(o, -1.3 + 0.006 * (i % 2), y + 0.0015, 0.71, 1.3 - 0.006 * (i % 3), y + 0.1785, 0.75, "BoisClair", i * 3 + 1, 0.006, 0.17, 0.0012)
    planche(o, -1.24, -0.38, 0.03, -0.7, 0.4, 0.7, "BoisFonce", 2, 0.01, 0.17, 0.003); planche(o, -1.22, -0.36, 0, -0.72, 0.38, 0.032, "BoisFonce", 4, 0.004, 0.3)
    for i in range(3): z = 0.055 + i * 0.213; planche(o, -1.215, -0.402, z, -0.725, -0.365, z + 0.202, "BoisClair", 11 + i, 0.009, 0.11, 0.003); poignee(o, -0.97, z + 0.105, -0.401)
    for y in (-0.38, 0.38): planche(o, 1.165, y - 0.04, 0, 1.245, y + 0.04, 0.712, "BoisFonce", 20 + y, 0.01, 0.13, 0.003)
    planche(o, -0.71, 0.34, 0.3, 1.18, 0.365, 0.66, "BoisFonce", 8, 0.005, 0.2, 0.0025); planche(o, 1.185, -0.35, 0.12, 1.225, 0.35, 0.165, "BoisFonce", 9, 0.006, 0.17); planche(o, -0.71, -0.36, 0.645, 1.18, -0.33, 0.71, "BoisFonce", 10, 0.005, 0.18)
def tablebasse(o):
    # Lames claires, pieds carrés, tablette avec les trois livres
    for i in range(5): x = -0.6 + i * 0.24; planche(o, x + 0.002, -0.6 + 0.006 * (i % 2), 0.405, x + 0.238, 0.6 - 0.007 * (i % 3), 0.45, "BoisClair", i * 3 + 2, 0.007, 0.13, 0.0012)
    for x in (-0.52, 0.52):
        for y in (-0.52, 0.52): planche(o, x - 0.04, y - 0.04, 0, x + 0.04, y + 0.04, 0.408, "BoisFonce", x * 3 + y * 5, 0.01, 0.13, 0.003)
    for y in (-0.52, 0.52): planche(o, -0.5, y - 0.015, 0.33, 0.5, y + 0.015, 0.405, "BoisFonce", y * 9, 0.005, 0.16)
    for i in range(4): planche(o, -0.5, -0.5 + i * 0.25 + 0.003, 0.13, 0.5, -0.253 + i * 0.25, 0.155, "BoisFonce", 30 + i, 0.004, 0.17)
    z = 0.156
    for i, (l, m, a) in enumerate(((0.3, ("LivreBleu", "TapisFond", "PhotoBleue"), 4), (0.27, ("LivreRouge", "TissuSombre", "TissuMoyen"), -9), (0.24, ("LivreOcre", "ManteauOcre", "Coussin"), 6))): cahier(o, 0.2, -0.22, z, l, l * 0.72, 0.032, a, m, 40 + i * 3, 0.004); z += 0.0355
