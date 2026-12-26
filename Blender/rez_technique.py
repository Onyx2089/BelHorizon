"""Local technique et plafond, choisis par Arthur sur photos. Tout regarde vers -Y, rez.py les tourne ; pour le plafond, z = 0 est le plafond."""
from rez_locaux import *
R3 = lambda t, a="Z": Matrix.Rotation(math.radians(t), 4, a)
_mou = mou
def mou(o, x1, y1, z1, x2, y2, z2, rad, tons, *a, **k): _mou(o, x1, y1, z1, x2, y2, z2, rad, (tons,) * 3 if isinstance(tons, str) else tons, *a, **k)
FACE = R3(90, "X")  # profil tourné couché, vers -Y
def bois(tons, g, lon=2.4): return lambda p: ton(Vector((p.x * 0.35, p.y * lon, p.z * lon)), tons, 8, g, 0.1)
def metal(m, g, s=0.42): return lambda p: "MetalUse" if perlin(p * 13 + Vector((g, 3, g))) > s else ton(p, trio(m), 6, g, 0.13)
def vis_(o, x, y, z, r=0.009, m="Etain"): sur(o, lambda q: tourne(q, [(0, r), (0.004, r * 0.9), (0.006, 0.0004)], trio(m), 1, 0.03, 6), TR(x, y, z) @ FACE)
def anneaux(o, x, y, z, r, n, e, m, g=0, tours=26, pas=0.0): 
    for k in range(n): R = r * (1 + 0.05 * perlin(Vector((k * 1.7, g, 0)))); a0 = k * 0.7; tuyau(o, [(x + R * math.cos(a0 + 2 * math.pi * i / 14) + 0.006 * perlin(Vector((k, g, 1))), y + R * math.sin(a0 + 2 * math.pi * i / 14), z + e + k * e * 1.7 + 0.003 * perlin(Vector((i * 0.5, k, g)))) for i in range(14)], e, trio(m), g + k, 5, 0.08, True)

# ---------- 1. Table : 2 m x 0,56, dessus à 0,81, tablette à 0,23 ----------
def etabli(o):
    # Gros établi en bois, plateau de planches usées, étau
    W, F = trio("BoisClair"), trio("BoisFonce")
    for k in range(4): y = -0.28 + k * 0.14; mou(o, -1.0 + 0.008 * (k % 2), y + 0.002, 0.745, 1.0 - 0.01 * (k % 3), y + 0.138, 0.81, 0.01, lambda p, k=k: "BoisFonce" if perlin(p * 9 + Vector((k * 3, 1, 0))) > 0.52 else bois(W, k * 5)(p), k, bosse=0.004, pas=0.11)
    for x in (-0.9, 0.9):
        for y in (-0.21, 0.21): mou(o, x - 0.045, y - 0.045, 0, x + 0.045, y + 0.045, 0.75, 0.01, bois(F, int(x * 9 + y * 20)), 3, bosse=0.004, pas=0.12)
        mou(o, x - 0.03, -0.2, 0.12, x + 0.03, 0.2, 0.19, 0.008, bois(F, 4), 5, bosse=0.003, pas=0.1)
    mou(o, -0.86, -0.25, 0.655, 0.86, -0.215, 0.745, 0.008, bois(F, 7), 8, bosse=0.003, pas=0.12); mou(o, -0.86, 0.2, 0.62, 0.86, 0.235, 0.745, 0.008, bois(F, 9), 8, bosse=0.003, pas=0.12)
    for k in range(3): y = -0.235 + k * 0.158; mou(o, -0.95, y, 0.19, 0.95, y + 0.152, 0.23, 0.008, bois(W, k * 4 + 2), k + 11, bosse=0.003, pas=0.14)
    E = metal("BleuEmail", 4, 0.36); mou(o, 0.7, -0.29, 0.79, 0.88, -0.12, 0.835, 0.01, E, 2, bosse=0.002, pas=0.06); mou(o, 0.705, -0.2, 0.825, 0.875, -0.15, 0.925, 0.012, E, 3, bosse=0.003, pas=0.05); mou(o, 0.705, -0.29, 0.825, 0.875, -0.245, 0.925, 0.012, E, 5, bosse=0.003, pas=0.05)
    for y in (-0.205, -0.243): mou(o, 0.71, y - 0.004, 0.875, 0.87, y + 0.006, 0.922, 0.003, trio("Etain"), 3, bosse=0.001, pas=0.06)
    tuyau(o, [(0.79, -0.15, 0.855), (0.79, -0.33, 0.855)], 0.013, trio("Etain"), 1, 7); tuyau(o, [(0.72, -0.322, 0.835), (0.86, -0.322, 0.875)], 0.0065, trio("Etain"), 2, 5)
    for x in (0.72, 0.86): sur(o, lambda q: tourne(q, [(-0.01, 0.0004), (-0.006, 0.01), (0.006, 0.01), (0.01, 0.0004)], trio("Etain"), 1, 0.02, 6), TR(x, -0.322, 0.835 if x < 0.8 else 0.875))

