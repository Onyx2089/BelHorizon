"""Toilettes, fuite et plantes de l'appartement, en A et B. Repère du plan : X, Y du plan, Z la hauteur."""
from outils import *
from bain_objets import *
import random
VERT = ("Feuille2", "Feuille1", "Feuille2Clr"); SECHE = ("FeuilleSeche", "FeuilleSecheOmb", "FeuilleSecheClr"); BRUNE = ("FeuilleBrune", "Paillasson", "FeuilleSecheOmb"); OLIVE = ("FeuilleOlive", "FeuilleOliveOmb", "FeuilleSecheOmb")
TERRE = trio("TerreCuite"); FANE = (SECHE, BRUNE, SECHE, OLIVE); MOUILLE = "MiroirPale"

def borne(o, x1, x2, y1, y2):
    for v in o.bm.verts: v.co.x = min(max(v.co.x, x1), x2); v.co.y = min(max(v.co.y, y1), y2)

def pot(o, r, h, tons, g, sous=True, terre=("Terreau", "Terreau", "TerreauClair")):
    """Pot : r au bord, h la hauteur, posé en z = 0. Rend la hauteur de la terre."""
    n = 13; b = 0.0
    if sous: tourne(o, [(0, 0.0005), (0, r * 0.86), (0.012, r * 0.98), (0.018, r * 0.98), (0.012, r * 0.88), (0.008, 0.0005)], tons, g + 3, 0.02, n); b = 0.009
    tourne(o, [(b, 0.001), (b, r * 0.66), (b + h * 0.35, r * 0.78), (b + h * 0.74, r * 0.89), (b + h * 0.77, r * 0.99), (h * 0.97, r), (h, r * 0.96), (h, r * 0.87), (h * 0.84, r * 0.83)], tons, g, 0.03, n)
    R = r * 0.85; Z = h * 0.86
    def T(i, j): a, q = 2 * math.pi * i / n, R * (1 - j / 4); return Vector((q * math.cos(a), q * math.sin(a), Z + 0.01 * (1 - (q / R) ** 2) + r * 0.09 * perlin(Vector((q * math.cos(a) * 24, q * math.sin(a) * 24, g)))))
    grille(o, T, n, 4, terre, 26, g, double=False); return Z

def tige(o, a, b, courbure, mat, r, g):
    a, b = Vector(a), Vector(b); d = b - a; c = Vector((d.x, d.y, 0)); K = [a.lerp(b, t) - c * courbure * math.sin(math.pi * t) + Vector((perlin(Vector((t * 2, g, 0))), perlin(Vector((t * 2, g, 9))), 0)) * 0.05 * d.length * math.sin(math.pi * t) for t in (0, .25, .5, .75, 1)]
    o.tube(K, r, mat, 5); return K

def tombees(o, n, r1, r2, g, long=0.1, tons=(SECHE, BRUNE)):
    H = random.Random(g)
    for k in range(n): a, r, s = H.uniform(0, 6.28), H.uniform(r1, r2), H.uniform(0, 6.28); feuille(o, (r * math.cos(a), r * math.sin(a), 0.012), Vector((math.cos(s), math.sin(s), 0.2)), long * H.uniform(0.8, 1.1), long * 0.24, 0.4, tons[k % len(tons)], k + g)

def liane(o, pts, tons, g, long=0.075, pas=0.055, mat="Paillasson", chute=1.5):
    """Tige qui retombe, avec une feuille de chaque côté."""
    K = courbe([Vector(p) for p in pts], 0.03); K = [p + Vector((perlin(Vector((i * 0.3, g, 0))), perlin(Vector((i * 0.3, g, 5))), 0)) * 0.018 * min(1, i / 4) for i, p in enumerate(K)]
    o.tube(K, 0.0032, mat, 5); L = 0; cote = 1; k = 0
    for i in range(1, len(K)):
        L += (K[i] - K[i - 1]).length
        if L < pas: continue
        L = 0; cote = -cote; k += 1; s = (K[i] - K[i - 1]).normalized(); c = s.cross(Vector((0.3, 0.8, 0.2))).normalized() if abs(s.z) > 0.6 else Vector((-s.y, s.x, 0)).normalized()
        c = Matrix.Rotation(0.9 * perlin(Vector((k * 1.3, g, 2))) * 2, 3, "Z") @ (c * cote); c.z = 0.15
        feuille(o, K[i], c, long * (0.85 + 0.3 * (k * 7 % 5) / 5), long * 0.33, chute, tons[k % len(tons)] if isinstance(tons[0], tuple) else tons, g * 11 + k)
    return K

