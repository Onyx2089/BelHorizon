"""Murs de l'appartement choisis par Arthur : papiers peints et peintures, à plat, nuancés au bruit de Perlin."""
from formes import *
PAPIER, MOTIF, DESSUS = 0.0105, 0.0111, 0.0117  # distances au mur, en mètres
def T(n): return trio(n)
def etoile(cx, cy, r, tour=0.3, k=0.45): return [(cx + r * (1 if i % 2 == 0 else k) * math.cos(tour + i * math.pi / 5), cy + r * (1 if i % 2 == 0 else k) * math.sin(tour + i * math.pi / 5)) for i in range(10)]

def coupe(P, x1, z1, x2, z2):
    """Garde la partie du polygone qui est dans le rectangle."""
    for k, v, s in ((0, x1, 1), (0, x2, -1), (1, z1, 1), (1, z2, -1)):
        R = []
        for a, b in zip(P, P[1:] + P[:1]):
            da, db = s * (a[k] - v), s * (b[k] - v)
            if da >= 0: R.append(a)
            if da * db < 0: t = da / (da - db); R.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
        P = R
        if len(P) < 3: return None
    Q = [p for i, p in enumerate(P) if math.dist(p, P[i - 1]) > 1e-5]
    return Q if len(Q) > 2 and abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(Q, Q[1:] + Q[:1]))) > 2e-6 else None

