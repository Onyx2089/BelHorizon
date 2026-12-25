"""Objets de la cuisine choisis par Arthur sur photos. Toujours à facettes, au bruit de Perlin."""
from salon_objets import *


X_, Z_ = Vector((1, 0, 0)), Vector((0, 0, 1))
def disque(o, P, cu, cv, ru, rv, mats, d, n=12, g=0, tour=0.0):
    """Rond à facettes posé sur P(u, v, d)."""
    c = P(cu, cv, d); som = [c] + [P(cu + ru * math.cos(tour + 2 * math.pi * k / n), cv + rv * math.sin(tour + 2 * math.pi * k / n), d) for k in range(n)]
    maille(o, som, [(ton((som[0] + som[k + 1] + som[(k + 1) % n + 1]) / 3, mats, 17, g), (0, k + 1, (k + 1) % n + 1)) for k in range(n)])
def cuve(o, x1, y1, x2, y2, R, mats, g, n=32, e=0.32, f=9):
    """Bassin à angles ronds. R : (retrait, hauteur), de l'extérieur vers le fond."""
    cx, cy, hx, hy = (x1 + x2) / 2, (y1 + y2) / 2, (x2 - x1) / 2, (y2 - y1) / 2; s = lambda t: math.copysign(abs(t) ** e, t); som = []
    for i, z in R:
        for k in range(n): a = 2 * math.pi * k / n; w = Vector((cx + (hx - i) * s(math.cos(a)), cy + (hy - i) * s(math.sin(a)), z)); som.append(w + Vector((0, 0, 0.0015 * perlin(w * 15))))
    F = []
    for a in range(len(R) - 1):
        for k in range(n):
            q = (a * n + k, a * n + (k + 1) % n, (a + 1) * n + (k + 1) % n, (a + 1) * n + k)
            for t in (((q[0], q[1], q[2]), (q[0], q[2], q[3])) if (a + k) % 2 else ((q[0], q[1], q[3]), (q[1], q[2], q[3]))): F.append((ton((som[t[0]] + som[t[1]] + som[t[2]]) / 3, mats, f, g), t))
    maille(o, som, F + [(mats[1] if not callable(mats) else mats(som[-1]), tuple(range(len(som) - n, len(som))))])
def anse(o, pts, r, mat, n=6, pas=0.015): o.tube(courbe(pts, pas), r, mat, n)
def manche(o, a, b, r1, r2, nom, g, n=7):
    """Manche en bois, un peu renflé."""
    a, b = Vector(a), Vector(b); s = (b - a).normalized(); c = s.orthogonal().normalized(); d = s.cross(c); t = trio(nom); K = [(0, 0.7), (0.08, 1), (0.45, 1.12), (0.85, 1), (1, 0.75)]; som = [a.lerp(b, h) + (c * math.cos(k * 2 * math.pi / n) + d * math.sin(k * 2 * math.pi / n)) * (r1 + (r2 - r1) * h) * m * (1 + 0.08 * perlin(Vector((k, h * 5, g)))) for h, m in K for k in range(n)]
    maille(o, som, [(ton((som[j * n + k] + som[(j + 1) * n + k]) / 2, t, 30, g), (j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k)) for j in range(len(K) - 1) for k in range(n)] + [(t[1], tuple(range(n))[::-1]), (t[1], tuple(range(len(som) - n, len(som))))])
def pose_(o, d, M):
    for w in d.bm.verts: w.co = M @ w.co
    fusion(o, d)

PLAQUES = ((0.74, 0.115), (0.74, -0.115), (1.02, -0.115), (1.02, 0.115))
def facade(o, t, cadre, y=-0.285):
    use = lambda g: (lambda p: ton(p, t, 7, g))
    for i, (a, b, c, d) in enumerate(((0.583, 0.12, 0.662, 0.84), (1.098, 0.12, 1.177, 0.84), (0.655, 0.12, 1.105, 0.24), (0.655, 0.6, 1.105, 0.84))): mou(o, a, y - 0.016, b, c, y + 0.004, d, 0.006, use(i), i, bosse=0.0012, pas=0.08)
    anneaux(o, [octo(0.655 - e, 0.235 - e, 1.105 + e, 0.605 + e, yy, c) for e, yy, c in ((0.036, y - 0.014, 0.03), (0.03, y - 0.032, 0.027), (0.008, y - 0.032, 0.02), (0.0, y - 0.004, 0.018))], cadre)
def four(o):
    # Cuisinière à gaz sombre, boutons orange, grilles en fonte
    facade(o, trio("Fonte"), ["EtainSombre", "Etain", "PlastiqueNoir"])
    for x in (0.7, 1.06): mou(o, x - 0.014, -0.35, 0.65, x + 0.014, -0.296, 0.68, 0.005, trio("Etain"), 2, bosse=0.0005, pas=0.03)
    mou(o, 0.655, -0.36, 0.652, 1.105, -0.338, 0.678, 0.007, lambda p: ton(p, trio("BoisClair"), 12, 2), 4, bosse=0.001, pas=0.06)
    o.boite(0.598, -0.304, 0.712, 1.162, -0.298, 0.822, "EtainSombre", 0.002)
    for i in range(4): x = 0.655 + i * 0.105; bouton_y(o, x, 0.767, -0.303, 0.025, 0.03, ("OrangePlastique", "OrangePlastiqueSombre", "OrangePlastiqueClair"), 8); o.boite(x - 0.002, -0.3365, 0.77, x + 0.002, -0.333, 0.788, "CremeEmail", 0)
    anneaux(o, [[(1.095 + r * math.cos(k * math.pi / 6), y, 0.767 + r * math.sin(k * math.pi / 6)) for k in range(12)] for r, y in ((0.036, -0.303), (0.035, -0.31), (0.029, -0.311), (0.028, -0.306), (0.0004, -0.306))], ["Laiton", "Laiton", "BoisFonce", "CremeEmail"]); o.tube([(1.095, -0.308, 0.767), (1.095, -0.308, 0.789)], 0.0018, "Encre", 4); o.tube([(1.095, -0.308, 0.767), (1.109, -0.308, 0.76)], 0.0022, "Encre", 4)
    mou(o, 0.598, -0.243, 0.896, 1.162, 0.243, 0.907, 0.004, lambda p: ton(p, trio("EtainSombre"), 7, 3), 3, bosse=0.0005, pas=0.11)
    for i, (x, y) in enumerate(PLAQUES):
        d = Objet("t"); tourne(d, [(0, 0.05), (0.004, 0.048), (0.005, 0.034), (0.016, 0.031), (0.018, 0.026), (0.02, 0.012), (0.02, 0.0005)], lambda p: "Laiton" if 0.0335 < math.hypot(p.x, p.y) < 0.0445 else ton(p, trio("Fonte"), 25, i), i, 0.02, 12); fusion(o, d, x, y, 0.904)
    for x in (0.74, 1.02):
        for a, b in (((x - 0.122, -0.225), (x + 0.122, -0.225)), ((x - 0.122, 0.225), (x + 0.122, 0.225)), ((x - 0.122, -0.225), (x - 0.122, 0.225)), ((x + 0.122, -0.225), (x + 0.122, 0.225)), ((x - 0.122, 0), (x + 0.122, 0))): o.tube([(*a, 0.93), (*b, 0.93)], 0.0065, "Fonte", 4)
        for y in (-0.115, 0.115):
            for q in range(4): c, s = math.cos(q * math.pi / 2), math.sin(q * math.pi / 2); L = 0.122 if q % 2 == 0 else 0.112; o.tube([(x + c * 0.03, y + s * 0.03, 0.934), (x + c * L, y + s * L, 0.931)], 0.006, "FonteClr", 4)
        for sx in (-1, 1):
            for sy in (-1, 1): o.rond(x + sx * 0.122, sy * 0.225, 0.905, 0.935, 0.01, 0.008, "Fonte", 6)
    return 0.94