# ---------- 2. Cartons sous la table : posés en z = 0, trois places ----------
def bande_(o, x, l, y1, y2, z, g): mou(o, x - l, y1, z - 0.001, x + l, y2, z + 0.003, 0.001, ("PapierJauni", "PapierOmbre", "PapierJauni"), g, bosse=0.001, pas=0.06)
def carton(o, x, l, p, h, g, mot=None, ouvert=False, t=0):
    q = Objet("k"); K = ("Carton", "CartonSombre", "CartonClair"); a, b_ = l / 2, p / 2
    if not ouvert:
        mou(q, -a, -b_, 0, a, b_, h, 0.008, K, g, gonfle=(0.006, 0.006, 0.004), bosse=0.005, pas=0.075); bande_(q, 0, 0.026, -b_ - 0.001, b_ + 0.001, h + 0.003, g); mou(q, -0.026, -b_ - 0.0075, h - 0.07, 0.026, -b_ - 0.003, h + 0.005, 0.001, ("PapierJauni", "PapierOmbre", "PapierJauni"), g, bosse=0.001, pas=0.05); fente = [(-a + 0.01, h + 0.0035), (a - 0.01, h + 0.0035)]
    else:
        for u, v, w, z in ((-a, -b_, a, -b_ + 0.008), (-a, b_ - 0.008, a, b_), (-a, -b_, -a + 0.008, b_), (a - 0.008, -b_, a, b_)): mou(q, u, v, 0, w, z, h, 0.002, K, g + int(u * 30), bosse=0.004, pas=0.07)
        mou(q, -a, -b_, 0, a, b_, 0.01, 0.002, K, g, bosse=0.001, pas=0.12)
        for s, e in ((-1, 32), (1, 24)): sur(q, lambda w: mou(w, 0, -b_ + 0.01, -0.003, a * 0.62, b_ - 0.01, 0.003, 0.001, K, g + s, bosse=0.003, pas=0.06), TR(s * a, 0, h) @ (R3(-e, "Y") if s > 0 else R3(180) @ R3(-e, "Y")))
    if mot: aumur(q, lambda d, u, v: (fo(d, R4(-u, -v, u, v), ("Papier", "PapierOmbre", "PhotoBlanc"), 0, 0.03, g), mn(d, mot, 0, -0.002, 0.029, "Encre", g, 2)), 0.18, 0.08, -a * 0.12, h * 0.42, (-4, 3, -2)[g % 3], 0.003, g, -b_ - 0.0105)
    pose_(o, q, TR(x, 0, 0, t))
def ampoule(o, M, g=0, m=None):
    q = Objet("a"); tourne(q, [(0.0, 0.0004), (0.003, 0.012), (0.026, 0.013), (0.03, 0.014)], trio("Laiton"), g, 0.03, 8); tourne(q, [(0.028, 0.014), (0.045, 0.021), (0.066, 0.031), (0.085, 0.029), (0.098, 0.016), (0.103, 0.0004)], m or ("PhotoCreme", "PapierJauni", "PhotoBlanc"), g, 0.02, 9); pose_(o, q, M)