class Mur:
    def __init__(self, o, vertical, fixe, vers, debut, fin, trous=()):
        self.o, self.v, self.fixe, self.vers, self.a, self.b, self.g = o, vertical, fixe, vers, debut, fin, fixe * 7.3 + (31 if vertical else 0)
        self.morceaux, pos = [], debut
        for a, z, bas, haut in sorted(trous):
            self.morceaux += [(pos, 0, a, H), (a, haut, z, H)] + ([(a, 0, z, bas)] if bas > 0 else []); pos = z
        self.morceaux.append((pos, 0, fin, H)); self.morceaux = [m for m in self.morceaux if m[2] - m[0] > 0.005]
    def p(self, u, h, d): return Vector((self.fixe + self.vers * d, u, h) if self.v else (u, self.fixe + self.vers * d, h))
    def bouts(self, z1, z2):
        for a, b, c, d in self.morceaux:
            b, d = max(b, z1), min(d, z2)
            if d - b > 0.004: yield a, b, c, d
    def faces(self, L, d):
        """L : (matière, polygone). Une seule couche, tournée vers la pièce."""
        som, F = [], []
        for m, P in L:
            s = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])); bon = (s > 0) == ((self.vers > 0) == self.v)
            n = len(som); som += [self.p(u, h, d) for u, h in P]; k = tuple(range(n, n + len(P))); F.append((m, k if bon else k[::-1]))
        if F: maille(self.o, som, F)
    def nuance(self, u, h, tons, f=1.6, g=0.0, s=0.12): return ton(Vector((u, h, self.g + g)), tons, f, 0, s)
    def fond(self, z1, z2, tons, pas=0.3, d=PAPIER, f=1.6, g=0.0):
        L = []
        for a, b, c, e in self.bouts(z1, z2):
            nx, nz = max(1, round((c - a) / pas)), max(1, round((e - b) / pas))
            def q(i, j):
                u, h = a + (c - a) * i / nx, b + (e - b) * j / nz
                if 0 < i < nx: u += pas * 0.75 * perlin(Vector((u * 3.1, h * 3.1, self.g)))
                if 0 < j < nz: h += pas * 0.75 * perlin(Vector((u * 3.1, h * 3.1, self.g + 9)))
                return u, h
            for i in range(nx):
                for j in range(nz):
                    k = [q(i, j), q(i + 1, j), q(i + 1, j + 1), q(i, j + 1)]
                    for t in ((k[0], k[1], k[2]), (k[0], k[2], k[3])) if (i + j) % 2 else ((k[0], k[1], k[3]), (k[1], k[2], k[3])): L.append((self.nuance(sum(x[0] for x in t) / 3, sum(x[1] for x in t) / 3, tons, f, g), list(t)))
        self.faces(L, d)
    def motifs(self, L, z1=0.0, z2=H, d=MOTIF):
        """Un nom qui commence par + va juste devant les autres."""
        haut = [(m[1:], P) for m, P in L if isinstance(m, str) and m[0] == "+"]
        if haut: self.motifs([q for q in L if not (isinstance(q[0], str) and q[0][0] == "+")], z1, z2, d); return self.motifs(haut, z1, z2, d + 0.0003)
        B = list(self.bouts(z1, z2)); R = []
        for m, P in L:
            x1, x2, y1, y2 = min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P)
            for b in B:
                if x2 > b[0] and x1 < b[2] and y2 > b[1] and y1 < b[3]:
                    Q = coupe(list(P), *b)
                    if Q: R.append((m if isinstance(m, str) else self.nuance(Q[0][0], Q[0][1], m, 5, 2), Q))
        self.faces(R, d)
    def carreaux(self, a, b, z1, z2, taille, tons, d=0.0145, joint="JointClair"):
        L = []; self.motifs([(joint, [(a, z1), (b, z1), (b, z2), (a, z2)])], z1, z2, d); nx, nz = max(1, round((b - a) / taille)), max(1, round((z2 - z1) / taille)); w, h = (b - a) / nx, (z2 - z1) / nz
        for i in range(nx):
            for j in range(nz):
                x1, y1, x2, y2 = a + i * w + 0.004, z1 + j * h + 0.004, a + (i + 1) * w - 0.004, z1 + (j + 1) * h - 0.004; t = tons(i, j) if callable(tons) else tons
                L += [(self.nuance(x1 * 7, y1 * 7, t, 1.6), [(x1, y1), (x2, y1), (x2, y2)]), (self.nuance(x1 * 7 + 1, y2 * 7, t, 1.6), [(x1, y1), (x2, y2), (x1, y2)])]
        self.motifs(L, z1, z2, d + 0.0006)
    def decolle(self, u, l=0.2, h=0.27, z=H):
        """Coin de papier décollé en haut : le mur se voit dessous, le dos du papier retombe."""
        A, B, C = (u, z), (u + l, z), (u, z - abs(h)); dx, dy = B[0] - C[0], B[1] - C[1]; t = ((A[0] - C[0]) * dx + (A[1] - C[1]) * dy) / (dx * dx + dy * dy); P = (C[0] + dx * t, C[1] + dy * t); R = (2 * P[0] - A[0], 2 * P[1] - A[1])
        self.motifs([("BetonNu", [A, B, C])], 0, H, DESSUS); self.motifs([("DosPapier", [B, C, ((C[0] + R[0] * 4) / 5, (C[1] + R[1] * 4) / 5)]), ("DosPapierOmb", [C, B, (C[0] * .5 + B[0] * .5 + (R[0] - P[0]) * .12, C[1] * .5 + B[1] * .5 + (R[1] - P[1]) * .12)])][:1], 0, H, DESSUS + 0.0006)

# ---------- Motifs : listes de (couleurs, polygone) ----------
def tourne2(P, x, y, a=0.0, k=1.0, miroir=1): c, s = math.cos(a), math.sin(a); return [(x + k * (miroir * u * c - v * s), y + k * (miroir * u * s + v * c)) for u, v in P]
def feuille2(x, y, a, l, w, t1, t2):
    """Feuille pointue en deux moitiés, le long de sa nervure."""
    return [(t1, tourne2([(0, 0), (w * 0.8, l * 0.3), (w, l * 0.52), (w * 0.55, l * 0.8), (0, l)], x, y, a)), (t2, tourne2([(0, 0), (0, l), (-w * 0.55, l * 0.8), (-w, l * 0.52), (-w * 0.8, l * 0.3)], x, y, a))]
def tige2(P, e): return [[(a[0] - e, a[1]), (a[0] + e, a[1]), (b[0] + e, b[1]), (b[0] - e, b[1])] for a, b in zip(P, P[1:])]
def semis(m, px, py, f, decale=0.5):
    """Répète f(x, y, i, j) en quinconce."""
    L = []; i = math.floor(m.a / px) - 1
    while i * px < m.b + px:
        for j in range(-1, math.ceil(H / py) + 1): L += f(i * px, (j + decale * (i % 2)) * py, i, j)
        i += 1
    return L
