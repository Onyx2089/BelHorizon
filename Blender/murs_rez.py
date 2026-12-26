"""Murs du rez-de-chaussée choisis par Arthur : à plat, en facettes nuancées au bruit de Perlin."""
import murs as MU
MU.H = 2.7
from murs import *
H = 2.7; Mur.motifs.__defaults__ = (0.0, H, MOTIF)  # le plafond est plus haut qu'à l'étage
def ecaille(x, y, r, bord, g=0):
    """Peinture écaillée : un éclat pointu, le béton se voit dessous."""
    h = random.Random(round(x * 971 + g * 13)); n = h.choice((5, 6, 7)); t = h.uniform(0, 1); P = []
    for k in range(n): a, q = t + (k + h.uniform(-0.3, 0.3)) * 2 * math.pi / n, r * (h.uniform(1.0, 1.7) if k % 2 else h.uniform(0.35, 0.75)); P.append((q * math.cos(a) * 0.8, q * math.sin(a) * 1.3))
    return [(bord, [(x + a * 1.2 + 0.004, y + b * 1.2 + 0.005) for a, b in P]), ("+RezNu", [(x + a, y + b) for a, b in P])]
def usure(m, n, z1, z2, bord, g=0):
    L = []
    for k in range(max(1, round((m.b - m.a) * n))):
        x = m.a + (m.b - m.a) * ((k * 0.7549 + 0.21 + g * 0.37) % 1); y = z1 + (z2 - z1) * ((k * 0.5698 + 0.13 + g * 0.2) % 1); L += ecaille(x, y, 0.03 + 0.05 * ((k * 0.618) % 1) ** 2, bord, k + g)
    return L
def ligne(m, z, e, t, pas=0.6):
    """Bande peinte, en morceaux nuancés."""
    n = max(1, round((m.b - m.a) / pas)); X = [m.a + (m.b - m.a) * k / n for k in range(n + 1)]
    return [(t, [(a, z), (b, z), (b, z + e), (a, z + e)]) for a, b in zip(X, X[1:])]
def velo2(x, y, r, c):
    """Vélo au pochoir."""
    L = []; e = r * 0.13
    def trait(p, q, e=e): d = math.dist(p, q); n = ((p[1] - q[1]) / d * e / 2, (q[0] - p[0]) / d * e / 2); L.append((c, [(p[0] + n[0], p[1] + n[1]), (p[0] - n[0], p[1] - n[1]), (q[0] - n[0], q[1] - n[1]), (q[0] + n[0], q[1] + n[1])]))
    for w in (-1.25, 1.25):
        for k in range(12):
            a, b = k * math.pi / 6, (k + 1) * math.pi / 6; L.append((c, [(x + w * r + r * math.cos(a), y + r * math.sin(a)), (x + w * r + r * math.cos(b), y + r * math.sin(b)), (x + w * r + r * 0.86 * math.cos(b), y + r * 0.86 * math.sin(b)), (x + w * r + r * 0.86 * math.cos(a), y + r * 0.86 * math.sin(a))]))
    A, B, C, D = (x - 1.25 * r, y), (x - 0.15 * r, y - 0.05 * r), (x - 0.5 * r, y + 1.05 * r), (x + 0.85 * r, y + 1.1 * r)
    for p, q in ((A, B), (A, C), (B, C), (C, D), (B, D), (D, (x + 1.25 * r, y)), (D, (x + 0.75 * r, y + 1.5 * r)), ((x + 0.75 * r, y + 1.5 * r), (x + 1.1 * r, y + 1.55 * r)), (C, (x - 0.57 * r, y + 1.3 * r))): trait(p, q)
    trait((x - 0.8 * r, y + 1.33 * r), (x - 0.35 * r, y + 1.33 * r), e * 1.7)
    return L
def couloir(m, i):
    m.fond(0.05, 1.1, T("RezBleu")); m.fond(1.1, H, T("RezGris")); m.motifs(ligne(m, 1.1, 0.045, T("RezListel")) + ligne(m, 1.17, 0.016, T("RezOrange"))); m.motifs(usure(m, 1.1, 0.2, 0.95, "RezBleuOmb", i) + usure(m, 0.4, 1.4, 2.5, "RezGrisOmb", i + 5), d=0.0124)
def velos(m, i):
    m.fond(0.05, 1.25, T("RezOrange")); m.fond(1.25, H, T("RezCreme")); m.motifs(ligne(m, 1.25, 0.045, T("RezBleu")))
    L = []; n = max(1, round((m.b - m.a) / 0.75)); p = (m.b - m.a) / n
    for k in range(n): L += velo2(m.a + p * (k + 0.5), 1.98, 0.115, "RezBleu" if k % 3 else "RezOrange")
    m.motifs(L); m.motifs(usure(m, 0.6, 0.25, 1.1, "RezOrangeOmb", i), d=0.0124)
def poubelles(m, i):
    m.fond(1.6, H, T("RezGris")); m.carreaux(m.a, m.b, 0.05, 1.6, 0.2, lambda x, y: T("RezJaune") if y == 6 else T("RezBac") if y == 5 else T("RezNu") if (x * 13 + y * 7 + i * 3) % 53 == 0 else T("RezBlanc"), joint="RezJoint"); m.motifs(usure(m, 0.5, 1.8, 2.5, "RezGrisOmb", i))
def local(m, i):
    m.motifs([("RezMortier", [(m.a, 0.05), (m.b, 0.05), (m.b, H), (m.a, H)])], d=PAPIER); L = []; h, l = 0.225, 0.45
    for j in range(12):
        for k in range(-1, math.ceil((m.b - m.a) / l) + 1):
            x, y = m.a + (k + 0.5 * (j % 2)) * l + 0.006, j * h + 0.006; X, Y = x + l - 0.012, y + h - 0.012; c = x + l * (0.35 + 0.3 * abs(perlin(Vector((k * 1.3, j * 1.7, m.g)))))
            L += [(T("RezParpaing"), [(x, y), (c, y), (x, Y)]), (T("RezParpaing"), [(c, y), (c, Y), (x, Y)]), (T("RezParpaing"), [(c, y), (X, y), (X, Y)]), (T("RezParpaing"), [(c, y), (X, Y), (c, Y)])]
    m.motifs(L, 0.05); z, e = 1.5, 0.13; m.motifs(ligne(m, z, e, T("RezJaune")), d=0.0119); n = math.ceil((m.b - m.a) / 0.26) + 1
    m.motifs([("RezNoir", [(m.a + k * 0.26 - 0.13, z), (m.a + k * 0.26, z), (m.a + k * 0.26 + 0.13, z + e), (m.a + k * 0.26, z + e)]) for k in range(n)], z, z + e, d=0.0125)
PIECES = dict(couloir=couloir, velos=velos, poubelles=poubelles, local=local)
def murs_rez(o, piece, L):
    """Habille les murs d'une pièce : peinture et plinthe. Les passages restent libres."""
    for i, (v, fixe, vers, a, b, trous) in enumerate(L):
        m = Mur(o, v, fixe - vers * 0.003, vers, a, b, trous); PIECES[piece](m, i); f = sorted((fixe, fixe + vers * 0.022))
        for u, bas, w, _ in m.morceaux:
            if bas == 0: o.boite(*((f[0], u, 0, f[1], w, 0.09) if v else (u, f[0], 0, w, f[1], 0.09)), "RezPlinthe", 0)