def cartons(o):
    # Caisse en bois pleine d'ampoules, bac bleu de câbles, vieux carton
    W = trio("BoisClair")
    for k in range(3):
        z = 0.004 + k * 0.088
        for s in (-1, 1): mou(o, -0.88, s * 0.165 - 0.007, z, -0.44, s * 0.165 + 0.007, z + 0.076, 0.003, bois(W, k * 3 + s), k + s, bosse=0.003, pas=0.09)
        for x in (-0.874, -0.446): mou(o, x - 0.007, -0.16, z, x + 0.007, 0.16, z + 0.076, 0.003, bois(W, k * 5 + 1), k + 7, bosse=0.003, pas=0.09)
    mou(o, -0.88, -0.165, 0, -0.44, 0.165, 0.012, 0.003, W, 2, bosse=0.002, pas=0.12); [mou(o, x - 0.018, y - 0.018, 0, x + 0.018, y + 0.018, 0.272, 0.004, trio("BoisFonce"), 3, bosse=0.002, pas=0.1) for x in (-0.856, -0.464) for y in (-0.142, 0.142)]
    grille(o, lambda i, j: Vector((-0.86 + i * 0.04, -0.15 + j * 0.043, 0.185 + 0.035 * perlin(Vector((i * 0.9, j * 0.9, 3))))), 10, 7, ("NoteJaune", "ManteauOcre", "PapierJauni"), 12, 2)
    for k, (x, y, a, t) in enumerate(((-0.79, -0.08, 75, 20), (-0.68, 0.0, 82, 140), (-0.56, -0.07, 70, 260), (-0.76, 0.08, 80, 300), (-0.57, 0.08, 78, 60), (-0.67, -0.1, 74, 190))): ampoule(o, TR(x, y, 0.232, t) @ R3(a, "Y"), k)
    sur(o, lambda q: loft(q, [(0.0, 0.15, 0.125), (0.19, 0.175, 0.15), (0.2, 0.19, 0.165), (0.215, 0.19, 0.165), (0.215, 0.17, 0.145), (0.12, 0.155, 0.13)], trio("BleuEmail"), 3, 0.004, 0.035, 0.09), TR(-0.14, 0, 0))
    for k, (x, y, m) in enumerate(((-0.19, 0.0, "OrangeEmail"), (-0.08, 0.03, "CremeEmail"), (-0.12, -0.04, "PlastiqueNoir"))): anneaux(o, x, y, 0.165 + 0.014 * k, 0.068, 3, 0.0085, m, k * 3 + 1)
    carton(o, 0.5, 0.52, 0.36, 0.29, 7, "piles", t=-2); mou(o, 0.32, -0.12, 0.297, 0.6, 0.1, 0.335, 0.004, trio("LivreOcre"), 3, bosse=0.002, pas=0.07); mou(o, 0.36, -0.1, 0.337, 0.61, 0.09, 0.362, 0.004, trio("LivrePrune"), 5, bosse=0.002, pas=0.07)

# ---------- 3. Outils sur la table : posés en z = 0 ----------
def manche(o, a, b_, r, m, g): 
    A, B_ = Vector(a), Vector(b_); tuyau(o, [A.lerp(B_, t) for t in (0, 0.15, 0.5, 0.85, 1)], r, trio(m), g, 7, 0.12)
def tournevis(o, x, y, t, m, g, l=0.24):
    q = Objet("t"); tuyau(q, [(0, 0, 0.012), (l * 0.55, 0, 0.012)], 0.0045, trio("Etain"), g, 5); mou(q, l * 0.55 - 0.012, -0.007, 0.0105, l * 0.55 + 0.006, 0.007, 0.0135, 0.001, trio("Etain"), g, bosse=0.0005, pas=0.03); manche(q, (0.005, 0, 0.0145), (-l * 0.42, 0, 0.0145), 0.0145, m, g); pose_(o, q, TR(x, y, 0, t))
def pince(o, x, y, t, m, g):
    q = Objet("p")
    for s in (-1, 1): tuyau(q, courbe([(0.0, 0, 0.012), (-0.03, s * 0.016, 0.012), (-0.09, s * 0.024, 0.012), (-0.16, s * 0.018, 0.012)], 0.03), 0.0095, trio(m), g + s, 6); mou(q, -0.004, min(0, s * 0.017), 0.004, 0.055, max(0, s * 0.017), 0.021, 0.004, trio("Etain"), g + s, bosse=0.001, pas=0.03)
    sur(q, lambda w: tourne(w, [(0, 0.017), (0.02, 0.017), (0.024, 0.008), (0.024, 0.0004)], trio("EtainSombre"), 1, 0.03, 8), TR(0, 0, 0.002)); pose_(o, q, TR(x, y, 0, t))