# ---------- Toilettes : mur en y = 0, tournées vers -Y ----------
def tour(a, cy, av, ar, z, n=26, p=0.86):
    r = []
    for k in range(n): c, s = math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n); r.append(Vector((a * math.copysign(abs(c) ** p, c), cy + (av if s < 0 else ar) * math.copysign(abs(s) ** p, s), z)))
    return r
def coque(o, tours, tons, g, bosse=0.004, f=7):
    n = len(tours[0]); som = [p + (Vector((perlin(p * 6 + Vector((g, 0, 0))), perlin(p * 6 + Vector((0, g, 0))), 0)) * bosse) for t in tours for p in t]; F = []
    for j in range(len(tours) - 1):
        for k in range(n):
            a, b, c, d = j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k
            for t in (((a, b, c), (a, c, d)) if (j + k) % 2 else ((a, b, d), (b, c, d))): m = (som[t[0]] + som[t[1]] + som[t[2]]) / 3; F.append((ton(m, tons, f, g), t))
    maille(o, som, F)
def cuvette(o, pied):
    # pied, corps qui s'élargit, bord roulé, puis l'intérieur et son eau
    C = -0.44; T = [(0.001, .001, .001, 0), (pied, 0.19, 0.24, 0), (pied, 0.19, 0.24, 0.03), (pied * 0.86, 0.15, 0.235, 0.07), (pied * 0.88, 0.15, 0.24, 0.17), (0.155, 0.205, 0.245, 0.27), (0.182, 0.24, 0.25, 0.35), (0.19, 0.25, 0.255, 0.385), (0.186, 0.246, 0.25, 0.4), (0.14, 0.195, 0.16, 0.4), (0.13, 0.18, 0.15, 0.36), (0.085, 0.11, 0.1, 0.25)]
    coque(o, [tour(a, C, b, c, z) for a, b, c, z in T], BLANC, 3); e = tour(0.095, C, 0.125, 0.11, 0.268); maille(o, e, [(MOUILLE, tuple(range(len(e))))])
def lunette(o, tons, z=0.402):
    C = -0.44; coque(o, [tour(a, C, b, c, z + h) for a, b, c, h in ((0.125, 0.175, 0.145, 0), (0.19, 0.252, 0.215, 0), (0.194, 0.256, 0.218, 0.01), (0.186, 0.248, 0.212, 0.022), (0.13, 0.182, 0.15, 0.022), (0.122, 0.172, 0.142, 0.012), (0.125, 0.175, 0.145, 0))], tons, 5, 0.002, 12)
def abattant(o, tons, M):
    # charnière en y = 0, z = 0 ; le couvercle part vers -Y
    d = Objet("t"); C = -0.215; coque(d, [tour(a, C, b, c, h) for a, b, c, h in ((0.001, .001, .001, 0), (0.19, 0.258, 0.21, 0), (0.194, 0.262, 0.213, 0.008), (0.186, 0.254, 0.206, 0.02), (0.12, 0.165, 0.13, 0.025), (0.001, .001, .001, 0.026))], tons, 8, 0.002, 12); pose_(o, d, M)
def charnieres(o, z):
    for s in (-1, 1): o.rond(s * 0.08, -0.205, 0.4, z, 0.014, 0.012, "Laiton", 8)
def rouleau(o, M):
    d = Objet("t"); C = (("DrapBlanc", "DrapBlancOmb", "DrapBlancClr"))
    for s in (-1, 1): d.tube([(s * 0.075, 0, 0.03), (s * 0.075, -0.075, 0.03), (s * 0.075, -0.082, 0)], 0.005, "Laiton", 6)
    d.boite(-0.095, -0.012, 0.012, 0.095, 0, 0.048, "BoisClair", 0.004); d.tube([(-0.08, -0.082, 0), (0.08, -0.082, 0)], 0.008, "BoisClair", 7)
    q = Objet("t"); tourne(q, [(-0.055, 0.02), (-0.055, 0.049), (-0.052, 0.053), (0.052, 0.053), (0.055, 0.049), (0.055, 0.02)], C, 4, 0.03, 14); pose_(d, q, TR(0, -0.082, 0) @ Matrix.Rotation(math.pi / 2, 4, "Y"))
    grille(d, lambda i, j: Vector((-0.05 + 0.1 * i / 4, -0.136 + 0.006 * perlin(Vector((i, j, 3))), -0.005 - 0.115 * j / 5 - (0.008 * (i % 2) if j == 5 else 0))), 4, 5, C, 9, 2); pose_(o, d, M)