def branche(x, y, i, j):
    s = 1 if (i + j) % 2 else -1; P = [(x + s * 0.045 * math.sin(k / 6 * 3.0), y + k * 0.095) for k in range(7)]; L = [("FeuilleMurOmb", q) for q in tige2(P, 0.0035)]
    for k in range(1, 6):
        l = 0.165 - 0.014 * k; clair = (k + i) % 3 == 0; t = (("FeuillePale", "FeuillePaleOmb") if clair else ("FeuilleMur", "FeuilleMurOmb"))
        for c in (-1, 1): L += feuille2(P[k][0], P[k][1] - (0.03 if c > 0 else 0), -c * (0.95 - 0.06 * k), l, l * 0.24, "+" + t[0], "+" + t[1])
    L += feuille2(*P[6], -s * 0.15, 0.12, 0.028, "FeuilleMurClr", "FeuilleMur")
    for a, b in ((0.17, 0.32), (0.2, 0.36), (0.155, 0.375)): L.append((("BaieMur", "BaieMurOmb", "BaieMurClr"), [(x - s * a + 0.014 * math.cos(q * math.pi / 3), y + b + 0.014 * math.sin(q * math.pi / 3)) for q in range(6)]))
    return L
def rose2(x, y, i, j):
    k = 1.0 if (i + j) % 2 else 0.78; clair = (i + 2 * j) % 3 == 0; t = ("PetalePale", "PetalePaleOmb") if clair else ("PetaleMur", "PetaleMurClr"); a0 = (i * 5 + j * 3) * 0.7; L = []
    for b in (0.7, 2.6, 4.4): L += feuille2(x, y, a0 + b, 0.115 * k, 0.024 * k, "FeuilleRose", "FeuilleRoseOmb")
    for q in range(5): L.append(("+" + t[q % 2], tourne2([(0, 0), (0.019, 0.028), (0.033, 0.048), (0.026, 0.064), (0.008, 0.07), (-0.008, 0.07), (-0.026, 0.064), (-0.033, 0.048), (-0.019, 0.028)], x, y, a0 + q * 2 * math.pi / 5, k)))
    L.append(("++BaieMur", [(x + 0.014 * k * math.cos(q * math.pi / 3), y + 0.014 * k * math.sin(q * math.pi / 3)) for q in range(6)])); bx, by = x + 0.02, y + 0.21
    return L + feuille2(bx, by, a0, 0.05, 0.011, "FeuilleRose", "FeuilleRoseOmb") + feuille2(bx, by, a0 + 2.2, 0.045, 0.011, "PetaleMur", "PetaleMurOmb")
def ciel(m):
    L = []; n = round((m.b - m.a) * 9)
    for k in range(n):
        x, y = m.a + (m.b - m.a) * ((k * 0.7549 + 0.3) % 1), 0.15 + 2.4 * ((k * 0.5698 + 0.1) % 1); q = k % 9
        if q == 4: r = 0.05; L.append(("EtoileMur", [(x + r * math.cos(b), y + r * math.sin(b)) for b in [0.9 + w * 0.42 for w in range(11)]] + [(x + 0.022 + r * 0.78 * math.cos(b), y + 0.014 + r * 0.78 * math.sin(b)) for b in [4.9 - w * 0.4 for w in range(10)]]))
        else: r = (0.042, 0.02, 0.028, 0.016)[k % 4]; L.append(("EtoileMur" if k % 3 else "EtoilePale", etoile(x, y, r, 0.31 + k * 0.4, 0.42 if r > 0.02 else 0.55)))
    for k in range(n * 2): x, y = m.a + (m.b - m.a) * ((k * 0.6180 + 0.15) % 1), 0.12 + 2.44 * ((k * 0.4142 + 0.4) % 1); r = 0.006; L.append(("EtoilePale", [(x - r, y), (x, y - r), (x + r, y), (x, y + r)]))
    return L