def casserole(o):
    # Cuivre martelé, manche en fer, couvercle posé
    t = trio("Cuivre")
    def c(p): return ("EtainClair" if p.z > 0.03 else "Etain") if math.hypot(p.x, p.y) < 0.0985 and p.z > 0.005 and p.z < 0.112 else "Laiton" if p.z > 0.112 else ton(p, t, 26, 2)
    tourne(o, [(0, 0.001), (0, 0.092), (0.006, 0.1), (0.03, 0.103), (0.056, 0.1015), (0.082, 0.103), (0.106, 0.102), (0.116, 0.107), (0.12, 0.106), (0.116, 0.1)], c, 4, 0.02, 16)
    tourne(o, [(0.114, 0.1), (0.121, 0.1035), (0.125, 0.1), (0.136, 0.07), (0.142, 0.035), (0.143, 0.014), (0.152, 0.009), (0.16, 0.016), (0.169, 0.015), (0.173, 0.0005)], lambda p: "Laiton" if p.z > 0.1435 else ton(p, t, 24, 6), 7, 0.02, 14)
    o.tube(courbe([(0, -0.1, 0.088), (0, -0.15, 0.1), (0, -0.24, 0.112), (0, -0.29, 0.112)], 0.04), 0.0085, "Fonte", 6); boucle(o, [Vector((0.011 * math.cos(k * math.pi / 4), -0.303 + 0.014 * math.sin(k * math.pi / 4), 0.112)) for k in range(8)], 0.0045, "Fonte", 5)
    for x in (-0.016, 0.016): o.rond(x, 0.088, -0.111, -0.1, 0.005, 0.006, "Laiton", 6, "Y")
    o.boite(-0.024, -0.108, 0.076, 0.024, -0.1, 0.1, "Fonte", 0.003)
def ustensiles(o):
    def c(p): return ton(p, trio("CremeEmail"), 17, 2) if p.z > 0.062 + 0.018 * perlin(Vector((math.atan2(p.y, p.x) * 1.5, 2, 1))) else ton(p, ("TerreCuite", "TerreSombre", "TerreClaire"), 17, 3)
    tourne(o, [(0, 0.001), (0, 0.046), (0.008, 0.052), (0.045, 0.06), (0.09, 0.058), (0.13, 0.055), (0.145, 0.06), (0.152, 0.058), (0.146, 0.052), (0.02, 0.047), (0.02, 0.001)], c, 3, 0.05, 13)
    # Cuillère, spatule, fourchette de bois, fouet
    manche(o, (0.012, 0.012, 0.022), (0.045, 0.03, 0.245), 0.005, 0.0062, "BoisClair", 1); d = Objet("t"); tourne(d, [(-0.034, 0.0005), (-0.031, 0.011), (-0.018, 0.0205), (0.0, 0.0235), (0.018, 0.0195), (0.03, 0.01), (0.033, 0.0005)], lambda p: ton(p, trio("BoisClair"), 25, 1), 1, 0.02, 10); pose_(o, d, Matrix.Translation((0.05, 0.033, 0.272)) @ Matrix.Rotation(0.15, 4, "Y") @ Matrix.Diagonal((1, 0.32, 1, 1)))
    manche(o, (-0.01, 0.01, 0.022), (-0.045, 0.02, 0.24), 0.005, 0.006, "BoisFonce", 2); d = Objet("t"); planche(d, -0.024, -0.004, -0.035, 0.024, 0.004, 0.035, "BoisFonce", 2, 0.003, 0.03, 0.0005); pose_(o, d, Matrix.Translation((-0.051, 0.021, 0.272)) @ Matrix.Rotation(-0.17, 4, "Y"))
    a, b = Vector((0, -0.012, 0.022)), Vector((0.004, -0.032, 0.2)); o.tube([a, b], 0.006, "Etain", 6)
    for k in range(4): q = k * math.pi / 4; e = Vector((math.cos(q), math.sin(q), 0)); anse(o, [b, b + e * 0.022 + Vector((0, 0, 0.045)), b + Vector((0.001, -0.003, 0.085)), b - e * 0.022 + Vector((0, 0, 0.045)), b], 0.0013, "EtainClair", 3, 0.03)

def bonde(o, x, y, z): d = Objet("t"); tourne(d, [(0, 0.034), (0.004, 0.032), (0.004, 0.024), (0.0005, 0.02), (0.0005, 0.0005)], lambda p: "Fonte" if math.hypot(p.x, p.y) < 0.02 else "Laiton", 1, 0, 12); fusion(o, d, x, y, z)
def lavabo(o):
    # Inox : cuve à gauche, égouttoir rainuré à droite
    t = trio("Etain"); cuve(o, -0.74, -0.215, -0.32, 0.205, [(0.0, 0.899), (0.002, 0.909), (0.012, 0.912), (0.034, 0.908), (0.044, 0.89), (0.05, 0.8), (0.075, 0.762), (0.15, 0.756)], t, 4, 28); bonde(o, -0.53, -0.005, 0.755)
    mou(o, -0.328, -0.215, 0.897, -0.1, 0.205, 0.909, 0.004, lambda p: ton(p, t, 8, 5), 5, bosse=0.0005, pas=0.07)
    for i in range(8): y = -0.165 + i * 0.045; volume(o, rect(-0.3, y - 0.007, -0.125, y + 0.007, 0.907), rect(-0.293, y - 0.0025, -0.13, y + 0.0025, 0.915), t[1], t[0], t[2])
    # Éponge
    mou(o, -0.19, 0.075, 0.914, -0.115, 0.125, 0.944, 0.006, lambda p: "LivreVert" if p.z > 0.937 else ton(p, trio("NoteJaune"), 40, 3), 3, bosse=0.004, pas=0.018)
