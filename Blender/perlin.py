"""Formes au bruit de Perlin, toujours à facettes : tissus, coussins, poteries, feuilles."""
from outils import *
from mathutils import noise


def perlin(v): return noise.noise(v, noise_basis="PERLIN_ORIGINAL")
def lisse(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def ton(p, tons, f=3.0, g=0.0, seuil=0.14):
    """Couleur d'une facette : le bruit choisit dans tons (normal, sombre, clair). tons peut aussi être une fonction du centre."""
    if callable(tons): return tons(p)
    b = perlin(p * f + Vector((g, g * 1.7, 3.1))); return tons[2] if b > seuil else tons[1] if b < -seuil else tons[0]
def maille(o, som, faces):
    """faces : (matière, indices). Rendu à facettes."""
    bm = bmesh.new(); v = [bm.verts.new(p) for p in som]
    for m, f in faces:
        if m not in o.mats: o.mats.append(m)
        k = bm.faces.new([v[i] for i in f]); k.material_index = o.mats.index(m); k.smooth = False
    me = bpy.data.meshes.new("t"); bm.to_mesh(me); bm.free(); o.bm.from_mesh(me); bpy.data.meshes.remove(me)
def grille(o, P, nu, nv, tons, f=3.0, g=0.0, double=True, dos=None):
    """Nappe de points P(i, j). tons : liste, ou fonction (i, j, centre)."""
    som = [P(i, j) for i in range(nu + 1) for j in range(nv + 1)]; F = []
    for i in range(nu):
        for j in range(nv):
            a, b, c, d = i * (nv + 1) + j, (i + 1) * (nv + 1) + j, (i + 1) * (nv + 1) + j + 1, i * (nv + 1) + j + 1
            for t in (((a, b, c), (a, c, d)) if (i + j) % 2 else ((a, b, d), (b, c, d))):
                m = (som[t[0]] + som[t[1]] + som[t[2]]) / 3; F.append((tons(i, j, m) if callable(tons) else ton(m, tons, f, g), t))
    maille(o, som, F)
    if double:
        # L'envers est décalé d'un millimètre : sinon les deux côtés se battent à l'image.
        N = [Vector() for _ in som]
        for m, t in F:
            n = (som[t[1]] - som[t[0]]).cross(som[t[2]] - som[t[0]])
            for k in t: N[k] += n
        maille(o, [p - n.normalized() * 0.0012 for p, n in zip(som, N)], [(dos or m, t[::-1]) for m, t in F])
def boucle(o, pts, r, mat, n=4):
    N = len(pts); som = []
    for i, p in enumerate(pts):
        s = (pts[(i + 1) % N] - pts[i - 1]).normalized(); c = s.cross(Vector((0.13, 0.07, 1))).normalized(); a = s.cross(c)
        som += [p + (c * math.cos(q * 2 * math.pi / n) + a * math.sin(q * 2 * math.pi / n)) * r for q in range(n)]
    maille(o, som, [(mat, (i * n + k, i * n + (k + 1) % n, (i + 1) % N * n + (k + 1) % n, (i + 1) % N * n + k)) for i in range(N) for k in range(n)])

def mou(o, x1, y1, z1, x2, y2, z2, rad, tons, g, gonfle=(0, 0, 0), bosse=0.008, pli=0.0, creux=(), tourne=0, axe="Y", passepoil=None, pas=0.085, f=3.2):
    """Volume rembourré : bords ronds, faces gonflées, bosses et plis au bruit de Perlin."""
    h = Vector((x2 - x1, y2 - y1, z2 - z1)) / 2; c = Vector((x1 + x2, y1 + y2, z1 + z2)) / 2; R = Matrix.Rotation(math.radians(tourne), 3, axe)
    def pos(p):
        q = Vector([p[k] * h[k] for k in range(3)]); i = Vector([max(-(h[k] - rad), min(h[k] - rad, q[k])) for k in range(3)]); n = (q - i).normalized(); q = i + n * rad
        for k in range(3):
            a, b = p[(k + 1) % 3], p[(k + 2) % 3]; q[k] += p[k] * gonfle[k] * (1 - a * a) * (1 - b * b)
        w = c + q; e = Vector((g * 5.3, g * 2.9, g * 7.1))
        d = perlin(w * 4 + e) * bosse * 1.6 + perlin(w * 10 + e) * bosse * 0.6
        if pli: d -= pli * max(0, 1 - abs(perlin(Vector((w.x * 5, w.y * 5, w.z * 5)) + e * 2)) * 7) ** 2
        for (cx, cy, cz), ray, prof in creux: d -= prof * math.exp(-((w - Vector((cx, cy, cz))).length / ray) ** 2)
        return c + R @ (q + n * d)
    def coords(k):
        r = rad / h[k]; bord = [1 - r * s for s in ((0, 0.55))]; lim = bord[-1]; n = max(1, round(2 * lim * h[k] / pas)); return [-b for b in bord] + [-lim + 2 * lim * i / n for i in range(1, n)] + bord[::-1]
    K = [coords(k) for k in range(3)]; som, idx, F = [], {}, []
    def pt(p):
        cle = tuple(round(x, 5) for x in p)
        if cle not in idx: idx[cle] = len(som); som.append(pos(p))
        return idx[cle]
    for k in range(3):
        a, b = (k + 1) % 3, (k + 2) % 3
        for s in (-1, 1):
            def P(i, j): p = [0, 0, 0]; p[k], p[a], p[b] = s, K[a][i], K[b][j]; return pt(p)
            for i in range(len(K[a]) - 1):
                for j in range(len(K[b]) - 1):
                    q = (P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)); q = q if s > 0 else q[::-1]
                    for t in (((q[0], q[1], q[2]), (q[0], q[2], q[3])) if (i + j) % 2 else ((q[0], q[1], q[3]), (q[1], q[2], q[3]))):
                        F.append((ton((som[t[0]] + som[t[1]] + som[t[2]]) / 3, tons, f, g), t))
    maille(o, som, F)
    if passepoil:
        k, s, mat = passepoil; a, b = (k + 1) % 3, (k + 2) % 3; L = []
        for u, v in [(x, -1) for x in K[a][:-1]] + [(1, x) for x in K[b][:-1]] + [(x, 1) for x in K[a][:0:-1]] + [(-1, x) for x in K[b][:0:-1]]:
            p = [0, 0, 0]; p[k], p[a], p[b] = s, u, v; L.append(pos(p))
        boucle(o, L, 0.0065, mat)