def cle(o, x, y, t, l, g):
    q = Objet("c"); mou(q, -l / 2, -0.0095, 0.002, l / 2, 0.0095, 0.012, 0.003, trio("Etain"), g, bosse=0.001, pas=0.05)
    for s in (-1, 1): fo_ = [(s * (l / 2 - 0.005), -0.013), (s * (l / 2 + 0.018), -0.022), (s * (l / 2 + 0.034), -0.013), (s * (l / 2 + 0.014), -0.0065), (s * (l / 2 + 0.014), 0.0065), (s * (l / 2 + 0.034), 0.013), (s * (l / 2 + 0.018), 0.022), (s * (l / 2 - 0.005), 0.013)]; d = Objet("f"); fo(d, fo_ if s > 0 else fo_[::-1], trio("EtainClair"), 0, 0.05, g); pose_(q, d, TR(0, 0, 0.0128)); [q.faces([Vector((*fo_[k], 0.002)), Vector((*fo_[(k + 1) % 8], 0.002)), Vector((*fo_[(k + 1) % 8], 0.0128)), Vector((*fo_[k], 0.0128))], [(0, 1, 2, 3)], "Etain", True) for k in range(8)]
    pose_(o, q, TR(x, y, 0, t))
def scotch_(o, x, y, m, g, z=0.0): sur(o, lambda q: tourne(q, [(0.0, 0.03), (0.0, 0.052), (0.024, 0.053), (0.024, 0.03), (0.0, 0.03)], trio(m), g, 0.02, 12), TR(x, y, z))
def outils_(o):
    # Caisse rouge ouverte à plateaux, câble orange, outils épars
    R = metal("RougeEmail", 5, 0.46); x0 = -0.55
    for u, v, w, z in ((-0.23, -0.11, 0.23, -0.102), (-0.23, 0.102, 0.23, 0.11), (-0.23, -0.11, -0.222, 0.11), (0.222, -0.11, 0.23, 0.11)): mou(o, x0 + u, v, 0, x0 + w, z, 0.12, 0.003, R, int(u * 30) + 3, bosse=0.002, pas=0.07)
    mou(o, x0 - 0.23, -0.11, 0, x0 + 0.23, 0.11, 0.01, 0.002, R, 3, bosse=0.001, pas=0.1)
    for s in (-1, 1):  # Plateaux écartés sur leurs bras
        y1, y2 = sorted((s * 0.055, s * 0.2)); z = 0.15; mou(o, x0 - 0.225, y1, z, x0 + 0.225, y2, z + 0.008, 0.002, R, s + 5, bosse=0.001, pas=0.08)
        for u, v, w, h in ((-0.225, y1, 0.225, y1 + 0.006), (-0.225, y2 - 0.006, 0.225, y2), (-0.225, y1, -0.219, y2), (0.219, y1, 0.225, y2)): mou(o, x0 + u, v, z, x0 + w, h, z + 0.045, 0.002, R, s + int(u * 20), bosse=0.0015, pas=0.08)
        for x in (-0.232, 0.232): tuyau(o, [(x0 + x, s * 0.07, 0.09), (x0 + x, s * 0.12, 0.17)], 0.005, trio("Etain"), 1, 4)
    tuyau(o, courbe([(x0 - 0.2, 0, 0.1), (x0 - 0.2, 0, 0.25), (x0 - 0.15, 0, 0.275), (x0 + 0.15, 0, 0.275), (x0 + 0.2, 0, 0.25), (x0 + 0.2, 0, 0.1)], 0.06), 0.0085, trio("Etain"), 3, 6)
    for k, (y, m) in enumerate(((-0.13, "OrangeEmail"), (-0.165, "BleuEmail"), (0.12, "NoteJaune"))): sur(o, lambda q: tournevis(q, 0, 0, 0, m, k, 0.2), TR(x0 + 0.03 - 0.09 * k, y, 0.158, 4 - 5 * k))
    sur(o, lambda q: scotch_(q, 0, 0, "PlastiqueNoir", 2), TR(x0 + 0.13, 0.13, 0.158)); [ampoule(o, TR(x0 - 0.12 + 0.1 * k, -0.01, 0.06, 30 + 100 * k) @ R3(80, "Y"), k) for k in range(2)]
    anneaux(o, 0.03, 0.05, 0, 0.1, 4, 0.0085, "OrangeEmail", 2); tuyau(o, courbe([(0.12, 0.0, 0.03), (0.18, -0.04, 0.01), (0.19, -0.11, 0.01), (0.1, -0.16, 0.01)], 0.04), 0.0085, trio("OrangeEmail"), 4, 5)
    pince(o, 0.36, 0.09, 158, "RougeEmail", 2); tournevis(o, 0.4, -0.15, 8, "OrangeEmail", 7); cle(o, 0.58, -0.04, -14, 0.17, 3); scotch_(o, 0.62, 0.12, "BleuEmail", 3)