def robinet(o):
    """Base au point (0 ; 0), le bec va vers -Y."""
    # Mitigeur courbé en inox, manette et tuyau souple
    t = trio("EtainClair"); tourne(o, [(0, 0.03), (0.007, 0.029), (0.011, 0.023), (0.06, 0.021), (0.085, 0.022), (0.092, 0.016), (0.1, 0.012)], t, 2, 0.015, 11); o.tube(courbe([(0, 0, 0.095), (0, 0, 0.27), (0, -0.05, 0.35), (0, -0.13, 0.335), (0, -0.165, 0.27)], 0.03), 0.0095, "EtainClair", 8)
    c = courbe([(0, 0, 0.13), (0, 0, 0.27), (0, -0.05, 0.35), (0, -0.13, 0.335), (0, -0.163, 0.275)], 0.0032); s = []
    for i, p in enumerate(c): e = (c[min(i + 1, len(c) - 1)] - c[max(i - 1, 0)]).normalized(); n = e.cross(X_); s.append(p + (X_ * math.cos(i * 1.25) + n * math.sin(i * 1.25)) * 0.0145)
    o.tube(s, 0.0022, "Etain", 3)
    d = Objet("t"); tourne(d, [(0, 0.013), (0.004, 0.018), (0.02, 0.018), (0.05, 0.014), (0.065, 0.0135), (0.066, 0.0005)], ("Fonte", "Fonte", "FonteClr"), 2, 0.01, 9); pose_(o, d, Matrix.Translation((0, -0.168, 0.205)))
    o.tube([(0.018, 0, 0.055), (0.04, 0, 0.06)], 0.009, "EtainClair", 7); mou(o, 0.036, -0.008, 0.058, 0.05, 0.008, 0.135, 0.005, ("OrangePlastique", "OrangePlastiqueSombre", "OrangePlastiqueClair"), 3, bosse=0.0005, pas=0.03, tourne=14)
def theiere(o):
    # Bouilloire en émail rouge, anse de bois
    t = trio("RougeEmail")
    def c(p): return ton(p, t, 14, 2)
    tourne(o, [(0, 0.001), (0, 0.078), (0.008, 0.086), (0.03, 0.09), (0.065, 0.084), (0.1, 0.068), (0.128, 0.048), (0.137, 0.044), (0.137, 0.03)], c, 3, 0.035, 14); tourne(o, [(0.133, 0.043), (0.14, 0.044), (0.15, 0.034), (0.157, 0.016), (0.158, 0.008), (0.167, 0.008), (0.173, 0.014), (0.182, 0.012), (0.185, 0.0005)], lambda p: "Fonte" if p.z > 0.1585 else ton(p, t, 16, 5), 5, 0.02, 11)
    L = [((0.066, 0, 0.05), 0.021), ((0.095, 0, 0.076), 0.0165), ((0.116, 0, 0.112), 0.0125), ((0.137, 0, 0.128), 0.0115)]
    A = [Vector(a) for a, _ in L]; som = []
    for k, (a, r) in enumerate(L):
        e = (A[min(k + 1, 3)] - A[max(k - 1, 0)]).normalized(); n = e.cross(Vector((0, 1, 0))).normalized(); som += [A[k] + (n * math.cos(q * math.pi / 4) + Vector((0, 1, 0)) * math.sin(q * math.pi / 4)) * r for q in range(8)]
    maille(o, som, [(t[(q * 2 + k) % 3], (k * 8 + q, k * 8 + (q + 1) % 8, k * 8 + 8 + (q + 1) % 8, k * 8 + 8 + q)) for k in range(3) for q in range(8)] + [("Eclat", tuple(range(24, 32)))])
    for s in (-1, 1): o.tube(courbe([(s * 0.058, 0, 0.112), (s * 0.075, 0, 0.17), (s * 0.05, 0, 0.225)], 0.03), 0.0045, "Fonte", 5)
    manche(o, (-0.056, 0, 0.226), (0.056, 0, 0.226), 0.0095, 0.0095, "BoisClair", 4)
POTS = ((0.2, "ManteauOcre"), (0.17, "TerreCuite"), (0.14, "BleuEmail"))
def pots(o):
    """Trois pots en rang, le long du mur : le premier en (0 ; 0), les autres tous les 13 cm vers +Y. Étiquettes vers +X."""
    for i, (h, m) in enumerate(POTS):
        d = Objet("t"); g = i * 3 + 1
        # Céramique de couleur, couvercle de bois
        tourne(d, [(0, 0.001), (0, 0.046), (0.006, 0.051), (h * 0.35, 0.054), (h * 0.7, 0.052), (h - 0.008, 0.049), (h, 0.047)], lambda p: ton(p, trio(m), 15, g), g, 0.045, 12); tourne(d, [(h - 0.002, 0.046), (h, 0.054), (h + 0.014, 0.055), (h + 0.018, 0.05), (h + 0.018, 0.013), (h + 0.024, 0.009), (h + 0.034, 0.015), (h + 0.042, 0.011), (h + 0.043, 0.0005)], veines(trio("BoisClair"), 0, g, 6, 30), g, 0.02, 11)
        # Étiquette collée, qui suit l'arrondi
        r = 0.0565; zc = h * (0.42)
        def P(u, w, e=0): a = u / r; return Vector(((r + e) * math.cos(a), (r + e) * math.sin(a), zc + w))
        papier(d, P, 0.052, 0.036, ("Papier", "PapierOmbre", "Papier"), 4, 2, g, 0.001); traits(d, [[(-0.017 + k * 0.007, (0.006 if s == 0 else -0.008) + 0.0016 * perlin(Vector((k * 0.9, s, g)))) for k in range(6 - 2 * s)] for s in range(2)], lambda u, w: P(u, w, 0.0032), 0.0026, "Encre")
        fusion(o, d, 0, i * 0.13)
