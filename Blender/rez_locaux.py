"""Poubelles, lettres, robinet, extincteur, interphone, vélos et porte-manteau, choisis par Arthur sur photos. Tout regarde vers -Y, rez.py les tourne."""
from rez_objets import *
from tampon_helene import TAILLE, encrer
main.LETTRES["L"] = (.85, [[(.12, 1.85), (.08, .02), (.8, .06)]])
R3 = lambda t, a="Z": Matrix.Rotation(math.radians(t), 4, a)

def loft(o, prof, tons, g=0, bosse=0.006, r=0.07, pas=0.1, f=5, haut=True, bas=True, onde=None):
    """Caisse aux coins ronds, bosselée. prof : (hauteur, demi-largeur, demi-profondeur)."""
    X, Y = max(p[1] for p in prof), max(p[2] for p in prof); nx, ny = max(1, round(2 * (X - r) / pas)), max(1, round(2 * (Y - r) / pas))
    def tour(hx, hy):
        rr = min(r, hx * 0.9, hy * 0.9); L = []
        for sx, sy, a0, n, dx, dy in ((1, -1, -90, ny, 0, 1), (1, 1, 0, nx, -1, 0), (-1, 1, 90, ny, 0, -1), (-1, -1, 180, nx, 1, 0)):
            c = Vector((sx * (hx - rr), sy * (hy - rr)))
            for k in range(3): a = math.radians(a0 + 45 * k); L.append((c + Vector((math.cos(a), math.sin(a))) * rr, Vector((math.cos(a), math.sin(a)))))
            q, m = L[-1]; e = 2 * (hy - rr) if dy else 2 * (hx - rr)
            for k in range(1, n): L.append((q + Vector((dx, dy)) * e * k / n, m))
        return L
    T = [tour(a, b) for _, a, b in prof]; N = len(T[0]); som = []
    for (z, _, _), L in zip(prof, T):
        for q, m in L:
            w = Vector((*q, z)); d = bosse * (1.5 * perlin(w * 5 + Vector((g, g * 2, 0))) + 0.6 * perlin(w * 13 + Vector((0, g, g)))) + (onde(q, z) if onde else 0); som.append(Vector((q.x + m.x * d, q.y + m.y * d, z + bosse * 0.6 * perlin(w * 7 + Vector((g, 1, 1))))))
    F = []
    for j in range(len(prof) - 1):
        for i in range(N):
            a, b, c, d = j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i; F += [(a, b, c), (a, c, d)] if (i + j) % 2 else [(a, b, d), (b, c, d)]
    if bas: som.append(sum(som[:N], Vector()) / N); F += [(len(som) - 1, (i + 1) % N, i) for i in range(N)]
    if haut: d = (len(prof) - 1) * N; som.append(sum(som[d:d + N], Vector()) / N); F += [(len(som) - 1, d + i, d + (i + 1) % N) for i in range(N)]
    maille(o, som, [(ton((som[t[0]] + som[t[1]] + som[t[2]]) / 3, tons, f, g), t) for t in F])
def tuyau(o, pts, r, tons, g=0, n=7, bosse=0.08, ferme=False, f=14):
    """Tube bosselé à facettes. r : nombre ou fonction de 0 à 1."""
    P = [Vector(p) for p in pts]; N = len(P); som, F, c = [], [], None
    for i, p in enumerate(P):
        s = (P[(i + 1) % N] - P[i - 1]) if ferme else (P[min(i + 1, N - 1)] - P[max(i - 1, 0)]); s = s.normalized(); c = s.orthogonal().normalized() if c is None else (c - s * c.dot(s)).normalized(); d = s.cross(c); q = r(i / max(1, N - 1)) if callable(r) else r
        for k in range(n): a = 2 * math.pi * (k + 0.5 * (i % 2 if not ferme or N % 2 == 0 else 0)) / n; e = c * math.cos(a) + d * math.sin(a); som.append(p + e * q * (1 + bosse * perlin((p + e * q) * 30 + Vector((g, 0, g)))))
    for i in range(N if ferme else N - 1):
        j = (i + 1) % N
        for k in range(n):
            a, b, cc, d = i * n + k, i * n + (k + 1) % n, j * n + (k + 1) % n, j * n + k; F += [(a, b, cc), (a, cc, d)] if i % 2 else [(a, b, d), (b, cc, d)]
    if not ferme: F += [tuple(range(n))[::-1], tuple(range(len(som) - n, len(som)))]
    maille(o, som, [(ton(sum((som[k] for k in t), Vector()) / len(t), tons, f, g), t) for t in F])
def roue(o, x, y, z, r, l, tons, g=0, axe="Y"):
    sur(o, lambda q: tourne(q, [(-l / 2, 0.0004), (-l / 2, r * 0.8), (-l * 0.3, r), (l * 0.3, r), (l / 2, r * 0.8), (l / 2, 0.0004)], tons, g, 0.03, 10), TR(x, y, z) @ (R3(90, "X") if axe == "Y" else R3(90, "Y")))
def sale(tons, z0, z1, g=0, tache="Terreau", s=0.42):
    """Couleur salie vers le bas."""
    return lambda p: tache if perlin(p * 11 + Vector((g, 0, 4))) + 0.55 * lisse((z1 - p.z) / max(0.01, z1 - z0)) > s + 0.2 else ton(p, tons, 5, g, 0.17)

# ---------- 1. Bacs à poubelles : 0,96 x 0,92 x 1,05 m ----------
def ic_bouteille(d, y, k, m, z=0.01):
    fo(d, courbef([(-0.03 * k, y - 0.07 * k), (0.03 * k, y - 0.07 * k), (0.031 * k, y + 0.01 * k), (0.012 * k, y + 0.035 * k), (0.012 * k, y + 0.075 * k), (-0.012 * k, y + 0.075 * k), (-0.012 * k, y + 0.035 * k), (-0.031 * k, y + 0.01 * k)], 3), trio(m), z, 0.02 * k, 1); fo(d, R4(-0.031 * k, y - 0.045 * k, 0.031 * k, y - 0.012 * k), "PhotoBlanc", z + 0.002, 1); fo(d, R4(-0.014 * k, y + 0.068 * k, 0.014 * k, y + 0.08 * k), "Laiton", z + 0.002, 1)
def ic_papier(d, y, k, m, z=0.01):
    fo(d, [(-0.05 * k, y - 0.055 * k), (0.03 * k, y - 0.068 * k), (0.045 * k, y + 0.05 * k), (-0.035 * k, y + 0.062 * k)], trio(m), z, 0.025 * k, 2); fo(d, [(-0.035 * k, y - 0.07 * k), (0.045 * k, y - 0.06 * k), (0.032 * k, y + 0.035 * k), (0.012 * k, y + 0.058 * k), (-0.048 * k, y + 0.05 * k)], "PhotoBlanc", z + 0.002, 1); fo(d, [(0.012 * k, y + 0.058 * k), (0.032 * k, y + 0.035 * k), (0.01 * k, y + 0.032 * k)], "PhotoGrise", z + 0.003, 1); [trait(d, [(-0.03 * k, y + (0.018 - q * 0.022) * k), ((0.024 - 0.012 * (q == 2)) * k, y + (0.02 - q * 0.022) * k)], 0.0028 * k, m, z + 0.004) for q in range(3)]
