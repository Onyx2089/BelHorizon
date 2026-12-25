"""Objets de la salle de bain choisis par Arthur sur photos. Toujours à facettes, au bruit de Perlin."""
from helene_objets import *


EAU = ("CarreauVert", "CarreauVertOmb", "CarreauVertClr"); BLANC = ("EmailBlanc", "EmailBlancOmb", "EmailBlancClr"); LAIT = ("Laiton", "LaitonOmb", "LaitonClr"); ETAIN = ("Etain", "EtainSombre", "EtainClair")
def couche(o, M, profil, tons, g=2, bosse=0.01, n=11): d = Objet("t"); tourne(d, profil, tons, g, bosse, n); pose_(o, d, M)
def bassin(o, X, Y, cy, rx, ry, z, prof, tons, nu, nv, g, raide=0.3, p=3.5, cx=0.0):
    """Dessus d'une cuve : un rectangle avec un creux arrondi."""
    U = lambda k, n, c, r, L: -L + 2 * L * k / n
    def P(i, j):
        x, y = U(i, nu, cx, rx, X), U(j, nv, cy, ry, Y); d = (abs((x - cx) / rx) ** p + abs((y - cy) / ry) ** p) ** (1 / p); q = Vector((x, y, z))
        if d < 1: q.z -= prof * lisse(min(1, (1 - d) / raide)); q += Vector((perlin(Vector((x * 9, y * 9, g))), perlin(Vector((x * 9, y * 9, g + 5))), 0.35 * perlin(Vector((x * 7, y * 7, g + 9))))) * 0.012
        if i in (0, nu) or j in (0, nv): q.z -= 0.012
        elif d >= 1: q.z += 0.002 * perlin(Vector((x * 9, y * 9, g + 3)))
        return q
    def c(i, j, m):  # bord et fond clairs, parois plus sombres : le creux se lit bien
        k = (z - P(i + 0.5, j + 0.5).z) / prof; return tons[2] if k < 0.1 else tons[1] if k < 0.8 else tons[0]
    grille(o, P, nu, nv, c)
def croisillon(o, M, mats, bout):
    d = Objet("t"); tourne(d, [(0, 0.017), (0.005, 0.017), (0.009, 0.009), (0.03, 0.008), (0.032, 0.0005)], mats, 2, 0.01, 9)
    for k in range(4): a = k * math.pi / 2 + 0.4; c, s = math.cos(a), math.sin(a); d.tube([(0, 0, 0.032), (0.024 * c, 0.024 * s, 0.032)], 0.0045, mats[0], 6); sur(d, lambda q: tourne(q, [(-0.007, 0.0005), (-0.004, 0.0062), (0.004, 0.0062), (0.007, 0.0005)], (bout,) * 3, 1, 0.01, 7), TR(0.027 * c, 0.027 * s, 0.032))
    tourne(d, [(0.026, 0.009), (0.037, 0.0085), (0.041, 0.0005)], (bout,) * 3, 2, 0.01, 9); pose_(o, d, M)

def pendue(o, x1, x2, bas, coul, g, frange=None, dos=0.72):
    nu, nv = 12, 22
    def P(i, j):
        u, t = i / nu, j / nv; s = t * (bas + dos * bas + 0.05) - dos * bas; r = 0.019
        if s < 0: y, z = -0.06 + r, s
        elif s < 0.05: a = math.pi * s / 0.05; y, z = -0.06 + r * math.cos(a), r * math.sin(a)
        else: y, z = -0.06 - r, -(s - 0.05)
        k = lisse(min(1, abs(z) / 0.2)); y += (-1 if s > 0.025 else 0.4) * k * (0.011 + 0.011 * math.cos(u * 5.2 * math.pi + 1.5 * perlin(Vector((z * 2, g, 0))))) + 0.004 * perlin(Vector((u * 5, z * 9, g))); x = x1 + (x2 - x1) * (u + 0.018 * k * perlin(Vector((z * 5, u * 2, g + 3)))) - (u - 0.5) * 0.03 * k
        return Vector((x, min(-0.02, y), z + (0.006 * perlin(Vector((u * 6, g, 1))) if j in (0, nv) else 0)))
    grille(o, P, nu, nv, coul, double=True)
    if frange:
        for i in range(nu * 2 + 1): p = P(i / 2, nv); o.tube([p + Vector((0, 0, 0.004)), p + Vector((0.004 * math.sin(i * 2.1), -0.002, -0.034 - 0.006 * (i % 3)))], 0.0034, frange, 4)