def toilettes(o, b):
    d = Objet("t"); cuvette(d, 0.125 if b else 0.14)
    if not b:  # réservoir bas, abattant de bois fermé
        mou(d, -0.2, -0.195, 0.415, 0.2, -0.022, 0.77, 0.022, BLANC, 6, bosse=0.0025, pas=0.09); mou(d, -0.212, -0.205, 0.772, 0.212, -0.018, 0.806, 0.014, BLANC, 9, bosse=0.002, pas=0.09)
        mou(d, -0.13, -0.26, 0.34, 0.13, -0.05, 0.425, 0.02, BLANC, 12, bosse=0.002)
        couche(d, TR(0, -0.11, 0.806), [(0, 0.03), (0.006, 0.03), (0.009, 0.02), (0.02, 0.019), (0.023, 0.0005)], LAIT, 3)
        lunette(d, trio("BoisClair")); charnieres(d, 0.445); abattant(d, trio("BoisClair"), TR(0, -0.215, 0.426))
        d.tube(courbe([(0.23, -0.004, 0.18), (0.23, -0.05, 0.18), (0.225, -0.075, 0.24), (0.17, -0.085, 0.36), (0.16, -0.09, 0.42)], 0.03), 0.007, "Etain", 6); couche(d, TR(0.23, -0.003, 0.18) @ Matrix.Rotation(math.pi / 2, 4, "X"), [(0, 0.022), (0.006, 0.022), (0.01, 0.012), (0.03, 0.012), (0.031, 0.0005)], ETAIN, 2)
    else:  # chasse haute, tuyau de laiton, chaîne et poignée ; abattant relevé
        B = ("BleuEmail", "BleuSombre", "BleuClair")
        mou(d, -0.225, -0.205, 1.72, 0.225, -0.02, 1.98, 0.03, B, 6, bosse=0.0035, pas=0.09); mou(d, -0.24, -0.215, 1.982, 0.24, -0.012, 2.018, 0.014, BLANC, 9, bosse=0.002, pas=0.09)
        for s in (-1, 1): d.tube([(s * 0.16, -0.004, 1.6), (s * 0.16, -0.012, 1.71), (s * 0.16, -0.19, 1.71)], 0.009, "Fonte", 6); d.tube([(s * 0.16, -0.01, 1.6), (s * 0.16, -0.15, 1.7)], 0.007, "Fonte", 6)
        d.tube(courbe([(0, -0.075, 1.72), (0, -0.075, 0.6), (0, -0.08, 0.4), (0, -0.13, 0.345), (0, -0.22, 0.34)], 0.05), 0.019, "Laiton", 9)
        for z in (0.62, 1.15, 1.66): couche(d, TR(0, -0.075, z), [(0, 0.019), (0.003, 0.028), (0.022, 0.028), (0.026, 0.019)], LAIT, 3); d.boite(-0.008, -0.06, z + 0.006, 0.008, -0.001, z + 0.02, "Laiton", 0)
        mou(d, -0.055, -0.27, 0.29, 0.055, -0.17, 0.395, 0.02, BLANC, 12, bosse=0.002)
        x = 0.262; d.tube([(0.2, -0.11, 1.9), (0.3, -0.11, 1.93)], 0.007, "Laiton", 6); x = 0.295
        for k in range(17): z = 1.92 - k * 0.036; boucle(d, [Vector((x + (0.007 * math.cos(q * math.pi / 3) if k % 2 else 0), -0.11 + (0 if k % 2 else 0.007 * math.cos(q * math.pi / 3)), z + 0.021 * math.sin(q * math.pi / 3))) for q in range(6)], 0.0026, "Laiton", 4)
        couche(d, TR(x, -0.11, 1.18), [(0, 0.0005), (0.003, 0.014), (0.03, 0.021), (0.07, 0.015), (0.105, 0.01), (0.115, 0.0005)], BLANC, 4)
        lunette(d, trio("BoisFonce")); charnieres(d, 0.44); abattant(d, trio("BoisFonce"), TR(0, -0.205, 0.436) @ Matrix.Rotation(math.radians(-97), 4, "X"))
    rouleau(d, TR(-0.36, 0, 0.72)); pose_(o, d, TR(10.08, 3.119, 0, 180))