def ic_pomme(d, y, k, m, z=0.01):
    fo(d, courbef([(-0.035 * k, y + 0.045 * k), (0, y + 0.036 * k), (0.035 * k, y + 0.045 * k), (0.014 * k, y + 0.0 * k), (0.032 * k, y - 0.05 * k), (0, y - 0.058 * k), (-0.032 * k, y - 0.05 * k), (-0.014 * k, y + 0.0 * k)], 3), ("PommeJaune", "NoteJaune", "PommeJaune"), z, 0.02 * k, 3); fo(d, courbef([(-0.036 * k, y + 0.046 * k), (0, y + 0.036 * k), (0.036 * k, y + 0.046 * k), (0.026 * k, y + 0.028 * k), (0, y + 0.024 * k), (-0.026 * k, y + 0.028 * k)], 2), trio("RougeEmail"), z + 0.001, 0.02, 2); fo(d, courbef([(-0.033 * k, y - 0.05 * k), (0, y - 0.058 * k), (0.033 * k, y - 0.05 * k), (0.02 * k, y - 0.036 * k), (-0.02 * k, y - 0.036 * k)], 2), trio("RougeEmail"), z + 0.001, 0.02, 2)
    trait(d, [(0, y + 0.036 * k), (0.008 * k, y + 0.07 * k)], 0.003 * k, "BoisFonce", z + 0.002); fo(d, courbef([(0.008 * k, y + 0.055 * k), (0.03 * k, y + 0.075 * k), (0.036 * k, y + 0.058 * k)], 2), "LivreVert", z + 0.002, 1); [fo(d, rondf(s * 0.0045 * k, y - 0.005 * k, 0.003 * k, 0.006 * k, n=6), "BoisFonce", z + 0.003, 1) for s in (-1, 1)]
BACS = (("ManteauVert", "VERRE", ic_bouteille, "LivreVert", "Verre"), ("BleuEmail", "PAPIER", ic_papier, "BleuEmail", "Papier"), ("ManteauOcre", "RESTE", ic_pomme, "ManteauOcre", "Le reste"))
def devant(o, dess, l, h, z, x=0.0, t=0, g=0, e=0.011, bas=(0.09, 0.36), haut=(0.93, 0.44)):
    """Dessin collé sur le devant penché du bac."""
    c, s = math.cos(math.radians(t)), math.sin(math.radians(t))
    def f(u, v, d): X, Z = x + u * c - v * s, z + u * s + v * c; hy = bas[1] + (haut[1] - bas[1]) * (Z - bas[0]) / (haut[0] - bas[0]); return Vector((X, -hy - e - d * 0.35 - 0.002 * perlin(Vector((X * 9, Z * 9, g))), Z))
    souple(o, dess, l, h, f)
def pizza(o, M, g=3):
    """Boîte à pizza écrasée."""
    q = Objet("z"); mou(q, -0.17, -0.17, 0, 0.17, 0.17, 0.035, 0.004, ("Carton", "CartonSombre", "CartonClair"), g, bosse=0.004, pas=0.08); d = Objet("d")
    def des(d, a, b): fo(d, rondf(0, 0, 0.115, n=12), trio("RougeEmail"), 0.002, 0.04); fo(d, rondf(0, 0, 0.09, n=12), "PhotoCreme", 0.004, 0.04); tx(d, "PIZZA", 0, 0, 0.048, "RougeEmail", 0.008)
    souple(q, des, 0.24, 0.24, lambda u, v, d: Vector((u, v, 0.042 + d * 0.3))); pose_(o, q, M)
def papiers(o, L, z):
    for k, (x, y, r, m) in enumerate(L): sur(o, lambda q: tourne(q, [(-r * 0.8, 0.0004), (-r * 0.75, r * 0.5), (-r * 0.4, r * 0.95), (0, r * 0.8), (r * 0.35, r), (r * 0.7, r * 0.55), (r * 0.6, r * 0.2), (r * 0.75, 0.0004)], trio(m), k * 3 + 1, 0.9, 9), TR(x, y, z))
def bac(o, k):
    mat, mot, ic, coul, ecr = BACS[k]
    # Grands bacs en plastique d'Altéa, couvercle bombé
    t = trio(mat); V = lambda q, z: 0.012 if abs(z - 0.86) < 0.02 else 0.0
    loft(o, [(0.1, 0.36, 0.33), (0.13, 0.385, 0.36), (0.3, 0.402, 0.378), (0.48, 0.417, 0.394), (0.66, 0.434, 0.411), (0.82, 0.447, 0.424), (0.845, 0.462, 0.439), (0.935, 0.468, 0.445), (0.945, 0.44, 0.42)], sale(t, 0.09, 0.4, k), k + 1, 0.005, 0.07, 0.115)
    def couv(q):
        c = trio({0: "ManteauVert", 1: "BleuSombre", 2: "ManteauOcre"}[k] if k != 1 else "BleuEmail"); loft(q, [(0, 0.47, 0.45), (0.012, 0.492, 0.468), (0.04, 0.49, 0.466), (0.07, 0.44, 0.41), (0.095, 0.29, 0.25)], lambda p: ton(p, (mat, mat + "Omb", mat + "Clr"), 6, k + 4, 0.1), k + 7, 0.005, 0.08, 0.13)
        tuyau(q, [(-0.15, -0.468, 0.02), (-0.14, -0.505, 0.022), (0.14, -0.505, 0.022), (0.15, -0.468, 0.02)], 0.011, trio("PlastiqueNoir"), k)
    sur(o, couv, TR(0, 0.45, 0.945) @ R3(-9 if k == 1 else (0, 0, 1.5)[k], "X") @ TR(0, -0.45, 0))
    for s in (-1, 1): mou(o, s * 0.3 - 0.05, 0.42, 0.9, s * 0.3 + 0.05, 0.475, 0.985, 0.012, trio("PlastiqueNoir"), k + s + 3, bosse=0.002, pas=0.06); tuyau(o, [(s * 0.45, -0.14, 0.76), (s * 0.495, -0.13, 0.76), (s * 0.495, 0.13, 0.76), (s * 0.45, 0.14, 0.76)], 0.013, trio("PlastiqueNoir"), k + 2)
    def etiq(d, a, h):
        fo(d, R4(-a, -h, a, h), ("PhotoBlanc", "PapierOmbre", "PhotoBlanc"), 0, 0.06, k, 9); fo(d, R4(-a, h - 0.052, a, h), trio("BleuEmail"), 0.003, 0.05, k); tx(d, "ALTÉA", 0, h - 0.027, 0.029, "PhotoBlanc"); ic(d, 0.022, 1.12, coul); tx(d, mot, 0, -h + 0.047, 0.052, "Encre")
    devant(o, etiq, 0.31, 0.34, 0.6, 0, (-2, 1.5, -1)[k], k)
    if k == 1: pizza(o, TR(-0.16, -0.33, 0.955, 14) @ R3(5, "X")); papiers(o, ((0.2, -0.4, 0.05, "Papier"), (0.31, -0.37, 0.042, "NoteJaune")), 0.99)
    for sx in (-1, 1):
        for y in (-0.25, 0.25): roue(o, sx * 0.29, y, 0.058, 0.057, 0.036, trio("PlastiqueNoir"), k + sx + 2, "X"); mou(o, sx * 0.29 - 0.028, y - 0.03, 0.075, sx * 0.29 + 0.028, y + 0.03, 0.115, 0.004, trio("MetalFonce"), k, bosse=0.001, pas=0.08)