def oreiller(o, place, w, h, ep, M, tons, g, liseré):
    n = 8; U = [math.sin((i / n * 2 - 1) * math.pi / 2) for i in range(n + 1)]; som, F = [], []
    def pt(u, v, s):
        x, y = u * w / 2 * (1 - 0.1 * (1 - v * v)), v * h / 2 * (1 - 0.1 * (1 - u * u)); e = max(0, (1 - u ** 4) * (1 - v ** 4)) ** 0.6
        z = s * ep / 2 * e * (1 + 0.5 * perlin(Vector((u * 1.6, v * 1.6, s * 2 + g)))) - 0.035 * math.exp(-(u / 0.35) ** 2) * lisse((v + 0.1) / 1.1) * e * s
        if abs(v - 1) < 0.01 or v > 0.5: y -= 0.025 * math.exp(-(u / 0.4) ** 2) * lisse((v - 0.3) / 0.7)
        return Vector(place) + M @ Vector((x, y, z))
    for s in (1, -1):
        d = len(som); som += [pt(u, v, s) for u in U for v in U]
        for i in range(n):
            for j in range(n):
                q = [d + i * (n + 1) + j, d + (i + 1) * (n + 1) + j, d + (i + 1) * (n + 1) + j + 1, d + i * (n + 1) + j + 1]; q = q if s > 0 else q[::-1]
                for t in (((q[0], q[1], q[2]), (q[0], q[2], q[3])) if (i + j) % 2 else ((q[0], q[1], q[3]), (q[1], q[2], q[3]))): F.append((ton((som[t[0]] + som[t[1]] + som[t[2]]) / 3, tons, 7, g), t))
    maille(o, som, F)
    boucle(o, [pt(u, -1, 1) for u in U[:-1]] + [pt(1, v, 1) for v in U[:-1]] + [pt(u, 1, 1) for u in U[:0:-1]] + [pt(-1, v, 1) for v in U[:0:-1]], 0.006, liseré)

def tourne(o, profil, tons, g, bosse, n, f=5):
    N = len(profil) - 1
    def P(i, j): a = 2 * math.pi * (i % n) / n + (j % 2) * math.pi / n; z, r = profil[j]; r *= 1 + bosse * perlin(Vector((math.cos(a) * 1.3, math.sin(a) * 1.3, z * 7 + g))); return Vector((r * math.cos(a), r * math.sin(a), z))
    som = [P(i, j) for i in range(n) for j in range(N + 1)]; F = []
    for i in range(n):
        for j in range(N):
            a, b, c, d = i * (N + 1) + j, (i + 1) % n * (N + 1) + j, (i + 1) % n * (N + 1) + j + 1, i * (N + 1) + j + 1
            for t in (((a, b, d), (b, c, d)) if j % 2 == 0 else ((a, b, c), (a, c, d))):
                m = (som[t[0]] + som[t[1]] + som[t[2]]) / 3; F.append((ton(m, tons, f, g), t))
    maille(o, som, F)