def serviettes(o):
    # Épaisses, vert d'eau et rose, bandes et franges, barre de bois
    o.tube([(-0.57, -0.06, 0), (0.57, -0.06, 0)], 0.0125, "BoisClair", 8)
    for s in (-1, 1): couche(o, TR(s * 0.55, 0, 0) @ Matrix.Rotation(math.pi / 2, 4, "X"), [(0, 0.032), (0.008, 0.032), (0.014, 0.02), (0.05, 0.017), (0.075, 0.021), (0.078, 0.0005)], trio("BoisClair"), 3)
    t = lambda M, B: lambda i, j, m: B if j in (17, 19) else M[0 if perlin(m * 14) < 0.12 else 2] if (i + j) % 3 else M[1]
    pendue(o, -0.46, -0.03, 0.58, t(EAU, "CremeEmail"), 3, "CremeEmail"); pendue(o, 0.07, 0.45, 0.45, t(ROSE, "CremeEmail"), 8, "CremeEmail")

def lampebain(o):
    lum = lambda p: ton(p, ("LampePapier", "LampeOmbre", "LampeClaire"), 16, 3, 0.1)
    # Réflecteur émaillé vert, long tube de verre
    N = 9; som = [Vector((x, -0.055 - 0.062 * math.cos(a), 0.0 + 0.052 * math.sin(a))) for x in (-0.3, -0.15, 0.0, 0.15, 0.3) for a in [math.pi * (0.02 + 0.8 * q / (N - 1)) for q in range(N)]]; maille(o, som, [(ton((som[j * N + k] + som[j * N + N + k + 1]) / 2, EAU, 14, 3), (j * N + k, j * N + N + k, j * N + N + k + 1, j * N + k + 1)) for j in range(4) for k in range(N - 1)]); maille(o, [Vector((p.x * 0.995, -0.055 + (p.y + 0.055) * 0.94, p.z * 0.94)) for p in som], [("EmailBlanc", (j * N + k + 1, j * N + N + k + 1, j * N + N + k, j * N + k)) for j in range(4) for k in range(N - 1)])
    for s in (-1, 1): L = [Vector((s * 0.3, p.y, p.z)) for p in som[:N]]; maille(o, L, [("CarreauVertOmb", tuple(range(N)) if s < 0 else tuple(reversed(range(N))))]); maille(o, [p - Vector((s * 0.003, 0, 0)) for p in L], [("EmailBlanc", tuple(range(N)) if s > 0 else tuple(reversed(range(N))))]); couche(o, TR(s * 0.27, -0.06, 0.008) @ Matrix.Rotation(-s * math.pi / 2, 4, "Y"), [(-0.028, 0.019), (0.012, 0.019), (0.016, 0.012), (0.017, 0.0005)], LAIT, 2)
    couche(o, TR(-0.262, -0.06, 0.008) @ Matrix.Rotation(math.pi / 2, 4, "Y"), [(0, 0.016)] + [(0.524 * q / 8, 0.0165) for q in range(1, 9)], lum, 4, 0.03, 9)
    for x in (-0.2, 0.2): o.tube([(x, 0, 0.03), (x, -0.03, 0.045)], 0.009, "Laiton", 6)

def meublebain(o):
    o.boite(-0.38, -0.24, 0, 0.38, 0.33, 0.06, "BoisFonce", 0)
    # Bois, deux portes à persiennes, boutons de laiton
    planche(o, -0.42, -0.285, 0.055, 0.42, 0.34, 0.703, "BoisFonce", 3, 0.006, 0.15)
    for s in (-1, 1):
        a, b = sorted((s * 0.006, s * 0.414))
        for x1, x2, z1, z2 in ((a, a + 0.055, 0.075, 0.685), (b - 0.055, b, 0.075, 0.685), (a + 0.05, b - 0.05, 0.075, 0.135), (a + 0.05, b - 0.05, 0.625, 0.685)): planche(o, x1, -0.312, z1, x2, -0.283, z2, "BoisClair", int(x1 * 30 + z1 * 9) + 20, 0.005, 0.1, 0.001)
        for k in range(12): z = 0.142 + k * 0.0402; planche(o, a + 0.05, -0.302, z, b - 0.05, -0.288, z + 0.036, "BoisClair", 40 + k, 0.004, 0.12, 0.001, 24, "X")
        bouton_y(o, s * 0.034, 0.42, -0.312, 0.0145, 0.013, LAIT, 9)