def poubelles(o):
    for k, x in enumerate((-1.3, 0, 1.3)): sur(o, lambda q: bac(q, k), TR(x, 0, 0))

# ---------- 2. Lettres à Altéa, toutes revenues ----------
def renvoi(g):
    """Enveloppe écrite par Hélène à Altéa, tamponnée RETOUR."""
    def f(d, a, b):
        fo(d, R4(-a, -b, a, b), (("Papier", "PapierOmbre", "PhotoBlanc"), ("PapierJauni", "PapierOmbre", "Papier"))[g % 2], 0, 0.035, g, 14); timbre(d, a - 0.021, b - 0.022, ("RougeEmail", "LivreVert", "BleuEmail")[g % 3], g); mn(d, "Altéa", -a * 0.42, b * 0.42, 0.013, "BleuSombre", g, 2); griffe(d, -a * 0.8, b * 0.05, 0.07, "BleuSombre", g); griffe(d, -a * 0.8, -b * 0.18, 0.05, "BleuSombre", g + 2)
        q = Objet("q"); [fo(q, R4(*z), "RougeEmail", 0.03, 1) for z in ((-0.062, -0.0195, 0.062, -0.0165), (-0.062, 0.0165, 0.062, 0.0195), (-0.062, -0.0165, -0.059, 0.0165), (0.059, -0.0165, 0.062, 0.0165))]; tx(q, "RETOUR", 0, 0, 0.0195, "RougeEmail", 0.035); fusion(q, Objet("z")); pose_(d, q, TR(a * 0.18, -b * 0.42, 0, (9, -8, 12)[g % 3])); encrer(d, lambda u, v: Vector((-a * 0.7 + u, -b * 0.58 + v, 0.05)), tour=-10, g=g)
    return f
def enveloppe(o, M, g, l=0.24, h=0.15, corne=0.012):
    def f(u, v, d): c = lisse((abs(u) * 2 / l - 0.3) / 0.7) * lisse((abs(v) * 2 / h - 0.2) / 0.8) * max(0, 0.45 + perlin(Vector((u * 9 + g, v * 9, g * 1.7)))); return M @ Vector((u, v, 0.0025 + d + corne * c))
    souple(o, renvoi(g), l, h, f)
def tranche(o, x, h, g, m, prof=0.29, pen=0.18):
    """Lettre debout dans le carton, vue par la tranche."""
    grille(o, lambda i, j: Vector((x + pen * 0.24 * j / 2 + 0.006 * perlin(Vector((i * 0.8, j, g))), -prof / 2 + prof * i / 4, 0.03 + (h - 0.03) * j / 2 + 0.004 * perlin(Vector((i, g, 2))))), 4, 2, m, 20, g)
def cartonlettres(o):
    P = (("Papier", "PapierOmbre", "PhotoBlanc"), ("PapierJauni", "PapierOmbre", "Papier"), ("PhotoBlanc", "Papier", "PhotoBlanc"))
    # Bac postal bleu, lettres en paquets ficelés
    K = trio("BleuEmail"); w, d, h = 0.25, 0.18, 0.2
    loft(o, [(0.006, w - 0.03, d - 0.03), (0.03, w - 0.022, d - 0.022), (0.1, w - 0.014, d - 0.014), (h, w - 0.004, d - 0.004), (h + 0.004, w + 0.012, d + 0.012), (h + 0.02, w + 0.012, d + 0.012), (h + 0.02, w - 0.012, d - 0.012), (0.03, w - 0.034, d - 0.034)], sale(K, 0, 0.12, 3), 2, 0.003, 0.03, 0.07)
    mou(o, -0.06, -d - 0.014, 0.135, 0.06, -d + 0.006, 0.17, 0.006, trio("PlastiqueNoir"), 4, bosse=0.001, pas=0.05)
    for k, (x, n) in enumerate(((-0.155, 6), (0.0, 7), (0.145, 6))):
        for i in range(n): tranche(o, x - 0.05 + i * 0.016, 0.255 + 0.02 * perlin(Vector((i * 1.3, k, 7))), i + k * 9, P[(i + k) % 3], 0.26, 0.05)
        z = 0.285; boucle(o, [Vector(p) for p in ((x - 0.058, 0, 0.1), (x - 0.056, 0, 0.27), (x - 0.03, 0, z), (x + 0.045, 0, z + 0.002), (x + 0.066, 0, 0.27), (x + 0.068, 0, 0.1))], 0.0035, "FilRouge")
        for s in (-1, 1) if k == 0 else (): boucle(o, [Vector((x + 0.008 + s * (0.002 + 0.02 * math.sin(a) ** 2 * 1.4), s * 0.012 * math.sin(a * 2) , z + 0.004 + 0.014 * abs(math.sin(a)))) for a in [q * math.pi / 6 for q in range(1, 6)]], 0.003, "FilRouge")
    def nom(d_, a, c): fo(d_, R4(-a, -c, a, c), ("PhotoCreme", "PapierOmbre", "PhotoBlanc"), 0, 0.03); mn(d_, "Altéa", 0, 0, 0.026, "Encre", 5, 2, e=0.0036)
    souple(o, nom, 0.15, 0.062, lambda u, v, q: Vector((u - 0.13 * 0, -d + 0.008 - 0.012 - q * 0.4 - 0.004, 0.08 + v)))
def lettrerendue(o):
    """La lettre du dessus, à part : Elias la prend en main pour la lire."""
    enveloppe(o, TR(0.06, -0.05, 0.302, -14) @ R3(-5, "X"), 1)
def lettresol(o):
    enveloppe(o, TR(0, 0, 0.0085, -12), 3)
    enveloppe(o, TR(0.05, 0.1, 0.013, 34), 5)
def lettres(o): cartonlettres(o); sur(o, lambda q: lettresol(q), TR(-0.12, -0.42, 0))