def pain(o):
    """Posé en z = 0, centré."""
    t = ("Croute", "CrouteSombre", "CrouteClaire")
    # Pain long entamé, deux tranches et un couteau
    pr = lambda k: [(0.052 * k * math.cos(a) * (1.02 if math.sin(a) < 0 else 1), 0.034 + (0.034 if math.sin(a) < 0 else 0.05) * k * math.sin(a)) for a in [2 * math.pi * i / 12 for i in range(12)]]
    Y = [(-0.035, 1), (-0.01, 1.02), (0.02, 1.04), (0.05, 1.03), (0.08, 0.99), (0.105, 0.86), (0.122, 0.6), (0.13, 0.2), (0.131, 0.01)]; som = [Vector((x * (1 + 0.1 * perlin(Vector((x * 20, y * 14, 1)))), y, max(0, z * (1 + 0.08 * perlin(Vector((z * 20, y * 14, 5))))))) for y, k in Y for x, z in pr(k)]
    maille(o, som, [(("Farine" if (j % 2 == 0 and 2 <= i <= 4 and j < 5) else ton((som[j * 12 + i] + som[(j + 1) * 12 + (i + 1) % 12]) / 2, t, 18, 2)), x) for j in range(len(Y) - 1) for i in range(12) for x in ((j * 12 + i, (j + 1) * 12 + (i + 1) % 12, j * 12 + (i + 1) % 12), (j * 12 + i, (j + 1) * 12 + i, (j + 1) * 12 + (i + 1) % 12))])
    def tranche(M, e=0.012):
        a, b = [M @ Vector((x, 0, max(0, z))) for x, z in pr(1)], [M @ Vector((x, -e, max(0, z))) for x, z in pr(1)]; maille(o, a + b, [("Croute" if i % 2 else "CrouteSombre", (i, (i + 1) % 12, 12 + (i + 1) % 12, 12 + i)) for i in range(12)])
        for f, s, d in ((a, 1, 0.0004), (b, -1, -0.0004)): c = sum(f, Vector()) / 12; n = (M.to_3x3() @ Vector((0, d, 0))); q = [c + n] + [c + (p - c) * 0.9 + n for p in f]; maille(o, q, [(("Mie", "MieOmb", "Mie")[i % 3], (0, (i + 1) % 12 + 1, i + 1) if s > 0 else (0, i + 1, (i + 1) % 12 + 1)) for i in range(12)]); maille(o, f + [c], [("Croute", (i, 12, (i + 1) % 12) if s > 0 else (i, (i + 1) % 12, 12)) for i in range(12)])
    tranche(Matrix.Translation((0, -0.034, 0)), 0.002); tranche(Matrix.Translation((0.002, -0.062, 0)) @ Matrix.Rotation(0.28, 4, "X")); tranche(Matrix.Translation((-0.006, -0.105, 0.012)) @ Matrix.Rotation(1.38, 4, "X"))
    manche(o, (0.088, -0.17, 0.009), (0.082, -0.075, 0.009), 0.008, 0.0095, "BoisFonce", 5); maille(o, [Vector(p) for p in ((0.074, -0.075, 0.008), (0.092, -0.075, 0.008), (0.088, 0.07, 0.008), (0.078, 0.095, 0.008), (0.071, 0.06, 0.008), (0.074, -0.075, 0.0105), (0.092, -0.075, 0.0105), (0.088, 0.07, 0.0095), (0.078, 0.095, 0.009), (0.071, 0.06, 0.0085))], [("EtainClair", (5, 6, 7, 8, 9)), ("Etain", (4, 3, 2, 1, 0))] + [("EtainSombre", (k, (k + 1) % 5, 5 + (k + 1) % 5, 5 + k)) for k in range(5)])
def cafe(o, r, z, n=10): 
    som = [Vector((0, 0, z))] + [Vector((r * math.cos(k * 2 * math.pi / n), r * math.sin(k * 2 * math.pi / n), z)) for k in range(n)]; maille(o, som, [(("Terreau", "CuirFonce", "BoisFonce")[k % 3], (0, k + 1, (k + 1) % n + 1)) for k in range(n)])
def tassetable(o):
    # Mug crème à rayures orange
    def c(p): r = math.hypot(p.x, p.y); return "CremeEmail" if r < 0.0365 else "OrangeEmail" if 0.02 < p.z < 0.033 or 0.055 < p.z < 0.068 else ton(p, trio("CremeEmail"), 20, 2)
    tourne(o, [(0, 0.001), (0, 0.036), (0.005, 0.04), (0.02, 0.0415), (0.033, 0.042), (0.055, 0.042), (0.068, 0.041), (0.085, 0.041), (0.09, 0.0395), (0.085, 0.036), (0.012, 0.034), (0.012, 0.001)], c, 5, 0.03, 12); cafe(o, 0.0365, 0.07); anse(o, [(0.04, 0, 0.074), (0.064, 0, 0.076), (0.074, 0, 0.054), (0.064, 0, 0.03), (0.04, 0, 0.022)], 0.0055, "OrangeSombre")
def aplatir(o, d, uvh, pose):
    """Met tout le dessin de d sur une seule surface plate : en chaque point, seule la couleur du dessus reste."""
    from mathutils.geometry import delaunay_2d_cdt
    som, faces, F = [], [], []
    for f in d.bm.faces:
        q = [uvh(v.co) for v in f.verts]; n = Vector((0, 0, 0))
        for a, b in zip(q[1:], q[2:]): n += (Vector(a) - Vector(q[0])).cross(Vector(b) - Vector(q[0]))
        if abs(n.z) < 1e-8 or abs(n.z) < 0.1 * n.length: continue  # vue par la tranche
        if n.z < 0: q.reverse()
        k = len(som); som += [Vector((round(p[0], 5), round(p[1], 5))) for p in q]; faces.append(list(range(k, k + len(q)))); q = som[k:]
        F.append((min(p.x for p in q), max(p.x for p in q), min(p.y for p in q), max(p.y for p in q), q, sum(uvh(v.co)[2] for v in f.verts) / len(q), n / n.z, uvh(f.calc_center_median()), d.mats[f.material_index]))
    V, _, T, *_ = delaunay_2d_cdt(som, [], faces, 1, 1e-6); sortie = []
    for t in T:
        c = sum((V[i] for i in t), Vector((0, 0))) / len(t); haut = None
        for x1, x2, y1, y2, q, _, n, m, mat in F:
            if x1 <= c.x <= x2 and y1 <= c.y <= y2 and all((b - a).cross(c - a) >= -1e-10 for a, b in zip(q, q[1:] + q[:1])):
                h = m[2] - n.x * (c.x - m[0]) - n.y * (c.y - m[1])
                if haut is None or h > haut[0]: haut = (h, mat)
        if haut: sortie.append((haut[1], tuple(t)))
    e = Objet('plat'); maille(e, [pose(p) for p in V], sortie); bmesh.ops.remove_doubles(e.bm, verts=e.bm.verts[:], dist=1e-5); bmesh.ops.dissolve_limit(e.bm, angle_limit=0.01, verts=e.bm.verts[:], edges=e.bm.edges[:], delimit={'MATERIAL'}); bmesh.ops.triangulate(e.bm, faces=[f for f in e.bm.faces if len(f.verts) > 4]); fusion(o, e, 0, 0, 0)