# ---------- 4. Compteurs : 2,2 m x 0,7, haut 1,4, façade en y = -0,33 ----------
def cadran(d, r, a, g, tons=("PhotoBlanc", "PhotoCreme", "Papier")):
    fo(d, rondf(0, 0, r, n=20), tons, 0, 0.05, g, 14)
    for k in range(9): t = math.radians(215 - 31 * k); c, s = math.cos(t), math.sin(t); w = 0.003 if k % 4 else 0.005; fo(d, [(r * 0.75 * c - w * s, r * 0.75 * s + w * c), (r * 0.75 * c + w * s, r * 0.75 * s - w * c), (r * 0.92 * c + w * s, r * 0.92 * s - w * c), (r * 0.92 * c - w * s, r * 0.92 * s + w * c)][::1], "RougeEmail" if k > 6 else "Encre", 0.004, 1)
    c, s = math.cos(a), math.sin(a); fo(d, [(-0.014 * c + 0.007 * s, -0.014 * s - 0.007 * c), (r * 0.8 * c, r * 0.8 * s), (-0.014 * c - 0.007 * s, -0.014 * s + 0.007 * c)], "RougeEmail", 0.008, 1); fo(d, rondf(0, 0, 0.012, n=8), "Encre", 0.011, 1)
def chiffres(o, x, z, y, s, g, u=0.026):
    n = len(s); mou(o, x - n * u / 2 - 0.012, y - 0.008, z - 0.028, x + n * u / 2 + 0.012, y + 0.01, z + 0.028, 0.004, trio("PlastiqueNoir"), g, bosse=0.001, pas=0.06)
    for k, c in enumerate(s): aumur(o, lambda d, a, h: (fo(d, R4(-a, -h, a, h), "RougeEmail" if k == n - 1 else "PhotoBlanc", 0, 0.05), tx(d, c, 0, 0, 0.026, "PhotoBlanc" if k == n - 1 else "Encre", 0.006)), u - 0.004, 0.04, x + (k - (n - 1) / 2) * u, z, 0, 0, k, y - 0.0085)
def eclair(d, a, b): fo(d, [(0, b), (-a, -b), (a, -b)], "NoteJaune", 0, 0.05); fo(d, [(0.006, b * 0.42), (-0.016, -b * 0.3), (-0.002, -b * 0.24), (-0.008, -b * 0.82), (0.017, -b * 0.06), (0.003, -b * 0.12)], "Encre", 0.004, 1)
def compteurs(o):
    NUM = ("03582", "11602", "20356", "00948")
    # Quatre armoires en tôle crème, gros cadrans, portes bleues usées
    mou(o, -1.08, -0.29, 0, 1.08, 0.35, 0.09, 0.008, trio("PlastiqueNoir"), 1, bosse=0.003, pas=0.16)
    for i in range(4):
        x = -0.825 + i * 0.55; g = i * 7 + 2; mou(o, x - 0.272, -0.32, 0.08, x + 0.272, 0.36, 1.4, 0.016, metal("CremeEmail", g, 0.52), g, bosse=0.005, pas=0.13)
        mou(o, x - 0.235, -0.338, 0.14, x + 0.235, -0.315, 0.64, 0.01, metal("BleuEmail", g + 1, 0.4), g + 1, bosse=0.003, pas=0.09); [mou(o, x - 0.16, -0.342, 0.2 + k * 0.036, x + 0.1, -0.334, 0.212 + k * 0.036, 0.002, "PlastiqueNoir", k, bosse=0.001, pas=0.09) for k in range(4)]
        mou(o, x + 0.165, -0.352, 0.36, x + 0.195, -0.335, 0.46, 0.006, trio("PlastiqueNoir"), g, bosse=0.001, pas=0.05)
        sur(o, lambda q: tourne(q, [(0, 0.165), (0.02, 0.165), (0.032, 0.155), (0.032, 0.14), (0.018, 0.136)], trio("MetalFonce"), g, 0.012, 20), TR(x, -0.315, 1.13) @ FACE)
        aumur(o, lambda d, a, h: cadran(d, 0.138, 2.6 - i * 0.62, g), 0.28, 0.28, x, 1.13, 0, 0, g, -0.332); chiffres(o, x - 0.01, 0.84, -0.322, NUM[i], g)
        aumur(o, lambda d, a, h: (fo(d, R4(-a, -h, a, h), trio("BleuEmail"), 0, 0.05), tx(d, "ALTÉA", 0, 0, 0.018, "PhotoBlanc", 0.006)), 0.11, 0.034, x, 0.735, 0, 0, g, -0.3225); [vis_(o, x + s * 0.245, -0.32, z) for s in (-1, 1) for z in (0.72, 1.36)]
    aumur(o, eclair, 0.12, 0.11, -0.825, 0.53, 0, 0.001, 2, -0.3405)