# ---------- 3. Robinet du local : mur en y = 0, sol en z = 0 ----------
def robinet(o):
    CU = trio("Cuivre")
    for z in (0.22, 0.52): mou(o, -0.028, -0.036, z - 0.012, 0.028, 0, z + 0.012, 0.004, trio("MetalFonce"), int(z * 9), bosse=0.001, pas=0.05)
    # Cuivre, volant rouge, seau dessous
    tuyau(o, courbe([(0, -0.03, 0), (0, -0.03, 0.3), (0, -0.03, 0.62), (0, -0.05, 0.69), (0, -0.09, 0.7)], 0.06), 0.013, lambda p: "MetalUse" if perlin(p * 26) > 0.36 else ton(p, CU, 14, 1), 1)
    sur(o, lambda q: tourne(q, [(0, 0.012), (0.004, 0.024), (0.05, 0.024), (0.056, 0.015)], LAIT, 2, 0.03, 8), TR(0, -0.085, 0.7) @ R3(90, "X")); tuyau(o, courbe([(0, -0.125, 0.7), (0, -0.165, 0.695), (0, -0.182, 0.66), (0, -0.183, 0.635)], 0.022), lambda t: 0.013 + 0.003 * (t > 0.85), LAIT, 3)
    tuyau(o, [(0, -0.115, 0.715), (0, -0.115, 0.765)], 0.008, LAIT, 2); tuyau(o, [(0.044 * math.cos(k * math.pi / 6), -0.115 + 0.044 * math.sin(k * math.pi / 6), 0.768) for k in range(12)], 0.008, trio("RougeEmail"), 4, 6, ferme=True); [tuyau(o, [(-0.042 * math.cos(a), -0.115 - 0.042 * math.sin(a), 0.768), (0.042 * math.cos(a), -0.115 + 0.042 * math.sin(a), 0.768)], 0.0055, trio("RougeEmail"), 5, 5) for a in (0.4, 0.4 + math.pi / 2)]
    maille(o, [Vector((0.007 * math.cos(k * 1.26), -0.183 + 0.007 * math.sin(k * 1.26), 0.585)) for k in range(5)] + [Vector((0, -0.183, 0.61)), Vector((0, -0.183, 0.576))], [(("CouetteBleueClair", "PhotoCiel1")[k % 2], (k, (k + 1) % 5, 5)) for k in range(5)] + [("CouetteBleueClair", ((k + 1) % 5, k, 6)) for k in range(5)])
    def seau(q):
        Z = trio("Etain"); tourne(q, [(0, 0.0004), (0.0, 0.1), (0.015, 0.105), (0.1, 0.118), (0.2, 0.134), (0.215, 0.143), (0.226, 0.143), (0.226, 0.128), (0.15, 0.119)], sale(Z, 0, 0.12, 3, "MetalUse"), 3, 0.025, 12); tourne(q, [(0.15, 0.12), (0.152, 0.07), (0.151, 0.0004)], ("CouetteBleueClair", "CarreauBleu", "PhotoCiel1"), 5, 0.02, 12)
        tuyau(q, courbe([(-0.142, 0, 0.2), (-0.13, -0.09, 0.17), (0, -0.165, 0.15), (0.13, -0.09, 0.17), (0.142, 0, 0.2)], 0.05), 0.0045, trio("MetalFonce"), 2, 5)
    sur(o, seau, TR(0.0, -0.19, 0.008, 20))

# ---------- 4. Extincteur : mur en y = 0 ----------
def flamme(d, x, y, k, z=0.01):
    fo(d, courbef([(x - 0.03 * k, y - 0.03 * k), (x - 0.034 * k, y + 0.01 * k), (x - 0.012 * k, y + 0.03 * k), (x, y + 0.065 * k), (x + 0.018 * k, y + 0.03 * k), (x + 0.032 * k, y + 0.012 * k), (x + 0.028 * k, y - 0.03 * k), (x, y - 0.045 * k)], 2), trio("OrangeEmail"), z, 0.012 * k, 2); fo(d, courbef([(x - 0.015 * k, y - 0.028 * k), (x - 0.012 * k, y), (x + 0.002 * k, y + 0.026 * k), (x + 0.016 * k, y), (x + 0.014 * k, y - 0.03 * k), (x, y - 0.038 * k)], 2), "PhotoLueur1", z + 0.002, 1)
def corps(o, y, r, z0, z1, g=0, vieux=False):
    """Bouteille rouge, poignée, cadran et tuyau."""
    RO_ = trio("RougeEmail"); h = z1 - z0; coul = lambda p: "MetalUse" if perlin(p * 22 + Vector((g, 0, 1))) > 0.42 else ton(p, RO_, 9, g, 0.15)
    sur(o, lambda q: tourne(q, [(0, 0.0004), (0, r * 0.93), (0.03, r * 0.98), (0.032, r), (h * 0.35, r), (h * 0.7, r), (h * 0.86, r * 0.97), (h * 0.94, r * 0.78), (h, r * 0.4), (h + 0.02, r * 0.34)], coul, g, 0.018, 12), TR(0, y, z0)); sur(o, lambda q: tourne(q, [(-0.004, r * 0.9), (0, r * 1.035), (0.024, r * 1.035), (0.028, r * 0.95)], trio("PlastiqueNoir"), g, 0.02, 12), TR(0, y, z0))
    z = z1 + 0.015; sur(o, lambda q: tourne(q, [(0, 0.02), (0.035, 0.022), (0.045, 0.012)], LAIT, g, 0.03, 8), TR(0, y, z)); mou(o, -0.013, y - 0.105, z + 0.04, 0.013, y + 0.02, z + 0.056, 0.005, trio("PlastiqueNoir"), g, bosse=0.002, pas=0.03); sur(o, lambda q: mou(q, -0.011, -0.1, 0, 0.011, 0.005, 0.011, 0.004, RO_, g + 1, bosse=0.002, pas=0.03), TR(0, y, z + 0.066) @ R3(-14, "X"))
    bouton_y(o, 0, z + 0.018, y - 0.02, 0.0155, 0.01, ("PhotoBlanc", "Etain", "PhotoBlanc"), 9); o.boite(-0.0012, y - 0.0335, z + 0.017, 0.0012, y - 0.0312, z + 0.029, "RougeEmail", 0, 35, "Y")
    boucle(o, [Vector((0.022 + 0.011 * math.cos(a), y - 0.03, z + 0.06 + 0.011 * math.sin(a))) for a in [q * math.pi / 4 for q in range(8)]], 0.002, "Etain")
def etiquette(o, y, r, z, dess, l, h, a0=0.0):
    souple(o, dess, l, h, lambda u, v, d: Vector(((r + 0.011 + d * 0.35) * math.sin(a0 + u / r), y - (r + 0.011 + d * 0.35) * math.cos(a0 + u / r), z + v)))
def notice(d, a, b):
    fo(d, R4(-a, -b, a, b), ("PhotoBlanc", "PapierOmbre", "PhotoBlanc"), 0, 0.03, 3, 14); fo(d, R4(-a, b - 0.028, a, b), trio("BleuEmail"), 0.003, 0.03); tx(d, "ALTÉA", 0, b - 0.0145, 0.0165, "PhotoBlanc")
    for k in range(3): y = b - 0.055 - k * 0.036; fo(d, rondf(-a + 0.02, y, 0.0125, n=8), "RougeEmail", 0.004, 1); tx(d, str(k + 1), -a + 0.02, y, 0.0125, "PhotoBlanc"); lignes(d, -a + 0.04, y + 0.005, (0.055 - 0.008 * k, 0.04), 0.01, "Encre", 0.0014)
def controle(d, a, b):
    fo(d, R4(-a, -b, a, b), trio("NoteJaune"), 0, 0.025, 4); fo(d, rondf(0, b - 0.011, 0.005, n=7), "MetalFonce", 0.004, 1); tx(d, "À CONTRÔLER", 0, b - 0.032, 0.0098, "Encre")
    for k in range(3): y = b - 0.058 - k * 0.02; [fo(d, R4(*q), "Encre", 0.005, 1) for q in ((-a + 0.012, y - 0.006, -a + 0.024, y - 0.0048), (-a + 0.012, y + 0.0048, -a + 0.024, y + 0.006), (-a + 0.012, y - 0.0048, -a + 0.0132, y + 0.0048), (-a + 0.0228, y - 0.0048, -a + 0.024, y + 0.0048))]; lignes(d, -a + 0.032, y, (0.055 - 0.01 * k,), 0.01, "PhotoGrise", 0.0014)
