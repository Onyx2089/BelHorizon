"""Formes communes aux objets refaits : volumes, papiers, bois, livres. Toujours à facettes."""
from perlin import *
from main import ecrit, plan, traits


def trio(nom):
    """La couleur, sa version sombre et sa version claire (couleurs.txt)."""
    return (nom, nom + "Omb", nom + "Clr")
def volume(o, bas, haut, mat, cotes=None, dessus=None):
    """Volume entre deux contours qui ont autant de points."""
    n = len(bas); som = [Vector(p) for p in bas] + [Vector(p) for p in haut]; c = sum(som, Vector()) / len(som); F = [(cotes or mat, (k, (k + 1) % n, n + (k + 1) % n, n + k)) for k in range(n)] + [(mat, tuple(range(n))[::-1]), (dessus or mat, tuple(range(n, 2 * n)))]
    r = []
    for m, f in F:
        a = (som[f[1]] - som[f[0]]).cross(som[f[2]] - som[f[1]]); r.append((m, f if a.dot(sum((som[i] for i in f), Vector()) / len(f) - c) > 0 else f[::-1]))
    maille(o, som, r)
def rect(x1, y1, x2, y2, z): return [(x1, y1, z), (x2, y1, z), (x2, y2, z), (x1, y2, z)]
def touche(o, x, y, z, l, p, h, mat, g=0, n=4):
    """Touche de clavier : plus étroite en haut, un peu de travers."""
    a = 0.05 * perlin(Vector((x * 31, y * 37, g))); e = 0.0035; dz = 0.0018 * perlin(Vector((x * 45, y * 45, g + 2)))
    if n == 4: b, t = rect(-l / 2, -p / 2, l / 2, p / 2, 0), rect(-l / 2 + e, -p / 2 + e, l / 2 - e, p / 2 - e * 0.6, h)
    else: b, t = [[(l / 2 * k * math.cos(2 * math.pi * i / n), p / 2 * k * math.sin(2 * math.pi * i / n), zz) for i in range(n)] for k, zz in ((1, 0), (0.82, h))]
    M = Matrix.Translation((x, y, z + dz)) @ Matrix.Rotation(a, 4, "Z"); volume(o, [M @ Vector(q) for q in b], [M @ Vector(q) for q in t], mat)
def anneaux(o, rs, mats, ferme=True):
    """Bandes entre des contours successifs (même nombre de points)."""
    n = len(rs[0]); som = [Vector(p) for r in rs for p in r]; F = [(mats[a], (a * n + k, a * n + (k + 1) % n, (a + 1) * n + (k + 1) % n, (a + 1) * n + k)) for a in range(len(rs) - 1) for k in range(n)]
    maille(o, som, F)
def octo(x1, z1, x2, z2, y, c): return [(x1 + c, y, z1), (x2 - c, y, z1), (x2, y, z1 + c), (x2, y, z2 - c), (x2 - c, y, z2), (x1 + c, y, z2), (x1, y, z2 - c), (x1, y, z1 + c)]
def papier(o, place, l, h, mats, nu=6, nv=6, g=0, d=0.0, double=True):
    """Feuille posée sur place(u, v, d) ; d : écart devant le support."""
    grille(o, lambda i, j: place(-l / 2 + l * i / nu, -h / 2 + h * j / nv, d), nu, nv, mats, 14, g, double=double)
def crayon(o, a, b, r, mat, gomme=False):
    a, b = Vector(a), Vector(b); d = b - a; L = d.length; s = d.normalized(); c = s.orthogonal().normalized(); e = s.cross(c)
    def cercle(t, k): return [a + s * t + (c * math.cos(q * math.pi / 3) + e * math.sin(q * math.pi / 3)) * r * k for q in range(6)]
    volume(o, cercle(0, 1), cercle(L - 0.022, 1), mat); volume(o, cercle(L - 0.022, 1), cercle(L - 0.007, 0.36), "CrayonBois"); volume(o, cercle(L - 0.007, 0.36), cercle(L, 0.05), mat)
    if gomme: volume(o, cercle(-0.006, 1.08), cercle(0.006, 1.08), "Etain"); volume(o, cercle(-0.018, 0.95), cercle(-0.006, 1), "Gomme")