# ---------- 5. Serveur : 1,6 m x 0,66, haut 1,6 ; façade en y = -0,34 ----------
def baie(o, x, l, z, y, k, g, froid=True):
    """Un étage de serveur : façade, prises, voyants."""
    r = random.Random(g * 31 + 7); m = ("MetalFonce", "MetalFonceOmb", "MetalFonceClr") if k % 3 else trio("MetalClair"); mou(o, x - l, y, z, x + l, y + 0.06, z + 0.088, 0.005, m, g, bosse=0.002, pas=0.1); n = 9
    for i in range(n):
        u = x - l + 0.05 + i * (2 * l - 0.13) / (n - 1)
        if k % 3 == 2: o.boite(u - 0.011, y - 0.003, z + 0.018, u + 0.011, y + 0.004, z + 0.07, "PlastiqueNoir", 0)
        else: o.boite(u - 0.016, y - 0.003, z + 0.016, u + 0.016, y + 0.004, z + 0.044, "PlastiqueNoir", 0)
        if r.random() < 0.62: o.boite(u - 0.009, y - 0.005, z + 0.054 if k % 3 != 2 else z + 0.074, u + 0.009, y + 0.002, z + 0.068 if k % 3 != 2 else z + 0.082, "VoyantVert", 0.001)
    if k == 3: o.boite(x + l - 0.03, y - 0.005, z + 0.04, x + l - 0.014, y + 0.002, z + 0.056, "MokaEcran", 0.001)
def serveur(o):
    N = metal("MetalFonce", 2, 0.47)
    # Armoire fermée d'Altéa, deux portes ajourées bleu nuit, propre et froide
    mou(o, -0.78, -0.29, 0, 0.78, 0.3, 0.07, 0.006, trio("PlastiqueNoir"), 1, bosse=0.002, pas=0.16); mou(o, -0.8, -0.25, 0.06, 0.8, 0.32, 1.6, 0.014, N, 2, bosse=0.004, pas=0.16)
    mou(o, -0.8, -0.335, 1.5, 0.8, -0.24, 1.6, 0.012, trio("MetalClair"), 3, bosse=0.003, pas=0.13); aumur(o, lambda d, a, h: (fo(d, R4(-a, -h, a, h), trio("BleuEmail"), 0, 0.05), tx(d, "ALTÉA", 0, 0, 0.04, "PhotoBlanc", 0.006)), 0.26, 0.066, 0, 1.55, 0, 0, 2, -0.3375)
    for c in (-1, 1):
        x = c * 0.4; M_ = trio("MetalClair")
        for u, v, w, z in ((-0.385, 0.08, 0.385, 0.42), (-0.385, 1.42, 0.385, 1.49), (-0.385, 0.42, -0.325, 1.42), (0.325, 0.42, 0.385, 1.42)): mou(o, x + u, -0.335, v, x + w, -0.25, z, 0.008, M_, int(u * 20 + v * 9) + c, bosse=0.003, pas=0.12)
        mou(o, x - 0.33, -0.27, 0.41, x + 0.33, -0.245, 1.43, 0.002, "PlastiqueNoir", 2, bosse=0.001, pas=0.2)
        for k in range(8): baie(o, x, 0.315, 0.445 + k * 0.121, -0.3, k, k * 3 + c)
        for k in range(6): mou(o, x - 0.27, -0.341, 0.13 + k * 0.042, x + 0.27, -0.33, 0.146 + k * 0.042, 0.002, "PlastiqueNoir", k, bosse=0.001, pas=0.12)
        mou(o, x - c * 0.355 - 0.012, -0.35, 0.85, x - c * 0.355 + 0.012, -0.33, 1.0, 0.005, trio("PlastiqueNoir"), 4, bosse=0.001, pas=0.05)