def courbef(pts, n=4):
    """Contour fermé et souple qui passe par les points."""
    K = [Vector(p) for p in pts]; m = len(K); r = []
    for i in range(m):
        a, b, c, d = K[i - 1], K[i], K[(i + 1) % m], K[(i + 2) % m]
        for k in range(n): t = k / n; r.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return r
def masse(o, pts, coul, h, pas, g=0):
    """Forme pleine découpée en petits triangles irréguliers. coul(centre) donne la couleur de chacun."""
    from mathutils.geometry import delaunay_2d_cdt
    pts = [Vector(p) for p in pts]; n = len(pts); x1, x2, y1, y2 = min(p.x for p in pts), max(p.x for p in pts), min(p.y for p in pts), max(p.y for p in pts); aire = sum(a.cross(b) for a, b in zip(pts, pts[1:] + pts[:1]))
    if aire < 0: pts.reverse()
    q = []
    for j in range(int((y2 - y1) / pas) + 2):
        for i in range(int((x2 - x1) / pas) + 2):
            u = Vector((x1 + (i + 0.5 * (j % 2)) * pas, y1 + j * pas)); u += Vector((perlin(Vector((i * 1.7, j * 1.3, g + 0.5))), perlin(Vector((i * 1.3, j * 1.9, g + 9.5))))) * pas * 0.55
            if min((u - p).length for p in pts) > pas * 0.4: q.append(u)
    V, _, T, *_ = delaunay_2d_cdt(pts + q, [], [list(range(n))], 1, 1e-6); maille(o, [Vector((p.x, p.y, h)) for p in V], [(coul(sum((V[i] for i in t), Vector((0, 0))) / len(t)), tuple(t)) for t in T])
def trait(o, pts, r, mat, h):
    """Trait plat : un rectangle par morceau, un petit rond à chaque coin."""
    K = [Vector(p) for p in pts]
    for k, a in enumerate(K):
        maille(o, [Vector((a.x + r * math.cos(i * math.pi / 4), a.y + r * math.sin(i * math.pi / 4), h)) for i in range(8)], [(mat, tuple(range(8)))])
        if k + 1 < len(K): b = K[k + 1]; n = (b - a).normalized(); n = Vector((-n.y, n.x)) * r; maille(o, [Vector((*p, h + 0.00002)) for p in (a - n, b - n, b + n, a + n)], [(mat, (0, 1, 2, 3))])
def degrade(L, x, p, g, bruit=0.12, f=28):
    """L : du plus clair au plus sombre, x de 0 à 1."""
    return L[max(0, min(len(L) - 1, int((x + bruit * perlin(Vector((p.x * f, p.y * f, g)))) * len(L))))]
PEAU = ("PhotoPeau1", "PhotoPeau2", "PhotoPeau3", "PhotoPeau4"); CHEV = ("PhotoCheveu1", "PhotoCheveu2", "PhotoCheveu3")
def enfant(o, lum, pull):
    """Elias enfant. lum(p) : 0 = en pleine lumière, 1 = à l'ombre."""
    S_ = lambda pts: pts + [(-x, y) for x, y in pts[::-1] if abs(x) > 1e-6]
    corps = [Vector((p.x, max(p.y, -0.087))) for p in courbef(S_([(-0.112, -0.09), (-0.098, -0.03), (-0.078, 0.012), (-0.045, 0.03), (-0.016, 0.037)]), 2)]; corps = [p for k, p in enumerate(corps) if p.y > -0.0869 or corps[k - 1].y > -0.0869 or corps[(k + 1) % len(corps)].y > -0.0869]
    masse(o, corps, lambda p: degrade(pull, lum(p), p, 3), 0.004, 0.017, 3)
    masse(o, [(-0.017, 0.02), (0.017, 0.02), (0.016, 0.056), (-0.016, 0.056)], lambda p: PEAU[3] if p.y > 0.034 else PEAU[2], 0.005, 0.01, 1); masse(o, courbef([(-0.024, 0.034), (0, 0.022), (0.024, 0.034), (0.02, 0.04), (0, 0.03), (-0.02, 0.04)], 2), lambda p: pull[-1], 0.0055, 0.01, 2)
    for s in (-1, 1): masse(o, courbef([(s * 0.036, 0.074), (s * 0.044, 0.071), (s * 0.049, 0.08), (s * 0.047, 0.091), (s * 0.038, 0.092)], 2), lambda p: degrade(PEAU, lum(p) + 0.2, p, 5), 0.006, 0.007, 5)
    visage = courbef(S_([(0, 0.0385), (-0.015, 0.0415), (-0.029, 0.054), (-0.038, 0.074), (-0.0395, 0.097), (-0.03, 0.123), (0, 0.133)]), 2)
    masse(o, visage, lambda p: degrade(PEAU, lum(p) + 9 * p.x * p.x / 0.04 * 0.25, p, 7, 0.1, 40), 0.007, 0.0085, 7)
    # Cheveux : la masse, puis la frange en mèches
    masse(o, courbef([(-0.041, 0.088), (-0.047, 0.108), (-0.043, 0.13), (-0.029, 0.146), (-0.008, 0.152), (0.005, 0.158), (0.013, 0.151), (0.031, 0.146), (0.044, 0.128), (0.047, 0.107), (0.041, 0.088), (0.0365, 0.1), (0.033, 0.112), (0.022, 0.1185), (0.012, 0.113), (0.004, 0.12), (-0.008, 0.111), (-0.02, 0.119), (-0.031, 0.108), (-0.037, 0.1)], 2), lambda p: degrade(CHEV, lum(p) * 0.6 + (0.16 - p.y) * 5, p, 9, 0.3, 45), 0.009, 0.0095, 9)
    for s in (-1, 1):
        x = s * 0.0158; masse(o, courbef([(x - 0.0074, 0.0835), (x, 0.0893), (x + 0.0074, 0.0835), (x, 0.0797)], 3), lambda p: "PhotoBlanc", 0.0095, 0.02); masse(o, courbef([(x + 0.0043 * math.cos(k), 0.0843 + 0.0049 * math.sin(k)) for k in (0, 1.05, 2.1, 3.14, 4.2, 5.24)], 2), lambda p: CHEV[2], 0.01, 0.02); masse(o, [(x - 0.0005, 0.0855), (x + 0.0022, 0.0855), (x + 0.0022, 0.0882), (x - 0.0005, 0.0882)], lambda p: "PhotoBlanc", 0.011, 0.02)
        trait(o, [(x - 0.008, 0.0838), (x - 0.004, 0.0884), (x + 0.001, 0.0898), (x + 0.0075, 0.0848)][::1 if s > 0 else 1], 0.0007, CHEV[2], 0.0105); trait(o, [(x - s * 0.007, 0.0975), (x + s * 0.001, 0.1005), (x + s * 0.0085, 0.0975)], 0.0013, CHEV[1], 0.0105)
        masse(o, courbef([(s * 0.0265 + 0.0065 * math.cos(k), 0.0695 + 0.0042 * math.sin(k)) for k in (0, 1.05, 2.1, 3.14, 4.2, 5.24)], 1), lambda p: "PhotoJoue", 0.0085, 0.006)
    masse(o, [(0.0005, 0.083), (0.0052, 0.0715), (-0.0035, 0.0708)], lambda p: PEAU[2], 0.009, 0.02); trait(o, [(-0.0045, 0.0713), (0, 0.0697), (0.0045, 0.0713)], 0.0007, PEAU[3], 0.0095)
    b = [(-0.0165, 0.0625), (-0.008, 0.0605), (0, 0.06), (0.008, 0.0605), (0.0165, 0.0625), (0.0105, 0.053), (0, 0.0495), (-0.0105, 0.053)]; masse(o, b, lambda p: "PhotoBouche", 0.0095, 0.03); masse(o, [(-0.0145, 0.0619), (-0.008, 0.0603), (0, 0.0598), (0.008, 0.0603), (0.0145, 0.0619), (0.0105, 0.0572), (0, 0.0558), (-0.0105, 0.0572)], lambda p: "PhotoBlanc", 0.0105, 0.03)