# ---------- La fuite et la plante verte ----------
def goutte(o, p, r, chute=False): d = Objet("t"); tourne(d, [(-r, 0.0005), (-r * 0.75, r * 0.68), (0, r), (r * 0.7, r * 0.62), (r * (2.1 if chute else 1.3), 0.0005)], ("MiroirPale", "MiroirPale", "MiroirClr"), 1, 0.02, 8); pose_(o, d, Matrix.Translation(p))
def flaque(o, cx, cy, z, rx, ry, g, n=22):
    som = [Vector((cx, cy, z))] + [Vector((cx + rx * (1 + 0.35 * perlin(Vector((math.cos(a) * 1.2, math.sin(a) * 1.2, g)))) * math.cos(a), cy + ry * (1 + 0.35 * perlin(Vector((math.cos(a) * 1.2, math.sin(a) * 1.2, g)))) * math.sin(a), z)) for a in [2 * math.pi * k / n for k in range(n)]]
    maille(o, som, [(MOUILLE, (0, 1 + k, 1 + (k + 1) % n)) for k in range(n)])
def fuite(o, b):
    H = random.Random(5)
    if not b:  # grande plante posée dans la baignoire, sous le bec
        bec = Vector((12.705, 3.625, 0.732)); goutte(o, bec - Vector((0, 0, 0.009)), 0.0105); goutte(o, bec - Vector((0, 0, 0.085)), 0.0115, True)
        flaque(o, 12.44, 3.625, 0.1685, 0.27, 0.13, 3); d = Objet("t"); z = pot(d, 0.115, 0.2, trio("CremeEmail"), 4, False, ("TerreSombre", "Terreau", "TerreSombre"))
        for i in range(15):
            a = i * 2.4 + 0.5; k = i / 14; e = Vector((math.cos(a), math.sin(a), 0)); h = 0.5 - 0.2 * k + H.uniform(-0.03, 0.03); s = 0.05 + 0.08 * k
            if e.x > 0.3: h = min(h, 0.33)
            K = tige(d, e * 0.025 + Vector((0, 0, z)), e * s + Vector((0, 0, z + h - 0.12)), 0.25, "Feuille1", 0.0042, i); feuille(d, K[-1], e * 0.8 + Vector((0, 0, 0.95 - 0.5 * k)), 0.21 if e.x < 0.3 else 0.15, 0.052, 1.3 + 0.4 * k, VERT, i)
        # une grande feuille reçoit les gouttes, juste sous le bec
        K = tige(d, (0.02, 0, z), (0.06, 0.005, z + 0.235), 0.2, "Feuille1", 0.0042, 40); feuille(d, K[-1], Vector((1, 0, 0.35)), 0.2, 0.06, 0.9, VERT, 41)
        pose_(o, d, TR(12.565, 3.625, 0.158))
    else:  # petite plante retombante posée dans le lavabo
        bec = Vector((12.613, 5.65, 0.926)); goutte(o, bec - Vector((0, 0, 0.008)), 0.009); goutte(o, bec - Vector((0, 0, 0.05)), 0.009, True)
        flaque(o, 12.45, 5.65, 0.7415, 0.13, 0.2, 3); d = Objet("t"); z = pot(d, 0.085, 0.1, TERRE, 4, False, ("TerreSombre", "Terreau", "TerreSombre"))
        for i in range(15):
            a = i * 2.4 + 0.5; e = Vector((math.cos(a), math.sin(a), 0))
            if e.x > 0.55: continue
            K = tige(d, e * 0.02 + Vector((0, 0, z)), e * (0.05 + 0.035 * (i % 3)) + Vector((0, 0, z + 0.07 + 0.045 * ((i * 5) % 4))), 0.2, "Feuille1", 0.003, i); feuille(d, K[-1], e + Vector((0, 0, 0.55)), 0.095, 0.034, 1.4, VERT, i)
        # les tiges passent au-dessus du bord, puis tombent devant le meuble
        for k, (y1, y2, bas) in enumerate(((0.1, 0.2, 0.3), (-0.13, -0.25, 0.22), (-0.02, -0.04, 0.4))): liane(d, [(-0.02, y1 * 0.2, z), (-0.09, y1 * 0.7, z + 0.1), (-0.2, y1 * 1.2, z + 0.085), (-0.33, y2 * 0.9, z + 0.04), (-0.405, y2, z + 0.02), (-0.425, y2, z - 0.06), (-0.425, y2 * 1.03, z - bas)], VERT, k + 2, 0.08, 0.055, "Feuille1", 1.2)
        pose_(o, d, TR(12.535, 5.65, 0.736))