# ---------- 6. Plafond (z = 0, vers le bas) : néon de 2 m, lampe ronde ----------
FROID = ("LampeFroide",) * 3
def neon(o):
    # Vieille rampe à deux tubes, réflecteur en tôle, chaînettes
    C = metal("CremeEmail", 3, 0.42)
    for x in (-0.8, 0.8): mou(o, x - 0.04, -0.03, -0.012, x + 0.04, 0.03, 0, 0.003, trio("MetalFonce"), 2, bosse=0.001, pas=0.05); [tuyau(o, [(x + (0.008 if k % 2 else -0.008), 0, -0.012 - k * 0.018), (x + (-0.008 if k % 2 else 0.008), 0, -0.03 - k * 0.018)], 0.0035, trio("Etain"), k, 4) for k in range(4)]
    prof = [(-0.13, -0.165), (-0.06, -0.105), (-0.045, -0.085), (0.045, -0.085), (0.06, -0.105), (0.13, -0.165)]
    grille(o, lambda i, j: Vector((-1.0 + i * 0.125, prof[j][0], prof[j][1] + 0.004 * perlin(Vector((i * 0.8, j, 2))))), 16, 5, lambda i, j, p: C(p), 5, 3, double=True)
    for x in (-0.985, 0.985): mou(o, x - 0.014, -0.085, -0.17, x + 0.014, 0.085, -0.085, 0.006, trio("PlastiqueNoir"), 3, bosse=0.002, pas=0.05)
    for y in (-0.052, 0.052): tuyau(o, [(-0.975 + 0.195 * k, y, -0.135) for k in range(11)], 0.019, FROID, 1, 8, 0.02); [tuyau(o, [(s * 0.975, y, -0.135), (s * 0.935, y, -0.135)], 0.024, trio("Etain"), 2, 8) for s in (-1, 1)]
def lampe_(o, chaud=False):
    L = ("LampePapier",) * 3 if chaud else FROID
    # Globe à facettes sous une cage de métal
    sur(o, lambda q: tourne(q, [(0, 0.155), (0.018, 0.16), (0.034, 0.145), (0.036, 0.11)], metal("MetalFonce", 3, 0.45), 2, 0.015, 14), R3(180, "X")); sur(o, lambda q: tourne(q, [(0.03, 0.115), (0.06, 0.12), (0.095, 0.1), (0.12, 0.062), (0.13, 0.0004)], L, 2, 0.02, 12), R3(180, "X"))
    for k in range(3): a = math.pi * k / 3; c, s = math.cos(a), math.sin(a); tuyau(o, courbe([(0.142 * c, 0.142 * s, -0.03), (0.136 * c, 0.136 * s, -0.075), (0.1 * c, 0.1 * s, -0.12), (0, 0, -0.145 - 0.002 * k), (-0.1 * c, -0.1 * s, -0.12), (-0.136 * c, -0.136 * s, -0.075), (-0.142 * c, -0.142 * s, -0.03)], 0.05), 0.005, trio("Etain"), k, 5)
    tuyau(o, [(0.137 * math.cos(2 * math.pi * k / 14), 0.137 * math.sin(2 * math.pi * k / 14), -0.076) for k in range(14)], 0.005, trio("Etain"), 5, 5, 0.05, True)