def gateau(o, corps, nappe, lum, cw=0.074, y=-0.072):
    """Gâteau rond à sept bougies, vu un peu d'en haut."""
    E = lambda rx, ry, cy, a, b, n: [(rx * math.cos(a + (b - a) * k / n), cy + ry * math.sin(a + (b - a) * k / n)) for k in range(n + 1)]; h = 0.036
    masse(o, E(cw + 0.016, 0.019, y + 0.002, 0, 2 * math.pi - 0.3, 19), lambda p: "PhotoBlanc" if p.x < 0.02 else "PapierOmbre", 0.012, 0.02, 2)
    masse(o, E(cw, 0.015, y, math.pi, 2 * math.pi, 12) + [(cw, y + h), (-cw, y + h)], lambda p: degrade(corps, 0.15 + abs(p.x) / cw * 0.6, p, 4), 0.013, 0.013, 4)
    masse(o, E(cw, 0.0155, y + h, 0, 2 * math.pi - 0.3, 19), lambda p: degrade(nappe, lum(p), p, 6), 0.0145, 0.015, 6); c = [(-cw, y + h)]
    for k in range(9): a = math.pi + math.pi * (k + 0.5) / 9; c += [(cw * 1.004 * math.cos(a - 0.11), y + h - 0.0155 * abs(math.sin(a)) - 0.005 - 0.006 * (k % 2)), (cw * 1.004 * math.cos(a + 0.11), y + h - 0.0155 * abs(math.sin(a)) - 0.0055 - 0.006 * (k % 2)), (cw * 1.004 * math.cos(a + math.pi / 18), y + h - 0.0155 * abs(math.sin(a + math.pi / 18)) - 0.0015)]
    masse(o, c[:-1] + E(cw, 0.0155, y + h, 2 * math.pi, math.pi, 12), lambda p: degrade(nappe, lum(p) + 0.1, p, 8), 0.014, 0.014, 8)
    for k in range(7):
        x = -0.054 + k * 0.018; z = y + h + 0.0045 * (1 if k % 2 else -1); [maille(o, [Vector((x + a * 0.0023, z + (j + b) * 0.004 + a * 0.0008, 0.016)) for a, b in ((-1, 0), (1, 0), (1, 1), (-1, 1))], [(("PhotoBlanc", "OrangeEmail")[j % 2], (0, 1, 2, 3))]) for j in range(5)]
        for r, m, e in ((1, "PhotoLueur1", 0.0165), (0.5, "PhotoBlanc", 0.0175)): masse(o, courbef([(x, z + 0.0205), (x + 0.0034 * r, z + 0.0255), (x + 0.0006, z + 0.027 + 0.0085 * r), (x - 0.0034 * r, z + 0.0255)], 3), lambda p: m, e, 0.02)
CHIFFRES = {"1": [[(0.06, 0.7), (0.2, 0.84), (0.31, 1.0), (0.3, 0.5), (0.27, 0)]], "4": [[(0.38, 1), (0.2, 0.68), (0.03, 0.36), (0.33, 0.37), (0.64, 0.41)], [(0.47, 0.68), (0.45, 0.3), (0.41, -0.06)]], "/": [[(0.03, -0.12), (0.24, 0.5), (0.44, 1.1)]],
    "0": [[(0.3 + 0.27 * math.cos(1.7 + k * math.pi / 8), 0.5 + 0.5 * math.sin(1.7 + k * math.pi / 8)) for k in range(17)]], "6": [[(0.47, 1), (0.3, 0.86), (0.16, 0.65), (0.07, 0.4), (0.07, 0.2), (0.15, 0.05), (0.3, 0.0), (0.45, 0.06), (0.52, 0.2), (0.48, 0.36), (0.36, 0.45), (0.22, 0.42), (0.1, 0.3)]]}
def photodessin(o):
    U, W1, W2 = 0.133, -0.088, 0.164; cadre = [(-U, W1), (U, W1), (U, W2), (-U, W2)]; masse(o, [(-0.15, -0.18), (0.15, -0.18), (0.15, 0.18), (-0.15, 0.18)], lambda p: ("Papier") if perlin(Vector((p.x * 14, p.y * 14, 3))) > -0.22 else "PapierOmbre", 0, 0.05, 1)
    # Le soir, éclairé par les bougies
    ray = lambda p: math.hypot(p.x * 0.95, p.y + 0.005); masse(o, cadre, lambda p: degrade(("PhotoLueur2", "PhotoLueur3", "PhotoLueur4", "PhotoNuit1", "PhotoNuit2", "PhotoNuit3"), (ray(p) - 0.05) / 0.14, p, 1, 0.05), 0.002, 0.0125, 2)
    for x, y, r in ((-0.105, 0.135, 0.008), (-0.07, 0.15, 0.005), (0.088, 0.14, 0.009), (0.113, 0.112, 0.006), (-0.12, 0.1, 0.005)): disque(o, lambda a, b, d: Vector((a, b, d)), x, y, r, r, ("PhotoLueur3", "PhotoLueur4", "PhotoLueur3"), 0.003, 7)
    lum = lambda p: max(0, (p.y - 0.045) / 0.115 + abs(p.x) * 2.2) if p.y > 0.03 else abs(p.x) * 7 - 0.1; enfant(o, lum, ("AfficheOrange", "OrangeEmail", "OrangeSombre", "PhotoLueur4")); masse(o, [(-U, W1), (U, W1), (U, -0.056), (-U, -0.056)], lambda p: degrade(("PhotoLueur2", "PhotoLueur3", "PhotoLueur4"), abs(p.x) * 7, p, 2, 0.05), 0.0115, 0.01, 3)
    gateau(o, ("PhotoRose1", "PhotoRose2", "PhotoRose3"), ("PhotoBlanc", "PhotoCreme"), lambda p: abs(p.x) * 9, y=-0.066)
    x, h = -0.1, 0.06
    for s, pas in (("1", 0.55), ("4", 0.84), ("/", 0.62), ("0", 0.8), ("6", 0.6)):
        for t in CHIFFRES[s]: trait(o, [(x + a * h + b * h * 0.08, -0.162 + b * h) for a, b in t], 0.0025, "Encre", 0.02)
        x += pas * h