def lavabo_(o):
    # Gros évier d'émail, bord épais
    for a, b, c, d in ((-0.45, -0.35, 0.45, -0.3), (-0.45, 0.3, 0.45, 0.35), (-0.45, -0.32, -0.4, 0.32), (0.4, -0.32, 0.45, 0.32)): mou(o, a, b, 0.7, c, d, 0.813, 0.012, BLANC, int(a * 9 + b * 20) + 19, bosse=0.0025, pas=0.09)
    bassin(o, 0.446, 0.346, -0.06, 0.37, 0.235, 0.821, 0.088, BLANC, 26, 20, 4, 0.42); couche(o, TR(0, -0.05, 0.731), [(0, 0.024), (0.004, 0.024), (0.006, 0.017), (0.002, 0.014), (0.002, 0.0005)], ETAIN, 2)

def robinetlav(o):
    # Col de cygne en laiton, deux croisillons à bout blanc
    couche(o, TR(0, 0, 0), [(0, 0.001), (0, 0.026), (0.006, 0.027), (0.012, 0.018), (0.03, 0.013), (0.04, 0.016), (0.05, 0.0005)], LAIT, 3, 0.01, 10); o.tube(courbe([(0, 0, 0.035), (0, 0.004, 0.11), (0, -0.03, 0.165), (0, -0.09, 0.175), (0, -0.14, 0.145), (0, -0.147, 0.118)], 0.018), 0.0095, "Laiton", 8); couche(o, TR(0, -0.147, 0.106), [(0, 0.0095), (0.002, 0.0125), (0.018, 0.0125), (0.02, 0.0005)], LAIT, 2, 0.01, 9)
    for s in (-1, 1): croisillon(o, TR(s * 0.095, 0, 0, s * 20), LAIT, "EmailBlanc")

def savonh(o):
    # Pavé de savon vert sur un porte-savon de bois
    for s in (-1, 1): planche(o, -0.052, s * 0.026 - 0.006, 0, 0.052, s * 0.026 + 0.006, 0.01, "BoisFonce", 4 + s, 0.002, 0.03, 0.0005)
    for k in range(6): x = -0.058 + k * 0.0205; planche(o, x, -0.04, 0.0095, x + 0.0135, 0.04, 0.0165, "BoisClair", 7 + k, 0.002, 0.03, 0.0005)
    mou(o, -0.036, -0.027, 0.0165, 0.036, 0.027, 0.056, 0.006, ("Poire", "LivreVertClr", "PoireClaire"), 4, gonfle=(0, 0, -0.002), bosse=0.0018, pas=0.02, tourne=9, axe="Z"); d = Objet("t"); q = Objet("q"); trait(q, [(-0.022, -0.013), (0.022, -0.013), (0.022, 0.013), (-0.022, 0.013), (-0.022, -0.013)], 0.0012, "LivreVert", 0); trait(q, etoile(0, 0, 0.009) + etoile(0, 0, 0.009)[:1], 0.001, "LivreVert", 0); aplatir(d, q, lambda w: (w.x, w.y, w.z), lambda w: Vector((w.x, w.y, 0))); pose_(o, d, TR(0, 0, 0.0568, 9))

def brosse(o, a, b, m, poil, l=1.0):
    """Brosse à dents, de a (manche) vers b (tête)."""
    a, b = Vector(a), Vector(b); d = Objet("t"); L = (b - a).length; mou(d, -0.0042, -0.003, 0, 0.0042, 0.003, L * 0.78, 0.0022, trio(m), 3, bosse=0.0004, pas=0.03); mou(d, -0.0055, -0.0025, L * 0.76, 0.0055, 0.0025, L, 0.002, trio(m), 4, bosse=0.0003, pas=0.02); [d.boite(-0.0044, -0.013, L * 0.79 + k * L * 0.05, 0.0044, -0.002, L * 0.79 + (k + 0.8) * L * 0.05, poil[k % 2], 0) for k in range(4)]; pose_(o, d, Matrix.Translation(a) @ (b - a).to_track_quat("Z", "Y").to_matrix().to_4x4())