def vis(o, x, y, z, r=0.007): o.rond(x, z, y - 0.003, y, r * 0.8, r, "MetalFonce", 7, "Y"); o.boite(x - r * 0.7, y - 0.0036, z - 0.001, x + r * 0.7, y - 0.0028, z + 0.001, "PlastiqueNoir", 0, 30, "Y")
def veines(mats, axe, g, f=2.2, serre=24, seuil=0.13):
    """Couleur de bois : taches étirées dans le sens de la planche."""
    def c(p): q = Vector([p[k] * (f if k == axe else serre) for k in range(3)]) + Vector((g * 3.1, g * 1.3, g)); b = perlin(q) + 0.45 * perlin(p * 5 + Vector((g, 0, 0))); return mats[2] if b > seuil else mats[1] if b < -seuil else mats[0]
    return c
def planche(o, x1, y1, z1, x2, y2, z2, nom="BoisClair", g=0, rad=0.005, pas=0.2, bosse=0.0012, tourne_=0, axe="Y"):
    """Planche usée : bords cassés, surface un peu creusée, veines à facettes."""
    d = (x2 - x1, y2 - y1, z2 - z1); mou(o, x1, y1, z1, x2, y2, z2, min(rad, min(d) * 0.4), veines(trio(nom), d.index(max(d)), g), g, bosse=bosse, pas=pas, tourne=tourne_, axe=axe)
def fusion(o, d, x=0, y=0, z=0):
    for w in d.bm.verts: w.co += Vector((x, y, z))
    me = bpy.data.meshes.new("t"); d.bm.to_mesh(me); bm = bmesh.new(); bm.from_mesh(me)
    for m in d.mats:
        if m not in o.mats: o.mats.append(m)
    idx = [o.mats.index(m) for m in d.mats]
    for f in bm.faces: f.material_index = idx[f.material_index]
    bm.to_mesh(me); bm.free(); o.bm.from_mesh(me)
def cahier(o, x, y, z, l, p, h, t, mats, g, corne=0.012, elastique=None):
    """Cahier usé : pages un peu gonflées, couverture qui rebique."""
    M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(t), 4, "Z"); e = 0.003
    def pages(k, zz): return [M @ Vector((a * (l / 2 - k) + 0.002 * perlin(Vector((a, b * 3, g + zz * 90))), b * (p / 2 - k) + 0.002 * perlin(Vector((a * 3, b, g + zz * 90))), zz)) for a, b in ((-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1))]
    n = 4
    for i in range(n): volume(o, pages(0.007 + 0.002 * (i % 2), e + (h - 2 * e) * i / n), pages(0.006 + 0.002 * (i % 2), e + (h - 2 * e) * (i + 0.92) / n), "Papier" if i % 2 else "PapierOmbre")
    def couv(haut):
        def P(i, j):
            u, v = i / 7 * 2 - 1, j / 5 * 2 - 1; c = lisse((u * 0.7 + (-v) * 0.6 - 0.55) / 0.75) if haut else 0; return M @ Vector((u * l / 2 - 0.008 * c, v * p / 2 + 0.006 * c, (h - 0.0005 if haut else 0.002) + corne * c + (0.0018 * perlin(Vector((u * 2, v * 2, g))) if haut else 0)))
        return P
    grille(o, couv(True), 7, 5, mats, 16, g); grille(o, couv(False), 7, 5, mats, 16, g)
    volume(o, [M @ Vector(q) for q in rect(-l / 2 - 0.003, -p / 2, -l / 2 + 0.012, p / 2, 0.0005)], [M @ Vector(q) for q in rect(-l / 2 - 0.002, -p / 2, -l / 2 + 0.013, p / 2, h + 0.0012)], mats[1])
    if elastique:
        for a, b in (((l * 0.3, -p / 2 - 0.002), (l * 0.3 + 0.007, p / 2 + 0.002)),): volume(o, [M @ Vector(q) for q in rect(*a, *b, 0.0)], [M @ Vector(q) for q in rect(*a, *b, h + 0.003)], elastique)
    return M