def extincteur(o):
    # Grand extincteur accroché, panneau au-dessus, étiquette d'Altéa
    y, r = -0.1, 0.078; mou(o, -0.045, -0.018, 0.92, 0.045, 0, 1.24, 0.004, trio("MetalFonce"), 2, bosse=0.001, pas=0.08)
    for z in (0.86, 1.14): tuyau(o, [(r * 1.07 * math.cos(a), y + r * 1.07 * math.sin(a), z) for a in [2 * math.pi * k / 14 for k in range(14)]], 0.0055, trio("Etain"), 3, 5, ferme=True); o.boite(-0.012, -0.03, z - 0.008, 0.012, 0, z + 0.008, "MetalFonce", 0)
    corps(o, y, r, 0.74, 1.22, 2); etiquette(o, y, r, 0.995, notice, 0.13, 0.17)
    tuyau(o, courbe([(0.02, y, 1.258), (0.075, y - 0.005, 1.26), (0.115, y, 1.18), (0.108, y, 1.0), (0.1, y - 0.005, 0.88)], 0.05), 0.0095, trio("PlastiqueNoir"), 2, 6); sur(o, lambda q: tourne(q, [(-0.1, 0.021), (-0.06, 0.016), (0, 0.011)], trio("PlastiqueNoir"), 2, 0.03, 8), TR(0.1, y - 0.005, 0.89))
    def pancarte(d, a, h): fo(d, R4(-a, -h, a, h), trio("RougeEmail"), 0, 0.05, 2); [fo(d, R4(*q), "PhotoBlanc", 0.004, 1) for q in ((-a + 0.008, h - 0.012, a - 0.008, h - 0.008), (-a + 0.008, -h + 0.008, a - 0.008, -h + 0.012), (-a + 0.008, -h + 0.008, -a + 0.012, h - 0.008), (a - 0.012, -h + 0.008, a - 0.008, h - 0.008))]; fo(d, courbef([(-0.055, -0.06), (-0.015, -0.06), (-0.013, 0.02), (-0.028, 0.038), (-0.042, 0.038), (-0.057, 0.02)], 2), "PhotoBlanc", 0.006, 1); fo(d, R4(-0.042, 0.036, -0.028, 0.052), "PhotoBlanc", 0.006, 1); trait(d, [(-0.03, 0.052), (-0.055, 0.058)], 0.004, "PhotoBlanc", 0.006); trait(d, [(-0.03, 0.05), (-0.004, 0.044), (0.0, 0.01), (-0.002, -0.02)], 0.0035, "PhotoBlanc", 0.006); flamme(d, 0.045, -0.02, 0.85)
    aumur(o, pancarte, 0.2, 0.2, 0, 1.62, 1.5, 0.003, 2, -0.002)
    tuyau(o, [(-0.03, y - 0.03, 1.27), (-0.05, y - 0.05, 1.25), (-0.055, y - 0.07, 1.22)], 0.0018, ("Papier", "PapierOmbre", "Papier"), 1, 4); souple(o, controle, 0.105, 0.125, lambda u, v, d: TR(-0.062, y - 0.083, 1.157, 0) @ R3(-24) @ R3(-6, "X") @ Vector((u, -0.002 - d * 0.35 - 0.012 * lisse((-v - 0.01) / 0.05) * (0.6 + 6 * abs(u)), v)))

# ---------- 5. Interphone de la sortie : 0,35 x 0,35 x 1 m, devant en -Y ----------
def ecranrez(d, a, b):
    masse(d, R4(-a, -b, a, b), lambda p: degrade(("PhotoBleueClr", "PhotoBleue", "PhotoBleueOmb"), (b - p.y) / (2 * b), p, 3, 0.2, 18), 0, 0.03); tx(d, "BELHORIZON", 0, b - 0.022, 0.0165, "PhotoBlanc"); fo(d, R4(-0.046, -b + 0.008, -0.016, 0.009), "PhotoBlanc", 0.004, 1); fo(d, [(-0.043, -b + 0.011), (-0.024, -b + 0.008), (-0.024, 0.003), (-0.043, 0.006)], trio("BleuEmail"), 0.006, 0.02); fo(d, rondf(-0.028, -0.017, 0.0022, n=6), "PhotoLueur1", 0.008, 1)
    trait(d, [(0.0, -0.016), (0.045, -0.016)], 0.004, "PhotoBlanc", 0.005); fo(d, [(0.036, -0.031), (0.058, -0.016), (0.036, -0.001)], "PhotoBlanc", 0.005, 1)
def borne(o):
    # Tête ronde en tôle crème, écran et trois gros boutons
    C = trio("CremeEmail"); use_ = lambda p: "MetalUse" if perlin(p * 15 + Vector((2, 0, 0))) > 0.44 else ton(p, ("CremeEmail", "PapierJauni", "CremeEmail"), 6, 2, 0.2)
    loft(o, [(0, 0.14, 0.13), (0.012, 0.145, 0.135), (0.03, 0.12, 0.11), (0.036, 0.075, 0.075)], trio("MetalFonce"), 1, 0.002, 0.04, 0.09); loft(o, [(0.03, 0.062, 0.062), (0.25, 0.058, 0.058), (0.48, 0.057, 0.057), (0.64, 0.066, 0.066), (0.69, 0.09, 0.09)], trio("MetalFonce"), 2, 0.003, 0.03, 0.12)
    [sur(o, lambda q: tourne(q, [(0, 0.011), (0.007, 0.009), (0.009, 0.0004)], trio("Etain"), 2, 0.02, 6), TR(sx * 0.115, sy * 0.1, 0.012)) for sx in (-1, 1) for sy in (-1, 1)]
    def tete(q):
        mou(q, -0.17, -0.09, 0, 0.17, 0.1, 0.33, 0.045, use_, 3, bosse=0.003, pas=0.08); mou(q, -0.125, -0.098, 0.165, 0.125, -0.082, 0.295, 0.012, ("MetalFonce", "Eclat", "MetalFonce"), 2, bosse=0.001, pas=0.08); aumur(q, ecranrez, 0.21, 0.098, 0, 0.23, 0, 0, 2, -0.0985)
        for k in range(3): bouton_y(q, 0.035 + k * 0.04, 0.115, -0.09, 0.015, 0.014, (trio("LivreVert"), trio("NoteJaune"), trio("RougeEmail"))[k], 9)
        for i in range(5):
            for j in range(4): q.rond(-0.115 + i * 0.02 + 0.01 * (j % 2), 0.075 + j * 0.017, -0.0945, -0.088, 0.0052, 0.0052, "Eclat", 6, "Y")
        sur(q, lambda w: tourne(w, [(0, 0.0085), (0.006, 0.0075), (0.0085, 0.0004)], ("VoyantVert",) * 3, 1, 0.0, 7), TR(0.115, -0.09, 0.07) @ R3(90, "X")); aumur(q, lambda d, a, h: (fo(d, R4(-a, -h, a, h), "Papier", 0, 0.03), tx(d, "SORTIE", 0, 0, 0.0165, "Encre")), 0.09, 0.028, 0.045, 0.07, 0, 0, 1, -0.0935)
    sur(o, tete, TR(0, 0, 0.655) @ R3(-7, "X"))