def potdents(o):
    # Gobelet à rayures, deux brosses, tube de dentifrice
    fusion(o, bol(0.036, 0.095, lambda p: ("BleuEmail", "BleuClair")[int(p.x * 900) % 2] if 0.02 < p.z % 0.036 else ton(p, BLANC, 20, 2), "EmailBlancOmb", 4, 11, 0.85)); brosse(o, (0.012, 0.005, 0.014), (-0.03, 0.012, 0.185), "RougeEmail", ("PhotoBlanc", "PhotoCiel1")); brosse(o, (-0.012, 0.0, 0.014), (0.032, -0.004, 0.165), "NoteJaune", ("PhotoBlanc", "Feuille2Clr"))
    d = Objet("t"); K = [(0, 0.03, 0.0015), (0.03, 0.028, 0.008), (0.08, 0.021, 0.0165), (0.105, 0.017, 0.017), (0.112, 0.009, 0.009)]; n = 10; som = [Vector((x * math.cos(2 * math.pi * k / n), y * math.sin(2 * math.pi * k / n), z)) for z, x, y in K for k in range(n)]; maille(d, som, [("OrangeEmail" if j == 1 else ton((som[j * n + k] + som[j * n + n + k]) / 2, BLANC, 40, 2), (j * n + k, j * n + (k + 1) % n, j * n + n + (k + 1) % n, j * n + n + k)) for j in range(4) for k in range(n)]); tourne(d, [(0.11, 0.0105), (0.112, 0.012), (0.128, 0.0105), (0.129, 0.0005)], trio("OrangeEmail"), 2, 0.01, 8); pose_(o, d, TR(0.085, -0.035, 0.0145, 25) @ Matrix.Rotation(-math.pi / 2, 4, "X") @ Matrix.Translation((0, 0, -0.04)))

def tapisbain(o):
    # Tissé, bandes vert d'eau et crème, franges aux deux bouts
    nu, nv = 30, 16; C = lambda i: ("CarreauVert", "CarreauVert", "CremeEmail", "CarreauVertClr", "CremeEmail")[i % 5] if 3 <= i < 27 else "CarreauVertOmb"
    def P(i, j): x, y = -0.44 + 0.88 * i / nu, -0.275 + 0.55 * j / nv; b = i in (0, nu) or j in (0, nv); return Vector((x + 0.004 * perlin(Vector((y * 8, x * 3, 2))), y + 0.005 * perlin(Vector((x * 6, y, 5))), 0.003 if b else 0.017 + 0.004 * perlin(Vector((x * 9, y * 9, 1))) + 0.002 * (j % 2)))
    grille(o, P, nu, nv, lambda i, j, m: C(i) if (j + i) % 4 or C(i) not in ("CarreauVert", "CremeEmail") else {"CarreauVert": "CarreauVertOmb", "CremeEmail": "Papier"}[C(i)])
    for s in (-1, 1):
        for k in range(23): y = -0.265 + k * 0.0241; o.tube([(s * 0.436, y, 0.009), (s * 0.458, y + 0.003 * math.sin(k * 2), 0.007), (s * 0.478, y + 0.006 * math.sin(k * 1.7), 0.004)], 0.0042, "CremeEmail", 4)