# ---------- Plantes fanées ----------
def fougere(o, r, h, g, n=15, ampleur=0.36, haut=0.42, M=None, tons=TERRE):
    """Longues palmes sèches qui retombent autour du pot."""
    d = Objet("t"); z = pot(d, r, h, tons, g); H = random.Random(g)
    for i in range(n):
        a = i * 2.4 + H.uniform(-0.2, 0.2); e = Vector((math.cos(a), math.sin(a), 0)); L = ampleur * H.uniform(0.75, 1); hh = haut * H.uniform(0.65, 1) * (1 if i % 3 else 0.6)
        K = courbe([e * r * 0.2 + Vector((0, 0, z)), e * L * 0.45 + Vector((0, 0, z + hh)), e * L * 0.85 + Vector((0, 0, z + hh * 0.72)), e * L + Vector((0, 0, z + hh * 0.18))], 0.03); d.tube(K, 0.003, "Paillasson", 4); c = Vector((-e.y, e.x, 0)); T = FANE[i % 4]
        for j in range(3, len(K)):
            t = j / len(K); l = 0.085 * math.sin(math.pi * min(1, t * 0.85 + 0.1)) + 0.012
            for s in (-1, 1):
                q = K[j]; f = c * s * l + Vector((0, 0, -l * 0.55)) + (K[j] - K[j - 1]) * 0.6; w = (K[j] - K[j - 1]).normalized() * 0.011; L = [q - w, q + f * 0.55 - w * 0.5, q + f, q + f * 0.5 + w * 1.1, q + w]; m = ton(q + f, T, 14, i); maille(d, L, [(m, (0, 1, 2, 3, 4))]); maille(d, [x - Vector((0, 0, 0.0012)) for x in L], [(m, (4, 3, 2, 1, 0))])
    tombees(d, 5, r * 1.3, r * 1.9, g); pose_(o, d, M or Matrix())
def basilic(o, r, h, g, haut, M, tons, larg=1.0, n=9, sol=True):
    """Touffe d'herbes : tiges sèches penchées, feuilles qui pendent."""
    d = Objet("t"); z = pot(d, r, h, tons, g); H = random.Random(g)
    for i in range(n):
        a = i * 2.4 + H.uniform(-0.3, 0.3); e = Vector((math.cos(a), math.sin(a), 0)); hh = haut * H.uniform(0.7, 1); K = tige(d, e * r * 0.3 + Vector((0, 0, z)), e * r * H.uniform(0.6, 1.25) + Vector((0, 0, z + hh)), 0.3, "Paillasson" if i % 3 else "FeuilleBrune", 0.0026, i + g)
        for j in (2, 3, 4):
            for s in (0.9, -0.9): u = Matrix.Rotation(s + j, 3, "Z") @ e; feuille(d, K[j], u + Vector((0, 0, 0.1)), 0.055 * larg, 0.017 * larg, 2.1, FANE[(i + j) % 4], i * 7 + j + (3 if s > 0 else 0))
    if sol: tombees(d, 3, r * 1.15, r * 1.6, g, 0.05)
    pose_(o, d, M)