def rayures(m):
    L = []; i = math.floor(m.a / 0.17)
    while i * 0.17 < m.b + 0.17:
        x = i * 0.17
        for k in range(4): L.append((T("RayureMur"), [(x, k * 0.65), (x + 0.06, k * 0.65), (x + 0.06, k * 0.65 + 0.65), (x, k * 0.65 + 0.65)]))
        L += [("FiletMur", [(a, 0), (a + 0.005, 0), (a + 0.005, H), (a, H)]) for a in (x - 0.013, x + 0.068)]; i += 1
    return L

# ---------- Une pièce, un style ----------
def salon(m, i):
    m.fond(0.05, H, T("MurSauge")); m.motifs(semis(m, 0.46, 0.68, branche))
    if i == 0: m.decolle(m.a)
def entree(m, i):
    m.fond(0.05, H, T("MurCreme")); m.motifs(rayures(m))
    if i == 0: m.decolle(m.a)
def cuisine(m, i):
    m.fond(0.05, H, T("MurJaune"))
    for q, a, b in ((2, 0.1, 3.25), (0, 9.55, 11.9)):
        if i == q: m.carreaux(a, b, 0.9, 1.45, 0.137, lambda x, y: T("CarreauMurSauge") if (x + y) % 2 else T("CarreauMurCreme"))
def bain(m, i): m.fond(1.335, H, T("MurEau"))
def elias(m, i):
    m.fond(0.05, H, T("MurNuit")); m.motifs(ciel(m))
    if i == 3: m.decolle(m.a)
def helene(m, i):
    m.fond(0.05, H, T("MurRose")); m.motifs(semis(m, 0.3, 0.4, rose2))
    if i == 1: m.decolle(m.a)
MURS = {"salon": (salon, [(True, 4.1, 1, 5.5, 11.9, [(6, 7, 0, 2.2), (9.2, 10.6, 0, 2.2)]), (True, 8.9, -1, 5.5, 11.9, [(9.4, 10.4, 0, 2.2)]), (False, 5.5, 1, 4.1, 8.9, [(5.4, 7.6, 0, 2.2)]), (False, 11.9, -1, 4.1, 8.9, [(5.15, 7.85, 0.9, 2.2)])]),
    "entree": (entree, [(True, 4.1, 1, 3.1, 5.3, []), (True, 8.9, -1, 3.1, 5.3, [(3.9, 4.9, 0, 2.2)]), (False, 3.1, 1, 4.1, 8.9, [(5, 6, 0, 2.2), (7.6, 8.6, 0, 2.2)]), (False, 5.3, -1, 4.1, 8.9, [(5.4, 7.6, 0, 2.2)])]),
    "cuisine": (cuisine, [(True, 0.1, 1, 7.7, 11.9, [(9.15, 10.65, 0.9, 2.2)]), (False, 7.7, 1, 0.1, 3.9, []), (False, 11.9, -1, 0.1, 3.9, []), (True, 3.9, -1, 7.7, 11.9, [(9.2, 10.6, 0, 2.2)])]),
    "salle_de_bain": (bain, [(True, 9.1, 1, 3.1, 6.9, [(3.9, 4.9, 0, 2.2)]), (True, 12.9, -1, 3.1, 6.9, []), (False, 3.1, 1, 9.1, 12.9, []), (False, 6.9, -1, 9.1, 12.9, [])]),
    "chambre_elias": (elias, [(True, 0.1, 1, 3.1, 7.5, [(4.55, 6.05, 0.9, 2.2)]), (True, 3.9, -1, 3.1, 7.5, [(6, 7, 0, 2.2)]), (False, 3.1, 1, 0.1, 3.9, []), (False, 7.5, -1, 0.1, 3.9, [])]),
    "chambre_helene": (helene, [(True, 9.1, 1, 7.1, 11.9, [(9.4, 10.4, 0, 2.2)]), (True, 12.9, -1, 7.1, 11.9, []), (False, 7.1, 1, 9.1, 12.9, []), (False, 11.9, -1, 9.1, 12.9, [(10.35, 11.85, 0.9, 2.2)])])}
def murs(o, piece):
    """Habille les quatre murs d'une pièce. Chaque passage est laissé libre."""
    f, L = MURS[piece]
    for i, q in enumerate(L): pan(o, *q, joint=None); f(Mur(o, *q), i)