def baignoire(o):
    # Sur pieds, coque bleue arrondie, bord roulé
    n = 30; E = lambda a, b, z, k: Vector((a * math.copysign(abs(math.cos(2 * math.pi * k / n)) ** 0.62, math.cos(2 * math.pi * k / n)), b * math.copysign(abs(math.sin(2 * math.pi * k / n)) ** 0.7, math.sin(2 * math.pi * k / n)), z)); K = [(0.0, 0.0, 0.105), (0.6, 0.24, 0.105), (0.74, 0.33, 0.14), (0.82, 0.39, 0.25), (0.86, 0.42, 0.42), (0.885, 0.435, 0.54), (0.915, 0.465, 0.557), (0.925, 0.475, 0.578), (0.91, 0.46, 0.598), (0.875, 0.425, 0.6), (0.85, 0.4, 0.585), (0.82, 0.385, 0.45), (0.77, 0.35, 0.27), (0.68, 0.28, 0.165), (0.35, 0.14, 0.148), (0.0, 0.0, 0.145)]
    som = [E(a, b, z, k) + (Vector((perlin(Vector((k * 0.8, j, 2))), perlin(Vector((k * 0.8, j, 5))), 0)) * 0.007 if a and not 6 <= j <= 8 else Vector()) for j, (a, b, z) in enumerate(K) for k in range(n)]; T = lambda j, m: ton(m, ("BleuEmail", "BleuSombre", "BleuClair"), 5, 3) if j < 5 else ton(m, BLANC, 7, 4); maille(o, som, [(T(j, (som[j * n + k] + som[j * n + n + (k + 1) % n]) / 2), (j * n + k, j * n + (k + 1) % n, j * n + n + (k + 1) % n, j * n + n + k)) for j in range(len(K) - 1) for k in range(n)])
    for sx in (-1, 1):
        for sy in (-1, 1): o.tube(courbe([(sx * 0.6, sy * 0.26, 0.15), (sx * 0.68, sy * 0.33, 0.115), (sx * 0.71, sy * 0.35, 0.06), (sx * 0.69, sy * 0.335, 0.03)], 0.03), 0.021, "Laiton", 7); couche(o, TR(sx * 0.695, sy * 0.34, 0), [(0, 0.001), (0, 0.027), (0.012, 0.034), (0.028, 0.03), (0.04, 0.018), (0.043, 0.0005)], LAIT, 3)
    c = (0.55, 0, 0.158)
    couche(o, TR(*c), [(0, 0.028), (0.004, 0.028), (0.007, 0.02), (0.002, 0.016), (0.002, 0.0005)], LAIT, 2); couche(o, TR(0.83, 0, 0.46) @ Matrix.Rotation(-math.pi / 2, 4, "Y"), [(0, 0.03), (0.006, 0.029), (0.009, 0.0005)], LAIT, 2)

def robinetbain(o):
    T = LAIT
    for s in (-1, 1): couche(o, TR(s * 0.075, 0, 0) @ Matrix.Rotation(math.pi / 2, 4, "X"), [(0, 0.03), (0.006, 0.03), (0.012, 0.017), (0.05, 0.015), (0.052, 0.0005)], T, 3 + s)
    # Laiton, deux croisillons, bec courbé
    couche(o, TR(-0.105, -0.062, 0) @ Matrix.Rotation(math.pi / 2, 4, "Y"), [(0, 0.0005), (0, 0.018), (0.03, 0.022), (0.09, 0.02), (0.105, 0.024), (0.12, 0.02), (0.18, 0.022), (0.21, 0.018), (0.21, 0.0005)], T, 3, 0.02, 10)
    for s in (-1, 1): croisillon(o, TR(s * 0.105, -0.062, 0) @ Matrix.Rotation(s * math.pi / 2, 4, "Y"), T, "EmailBlanc")
    o.tube(courbe([(0, -0.07, -0.005), (0, -0.12, -0.002), (0, -0.165, -0.015), (0, -0.18, -0.05)], 0.018), 0.0135, "Laiton", 8); couche(o, TR(0, -0.18, -0.068), [(0, 0.0135), (0.003, 0.018), (0.02, 0.0175), (0.024, 0.0005)], T, 2); couche(o, TR(0, -0.062, 0.018), [(0, 0.012), (0.012, 0.0115), (0.016, 0.006), (0.034, 0.005), (0.036, 0.011), (0.046, 0.0095), (0.048, 0.0005)], T, 2)

def pomme(o):
    # Colonne de laiton et large pomme de pluie
    o.tube(courbe([(0, -0.045, 0.04), (0, -0.045, 1.12), (0, -0.06, 1.2), (0, -0.12, 1.245), (0, -0.22, 1.25), (0, -0.265, 1.235)], 0.05), 0.0105, "Laiton", 8)
    for z in (0.35, 0.95): couche(o, TR(0, 0, z) @ Matrix.Rotation(math.pi / 2, 4, "X"), [(0, 0.024), (0.006, 0.024), (0.01, 0.009), (0.04, 0.009), (0.042, 0.0005)], LAIT, 3); couche(o, TR(0, -0.045, z - 0.014), [(0, 0.0105), (0.003, 0.0165), (0.025, 0.0165), (0.028, 0.0105)], LAIT, 2)
    couche(o, TR(0, -0.27, 1.165) @ Matrix.Rotation(-0.1, 4, "X"), [(0, 0.0005), (0, 0.098), (0.008, 0.104), (0.016, 0.1), (0.026, 0.055), (0.042, 0.02), (0.05, 0.016), (0.062, 0.02), (0.075, 0.013), (0.077, 0.0005)], lambda p: "LaitonOmb" if p.z < 0.004 else ton(p, LAIT, 14, 3), 3, 0.015, 14); d = Objet("t"); [d.rond(r * math.cos(k * 2 * math.pi / m), r * math.sin(k * 2 * math.pi / m), -0.0025, 0.001, 0.0045, 0.0045, "Fonte", 6) for r, m in ((0.0, 1), (0.03, 6), (0.058, 11), (0.082, 15)) for k in range(m)]; pose_(o, d, TR(0, -0.27, 1.165) @ Matrix.Rotation(-0.1, 4, "X"))