def photoelias(o):
    """Elias enfant derrière son gâteau, et la date écrite dessous : le code de sa chambre. Tout est à plat."""
    d = Objet("d"); photodessin(d); aplatir(o, d, lambda p: (p.x, p.y, p.z), lambda q: Vector((q.x, q.y, 0.0022))); o.boite(-0.1495, -0.1795, 0, 0.1495, 0.1795, 0.0019, "Papier", 0)
def tabouret(o):
    """Assise à 45 cm."""
    # Trois pieds, assise creusée
    t = trio("BoisClair"); tourne(o, [(0.41, 0.001), (0.41, 0.135), (0.418, 0.155), (0.436, 0.162), (0.45, 0.156), (0.4505, 0.13), (0.444, 0.085), (0.441, 0.04), (0.44, 0.0005)], veines(t, 0, 3, 5, 26), 3, 0.045, 14)
    A = [0.5 + k * 2.094 for k in range(3)]
    for k, a in enumerate(A): c, s = math.cos(a), math.sin(a); manche(o, (0.145 * c, 0.145 * s, 0), (0.09 * c, 0.09 * s, 0.415), 0.0145, 0.018, "BoisFonce", k)
    for k in range(3): a, b = A[k], A[(k + 1) % 3]; z = 0.15 + 0.03 * k; r = 0.145 - 0.055 * z / 0.415; o.tube([(r * math.cos(a), r * math.sin(a), z), (r * math.cos(b), r * math.sin(b), z)], 0.0085, "BoisClair", 6)
def bol(r, h, mats, dedans, g, n=12, pied=0.55):
    d = Objet("t"); tourne(d, [(0, 0.001), (0, r * pied), (0.006, r * pied), (h * 0.3, r * 0.78), (h * 0.65, r * 0.94), (h, r), (h * 0.97, r * 0.9), (h * 0.5, r * 0.82), (0.014, r * 0.45), (0.012, 0.0005)], lambda p: dedans if math.hypot(p.x, p.y) < r * (0.5 + 0.41 * min(1, max(0, p.z / h))) and p.z > 0.0115 else (mats(p) if callable(mats) else ton(p, mats, 18, g)), g, 0.05, n); return d
def bols(o):
    """Étagère et bols. Mur en y = 0,1, étagère de 1,4 m, dessus en z = 0. Devant : -Y."""
    # Piles de bols, tasses pendues, petite plante
    planche(o, -0.7, -0.09, -0.032, 0.7, 0.1, 0, "BoisFonce", 3, 0.007, 0.13, 0.002); planche(o, -0.7, -0.085, 0, 0.7, -0.075, 0.014, "BoisClair", 6, 0.003, 0.2)
    for x, S in ((-0.54, ("CremeEmail", "OrangeEmail", "CremeEmail", "OrangeSombre")), (-0.33, ("BleuEmail", "CarreauVert", "BleuEmail"))):
        z = 0
        for k, m in enumerate(S): fusion(o, bol(0.071 - 0.002 * k, 0.062, trio(m), "CremeEmail" if m != "CremeEmail" else "PapierOmbre", k * 5 + int(x * 10)), x + 0.004 * (k % 2), 0.005, z); z += 0.026
    fusion(o, bol(0.066, 0.09, trio("TerreCuite"), "Terreau", 8), 0.0, 0.005); 
    som = 8; maille(o, [Vector((0.057 * math.cos(k * math.pi / 4), 0.005 + 0.057 * math.sin(k * math.pi / 4), 0.076)) for k in range(8)], [("Terreau", tuple(range(8)))])
    for k in range(8): a = k * 0.785 + 0.2; e = Vector((math.cos(a), math.sin(a) * 0.55 - 0.15, 1.1 + 0.4 * (k % 2))); feuille(o, (0.02 * math.cos(a), 0.005 + 0.015 * math.sin(a), 0.075), e, 0.12 + 0.03 * (k % 3), 0.018, 1.5, trio("LivreVert"), k)
    for k, a in enumerate((0.3, 1.1)): fusion(o, bol(0.068, 0.075, trio(("OrangeEmail", "CremeEmail")[k]), ("CremeEmail", "BleuEmail")[k], 11 + k), 0.27 + 0.25 * k, 0.005)
    for k, m in enumerate(("OrangeEmail", "CremeEmail", "BleuEmail", "CarreauVert")):
        x = -0.45 + k * 0.3; o.tube(courbe([(x, 0, -0.03), (x, 0, -0.045), (x + 0.012, 0, -0.056), (x + 0.02, 0, -0.045)], 0.01), 0.0026, "Laiton", 5); d = Objet("t"); tourne(d, [(0, 0.001), (0, 0.032), (0.005, 0.036), (0.04, 0.038), (0.07, 0.038), (0.072, 0.036), (0.065, 0.034), (0.01, 0.031), (0.01, 0.0005)], trio(m), k + 3, 0.03, 11); anse(d, [(0.036, 0, 0.058), (0.058, 0, 0.058), (0.064, 0, 0.038), (0.054, 0, 0.018), (0.035, 0, 0.016)], 0.0045, m); pose_(o, d, Matrix.Translation((x - 0.024, 0, -0.112)) @ Matrix.Rotation(-1.15 + 0.15 * (k % 2), 4, "Y") @ Matrix.Translation((0, 0, -0.035)))