# ---------- 7. Câbles et tuyaux du plafond : le long de X, de x1 à x2 ----------
def tuyaux(o, x1, x2):
    """Tuyaux de l'immeuble, d'un seul tenant de x1 à x2 : un gros enveloppé en y = 0, un en cuivre en y = -0,105."""
    n = max(2, round((x2 - x1) / 0.45)); X = [x1 + (x2 - x1) * k / n for k in range(n + 1)]
    tuyau(o, [(x, 0, -0.115) for x in X], 0.052, ("EmailBlanc", "EmailBlancOmb", "Papier"), 2, 9, 0.14); tuyau(o, [(x, -0.105, -0.115) for x in X], 0.022, metal("Cuivre", 3, 0.36), 2, 8)
    for x in X[2::4]: tuyau(o, [(x - 0.03, 0, -0.115), (x + 0.03, 0, -0.115)], 0.0585, trio("PapierJauni"), 1, 9, 0.05)
    for x in X[1::2]: tuyau(o, [(x, -0.14, 0), (x, -0.14, -0.177), (x, 0.066, -0.177), (x, 0.066, 0)], 0.0065, trio("MetalFonce"), 2, 5)
    # Rosace contre chaque mur
    for x, c in ((x1, 1), (x2, -1)): a, b = sorted((x, x + c * 0.014)); mou(o, a, -0.145, -0.185, b, 0.07, -0.045, 0.004, trio("MetalFonce"), 3, bosse=0.001, pas=0.08)
def chemin(o, x1, x2, xs, bas):
    """Câbles accrochés en guirlande, de part et d'autre du néon, qui descendent dans le serveur en xs."""
    n = round((x2 - x1) / 0.14); M_ = ("BleuEmail", "OrangeEmail", "PlastiqueNoir", "CouetteBleueClair", "CremeEmail", "NoteJaune"); m = max(2, round((x2 - x1) / 0.75)); L = (x2 - x1) / m; Y = (-0.34, 0.34, -0.27, 0.27)
    for k in range(m + 1):
        x = min(max(x1 + k * L, x1 + 0.03), x2)
        for s in (-1, 1): mou(o, x - 0.022, s * 0.305 - 0.085, -0.02, x + 0.022, s * 0.305 + 0.085, 0, 0.004, bois(trio("BoisFonce"), k), k + s, bosse=0.002, pas=0.1)
        for y in Y: tuyau(o, courbe([(x, y, -0.015), (x, y, -0.05), (x, y - 0.028, -0.085), (x, y, -0.108), (x, y + 0.03, -0.085)], 0.025), 0.0055, trio("Etain"), k, 5)
    for s in (-1, 1): mou(o, x1, s * 0.305 - 0.08, -0.15, x1 + 0.016, s * 0.305 + 0.08, -0.035, 0.004, trio("MetalFonce"), 3 + s, bosse=0.001, pas=0.08)
    for k in range(8):
        y0 = Y[k % 4]; f = 0.05 + 0.028 * ((k * 5) % 4); y = y0 + 0.012 * (1 if k > 3 else -1); fin = (k % 2 * 2 - 1) * (0.1 + 0.045 * (k // 2))
        L_ = [(x1 + (x2 - x1) * i / n, y + 0.035 * math.sin(math.pi * (i / n * m % 1)) * perlin(Vector((int(i / n * m) * 1.7, k * 2.3, 4))), -0.092 - 0.004 * (k // 4) - f * math.sin(math.pi * (i / n * m % 1)) ** 1.2) for i in range(n)]
        tuyau(o, L_ + courbe([(x2, y, -0.094), ((x2 + xs) / 2, y * 0.95, -0.13), (xs, (y + fin) / 2, -0.32), (xs + 0.01 * (k % 3), fin, -0.6), (xs, fin, bas)], 0.12), (0.0125, 0.0095, 0.015)[k % 3], trio(M_[k % 6]), k, 6)
    mou(o, xs - 0.05, -0.29, bas - 0.002, xs + 0.05, 0.29, bas + 0.03, 0.006, trio("PlastiqueNoir"), 4, bosse=0.002, pas=0.1)
def montants(o, z1):
    """Quatre gaines au-dessus des compteurs."""
    for i in range(4): x = -0.825 + i * 0.55; tuyau(o, [(x, 0, z1 * (1 - k / 6)) for k in range(7)], 0.026, metal("Cuivre" if i % 2 else "MetalClair", i + 2, 0.36), i, 8); [tuyau(o, [(x, 0, z), (x, 0, z + 0.045)], 0.036, trio("MetalFonce"), i, 8) for z in (z1 + 0.004, z1 * 0.5, -0.05)]