def cuisine(o, b, petit=True):
    if not b:  # trois plantes différentes, réparties dans la pièce
        d = Objet("t"); fougere(d, 0.15, 0.27, 7, 17, 0.36, 0.5, TR(0.5, 8.12, 0)); borne(d, 0.115, 3.9, 7.715, 11.9); fusion(o, d)
        if petit: basilic(o, 0.075, 0.12, 5, 0.2, TR(0.5, 10.38, 0.9), ("BleuEmail", "BleuSombre", "BleuClair"), 1.25)
        d = Objet("t"); z = pot(d, 0.105, 0.16, ("CremeEmail", "MokaSale", "ToucheClaire"), 9)  # sur les placards, ses tiges pendent au bout
        for k, L in enumerate(([(0.02, -0.02, z), (0.1, -0.03, z + 0.09), (0.215, -0.03, z + 0.02), (0.265, -0.02, -0.12), (0.27, -0.01, -0.42), (0.262, 0, -0.7)], [(0.02, 0.02, z), (0.12, 0.04, z + 0.06), (0.22, 0.06, z - 0.02), (0.262, 0.07, -0.15), (0.262, 0.07, -0.42)], [(0, -0.02, z), (-0.01, -0.1, z + 0.08), (-0.02, -0.185, z - 0.02), (-0.03, -0.21, -0.1), (-0.03, -0.21, -0.36)], [(-0.02, 0, z), (-0.1, -0.06, z + 0.07), (-0.16, -0.17, z - 0.04), (-0.18, -0.205, -0.08), (-0.18, -0.208, -0.24)])): liane(d, L, FANE, k + 3, 0.085, 0.052)
        for k in range(6): a = k * 1.05 + 0.2; e = Vector((math.cos(a), math.sin(a), 0)); feuille(d, e * 0.03 + Vector((0, 0, z)), e * 0.7 + Vector((0, 0, 0.8)), 0.14, 0.032, 1.9, FANE[k % 4], k)
        pose_(o, d, TR(1.7, 11.75, 2.151)); borne(o, 0.115, 3.9, 7.715, 11.875)
    else:  # trois herbes de cuisine côte à côte, dans une caisse de bois
        d = Objet("t"); planche(d, -0.27, -0.085, 0, 0.27, 0.085, 0.012, "BoisClair", 3, 0.003, 0.12)
        for y in (-0.085, 0.075): planche(d, -0.27, y, 0.012, 0.27, y + 0.01, 0.07, "BoisClair", 5 + int(y * 100), 0.003, 0.12)
        for x in (-0.27, 0.26): planche(d, x, -0.075, 0.012, x + 0.01, 0.075, 0.085, "BoisClair", 8 + int(x * 100), 0.003, 0.1)
        for k, (T, h, l) in enumerate(((TERRE, 0.2, 1.25), (("CremeEmail", "MokaSale", "ToucheClaire"), 0.27, 0.8), (TERRE, 0.16, 1.05))): basilic(d, 0.07, 0.12, 4 + k * 3, h, TR(-0.175 + 0.175 * k, 0, 0.0125), T, l, 10, False)
        pose_(o, d, TR(1.87, 11.62, 0.9)); borne(o, 0.115, 3.9, 7.715, 11.875)