def plafonnier(o):
    """Suspension : plafond à 2,6 m, bas de l'abat-jour à 1,72 m."""
    tourne(o, [(2.594, 0.055), (2.585, 0.056), (2.565, 0.045), (2.555, 0.012), (2.55, 0.0005)][::-1], trio("Laiton"), 2, 0.03, 10); lum = lambda g: (lambda p: ton(p, ("LampePapier", "LampeOmbre", "LampeClaire"), 11, g, 0.1)); f = []
    for k in range(12): t = k / 11; f.append((0.004 * math.sin(k * 2.1), 0.004 * math.cos(k * 1.7), 2.56 - t * (0.62)))
    o.tube(f, 0.0048, "Fonte", 5)
    # Cloche en tôle émaillée orange, ampoule visible
    t = trio("OrangeEmail"); prof = [(1.72, 0.2), (1.735, 0.197), (1.775, 0.175), (1.82, 0.135), (1.86, 0.085), (1.885, 0.05), (1.9, 0.034), (1.935, 0.03), (1.945, 0.012)]
    tourne(o, prof, lambda p: "CremeEmail" if p.z < 1.735 else "Laiton" if p.z > 1.895 else ton(p, t, 10, 2), 3, 0.025, 16)
    tourne(o, [(z - 0.003, r - 0.005) for z, r in prof[:6]][::-1], lum(3), 3, 0.025, 16); tourne(o, [(1.735, 0.0005), (1.74, 0.02), (1.765, 0.032), (1.79, 0.026), (1.815, 0.015), (1.87, 0.014)], ("LampeClaire",) * 3, 1, 0.02, 9)
    boucle(o, [Vector((0.2 * math.cos(k * math.pi / 8), 0.2 * math.sin(k * math.pi / 8), 1.721)) for k in range(16)], 0.0055, "CremeEmail", 4)
def tableau_(o):
    """Tableau de 70 × 45 cm, vu depuis -Y."""
    P = lambda u, w, d=0: Vector((u, -0.012 - d, w)); l, h = 0.315, 0.19; Q = lambda x1, y1, x2, y2: [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]; o.boite(-0.335, -0.0095, -0.21, 0.335, 0.008, 0.21, "BoisFonce", 0); b = "BoisClair"; e = 0.026
    for i, (x1, z1, x2, z2) in enumerate(((-0.35, -0.225, 0.35, -0.225 + e), (-0.35, 0.225 - e, 0.35, 0.225), (-0.35, -0.225, -0.35 + e, 0.225), (0.35 - e, -0.225, 0.35, 0.225))): planche(o, x1, -0.03 - 0.001 * (i > 1), z1, x2, 0.008, z2, b, i + 3, 0.007, 0.09, 0.0015)
    d = Objet("d"); toile(d, P, l, h, Q); aplatir(o, d, lambda p: (p.x, p.z, -p.y), lambda q: Vector((q.x, -0.012, q.y)))
def toile(o, P, l, h, Q):
    # Soleil couchant derrière les immeubles du quartier
    def ciel(i, j, m): k = (m.z + 0.19) / 0.38 + 0.13 * perlin(Vector((m.x * 5, m.z * 9, 2))); return "AfficheOrangeClr" if k < 0.42 else "AfficheOrange" if k < 0.56 else "CouetteRoseClair" if k < 0.7 else "CouetteRose" if k < 0.82 else "LivrePrune"
    grille(o, lambda i, j: P(-l + 2 * l * i / 18, -h + 2 * h * j / 11), 18, 11, ciel, double=False)
    disque(o, P, 0.05, 0.005, 0.098, 0.098, ("NoteJaune", "NoteJaune", "NoteJauneClr"), 0.0016, 16, 2); disque(o, P, 0.05, 0.005, 0.066, 0.066, ("CremeEmail",) * 3, 0.003, 14, 5)
    for i, (x, w, t) in enumerate(((-0.315, 0.07, -0.03), (-0.235, 0.05, 0.03), (-0.16, 0.06, -0.05), (0.13, 0.05, -0.02), (0.2, 0.06, 0.05), (0.265, 0.05, -0.01))): pan4(o, P, [(x, -h), (x + w, -h), (x + w, t + 0.008 * (i % 2)), (x, t)], trio("PhotoBleue"), 2, 4, 0.0045, i)
    for i, (x, w, t) in enumerate(((-0.28, 0.085, -0.075), (-0.185, 0.07, 0.075), (-0.105, 0.09, -0.06), (0.0, 0.065, -0.085), (0.075, 0.085, -0.04), (0.17, 0.07, -0.08), (0.25, 0.065, -0.05))):
        pan4(o, P, [(x, -h), (x + w, -h), (x + w, t), (x, t + 0.004)], trio("TapisFond"), 2, 5, 0.0065, i + 7); H = random.Random(i + 2)
        for a in range(int(w / 0.02)):
            for b_ in range(int((t + h) / 0.026)):
                if H.random() < 0.55: u, z = x + 0.009 + a * 0.0195, t - 0.02 - b_ * 0.026; poly(o, P, Q(u, z, u + 0.009, z + 0.012), H.choice(["NoteJaune", "NoteJaune", "AfficheOrange"]), 0.0058)
    for i, (u, w) in enumerate(((-0.06, 0.12), (-0.02, 0.135), (0.21, 0.13))): traits(o, [[(u - 0.014, w + 0.006), (u - 0.006, w + 0.008), (u, w), (u + 0.006, w + 0.008), (u + 0.014, w + 0.006)]], lambda a, c: P(a, c, 0.004), 0.003, "TapisFond")
def planchette(o):
    """Planche à découper, centrée. Longueur vers Y."""
    # Rectangle à poignée, bois debout en damier
    def c(p): return ("BoisFonceOmb", "BoisFonceClr")[(math.floor((p.x + 0.2) / 0.05) + math.floor((p.y + 0.3) / 0.062)) % 2]
    mou(o, -0.125, -0.19, 0, 0.125, 0.17, 0.026, 0.009, c, 2, bosse=0.0012, pas=0.05); d = trio("BoisFonce"); mou(o, -0.034, 0.16, 0.002, 0.034, 0.255, 0.024, 0.01, d, 5, bosse=0.001, pas=0.04); o.rond(0, 0.228, 0.0235, 0.0258, 0.012, 0.012, "Eclat", 9)
    boucle(o, [Vector((0.02 * math.cos(k * math.pi / 5), 0.262 + 0.036 * math.sin(k * math.pi / 5 + 0.3), 0.0272 if 0.036 * math.sin(k * math.pi / 5 + 0.3) < 0 else 0.0035)) for k in range(10)], 0.0024, "Plaid", 4)
    for a, b in (((-0.06, -0.12), (0.02, -0.07)), ((-0.02, -0.15), (0.07, -0.11)), ((-0.08, 0.06), (-0.01, 0.1))): o.boite((a[0] + b[0]) / 2 - 0.035, (a[1] + b[1]) / 2 - 0.0008, 0.0262, (a[0] + b[0]) / 2 + 0.035, (a[1] + b[1]) / 2 + 0.0008, 0.0269, "BoisFonceOmb", 0, 28)