# ---------- 6. Vélos : roues en x = -0,5 et 0,5, plan y = 0 ----------
RV = 0.33
def rond_xz(cx, cz, r, n, y=0.0, a0=0.0): return [(cx + r * math.cos(a0 + 2 * math.pi * k / n), y, cz + r * math.sin(a0 + 2 * math.pi * k / n)) for k in range(n)]
def roue_velo(o, cx, g=0, rayons=9):
    tuyau(o, rond_xz(cx, RV, RV - 0.021, 22), 0.021, trio("PlastiqueNoir"), g, 6, 0.12, True); tuyau(o, rond_xz(cx, RV, RV - 0.05, 22), 0.0105, trio("Etain"), g + 1, 5, 0.08, True)
    for k in range(rayons): a = 2 * math.pi * k / rayons + g; tuyau(o, [(cx + 0.02 * math.cos(a), 0.018 * (-1) ** k, RV + 0.02 * math.sin(a)), (cx + (RV - 0.055) * math.cos(a), 0, RV + (RV - 0.055) * math.sin(a))], 0.0024, trio("EtainClair"), g, 4)
    sur(o, lambda q: tourne(q, [(-0.05, 0.0004), (-0.05, 0.012), (-0.03, 0.013), (-0.026, 0.024), (0.026, 0.024), (0.03, 0.013), (0.05, 0.012), (0.05, 0.0004)], trio("Etain"), g, 0.02, 8), TR(cx, 0, RV) @ R3(90, "X"))
def gardeboue(o, cx, a1, a2, tons, g, larg=0.03):
    def P(i, j): a = math.radians(a1 + (a2 - a1) * i / 12); t = j / 2 * 2 - 1; r = RV + 0.02 - 0.01 * abs(t); return Vector((cx + r * math.cos(a), t * larg, RV + r * math.sin(a) + 0.002 * perlin(Vector((i, j, g)))))
    grille(o, P, 12, 2, tons, 12, g)
def selle(o, tons, g=0, ressorts=True, M=None):
    q = Objet("s"); mou(q, -0.14, -0.078, 0, 0.14, 0.078, 0.045, 0.018, tons, g, bosse=0.004, pas=0.045)
    for v in q.bm.verts: k = lisse((v.co.x + 0.07) / 0.14); v.co.y *= 1 - 0.68 * k; v.co.z += 0.014 * lisse((-v.co.x - 0.04) / 0.1) - 0.006 * k
    if ressorts:
        for y in (-0.045, 0.045): tuyau(q, [(-0.1 + 0.014 * math.cos(k * 1.57), y + 0.014 * math.sin(k * 1.57), -0.052 + k * 0.0045) for k in range(13)], 0.0035, trio("Etain"), 1, 4)
        tuyau(q, [(-0.1, -0.045, -0.052), (-0.02, 0, -0.045), (-0.1, 0.045, -0.052)], 0.005, trio("Etain"), 2, 4)
    pose_(o, q, M or TR(-0.21, 0, 0.885))
def pedales(o, g=0, cache=None):
    P_ = trio("Etain"); sur(o, lambda q: tourne(q, [(-0.004, 0.0004), (-0.004, 0.085), (0, 0.092), (0.004, 0.085), (0.004, 0.0004)], trio("MetalFonce"), g, 0.05, 16), TR(-0.08, -0.042, 0.29) @ R3(90, "X"))
    for z in (1, -1): tuyau(o, [(-0.08, -0.042, 0.29 + z * 0.088), (-0.29, -0.042, 0.33 + z * 0.052), (-0.5, -0.042, RV + z * 0.03)], 0.0045, ("Eclat", "PlastiqueNoir", "MetalFonce"), g, 4)
    sur(o, lambda q: tourne(q, [(-0.004, 0.0004), (-0.004, 0.034), (0.004, 0.034), (0.004, 0.0004)], trio("MetalFonce"), g, 0.05, 9), TR(-0.5, -0.042, RV) @ R3(90, "X")); tuyau(o, [(-0.08, -0.06, 0.29), (-0.08, 0.06, 0.29)], 0.021, P_, g, 7)
    for c in (-1, 1): a = (0.11 * c, 0.062 * c, -0.12 * c); tuyau(o, [(-0.08, a[1], 0.29), (-0.08 + a[0], a[1] * 1.08, 0.29 + a[2])], 0.0095, P_, g + c, 5); y = sorted((a[1], a[1] + 0.085 * c)); mou(o, -0.08 + a[0] - 0.042, y[0], 0.279 + a[2], -0.08 + a[0] + 0.042, y[1], 0.301 + a[2], 0.005, trio("PlastiqueNoir"), g + c + 4, bosse=0.002, pas=0.04)
    if cache: maille_ = [(-0.04, 0.2), (-0.1, 0.19), (-0.5, 0.29), (-0.545, 0.33), (-0.5, 0.375), (-0.1, 0.395), (-0.02, 0.36), (0.015, 0.29)]; q = Objet("c"); fo(q, courbef(maille_, 3), cache, 0, 0.05, g); pose_(o, q, TR(0, -0.056, 0) @ R3(90, "X")); q = Objet("c"); fo(q, courbef(maille_, 3), cache, 0, 0.05, g); q.bm.transform(Matrix.Scale(-1, 4, (0, 0, 1))); bmesh.ops.reverse_faces(q.bm, faces=q.bm.faces[:]); pose_(o, q, TR(0, -0.0545, 0) @ R3(90, "X"))
def lampe(o, x, y, z, r, g=0):
    sur(o, lambda q: tourne(q, [(-0.05, 0.0004), (-0.045, r * 0.5), (-0.02, r * 0.95), (0.012, r * 1.05), (0.016, r * 0.95)], trio("Etain"), g, 0.02, 9), TR(x, y, z) @ R3(90, "Y")); sur(o, lambda q: tourne(q, [(0.012, r * 0.95), (0.02, r * 0.6), (0.023, 0.0004)], ("PhotoCreme", "PapierJauni", "PhotoBlanc"), g, 0.02, 9), TR(x, y, z) @ R3(90, "Y"))