def helene(o, b):
    if not b:  # grande plante sur pied, à côté de la fenêtre
        d = Objet("t"); z = pot(d, 0.15, 0.26, ("RoseSec", "RoseSecOmb", "RoseSecClr"), 6); H = random.Random(3)
        for q, (dx, dy, h) in enumerate(((0.015, 0, 0.98), (-0.05, -0.03, 0.62))):
            K = tige(d, (dx * 0.6, dy * 0.6, z), (dx * 2, dy * 2.2, z + h), 0.4, "BoisClair", 0.013 - 0.003 * q, q + 2)
            for i in range(17): a = i * 2.4 + q; k = i / 16; e = Vector((math.cos(a), math.sin(a), 0)); feuille(d, K[-1] - Vector((0, 0, 0.13 * k)), e * (0.45 + 0.5 * k) + Vector((0, 0, 1.0 - 0.95 * k)), 0.3 * H.uniform(0.85, 1.05), 0.02, 2.3 + 0.5 * k, FANE[(i + q) % 4], i + 20 * q)
        tombees(d, 5, 0.19, 0.27, 4, 0.16); pose_(o, d, TR(9.98, 11.56, 0))
    else:  # pot suspendu au plafond par des cordes, tiges sèches qui pendent
        d = Objet("t"); C = Vector((0, 0, 0)); h0 = 1.5; q = Objet("t"); z = pot(q, 0.125, 0.17, ("CremeEmail", "MokaSale", "ToucheClaire"), 6, False); pose_(d, q, TR(0, 0, h0)); z += h0
        corde = lambda P: d.tube(courbe(P, 0.05), 0.0045, "PapierJauni", 5)
        for k in range(4): a = k * math.pi / 2 + 0.6; e = Vector((math.cos(a), math.sin(a), 0)); corde([Vector((0, 0, h0 - 0.03)), e * 0.09 + Vector((0, 0, h0 - 0.006)), e * 0.133 + Vector((0, 0, h0 + 0.16)), e * 0.075 + Vector((0, 0, h0 + 0.55)), Vector((0, 0, h0 + 0.94))])
        couche(d, TR(0, 0, h0 - 0.06), [(0, 0.0005), (0.004, 0.012), (0.02, 0.016), (0.035, 0.0005)], ("PapierJauni",) * 3, 2)
        for k in range(7): d.tube([(0.006 * math.cos(k), 0.006 * math.sin(k), h0 - 0.05), (0.018 * math.cos(k), 0.018 * math.sin(k), h0 - 0.17 - 0.01 * (k % 3))], 0.0022, "PapierJauni", 4)
        d.tube(courbe([(0, 0, 2.6), (0, 0, 2.5), (0.02, 0, 2.475), (0.012, 0, 2.445), (-0.008, 0, 2.45)], 0.012), 0.005, "Laiton", 6); couche(d, TR(0, 0, 2.585), [(0, 0.0005), (0.002, 0.018), (0.014, 0.022)], LAIT, 2)
        for k in range(8): a = k * 0.785 + 0.2; e = Vector((math.cos(a), math.sin(a), 0)); L = 0.3 + 0.17 * ((k * 3) % 4); liane(d, [e * 0.04 + Vector((0, 0, z)), e * 0.12 + Vector((0, 0, z + 0.075)), e * 0.185 + Vector((0, 0, z - 0.03)), e * 0.2 + Vector((0, 0, z - L * 0.5)), e * 0.19 + Vector((0, 0, z - L))], FANE, k + 3, 0.075, 0.055)
        q = Objet("t"); tombees(q, 5, 0.05, 0.24, 4, 0.08); fusion(d, q); pose_(o, d, TR(9.95, 11.5, 0))
    borne(o, 9.115, 12.9, 7.1, 11.885)

# ---------- Cuisine : fenêtre en face du passage, et cinq plantes fanées ----------
FEN = (9.15, 10.65)
def mur_ouvert(s):
    """Le sol et les murs de la cuisine, avec le trou de la fenêtre."""
    import murs as m
    f, L = m.MURS["cuisine"]; L = [(True, 0.1, 1, 7.7, 11.9, [(*FEN, 0.9, 2.2)])] + L[1:]; m.MURS["cuisine"] = (f, L)
    carrelage(s, 0.1, 3.9, 7.7, 11.9, 0.4, "CarreauClair", "CarreauBleu", "JointClair"); m.murs(s, "cuisine")
def fenetre_cuisine(o):
    a, b = FEN; F = "CadreFenetre"
    # le cadre couvre le bord du mur ; les morceaux se touchent sans se croiser
    for y1, y2, z1, z2 in ((a - 0.03, a + 0.055, 0.9, 2.23), (b - 0.055, b + 0.03, 0.9, 2.23), (a + 0.055, b - 0.055, 2.145, 2.23), (a + 0.055, b - 0.055, 0.9, 0.95)): o.boite(-0.05, y1, z1, 0.118, y2, z2, F, 0.005)
    y = (a + b) / 2; o.boite(-0.04, y - 0.022, 0.93, 0.05, y + 0.022, 2.17, F, 0.008)
    # appui en bois, posé sur le plan de travail
    planche(o, 0.0, a - 0.07, 0.902, 0.23, b + 0.07, 0.957, "BoisClair", 4, 0.006, 0.14)