def rideaudouche(o):
    m = "Laiton"; o.tube([(0, 0, 2.05), (1.89, 0, 2.05)], 0.0115, m, 8); o.tube([(0.015, 0, 2.05), (0.015, 0, 2.6)], 0.008, m, 6); couche(o, TR(0.015, 0, 2.578), [(0, 0.009), (0.012, 0.028), (0.022, 0.03)], trio(m), 2); couche(o, TR(1.89, 0, 2.05) @ Matrix.Rotation(-math.pi / 2, 4, "Y"), [(0, 0.03), (0.008, 0.029), (0.014, 0.014)], trio(m), 2); couche(o, TR(-0.012, 0, 2.05) @ Matrix.Rotation(math.pi / 2, 4, "Y"), [(-0.006, 0.0005), (0, 0.016), (0.02, 0.018), (0.026, 0.0115)], trio(m), 2)
    nu, nv = 34, 20
    def P(i, j):
        u, t = i / nu, j / nv; z = 2.0 - 1.375 * t; ph = (u * 6.2 + 0.4 * perlin(Vector((u * 3, z * 0.8, 31))) * lisse(t * 3)) * 2 * math.pi; a = 0.026 + 0.009 * perlin(Vector((u * 2, z * 1.3, 6))); return Vector((0.03 + u * (0.62 + 0.05 * lisse(t)) + 0.012 * perlin(Vector((z * 2, u * 2, 3))), math.cos(ph) * a + 0.006 * perlin(Vector((u * 4, z * 3.5, 9))), z + (0.008 * perlin(Vector((u * 5, 1, 4))) if j == nv else 0.01 * abs(math.sin(ph / 2)) if j == 0 else 0)))
    def c(i, j, q):
        k = q.y / 0.024 + 0.7 * perlin(q * 6)
        return ("CremeEmail" if k > -0.4 else "PapierOmbre") if j in (nv - 2, nv - 3) else "CarreauVertOmb" if k < -0.45 or j == nv - 1 else "CarreauVertClr" if k > 0.75 else "CarreauVert"
    grille(o, P, nu, nv, c, double=True); H = random.Random(7)
    # petits poissons
    for q in range(17):
        i, j = 2 + int(30 * (q * 0.7549 % 1)), 2 + int(14 * (q * 0.5698 % 1)); p = P(i, j); p.y = max(p.y, P(i + 1, j).y, P(i - 1, j).y) + 0.007; s = 1 if q % 3 else -1; r = 0.026; M = (("AfficheOrange", "OrangeSombre"), ("NoteJaune", "ManteauOcre"), ("Papier", "PapierOmbre"))[q % 3]; L = [(r, 0), (r * 0.3, r * 0.5), (-r * 0.5, r * 0.25), (-r * 1.2, r * 0.55), (-r * 0.95, 0), (-r * 1.2, -r * 0.55), (-r * 0.5, -r * 0.25), (r * 0.3, -r * 0.5)]; K = [p] + [p + Vector((-s * x, 0, z)) for x, z in L]; ordre = lambda t: t if s > 0 else tuple(reversed(t)); maille(o, K, [(M[k % 2], ordre((0, k + 1, (k + 1) % 8 + 1))) for k in range(8)]); e = p + Vector((-s * r * 0.55, 0.0012, r * 0.1)); maille(o, [e + Vector((0.0032 * math.cos(-w * math.pi / 3), 0, 0.0032 * math.sin(-w * math.pi / 3))) for w in range(6)], [("Encre", tuple(range(6)))])
    for k in range(9): x = 0.05 + 0.6 * k / 8; boucle(o, [Vector((x, 0.022 * math.cos(q * math.pi / 4), 2.034 + 0.026 * math.sin(q * math.pi / 4))) for q in range(8)], 0.0032, "BoisClair", 5)