def osier(o, x1, x2, l, z1, z2, g=0):
    """Panier tressé, plus large en haut."""
    W = ("BoisClair", "BoisClairOmb", "BoisClairClr"); n, m = 28, 7; cx, ax = (x1 + x2) / 2, (x2 - x1) / 2
    def P(i, j): a = 2 * math.pi * (i % n) / n; k = 0.82 + 0.18 * j / m; c, s = math.cos(a), math.sin(a); e = 0.5; return Vector((cx + ax * k * math.copysign(abs(c) ** e, c) + 0.004 * ((i + j) % 2), l * k * math.copysign(abs(s) ** e, s) * (1 + 0.02 * ((i + j) % 2)), z1 + (z2 - z1) * j / m + 0.004 * perlin(Vector((i * 0.4, j, g)))))
    grille(o, P, n, m, lambda i, j, p: W[1] if (i // 2 + j) % 2 else W[2] if perlin(p * 30) > 0.1 else W[0], 9, g); tuyau(o, [P(i, m) for i in range(n)], 0.008, trio("BoisClair"), g, 5, 0.1, True)
    F = [P(i, 0) for i in range(n)]; maille(o, F + [Vector((cx, 0, z1))], [("BoisClairOmb", (i, n, (i + 1) % n)) for i in range(n)]); maille(o, [p + Vector((0, 0, 0.0015)) for p in F] + [Vector((cx, 0, z1 + 0.0015))], [("BoisClairOmb", (i, (i + 1) % n, n)) for i in range(n)])
def velo(o, coul, cuir, k=0):
    C = lambda p: "MetalUse" if perlin(p * 17 + Vector((k, 3, 0))) > 0.46 else ton(p, trio(coul), 8, k, 0.14); r = 0.017
    roue_velo(o, -0.5, k); roue_velo(o, 0.5, k + 0.4); tuyau(o, [(-0.08, 0, 0.29), (-0.14, 0, 0.53), (-0.2, 0, 0.79)], r, C, k)
    for y in (-0.033, 0.033): tuyau(o, [(-0.5, y, RV), (-0.3, y, 0.31), (-0.09, y * 0.6, 0.29)], 0.0095, C, k, 5); tuyau(o, [(-0.5, y, RV), (-0.34, y, 0.54), (-0.185, y * 0.45, 0.74)], 0.0085, C, k, 5)
    for y in (-0.04, 0.04): tuyau(o, [(0.5, y, RV), (0.462, y, 0.46), (0.425, y, 0.605)], 0.0105, C, k + 1, 5)
    mou(o, 0.405, -0.05, 0.592, 0.445, 0.05, 0.622, 0.006, C, k, bosse=0.001, pas=0.05); tuyau(o, [(0.422, 0, 0.61), (0.385, 0, 0.75), (0.36, 0, 0.83)], 0.02, C, k + 2, 7); tuyau(o, [(0.36, 0, 0.83), (0.345, 0, 0.92)], 0.012, trio("Etain"), k, 6); tuyau(o, [(-0.2, 0, 0.78), (-0.215, 0, 0.9)], 0.012, trio("Etain"), k, 6)
    N = trio("PlastiqueNoir")
    # Vélo de ville, cadre courbe, garde-boue, panier d'osier
    tuyau(o, courbe([(0.405, 0, 0.67), (0.25, 0, 0.52), (0.09, 0, 0.36), (-0.08, 0, 0.29)], 0.07), r, C, k); tuyau(o, courbe([(0.38, 0, 0.77), (0.22, 0, 0.62), (0.05, 0, 0.5), (-0.135, 0, 0.5)], 0.07), 0.014, C, k + 1); gardeboue(o, -0.5, 200, 35, trio(coul), k); gardeboue(o, 0.5, 170, 30, trio(coul), k + 2); pedales(o, k, trio(coul)); selle(o, trio(cuir), k)
    tuyau(o, courbe([(0.2, -0.27, 0.95), (0.3, -0.25, 0.965), (0.37, -0.1, 0.94), (0.37, 0.1, 0.94), (0.3, 0.25, 0.965), (0.2, 0.27, 0.95)], 0.07), 0.011, trio("Etain"), k, 6); [tuyau(o, [(0.2, y * 0.27, 0.95), (0.13, y * 0.275, 0.938)], 0.0165, trio(cuir), k + 3, 7) or tuyau(o, [(0.215, y * 0.27, 0.95), (0.1, y * 0.275, 0.932)], 0.0165, trio(cuir), k + 3, 7) for y in (-1, 1)]
    osier(o, 0.45, 0.73, 0.15, 0.71, 0.92, k); tuyau(o, [(0.5, -0.045, RV), (0.58, -0.05, 0.6), (0.6, -0.05, 0.71)], 0.005, trio("Etain"), k, 4); tuyau(o, [(0.5, 0.045, RV), (0.58, 0.05, 0.6), (0.6, 0.05, 0.71)], 0.005, trio("Etain"), k, 4); lampe(o, 0.5, 0, 0.665, 0.034, k)
    sur(o, lambda q: tourne(q, [(0, 0.022), (0.012, 0.021), (0.02, 0.012), (0.022, 0.0004)], LAIT, k, 0.03, 8), TR(0.345, -0.13, 0.955)); [mou(o, -0.78, -0.06, 0.725 - 0.0, -0.34, 0.06, 0.739, 0.005, trio("MetalFonce"), k, bosse=0.002, pas=0.09), [tuyau(o, [(-0.5, y, RV), (-0.66, y, 0.725)], 0.0055, trio("MetalFonce"), k, 4) for y in (-0.05, 0.05)]]
    tuyau(o, [(-0.2, 0.03, 0.3), (-0.25, 0.1, 0.13), (-0.27, 0.15, 0.008)], 0.0085, trio("MetalFonce"), k, 5)
main.LETTRES.setdefault("E", (.9, [[(.85, 1.8), (.12, 1.8), (.08, 0), (.85, .04)], [(.1, .95), (.7, .98)]]))
def mot_elias(d, a, h):
    """Vieille étiquette d'Hélène, déchirée et tachée."""
    fo(d, [(-a + 0.012, -h), (0.03, -h + 0.004), (a - 0.03, -h), (a - 0.016, -h + 0.016), (a, -h + 0.02), (a - 0.003, 0.0), (a, h), (0.02, h - 0.004), (-0.02, h), (-a + 0.004, h - 0.002), (-a, 0.01), (-a + 0.004, -h + 0.014)], ("MokaOmbre", "PapierJauni", "PapierOmbre"), 0, 0.03, 4, 14); fo(d, rondf(0.088, 0.045, 0.02, 0.017, n=8), "Paillasson", 0.003, 1); fo(d, rondf(-0.09, 0.05, 0.015, 0.012, n=8), "Liege", 0.003, 1); mn(d, "Elias", -0.008, 0.026, 0.027, "BoisFonce", 4, 2, e=0.0036); mn(d, "ne pas jeter", 0.0, -0.028, 0.019, "BoisFonce", 9, 1, e=0.0029)
def velopetit(o):
    """Vélo d'Elias enfant. Dessiné de profil puis réduit ; l'étiquette pend au guidon."""
    q = Objet("p"); k = 8; coul = "OrangeEmail"; C = lambda p: "MetalUse" if perlin(p * 13 + Vector((2, 3, 0))) > 0.42 else ton(p, trio(coul), 7, k, 0.14)
    roue_velo(q, -0.5, 2, 7); roue_velo(q, 0.5, 2.4, 7); pedales(q, 3, trio(coul)); selle(q, trio("CuirClair"), 2, False)
    tuyau(q, [(-0.08, 0, 0.29), (-0.2, 0, 0.79)], 0.022, C, k); tuyau(q, [(-0.2, 0, 0.78), (-0.215, 0, 0.9)], 0.015, trio("Etain"), k, 6)
    for y in (-0.036, 0.036): tuyau(q, [(-0.5, y, RV), (-0.09, y * 0.6, 0.29)], 0.012, C, k, 5); tuyau(q, [(-0.5, y, RV), (-0.185, y * 0.45, 0.72)], 0.012, C, k, 5); tuyau(q, [(0.5, y * 1.2, RV), (0.425, y * 1.2, 0.605)], 0.0135, C, k + 1, 5)
    mou(q, 0.4, -0.056, 0.59, 0.45, 0.056, 0.63, 0.006, C, k, bosse=0.001, pas=0.05); tuyau(q, [(0.422, 0, 0.61), (0.36, 0, 0.84)], 0.024, C, k, 7); tuyau(q, [(0.36, 0, 0.84), (0.345, 0, 0.93)], 0.015, trio("Etain"), k, 6)
    tuyau(q, courbe([(0.4, 0, 0.7), (0.2, 0, 0.47), (0.05, 0, 0.34), (-0.08, 0, 0.29)], 0.08), 0.024, C, k); gardeboue(q, -0.5, 190, 40, trio("CremeEmail"), 3); gardeboue(q, 0.5, 160, 35, trio("CremeEmail"), 4); osier(q, 0.44, 0.68, 0.13, 0.73, 0.89, 3); [tuyau(q, [(0.5, y, RV), (0.56, y, 0.6), (0.57, y, 0.735)], 0.007, trio("Etain"), 2, 4) for y in (-0.055, 0.055)]; tuyau(q, [(0.38, 0, 0.77), (0.5, 0, 0.765)], 0.009, trio("Etain"), 2, 5)
    tuyau(q, courbe([(0.22, -0.24, 1.0), (0.3, -0.22, 1.0), (0.36, -0.07, 0.94), (0.36, 0.07, 0.94), (0.3, 0.22, 1.0), (0.22, 0.24, 1.0)], 0.07), 0.014, trio("Etain"), k, 6)
    for s in (-1, 1):
        tuyau(q, [(0.25, s * 0.235, 1.0), (0.14, s * 0.245, 0.995)], 0.022, trio("PlastiqueNoir"), 3, 7)
        tuyau(q, [(-0.5, s * 0.05, RV), (-0.5, s * 0.17, 0.27), (-0.5, s * 0.21, 0.115)], 0.0085, trio("MetalFonce"), 2, 5); roue(q, -0.5, s * 0.225, 0.108, 0.106, 0.04, trio("PlastiqueNoir"), s + 3)
    tuyau(q, [(-0.2, 0.03, 0.3), (-0.26, 0.16, 0.008)], 0.01, trio("MetalFonce"), k, 5)
    pose_(o, q, Matrix.Scale(0.62, 4))
    p = pli_velo(-0.105, 0.065); tuyau(o, [p, p + Vector((0.012, 0.002, 0.03)), (0.098, -0.152, 0.598), (0.102, -0.169, 0.618), (0.104, -0.15, 0.6355), (0.106, -0.133, 0.618), (0.101, -0.15, 0.598)], 0.0022, trio("Carton"), 1, 4)
def pli_velo(u, v): a = math.radians(-17); x, z = u * math.cos(a) - v * math.sin(a), u * math.sin(a) + v * math.cos(a); e = 0.02 * math.sin(u * 17 + 0.6) + 0.55 * max(0, -v - 0.03) ** 1.3 * (1 + 6 * max(0, u)) + 0.3 * max(0, u - 0.06); return Vector((0.145 * 0 + 0.13 + x, -0.165 - e, 0.44 + z))
def etiquettevelo(o):
    """L'étiquette du petit vélo, à part : Elias la prend en main pour la lire."""
    souple(o, mot_elias, 0.25, 0.16, lambda u, v, d: pli_velo(u, v) + Vector((0, -0.002 - d * 0.35, 0)))

# ---------- 7. Porte-manteau du local : barre de 1,5 m, centre en z = 0 (1,66 m du sol) ----------
def casque(o, M, coul, g, bande="PhotoBlanc"):
    q = Objet("k"); n, m = 14, 6
    def P(i, j):
        a = 2 * math.pi * (i % n) / n; t = j / m * math.pi / 2; r = math.cos(t) ** (0.75) if j < m else 0.0005; z = math.sin(t); c, s = math.cos(a), math.sin(a); return Vector((0.105 * r * c, 0.135 * r * s * (1 if s > 0 else 1.0), 0.125 * z + (0.0))) * (1 + 0.03 * perlin(Vector((c * 2, s * 2, z * 3 + g))))
    def teinte(i, j, p):
        return bande if abs(p.x) < 0.02 and j < m - 1 else ton(p, trio(coul), 12, g, 0.13)
        return "Eclat" if 1 <= j <= 3 and abs(p.y) < 0.1 and (round((p.x + 0.105) / 0.035) % 2) else ton(p, trio(coul), 12, g, 0.13)
    grille(q, P, n, m, teinte, 12, g, double=True, dos="PlastiqueNoir"); tuyau(q, [P(i, 0) for i in range(n)], 0.0075, trio("CuirClair"), g, 5, 0.08, True)
    q.faces([Vector(p) for p in ((-0.06, 0.115, 0.012), (0.06, 0.115, 0.012), (0.045, 0.175, -0.012), (-0.045, 0.175, -0.012))], [(0, 1, 2, 3)], "CuirClair", True)
    for s in (-1, 1): tuyau(q, courbe([(s * 0.098, 0.04, 0), (s * 0.07, 0.03, -0.06), (s * 0.01, 0.01, -0.13 - 0.01 * s)], 0.05), 0.0045, trio("CuirClair"), g + s, 4)
    q.boite(-0.012, 0.0, -0.146, 0.012, 0.016, -0.124, "PlastiqueNoir", 0.003); pose_(o, q, M)
def sacoche(o, x, z, g):
    K = ("CuirClair", "Cuir", "CuirClair"); mou(o, x - 0.13, -0.105, z - 0.5, x + 0.13, -0.012, z - 0.27, 0.025, trio("ManteauVert"), g, gonfle=(0, 0.012, 0), bosse=0.006, pas=0.06); mou(o, x - 0.134, -0.122, z - 0.39, x + 0.134, -0.008, z - 0.262, 0.018, trio("ManteauVert"), g + 2, bosse=0.004, pas=0.06)
    for s in (-1, 1): mou(o, x + s * 0.07 - 0.012, -0.128, z - 0.43, x + s * 0.07 + 0.012, -0.112, z - 0.3, 0.003, trio("CuirClair"), g, bosse=0.001, pas=0.05); o.boite(x + s * 0.07 - 0.016, -0.132, z - 0.42, x + s * 0.07 + 0.016, -0.124, z - 0.398, "Laiton", 0.002)
    tuyau(o, courbe([(x - 0.125, -0.06, z - 0.3), (x - 0.06, -0.065, z - 0.1), (x, -0.07, z + 0.012), (x + 0.06, -0.065, z - 0.1), (x + 0.125, -0.06, z - 0.3)], 0.06), 0.0085, trio("CuirClair"), g, 5)
def portevelos(o):
    X = (-0.6, -0.2, 0.2, 0.6)
    # Tuyau en métal et crochets en S, vieux casques ronds, sacoche et chambre à air
    tuyau(o, [(x, -0.06, 0) for x in (-0.75, -0.4, 0, 0.4, 0.75)], 0.014, lambda p: "MetalUse" if perlin(p * 14) > 0.3 else ton(p, trio("Etain"), 9, 1), 2)
    for x in (-0.72, 0, 0.72): mou(o, x - 0.022, -0.062, -0.02, x + 0.022, 0, 0.02, 0.005, trio("MetalFonce"), int(x * 9), bosse=0.001, pas=0.05)
    for x in X: tuyau(o, courbe([(x, -0.04, 0.012), (x, -0.06, 0.03), (x, -0.082, 0.01), (x, -0.075, -0.03), (x, -0.095, -0.062), (x, -0.125, -0.045), (x, -0.128, -0.028)], 0.02), 0.0055, trio("Etain"), 3, 5)
    for x, c, g, m in ((X[0], "RougeEmail", 2, "PhotoBlanc"), (X[2], "CremeEmail", 7, "BleuEmail")): casque(o, TR(x, -0.128, -0.16, 0) @ R3(8, "X") @ R3(g * 3 - 12), c, g, m)
    sacoche(o, X[1], -0.062, 4)
    for k in range(2): tuyau(o, [(X[3] + (0.125 - 0.012 * k) * math.sin(a) * (1 - 0.1 * math.cos(a)) + 0.01 * k, -0.105 - 0.02 * k, -0.235 - 0.012 * k + (0.185 - 0.006 * k) * math.cos(a)) for a in [2 * math.pi * q / 20 for q in range(20)]], 0.012, trio("PlastiqueNoir"), k + 3, 6, 0.1, True)