def cantonniere(o):
    # petit rideau court, en haut de la fenêtre
    a, b = FEN; o.tube([(0.17, a - 0.16, 2.33), (0.17, b + 0.16, 2.33)], 0.011, "BoisFonce", 7)
    for y in (a - 0.16, b + 0.16): couche(o, TR(0.17, y, 2.312), [(0, 0.0005), (0.006, 0.017), (0.03, 0.017), (0.036, 0.0005)], trio("BoisFonce"), 3)
    n = 46; L = lambda i, j, m: ton(m, trio("CremeEmail"), 6, 3) if j < 4 else ton(m, trio("OrangeEmail"), 6, 3)
    grille(o, lambda i, j: Vector((0.17 + 0.022 * math.sin(i * math.pi / 2) * (0.6 + j * 0.12) + 0.006 * perlin(Vector((i * 0.4, j, 2))), a - 0.12 + (b - a + 0.24) * i / n, 2.345 - 0.3 * j / 5 + 0.012 * perlin(Vector((i * 0.3, j, 7))))), n, 5, L)
def pendu(o, x, y, h0, r, h, tons, g, n, long):
    """Pot suspendu au plafond, tiges sèches qui pendent."""
    d = Objet("t"); q = Objet("t"); z = pot(q, r, h, tons, g, False) + h0; pose_(d, q, TR(0, 0, h0))
    for k in range(3): a = k * 2 * math.pi / 3 + g; e = Vector((math.cos(a), math.sin(a), 0)); d.tube(courbe([Vector((0, 0, h0 - 0.02)), e * r * 0.75 + Vector((0, 0, h0 - 0.004)), e * r * 1.06 + Vector((0, 0, h0 + h * 0.95)), Vector((0, 0, min(2.5, h0 + h + 0.42)))], 0.05), 0.004, "PapierJauni", 5)
    d.tube([(0, 0, min(2.5, h0 + h + 0.42)), (0, 0, 2.598)], 0.004, "PapierJauni", 5); couche(d, TR(0, 0, 2.585), [(0, 0.0005), (0.002, 0.016), (0.014, 0.02)], LAIT, 2)
    for k in range(n): a = k * 2.4 + g; e = Vector((math.cos(a), math.sin(a), 0)); L = long * (0.55 + 0.45 * ((k * 3) % 4) / 3); liane(d, [e * r * 0.3 + Vector((0, 0, z)), e * r * 0.95 + Vector((0, 0, z + 0.06)), e * r * 1.4 + Vector((0, 0, z - 0.03)), e * r * 1.5 + Vector((0, 0, z - L * 0.5)), e * r * 1.4 + Vector((0, 0, z - L))], FANE, k + g, 0.07, 0.06)
    pose_(o, d, TR(x, y, 0))
def cuisine2(o, b):
    fenetre_cuisine(o); C = ("CremeEmail", "MokaSale", "ToucheClaire"); BL = ("BleuEmail", "BleuSombre", "BleuClair"); d = Objet("t")
    if not b:  # trois pots sur l'appui, une plante sur les placards, une grande au sol
        cantonniere(o)
        for y, T, h, l, g in ((9.42, TERRE, 0.24, 1.25, 4), (9.7, BL, 0.34, 0.9, 7), (10.37, C, 0.2, 1.15, 10)): basilic(d, 0.072, 0.125, g, h, TR(0.13, y, 0.957), T, l, 10, False)
        borne(d, 0.055, 3.9, 9.22, 10.58); fusion(o, d); d = Objet("t"); cuisine(d, False, False); fusion(o, d)
    else:  # trois pots pendus devant la vitre, deux sur l'appui
        for y, h0, T, g, n, L in ((9.4, 1.72, TERRE, 3, 7, 0.42), (9.92, 1.92, C, 5, 8, 0.55), (10.42, 1.62, BL, 8, 7, 0.36)): pendu(d, 0.29, y, h0, 0.09, 0.13, T, g, n, L)
        borne(d, 0.125, 3.9, 7.8, 11.8); fusion(o, d); d = Objet("t")
        for y, T, h, l, g in ((9.62, C, 0.2, 1.1, 4), (10.2, TERRE, 0.17, 1.25, 10)): basilic(d, 0.072, 0.125, g, h, TR(0.13, y, 0.957), T, l, 10, False)
        borne(d, 0.055, 3.9, 9.22, 10.58); fusion(o, d)
def cuisine_choisie(o, b):
    """Choix d'Arthur : la fenêtre B et ses cinq plantes, plus les deux plantes des côtés de A."""
    cuisine2(o, True); d = Objet("t"); cuisine(d, False, False); fusion(o, d)