def feuille(o, base, sens, longueur, large, chute, tons, g):
    """Feuille pliée sur sa nervure, qui retombe, bord ondulé."""
    nt, ns = 5, 2; sens = sens.normalized(); cote = Vector((-sens.y, sens.x, 0)).normalized(); axe = [Vector(base)]; d = sens.copy()
    for i in range(nt): d = (d + Vector((0, 0, -chute / nt)) + cote * 0.08 * perlin(Vector((i * 0.4, g, 1)))).normalized(); axe.append(axe[-1] + d * longueur / nt)
    def P(i, j):
        t, s = i / nt, j / ns * 2 - 1; w = large * math.sin(math.pi * min(1, t * 0.92 + 0.06) ** 0.72) ** 0.9 if i < nt else 0.0004; a = axe[min(i + 1, nt)] - axe[max(i - 1, 0)]; n = cote.cross(a).normalized(); n = n if n.z > 0 else -n
        return axe[i] + cote * s * w + n * (abs(s) * w * 0.42 + large * 0.45 * perlin(Vector((t * 3.2, s * 1.4, g * 1.9))) * abs(s))
    grille(o, P, nt, ns, lambda i, j, m: ton(m, tons, 9, g, 0.17) if i < nt * 0.8 else tons[1])
    o.tube([p + Vector((0, 0, 0.0015)) for p in axe[:-1]], 0.0022, tons[0], 4)


def courbe(pts, pas):
    """Courbe douce qui passe par tous les points."""
    pts = [Vector(p) for p in pts]; r = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]; k = (p2 - p1).length * 0.6; n = max(2, math.ceil((p2 - p1).length / pas))
        t1, t2 = (p2 - p0).normalized() * k, (p3 - p1).normalized() * k
        for j in range(n): t = j / n; r.append(p1 * (2 * t**3 - 3 * t**2 + 1) + t1 * (t**3 - 2 * t**2 + t) + p2 * (-2 * t**3 + 3 * t**2) + t2 * (t**3 - t**2))
    return r + [pts[-1]]


def cable(o, brut, libre, rubans):
    """Câble orange qui serpente au sol. libre(p) : de 0 à 1, combien il peut s'écarter à cet endroit. rubans : places sur le trajet, de 0 à 1."""
    pts, axe = courbe(brut, 0.055), []
    for i, p in enumerate(pts):
        s = pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]; c = Vector((-s.y, s.x, 0)); w = libre(p) if p.z < 0.06 else 0
        axe.append(p + (c.normalized() * (0.075 * perlin(p * 2.3) + 0.03 * perlin(p * 6 + Vector((0, 0, 5)))) * w if c.length > 1e-6 else Vector()))
        axe[-1].z = max(axe[-1].z, 0.02)
    n, som, F, c = 6, [], [], None
    for i, p in enumerate(axe):
        s = (axe[min(i + 1, len(axe) - 1)] - axe[max(i - 1, 0)]).normalized(); c = s.orthogonal().normalized() if c is None else (c - s * c.dot(s)).normalized(); d = s.cross(c); e = 0.0145 * (1 + 0.1 * perlin(p * 21))
        som += [p + (c * math.cos(k * 2 * math.pi / n) + d * math.sin(k * 2 * math.pi / n)) * e for k in range(n)]
    for i in range(len(axe) - 1):
        m = "CableSombre" if perlin(axe[i] * 4.1) < -0.16 else "CableOrange"
        for k in range(n): F.append((m, (i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k)))
    maille(o, som, F + [("CableOrange", tuple(range(n))[::-1]), ("CableOrange", tuple(range(len(som) - n, len(som))))])
    # Morceaux de ruban qui le tiennent au sol
    for g, t in enumerate(rubans):
        i = min(int(t * len(axe)), len(axe) - 3); p = axe[i]; s = axe[i + 2] - axe[i - 2]; s.z = 0; s.normalize(); s = Matrix.Rotation(0.5 * perlin(Vector((g * 1.7, 2, 5))), 3, "Z") @ s; c = Vector((-s.y, s.x, 0))
        prof = [(-0.085, 0.0095), (-0.05, 0.011), (-0.024, 0.017), (-0.012, 0.0385), (0.012, 0.0385), (0.024, 0.017), (0.05, 0.011), (0.085, 0.0095)]
        def P(i, j):
            d, z = prof[i]; u = j / 3 * 2 - 1; q = p + c * (d + 0.006 * perlin(Vector((u * 2, d * 9, g)))) + s * (u * 0.027 + 0.004 * perlin(Vector((d * 40, u, g))))
            q.z = z + 0.003 * max(0, perlin(Vector((d * 60, u * 2, g + 0.5)))) + (0.008 if i == 7 and j == 3 else 0); return q
        grille(o, P, 7, 3, ("Ruban", "Ruban", "RubanClair"), 25, g)
