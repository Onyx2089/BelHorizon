"""Objets de la chambre d'Elias choisis par Arthur sur photos. Toujours à facettes, au bruit de Perlin. Les images sont à plat."""
from cuisine_objets import *
from tampon_helene import TAILLE, encrer


TR = lambda x, y, z=0, a=0, axe="Z": Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(a), 4, axe)
R4 = lambda x1, y1, x2, y2: [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]
def etoile(cx, cy, r, tour=0.3, k=0.45): return [(cx + r * (1 if i % 2 == 0 else k) * math.cos(tour + i * math.pi / 5), cy + r * (1 if i % 2 == 0 else k) * math.sin(tour + i * math.pi / 5)) for i in range(10)]

def couette(o, coul, y1, y2, z, g, tombe, nu=26, nv=20, ep=0.0):
    """Couette qui retombe des deux côtés et au pied, avec des plis."""
    def P(i, j):
        u, y = (i / nu * 2 - 1), y1 + (y2 - y1) * j / nv; s = u * 0.80; b = 0.6; w = abs(s); bord = max(0, w - b)
        r = min(bord, 0.03); x = math.copysign(min(w, b) + r * 0.6 + ep * 0.4, s); zz = z - r * 0.35 - max(0, bord - 0.03); m = lisse(min(1, (b - w) / 0.12)) if w < b else 0
        calme = 1 - 0.85 * math.exp(-(((s - 0.17) / 0.28) ** 2 + ((y + 0.03) / 0.2) ** 2))
        zz += (0.016 * perlin(Vector((s * 4, y * 3.2, g))) + 0.01 * perlin(Vector((s * 9, y * 8, g + 4))) - 0.006) * m * calme
        if bord > 0.03: x += math.copysign(max(-0.012, min(0.008, 0.018 * perlin(Vector((y * 6, zz * 3, g + 7))))), s); zz = max(zz, tombe + 0.022 * perlin(Vector((y * 3.5, s, g + 2))))
        if j == 0: zz = min(zz, tombe + 0.03)
        if j == 1: zz = min(zz, z - 0.008)
        return Vector((max(-0.638, min(0.638, x)), y + 0.008 * perlin(Vector((s * 5, y * 4, g + 9))), zz))
    grille(o, P, nu, nv, coul)
def lit(o):
    # Lit-coffre peint, deux tiroirs, couette de nuit étoilée
    o.boite(-0.6, -1.05, 0, 0.6, 1.05, 0.05, "BoisFonce", 0); c = lambda p: "BoisClair" if perlin(p * 16 + Vector((2, 0, 1))) > 0.42 else ton(p, ("PapierJauni", "PapierOmbre", "Papier"), 6, 2)
    mou(o, -0.605, -1.07, 0.045, 0.605, 1.07, 0.3, 0.008, c, 3, bosse=0.002, pas=0.13)
    for y in (-0.52, 0.52): mou(o, 0.598, y - 0.49, 0.075, 0.622, y + 0.49, 0.275, 0.007, lambda p: ton(p, trio("BleuEmail"), 6, 3), 6, bosse=0.0015, pas=0.14); [o.rond(0.62, yy, 0.17, 0.19, 0.016, 0.016, "OrangeEmail", 7) for yy in (y - 0.2, y + 0.2)]
    mou(o, -0.6, -1.03, 0.28, 0.6, 1.05, 0.44, 0.04, trio("DrapBlanc"), 3, bosse=0.006, pas=0.16); n = lambda i, j, m: ton(m, ("CouetteBleue", "TapisFond", "PhotoBleue"), 5, 3, 0.18); couette(o, n, -1.06, 0.42, 0.492, 6, 0.31)
    H = random.Random(5)
    for k in range(26):
        x, y = H.uniform(-0.56, 0.56), H.uniform(-1.0, 0.2); r = H.choice((0.02, 0.028, 0.04))
        if (x - 0.17) ** 2 / 0.09 + (y + 0.03) ** 2 / 0.05 < 1: continue
        t = etoile(x, y, r, H.uniform(0, 1)); m = H.choice(("NoteJaune", "NoteJaune", "CremeEmail")); d = Objet("t"); maille(d, [Vector((x, y, 0.5))] + [Vector((a, b, 0.5)) for a, b in t], [(m, (0, q + 1, (q + 1) % 10 + 1)) for q in range(10)])
        for w in d.bm.verts: w.co.z = 0.4925 + 0.0045 + (0.016 * perlin(Vector((w.co.x * 4, w.co.y * 3.2, 6))) + 0.01 * perlin(Vector((w.co.x * 9, w.co.y * 8, 10))) - 0.006) * lisse(min(1, max(0, (0.6 - abs(w.co.x)) / 0.12)))
        fusion(o, d)
    mou(o, -0.632, 0.24, 0.4, 0.632, 0.45, 0.506, 0.028, ("ManteauOcre", "Coussin", "ManteauOcreClr"), 5, bosse=0.008, pli=0.004, pas=0.09)
    oreiller(o, (-0.03, 0.78, 0.5), 0.84, 0.44, 0.165, Matrix.Rotation(0.05, 3, "Z"), ("CouetteBleueClair", "CouetteBleue", "CouetteBleueClair"), 5, "BleuSombre")
    # Pull vert plié
    d = Objet("t"); t = trio("ManteauVert"); mou(d, -0.17, -0.13, 0, 0.17, 0.13, 0.034, 0.014, t, 3, gonfle=(0, 0, 0.005), bosse=0.006, pli=0.004, pas=0.05)
    for s in (-1, 1): mou(d, s * 0.085 - 0.045, -0.115, 0.026, s * 0.085 + 0.045, 0.09, 0.047, 0.009, t, 5 + s, bosse=0.004, pli=0.003, pas=0.05, tourne=s * 9, axe="Z")
    boucle(d, [Vector((0.055 * math.cos(k * math.pi / 5), 0.115 + 0.016 * math.sin(k * math.pi / 5), 0.047)) for k in range(10)], 0.007, "ManteauVertOmb", 5); pose_(o, d, TR(-0.27, -0.42, 0.498, 14))

def carte_(d, M, l, h, fond, motif, g):
    """Carte d'anniversaire : motif à plat, au centre."""
    p = Objet("p"); masse(p, [(-l / 2, -h / 2), (l / 2, -h / 2), (l / 2, h / 2), (-l / 2, h / 2)], lambda q: ton(Vector((q.x, q.y, g)), fond, 20, g), 0, 0.03, g); k = h / 0.11
    if motif == 0:  # gâteau
        masse(p, [(-0.024 * k, -0.03 * k), (0.024 * k, -0.03 * k), (0.022 * k, 0), (-0.022 * k, 0)], lambda q: "CouetteRose", 0.001, 0.02); masse(p, [(-0.024 * k, -0.008 * k), (0.024 * k, -0.008 * k), (0.022 * k, 0.003 * k), (-0.022 * k, 0.003 * k)], lambda q: "PhotoBlanc", 0.002, 0.02)
        for x in (-0.012, 0, 0.012): trait(p, [(x * k, 0.004 * k), (x * k, 0.016 * k)], 0.0014 * k, "OrangeEmail", 0.002); masse(p, courbef([(x * k - 0.003 * k, 0.021 * k), (x * k, 0.017 * k), (x * k + 0.003 * k, 0.021 * k), (x * k, 0.029 * k)], 2), lambda q: "PhotoLueur1", 0.002, 0.02)
    elif motif == 1: masse(p, etoile(0, 0, 0.032 * k), lambda q: "NoteJaune" if q.x < 0.004 else "ManteauOcre", 0.001, 0.014)
    elif motif == 2:  # ballon
        masse(p, courbef([(0.018 * k * math.cos(a * math.pi / 4), 0.012 * k + 0.022 * k * math.sin(a * math.pi / 4)) for a in range(8)], 2), lambda q: "RougeEmail" if q.x < 0.003 else "RougeEmailOmb", 0.001, 0.012); trait(p, [(0, -0.011 * k), (0.004 * k, -0.024 * k), (-0.002 * k, -0.038 * k)], 0.0008 * k, "Encre", 0.001)
    elif motif == 3:  # coeur
        masse(p, courbef([(0, -0.028 * k), (0.026 * k, 0.002 * k), (0.022 * k, 0.021 * k), (0.008 * k, 0.022 * k), (0, 0.012 * k), (-0.008 * k, 0.022 * k), (-0.022 * k, 0.021 * k), (-0.026 * k, 0.002 * k)], 2), lambda q: "OrangeEmail" if q.x < 0 else "OrangeSombre", 0.001, 0.014)
    else:  # fusée
        masse(p, courbef([(0, 0.034 * k), (0.011 * k, 0.012 * k), (0.01 * k, -0.018 * k), (-0.01 * k, -0.018 * k), (-0.011 * k, 0.012 * k)], 2), lambda q: "PhotoBlanc" if q.x < 0.002 else "PapierOmbre", 0.002, 0.012); masse(p, [(-0.02 * k, -0.024 * k), (0.02 * k, -0.024 * k), (0.009 * k, 0), (-0.009 * k, 0)], lambda q: "RougeEmail", 0.001, 0.02); masse(p, [(-0.007 * k, -0.02 * k), (0.007 * k, -0.02 * k), (0, -0.038 * k)], lambda q: "PhotoLueur1", 0.001, 0.02)
    q = Objet("q"); aplatir(q, p, lambda w: (w.x, w.y, w.z), lambda w: Vector((w.x, w.y, 0.0014))); q.boite(-l / 2, -h / 2, 0, l / 2, h / 2, 0.0011, fond[0], 0); pose_(d, q, M)
FONDS = (("Papier", "PapierOmbre", "Papier"), ("CouetteRoseClair",) * 3, ("CouetteBleueClair",) * 3, ("Poire", "Poire", "PoireClaire"), ("CremeEmail", "PapierJauni", "CremeEmail"), ("AfficheOrange", "AfficheOrange", "AfficheOrangeClr"))
def enveloppe(d, M, l, h, g):
    """Enveloppe fermée, timbre, jamais ouverte."""
    p = Objet("p"); masse(p, [(-l / 2, -h / 2), (l / 2, -h / 2), (l / 2, h / 2), (-l / 2, h / 2)], lambda q: ton(Vector((q.x, q.y, g)), ("PapierJauni", "PapierOmbre", "Papier"), 16, g), 0, 0.035, g)
    trait(p, [(-l / 2 + 0.003, h / 2 - 0.003), (0, -0.006), (l / 2 - 0.003, h / 2 - 0.003)], 0.0009, "PapierOmbreOmb" if "PapierOmbreOmb" in matieres else "CartonSombre", 0.001); masse(p, courbef([(0.0085 * math.cos(k * math.pi / 4), -0.006 + 0.0085 * math.sin(k * math.pi / 4)) for k in range(8)], 1), lambda q: "RougeEmail", 0.002, 0.006)
    q = Objet("q"); aplatir(q, p, lambda w: (w.x, w.y, w.z), lambda w: Vector((w.x, w.y, 0.0026))); q.boite(-l / 2, -h / 2, 0, l / 2, h / 2, 0.0023, "PapierJauni", 0); pose_(d, q, M)
def lettres(o):
    # Paquet d'enveloppes ficelé, couvercle ouvert, cartes en éventail
    H = random.Random(3); z = 0.003
    for i in range(8): enveloppe(o, TR(-0.06 + H.uniform(-0.006, 0.006), 0.02 + H.uniform(-0.005, 0.005), z, H.uniform(-5, 5)), 0.2, 0.135, i); z += 0.0095
    for a, b in (((-0.171, 0.02), (0.051, 0.02)), ((-0.06, -0.059), (-0.06, 0.099))): K = [(*a, 0.004), (*a, z - 0.004), (*b, z - 0.004), (*b, 0.004)]; o.tube(K, 0.0024, "FilRouge", 4)
    for s in (-1, 1): boucle(o, [Vector((-0.06 + s * (0.018 + 0.016 * math.cos(k * math.pi / 4)), 0.02 + 0.011 * math.sin(k * math.pi / 4) + s * 0.004, z + 0.002 + 0.004 * (k % 2))) for k in range(8)], 0.0021, "FilRouge", 4); o.tube([(-0.06, 0.02, z), (-0.06 + s * 0.02, 0.0, z + 0.001), (-0.06 + s * 0.032, -0.022, z - 0.003)], 0.0021, "FilRouge", 4)
    for i in range(6): carteposee(o, i)
def carteposee(o, i):
    """Carte de l'éventail. La dernière, dessus, est à part : Elias la prend en main pour la lire."""
    a = -34 + i * 12; carte_(o, TR(0.18 + 0.0002 * i, -0.13, 0.004 + i * 0.0017, -a) @ Matrix.Translation((0, 0.085, 0)), 0.1, 0.14, FONDS[(i * 5) % 6], i % 5, i + 3)
    encrer(o, lambda u, v: TR(0.18 + 0.0002 * i, -0.13, 0.004 + i * 0.0017, -a) @ Vector((0.028 + u, 0.085 - 0.048 + v, 0.0018)), tour=8, g=3 + (i - 6) * 7)

def armoire(o):
    # Bois clair, portes à cadre, poignées de laiton, autocollants
    nom, por = "BoisClair", lambda g: veines(trio("BoisClair"), 2, g, 1.2, 30, 0.34)
    corps = veines(trio("BoisFonce"), 2, 2)
    mou(o, -0.61, -0.322, 0.06, 0.61, 0.345, 1.955, 0.008, corps, 2, bosse=0.0025, pas=0.17)
    planche(o, -0.6, -0.31, 0, 0.6, 0.33, 0.07, "BoisFonce", 3, 0.004, 0.2)
    planche(o, -0.625, -0.345, 1.945, 0.625, 0.35, 2.0, nom, 5, 0.012, 0.14, 0.003)
    for s, a, b in ((-1, -0.6, -0.004), (1, 0.004, 0.6)):
        mou(o, a, -0.336, 0.095, b, -0.318, 1.93, 0.004, por(3 + s), 3 + s, bosse=0.0015, pas=0.13); e = 0.075
        for x1, x2, z1, z2 in ((a + 0.004, a + e, 0.1, 1.925), (b - e, b - 0.004, 0.1, 1.925), (a + e, b - e, 0.1, 0.18), (a + e, b - e, 0.66, 0.73), (a + e, b - e, 1.845, 1.925)): mou(o, x1, -0.35, z1, x2, -0.33, z2, 0.006, por(6 + s), 6, bosse=0.0012, pas=0.13)
        x = b - 0.036 if s < 0 else a + 0.036
        o.tube(courbe([(x, -0.35, 1.0), (x, -0.362, 1.015), (x, -0.362, 1.115), (x, -0.35, 1.13)], 0.02), 0.0055, "Laiton", 6)
    M = lambda q: Vector((q.x, -0.3385, q.y)); d = Objet("t")
    # vieux autocollants
    masse(d, courbef([(0.2 + 0.052 * math.cos(k * math.pi / 5), 1.42 + 0.052 * math.sin(k * math.pi / 5)) for k in range(10)], 2), lambda p: ton(Vector((p.x, p.y, 1)), ("AfficheOrange", "OrangeSombre", "AfficheOrangeClr"), 20, 1), 0, 0.02, 1); masse(d, [(0.2 + 0.083 * math.cos(t) * c - 0.018 * math.sin(t) * k, 1.42 + 0.03 * math.cos(t) * c + 0.012 * math.sin(t)) for t in [2 * math.pi * i / 14 for i in range(14)] for c, k in ((1, 0),)], lambda p: "CremeEmail", 0.001, 0.02)
    masse(d, etoile(0.36, 1.31, 0.042), lambda p: "NoteJaune", 0, 0.018); masse(d, etoile(0.28, 1.27, 0.024, 0.8), lambda p: "CremeEmail", 0, 0.018)
    aplatir(o, d, lambda w: (w.x, w.y, w.z), M)

def rideaux_(o):
    o.tube([(-1.0, -0.17, 2.36), (1.0, -0.17, 2.36)], 0.012, "BoisFonce", 8)
    for s in (-1, 1): mou(o, s * 1.015 - 0.024, -0.194, 2.336, s * 1.015 + 0.024, -0.146, 2.384, 0.016, trio("BoisFonce"), 2, bosse=0.002, pas=0.03); o.tube([(s * 0.9, 0, 2.36), (s * 0.9, -0.17, 2.36)], 0.008, "BoisFonce", 5)
    nu, nv = 24, 16
    for s in (-1, 1):
        g = 5 + 3 * s
        def P(i, j):
            u, t = i / nu, j / nv; z = 2.34 - 1.41 * t; serre = 0; l = (0.335 + 0.03 * lisse(t)) * (1 - 0.6 * serre); ph = (u * 4.4 + 0.5 * perlin(Vector((u * 3, z * 0.8, g))) * lisse(t * 3)) * 2 * math.pi; a = (0.026 + 0.012 * perlin(Vector((u * 2, z * 1.3, g + 5)))) * (1 - 0.45 * serre)
            return Vector((s * (0.965 - u * l - 0.01 * perlin(Vector((z * 2, u * 2, g + 2)))), min(-0.115, -0.165 + math.cos(ph) * a + 0.01 * perlin(Vector((u * 4, z * 3.5, g + 8)))), z + (0.012 * perlin(Vector((u * 5, 1, g))) if j == nv else 0)))
        def c(i, j, m):
            k = (m.y + 0.165) / 0.026 + 0.7 * perlin(m * 6)
            return ("ManteauOcre" if k < 0.3 else "ManteauOcreOmb") if j in (nv - 2, nv - 4) else "TapisFond" if k > 0.55 or j == nv - 1 else "CouetteBleueClair" if k < -0.75 else "CouetteBleue"
        grille(o, P, nu, nv, c)
        # étoiles cousues
        for q, (i, j) in enumerate(((5, 5), (13, 8), (19, 4), (9, 11), (17, 12))): p = P(i, j) + Vector((0, -0.016, 0)); poly_ = etoile(0, 0, 0.026, q); maille(o, [p] + [p + Vector((a, -0.001, b)) for a, b in poly_], [("NoteJaune", (0, k + 1, (k + 1) % 10 + 1)) for k in range(10)])
        for k in range(7): x = s * (0.955 - 0.31 * k / 6); boucle(o, [Vector((x, -0.17 + 0.021 * math.cos(q * math.pi / 4), 2.352 + 0.021 * math.sin(q * math.pi / 4))) for q in range(8)], 0.0035, "BoisClair", 5)
def rondf(cx, cy, rx, ry=None, n=10, t=0.0, k=2): ry = ry or rx; return courbef([(cx + rx * math.cos(t + 2 * math.pi * i / n), cy + ry * math.sin(t + 2 * math.pi * i / n)) for i in range(n)], k)
def fo(o, pts, L, h, pas, g=0, f=14, seuil=0.14):
    """Forme aux nuances de Perlin. L : une couleur, ou (normal, sombre, clair)."""
    L = (L,) * 3 if isinstance(L, str) else L; masse(o, pts, lambda p: ton(Vector((p.x, p.y, g)), L, f, g, seuil), h, pas, g)
def affiche(o, dessin, l, h, mur=True):
    """Dessin à plat, d'une seule couche. mur : vu depuis -Y ; sinon posé, vu du dessus."""
    d = Objet("d"); dessin(d, l / 2, h / 2); aplatir(o, d, lambda p: (p.x, p.y, p.z), (lambda q: Vector((q.x, -0.0045, q.y))) if mur else (lambda q: Vector((q.x, q.y, 0.0024))))
    if mur: o.boite(-l / 2 + 0.001, -0.004, -h / 2 + 0.001, l / 2 - 0.001, 0, h / 2 - 0.001, "PapierOmbre", 0)
    else: o.boite(-l / 2 + 0.001, -h / 2 + 0.001, 0, l / 2 - 0.001, h / 2 - 0.001, 0.0021, "PapierOmbre", 0)
def scotch(o, l, h, m="Plaid"):
    for x, y, a in ((-l, h, 0.8), (l, h, -0.75), (-l, -h, -0.8), (l, -h, 0.7)):
        cx, cy = x * 0.95, y * 0.96; c, s = math.cos(a), math.sin(a); fo(o, [(max(-l, min(l, cx + u * c - w * s)), max(-h, min(h, cy + u * s + w * c))) for u, w in ((-0.03, -0.009), (0.03, -0.009), (0.03, 0.009), (-0.03, 0.009))], m, 0.05, 0.05)
def ciel(o, l, h, L, bas=-1.0, haut=1.0, e=0.016, pas=0.035, g=1, bruit=0.09): masse(o, R4(-l + e, -h + e, l - e, h - e), lambda p: degrade(L, (p.y / h - bas) / (haut - bas), p, g, bruit, 9), 0.001, pas, g)

def grande(o, l, h):  # Fusée au-dessus de la ville
    fo(o, R4(-l, -h, l, h), ("Papier", "PapierOmbre", "Papier"), 0, 0.09); ciel(o, l, h, ("AfficheOrangeClr", "AfficheOrange", "PhotoRose3", "PhotoNuit1", "PhotoNuit2", "PhotoNuit3", "PhotoNuit3"), -1.05, 0.75); H = random.Random(4)
    for k in range(26): x, y = H.uniform(-0.215, 0.215), H.uniform(-0.02, 0.315); masse(o, etoile(x, y, H.choice((0.004, 0.005, 0.008)), k), lambda p: "PhotoBlanc", 0.002, 0.03)
    fo(o, rondf(-0.12, 0.215, 0.062, n=12), ("PhotoCreme", "PapierOmbre", "PhotoBlanc"), 0.003, 0.02, 3, 30)
    for x, y, r in ((-0.14, 0.235, 0.012), (-0.1, 0.2, 0.016), (-0.135, 0.185, 0.008)): fo(o, rondf(x, y, r, n=7), "PapierOmbre", 0.004, 0.03)
    for i, (x, y, r) in enumerate(((-0.075, -0.225, 0.052), (0.0, -0.24, 0.06), (0.09, -0.225, 0.055), (0.045, -0.19, 0.042), (0.0, -0.165, 0.034), (0.03, -0.13, 0.026))): fo(o, rondf(x, y, r, n=8, t=i), ("PhotoCreme", "PhotoRose1", "PhotoBlanc"), 0.004 + i * 0.0002, 0.022, i, 26)
    M = lambda L: [(0.045 + x * math.cos(-0.13) - y * math.sin(-0.13), 0.06 + x * math.sin(-0.13) + y * math.cos(-0.13)) for x, y in L]
    for r, m in ((1, "AfficheOrange"), (0.72, "NoteJaune"), (0.42, "PhotoBlanc")): fo(o, courbef(M([(-0.03 * r, -0.105), (0.03 * r, -0.105), (0.022 * r, -0.105 - 0.05 * r), (0.004, -0.105 - 0.1 * r), (-0.018 * r, -0.105 - 0.055 * r)]), 2), m, 0.0062 + (1 - r) * 0.001, 0.03)
    for s in (-1, 1): masse(o, M([(s * 0.04, -0.02), (s * 0.085, -0.085), (s * 0.08, -0.125), (s * 0.035, -0.095)]), lambda p: "RougeEmail" if s < 0 else "RougeEmailOmb", 0.007, 0.03)
    masse(o, courbef(M([(0, 0.155), (0.028, 0.105), (0.043, 0.045), (0.044, -0.03), (0.034, -0.105), (-0.034, -0.105), (-0.044, -0.03), (-0.043, 0.045), (-0.028, 0.105)]), 2), lambda p: "PhotoBlanc" if p.x < 0.032 + (p.y - 0.06) * 0.13 else "PhotoCreme" if p.x < 0.06 + (p.y - 0.06) * 0.13 else "PapierOmbre", 0.008, 0.017)
    masse(o, courbef(M([(0, 0.156), (0.028, 0.105), (0.034, 0.082), (0, 0.09), (-0.034, 0.082), (-0.028, 0.105)]), 2), lambda p: "RougeEmail" if p.x < 0.062 else "RougeEmailOmb", 0.009, 0.02); fo(o, M([(-0.037, -0.085), (0.037, -0.085), (0.034, -0.105), (-0.034, -0.105)]), "BleuEmail", 0.009, 0.03)
    cx, cy = M([(0, 0.035)])[0]; fo(o, rondf(cx, cy, 0.0245), "BleuSombre", 0.009, 0.03); fo(o, rondf(cx, cy, 0.0175), "PhotoCiel2", 0.01, 0.03); fo(o, rondf(cx - 0.006, cy + 0.006, 0.0065), "PhotoBlanc", 0.011, 0.03)
    for i, (x, w, t) in enumerate(((-0.234, 0.05, -0.215), (-0.18, 0.06, -0.255), (-0.118, 0.045, -0.235), (-0.07, 0.08, -0.28), (0.012, 0.055, -0.262), (0.07, 0.05, -0.285), (0.122, 0.06, -0.24), (0.184, 0.05, -0.265))):
        fo(o, R4(x, -h + 0.016, x + w, t), ("PhotoNuit2", "PhotoNuit3", "PhotoNuit2"), 0.02 + i * 0.0001, 0.04, i)
        for a in range(int(w / 0.016)):
            for b in range(int((t + 0.325) / 0.02)):
                if H.random() < 0.5: q = x + 0.006 + a * 0.0155; z = t - 0.015 - b * 0.02; masse(o, R4(q, z, q + 0.007, z + 0.009), lambda p: "PhotoLueur1", 0.022, 0.05)
    scotch(o, l, h)
def petite(o, l, h):  # Chat sur un toit, pleine lune
    fo(o, R4(-l, -h, l, h), ("Papier", "PapierOmbre", "Papier"), 0, 0.08); ciel(o, l, h, ("PhotoRose3", "PhotoNuit1", "PhotoNuit2", "PhotoNuit3"), -0.9, 0.7, 0.014, 0.03, 3); H = random.Random(2)
    for k in range(14): masse(o, etoile(H.uniform(-0.16, 0.16), H.uniform(0.0, 0.22), H.choice((0.004, 0.006)), k), lambda p: "PhotoBlanc", 0.002, 0.03)
    masse(o, rondf(0.03, 0.06, 0.112, n=14), lambda p: ton(Vector((p.x, p.y, 2)), ("PhotoLueur1", "PhotoLueur2", "PhotoBlanc"), 16, 2), 0.003, 0.022, 2)
    fo(o, [(-0.176, -0.236), (0.176, -0.236), (0.176, -0.115), (-0.176, -0.075)], ("PhotoLueur4", "PhotoNuit1", "PhotoLueur4"), 0.005, 0.03, 4)
    for k in range(6):
        for j in range(3): x = -0.176 + k * 0.0587 + 0.029 * (j % 2); y = -0.093 - 0.114 * (x + 0.176) / 0.352 * 0.35 - j * 0.046; trait(o, [(max(-0.174, x), y), (max(-0.174, min(0.174, x + 0.01)), y - 0.018), (max(-0.174, min(0.174, x + 0.045)), y - 0.02), (max(-0.174, min(0.174, x + 0.056)), y - 0.004)], 0.0016, "PhotoNuit3", 0.006)
    fo(o, [(-0.135, -0.108), (-0.075, -0.115), (-0.075, 0.01), (-0.135, 0.01)], "PhotoNuit1", 0.007, 0.04); fo(o, [(-0.09, -0.113), (-0.075, -0.115), (-0.075, 0.01), (-0.09, 0.01)], "PhotoLueur4", 0.0075, 0.04); fo(o, R4(-0.143, 0.005, -0.067, 0.024), "PhotoNuit2", 0.008, 0.04)
    N = lambda p: "PhotoNuit3" if p.x > 0.02 + 0.02 * perlin(Vector((p.x * 40, p.y * 40, 1))) else "PhotoNuit2"
    masse(o, courbef([(-0.022, -0.09), (-0.026, -0.03), (-0.005, 0.03), (0.028, 0.048), (0.056, 0.02), (0.078, -0.035), (0.082, -0.095), (0.03, -0.103)], 3), N, 0.009, 0.016, 3)
    masse(o, courbef([(-0.012, 0.045), (-0.02, 0.075), (-0.017, 0.12), (0.0, 0.1), (0.032, 0.102), (0.05, 0.123), (0.053, 0.075), (0.042, 0.044), (0.015, 0.032)], 2), N, 0.01, 0.014, 4)
    trait(o, courbef([(0.075, -0.08), (0.115, -0.1), (0.135, -0.14), (0.125, -0.175), (0.1, -0.18), (0.125, -0.172), (0.133, -0.14), (0.112, -0.103)], 3)[:17], 0.0075, "PhotoNuit3", 0.0105)
    for x in (0.0, 0.034): fo(o, courbef([(x - 0.01, 0.07), (x, 0.0785), (x + 0.01, 0.07), (x, 0.0635)], 2), "LivreVertClr", 0.012, 0.03); fo(o, R4(x - 0.0017, 0.0645, x + 0.0017, 0.0775), "Encre", 0.013, 0.03)
    fo(o, [(0.013, 0.058), (0.021, 0.058), (0.017, 0.053)], "PhotoRose1", 0.012, 0.03)
    for s in (-1, 1):
        for k in (-1, 1): trait(o, [(0.017 + s * 0.012, 0.053), (0.017 + s * 0.05, 0.053 + k * 0.006)], 0.0006, "PhotoCreme", 0.012)
    fo(o, courbef([(-0.012, 0.034), (0.015, 0.026), (0.042, 0.034), (0.04, 0.042), (0.015, 0.034), (-0.012, 0.042)], 2), "RougeEmail", 0.0115, 0.03); fo(o, rondf(0.015, 0.024, 0.006, n=6), "NoteJaune", 0.0125, 0.03); scotch(o, l, h)
def droite(o, l, h):  # Carte du ciel
    fo(o, R4(-l, -h, l, h), ("PapierJauni", "PapierOmbre", "Papier"), 0, 0.1); masse(o, R4(-l + 0.018, -h + 0.018, l - 0.018, h - 0.018), lambda p: degrade(("PhotoNuit2", "PhotoNuit3", "TapisFond"), math.hypot(p.x, p.y * 1.4) * 2.3, p, 2, 0.2, 7), 0.001, 0.045, 2)
    for r in (0.09, 0.155, 0.215): K = [(r * math.cos(k * math.pi / 16), r * math.sin(k * math.pi / 16)) for k in range(33)]; trait(o, K, 0.0011, "PhotoBleue", 0.002)
    for k in range(6): a = k * math.pi / 6 + 0.1; trait(o, [(0.03 * math.cos(a), 0.03 * math.sin(a)), (0.215 * math.cos(a), 0.215 * math.sin(a))], 0.0008, "PhotoBleue", 0.002); trait(o, [(-0.03 * math.cos(a), -0.03 * math.sin(a)), (-0.215 * math.cos(a), -0.215 * math.sin(a))], 0.0008, "PhotoBleue", 0.002)
    H = random.Random(6)
    for k in range(70): x, y = H.uniform(-0.37, 0.37), H.uniform(-0.22, 0.22); masse(o, etoile(x, y, H.choice((0.003, 0.004, 0.006)), k), lambda p: "PhotoBlanc" if k % 4 else "PhotoLueur1", 0.003, 0.03)
    # Voie lactée, puis cinq figures
    masse(o, [(-0.3773, -0.1004), (-0.29, -0.055), (-0.2, -0.02), (-0.1, 0.008), (0.0, 0.03), (0.1, 0.06), (0.2, 0.1), (0.29, 0.148), (0.3776, 0.1996), (0.3769, 0.1307), (0.29, 0.085), (0.2, 0.045), (0.1, 0.005), (0.0, -0.03), (-0.1, -0.052), (-0.2, -0.08), (-0.29, -0.118), (-0.3767, -0.1693)], lambda p: "PhotoNuit1" if perlin(Vector((p.x * 22, p.y * 22, 3))) > 0.02 else "PhotoNuit2", 0.0015, 0.022, 4)
    F = ([(-0.33, 0.13), (-0.285, 0.155), (-0.245, 0.14), (-0.205, 0.12), (-0.195, 0.07), (-0.14, 0.075), (-0.135, 0.125), (-0.205, 0.12)], [(0.02, 0.17), (0.055, 0.125), (0.09, 0.165), (0.125, 0.12), (0.16, 0.155)], [(0.24, 0.04), (0.265, -0.005), (0.26, -0.05), (0.235, -0.1), (0.31, -0.11), (0.29, -0.055), (0.31, 0.02), (0.265, -0.005)], [(-0.3, -0.12), (-0.24, -0.085), (-0.18, -0.13), (-0.12, -0.17), (-0.2, -0.19), (-0.24, -0.085)], [(0.0, -0.14), (0.05, -0.11), (0.11, -0.13), (0.14, -0.18), (0.05, -0.11), (0.06, -0.19)])
    for q, K in enumerate(F):
        trait(o, K, 0.0016, ("PhotoCiel2", "PhotoLueur2")[q % 2], 0.004)
        for j, (x, y) in enumerate(K): masse(o, etoile(x, y, 0.0105 if j % 3 else 0.014, j), lambda p: "PhotoBlanc" if j % 2 else "PhotoLueur1", 0.005, 0.03)
    fo(o, rondf(0, 0, 0.026, n=10), "PhotoLueur1", 0.006, 0.02); fo(o, rondf(0.011, 0.006, 0.022, n=10), "PhotoNuit3", 0.007, 0.02); scotch(o, l, h)
def quartier():
    def hach(o, x1, y1, x2, y2, m, h, g, pas=0.0052, r=0.0019):
        """Remplissage au crayon : des traits serrés, un peu tremblés."""
        n = max(2, int((x2 - x1 + y2 - y1) / pas * 0.72))
        for k in range(1, n):
            t = (x2 - x1 + y2 - y1) * k / n; a = (x1 + min(t, x2 - x1), y1 + max(0, t - (x2 - x1))); b = (x1 + max(0, t - (y2 - y1)), y1 + min(t, y2 - y1)); j = 0.0016; trait(o, [(a[0] + j * perlin(Vector((k * 1.7, g, 1))), a[1] + j * perlin(Vector((k * 1.7, g, 2)))), (b[0] + j * perlin(Vector((k * 1.3, g, 3))), b[1] + j * perlin(Vector((k * 1.3, g, 4))))], r, m if (k + g) % 4 else m + "Clr", h)
    def contour(o, x1, y1, x2, y2, m, h, g): e = lambda k: 0.0022 * perlin(Vector((k * 1.9, g * 1.3, 5))); trait(o, [(x1 + e(1), y1 + e(2)), (x2 + e(3), y1 + e(4)), (x2 + e(5), y2 + e(6)), (x1 + e(7), y2 + e(8)), (x1 + e(1), y1 + e(9))], 0.0013, m, h + 0.001)
    BL = ((-0.145, 0.045, -0.085, 0.1, "BleuEmail"), (-0.055, 0.04, -0.01, 0.105, "OrangeEmail"), (0.05, 0.05, 0.145, 0.1, "BleuEmail"), (-0.145, -0.1, -0.07, -0.045, "OrangeEmail"), (0.045, -0.1, 0.09, -0.04, "LivreVert"), (0.108, -0.1, 0.148, -0.035, "BleuEmail"))
    def faille(o, h):
        for K in ([(-0.158, -0.012), (-0.1, -0.006), (-0.04, -0.016), (0.02, -0.004), (0.08, -0.012), (0.155, -0.002)], [(0.02, 0.108), (0.026, 0.05), (0.018, 0.0), (0.012, -0.05), (0.018, -0.108)]):
            for a, b in zip(K, K[1:]): a, b = Vector(a), Vector(b); [trait(o, [a.lerp(b, t), a.lerp(b, t + 0.2)], 0.0018, "FilRouge", h) for t in (0.05, 0.38, 0.71)]
        for x, y in ((-0.085, 0.072), (0.05, 0.075), (0.09, -0.07)):
            for s in (-1, 1): trait(o, [(x - 0.007, y - s * 0.007), (x + 0.007, y + s * 0.007)], 0.0022, "FilRouge", h + 0.001)
    def A(o, l, h):  # Crayons de couleur
        fo(o, R4(-l, -h, l, h), ("PhotoBlanc", "Papier", "PhotoBlanc"), 0, 0.05, 1, 9); hach(o, -0.16, -0.028, 0.16, 0.022, "MetalClair", 0.001, 1, 0.009, 0.0016); hach(o, -0.002, -0.11, 0.036, 0.11, "MetalClair", 0.001, 2, 0.009, 0.0016)
        for g, (a, b, c, d, m) in enumerate(BL): hach(o, a, b, c, d, m, 0.003, g); contour(o, a, b, c, d, "Encre", 0.004, g)
        for g, (x, y, r) in enumerate(((-0.05, -0.065, 0.013), (-0.025, -0.085, 0.011), (-0.03, -0.05, 0.009), (-0.11, 0.032, 0.008), (0.05, 0.035, 0.008))): K = [(x + r * (1 - 0.03 * k) * math.cos(k * 0.75), y + r * (1 - 0.03 * k) * math.sin(k * 0.75)) for k in range(26)]; trait(o, K, 0.0014, "LivreVert", 0.004)
        faille(o, 0.007)
        for k in range(4): x = -0.12 + k * 0.07; contour(o, x - 0.009, 0.004, x + 0.009, 0.013, "OrangeSombre" if k % 2 else "BleuSombre", 0.005, k + 20); hach(o, x - 0.009, 0.004, x + 0.009, 0.013, "OrangeEmail" if k % 2 else "BleuEmail", 0.004, k + 9, 0.004, 0.0013)
    return A
affichegrande = lambda o: affiche(o, grande, 0.5, 0.7)
affichepetite = lambda o: affiche(o, petite, 0.38, 0.5)
affichedroite = lambda o: affiche(o, droite, 0.8, 0.5)
dessinelias = lambda o: affiche(o, quartier(), 0.34, 0.24, False)
def bureau(o):
    # Bois clair, pieds sombres, laiton
    planche(o, -0.725, -0.375, 0.71, 0.725, 0.375, 0.75, "BoisClair", 3, 0.01, 0.12, 0.0015); planche(o, 0.3, -0.34, 0.02, 0.7, 0.325, 0.71, "BoisFonce", 4, 0.006, 0.15)
    for y in (-0.33, 0.33): manche(o, (-0.675, y, 0), (-0.665, y * 0.98, 0.71), 0.019, 0.031, "BoisFonce", 3)
    planche(o, -0.69, -0.32, 0.62, -0.65, 0.32, 0.7, "BoisFonce", 6, 0.005); planche(o, -0.66, -0.345, 0.6, 0.31, -0.32, 0.7, "BoisFonce", 7, 0.005)
    for i in range(3): z = 0.05 + i * 0.22; planche(o, 0.315, 0.318, z, 0.685, 0.345, z + 0.205, "BoisClair", 8 + i, 0.007, 0.1); o.tube(courbe([(0.45, 0.343, z + 0.1), (0.455, 0.36, z + 0.1), (0.545, 0.36, z + 0.1), (0.55, 0.343, z + 0.1)], 0.03), 0.0055, "Laiton", 6)
def tabouretelias(o):
    # Tabouret d'atelier : vis en métal, assise de bois, anneau
    t = trio("BoisClair"); tourne(o, [(0.415, 0.001), (0.415, 0.15), (0.422, 0.164), (0.44, 0.166), (0.45, 0.158), (0.45, 0.1), (0.445, 0.04), (0.444, 0.0005)], veines(t, 0, 5, 5, 26), 3, 0.03, 15); tourne(o, [(0.39, 0.0005), (0.39, 0.055), (0.415, 0.07), (0.416, 0.0005)], trio("EtainSombre"), 2, 0.02, 10); o.tube([(0, 0, 0.19), (0, 0, 0.4)], 0.014, "Etain", 8)
    for k in range(9): boucle(o, [Vector((0.0165 * math.cos(q * math.pi / 3), 0.0165 * math.sin(q * math.pi / 3), 0.21 + k * 0.019 + 0.003 * q)) for q in range(6)], 0.0022, "EtainSombre", 3)
    tourne(o, [(0.19, 0.0005), (0.19, 0.026), (0.2, 0.032), (0.25, 0.03), (0.257, 0.02), (0.258, 0.0005)], trio("OrangeEmail"), 4, 0.02, 10)
    for k in range(4): a = k * math.pi / 2 + 0.4; c, s = math.cos(a), math.sin(a); o.tube(courbe([(0.025 * c, 0.025 * s, 0.235), (0.075 * c, 0.075 * s, 0.2), (0.125 * c, 0.125 * s, 0.08), (0.152 * c, 0.152 * s, 0.008)], 0.05), 0.0095, "OrangeEmail", 7); o.rond(0.152 * c, 0.152 * s, 0, 0.014, 0.016, 0.013, "Fonte", 7)
    boucle(o, [Vector((0.1155 * math.cos(k * math.pi / 8), 0.1155 * math.sin(k * math.pi / 8), 0.105)) for k in range(16)], 0.0065, "Etain", 5)
def lampebureau(o):
    lum = lambda p: ton(p, ("LampePapier", "LampeOmbre", "LampeClaire"), 11, 3, 0.1)
    # Bras articulé à ressorts, rouge
    t = trio("RougeEmail"); tourne(o, [(0, 0.001), (0, 0.072), (0.008, 0.076), (0.017, 0.068), (0.022, 0.03), (0.03, 0.02), (0.04, 0.018), (0.042, 0.0005)], t, 2, 0.02, 14); A, B, T = Vector((0, 0, 0.035)), Vector((-0.085, -0.02, 0.215)), Vector((0.055, 0.085, 0.425)); e = Vector((0.6, -0.8, 0)) * 0.009
    for a, b in ((A, B), (B, T)):
        for s in (-1, 1): o.tube([a + e * s, b + e * s], 0.0038, "Etain", 6)
        d = (b - a).normalized(); n = d.orthogonal().normalized(); m = d.cross(n); o.tube([a + (b - a) * (0.12 + 0.4 * k / 40) + (n * math.cos(k * 1.35) + m * math.sin(k * 1.35)) * 0.0065 for k in range(41)], 0.0014, "EtainSombre", 3)
    for q in (A, B, T): d = Objet("t"); tourne(d, [(-0.016, 0.0005), (-0.016, 0.011), (0.016, 0.011), (0.016, 0.0005)], trio("Fonte"), 1, 0.01, 9); pose_(o, d, Matrix.Translation(q) @ e.normalized().to_track_quat("Z", "Y").to_matrix().to_4x4())
    M = TR(0.08, 0.12, 0.31) @ Matrix.Rotation(0.18, 4, Vector((0.8, -0.6, 0))); d = Objet("t"); P = [(0.0, 0.079), (0.004, 0.081), (0.03, 0.07), (0.062, 0.05), (0.088, 0.032), (0.098, 0.026), (0.122, 0.024), (0.128, 0.018), (0.129, 0.0005)]; tourne(d, P, lambda p: "CremeEmail" if p.z < 0.006 else ton(p, t, 18, 4), 3, 0.02, 13); tourne(d, [(z + 0.001, r - 0.004) for z, r in P[1:6]][::-1], lum, 3, 0.02, 13); tourne(d, [(0.008, 0.0005), (0.012, 0.018), (0.032, 0.026), (0.056, 0.018), (0.075, 0.012)], ("LampeClaire",) * 3, 1, 0.02, 9); pose_(o, d, M)
    o.tube(courbe([T, T + Vector((0.01, 0.02, 0.018)), (0.082, 0.125, 0.436)], 0.02), 0.006, "Fonte", 6)
def objetsbureau(o):
    # Radio démontée, tournevis, cahier à spirale, vis
    t = trio("OrangeEmail"); K = TR(0.27, -0.03, 0, 6); d = Objet("t"); mou(d, -0.13, -0.095, 0, 0.13, 0.095, 0.012, 0.004, t, 3, bosse=0.0008, pas=0.05)
    for a, b, c, e in ((-0.13, -0.095, 0.13, -0.086), (-0.13, 0.086, 0.13, 0.095), (-0.13, -0.09, -0.121, 0.09), (0.121, -0.09, 0.13, 0.09)): mou(d, a, b, 0.005, c, e, 0.05, 0.003, t, 4, bosse=0.0006, pas=0.05)
    d.boite(-0.11, -0.07, 0.012, 0.03, 0.07, 0.018, "LivreVert", 0); d.boite(-0.09, -0.02, 0.018, -0.055, 0.015, 0.026, "PlastiqueNoir", 0.002)
    for x, y in ((-0.09, 0.045), (-0.065, 0.05), (-0.035, 0.045), (0.0, 0.05)): d.rond(x, y, 0.018, 0.036, 0.008, 0.008, ("EtainClair", "BleuEmail")[int(x * 1000) % 2], 8); d.boite(x - 0.0008, y - 0.006, 0.036, x + 0.0008, y + 0.006, 0.0366, "Encre", 0)
    for y in (-0.055, -0.042, -0.03): d.boite(-0.03, y - 0.0035, 0.019, 0.005, y + 0.0035, 0.025, "ManteauOcre", 0.001); [d.boite(x, y - 0.0038, 0.0188, x + 0.004, y + 0.0038, 0.0254, m, 0) for x, m in ((-0.024, "RougeEmail"), (-0.016, "Encre"), (-0.008, "NoteJaune"))]
    for k in range(5): d.boite(-0.1, -0.055 + k * 0.007, 0.018, -0.045, -0.0535 + k * 0.007, 0.0186, "Laiton", 0)
    g = Objet("g"); tourne(g, [(0.012, 0.0005), (0.013, 0.02), (0.02, 0.022), (0.03, 0.038), (0.032, 0.036), (0.024, 0.014), (0.026, 0.0005)], lambda p: "PlastiqueNoir" if math.hypot(p.x, p.y) < 0.03 else "Etain", 2, 0.01, 12); fusion(d, g, 0.075, 0.03, 0)
    d.tube(courbe([(0.02, 0.0, 0.02), (0.045, -0.01, 0.045), (0.075, 0.0, 0.03)], 0.012), 0.0018, "FilRouge", 4); d.tube(courbe([(0.02, -0.05, 0.02), (0.06, -0.06, 0.04), (0.1, -0.02, 0.025)], 0.012), 0.0018, "NoteJaune", 4); mou(d, 0.05, -0.08, 0.012, 0.115, -0.045, 0.036, 0.005, ("BleuEmail", "BleuSombre", "BleuClair"), 6, bosse=0.0008, pas=0.03); pose_(o, d, K)
    d = Objet("t"); tourne(d, [(0, 0.0005), (0.002, 0.011), (0.02, 0.0135), (0.06, 0.012), (0.075, 0.008), (0.082, 0.009), (0.084, 0.0005)], ("RougeEmail", "RougeEmailOmb", "RougeEmail"), 1, 0.02, 7); d.tube([(0, 0, 0.082), (0, 0, 0.165)], 0.003, "EtainClair", 6); pose_(o, d, TR(0.38, 0.19, 0.0125) @ Matrix.Rotation(math.radians(20), 4, "Z") @ Matrix.Rotation(-math.pi / 2, 4, "Y"))
    for x, y in ((0.14, 0.15), (0.16, 0.17), (0.12, 0.18), (0.1, 0.155)): o.rond(x, y, 0, 0.004, 0.0055, 0.0045, "Etain", 6); o.boite(x - 0.004, y - 0.0007, 0.004, x + 0.004, y + 0.0007, 0.0045, "Encre", 0, x * 900)
    cahier(o, -0.24, 0.02, 0, 0.21, 0.27, 0.016, 97, ("LivreVert", "LivreVertOmb", "LivreVertClr"), 3); M = TR(-0.235, 0.025, 0.018, 188)
    fo_ = Objet("p"); fo(fo_, R4(-0.1, -0.07, 0.1, 0.07), ("PhotoBlanc", "Papier", "PhotoBlanc"), 0, 0.05)
    for k in range(1, 10): trait(fo_, [(-0.1 + k * 0.02, -0.07), (-0.1 + k * 0.02, 0.07)], 0.0004, "PhotoCiel2", 0.001)
    for k in range(1, 7): trait(fo_, [(-0.1, -0.07 + k * 0.02), (0.1, -0.07 + k * 0.02)], 0.0004, "PhotoCiel2", 0.001)
    for L in ([(-0.07, -0.02), (-0.07, 0.03), (-0.02, 0.03), (-0.02, -0.02), (-0.07, -0.02)], [(-0.02, 0.01), (0.03, 0.01), (0.03, -0.03), (0.07, -0.03)], [(0.03, 0.01), (0.03, 0.045), (0.065, 0.045)]): trait(fo_, L, 0.0014, "BleuSombre", 0.002)
    fo(fo_, rondf(0.07, -0.03, 0.008, n=7), "RougeEmail", 0.003, 0.02); q = Objet("q"); aplatir(q, fo_, lambda w: (w.x, w.y, w.z), lambda w: Vector((w.x, w.y, 0.0022))); q.boite(-0.1, -0.07, 0, 0.1, 0.07, 0.0019, "Papier", 0); pose_(o, q, M); crayon(o, (-0.3, 0.08, 0.026), (-0.18, 0.03, 0.026), 0.0045, "NoteJaune", True)
def rangs(o, L, g, z=0.0):
    """Livres debout, tranche vers +Y. L : (x, épaisseur, hauteur, couleur, penche)."""
    for k, (x, e, h, m, a) in enumerate(L): d = Objet("t"); livre(d, 0, e, h, 0.15, m, g + k, a, z, 0); pose_(o, d, TR(x, 0.012, 0, -90))
def etagereelias(o):
    planche(o, -0.675, 0.0, -0.032, 0.675, 0.21, 0, "BoisFonce", 3, 0.007, 0.12, 0.002)
    for x in (-0.5, 0.5):
        volume(o, [(x - 0.012, 0, -0.14), (x + 0.012, 0, -0.14), (x + 0.012, 0.03, -0.13), (x - 0.012, 0.03, -0.13)], [(x - 0.012, 0, -0.032), (x + 0.012, 0, -0.032), (x + 0.012, 0.16, -0.032), (x - 0.012, 0.16, -0.032)], "BoisFonce")
    H = random.Random(12); C = ["LivreBleu", "LivreVert", "LivreRouge", "LivreOcre", "Plaid", "LivrePrune", "BleuEmail", "OrangeSombre"]
    # Livres debout, pile couchée, petit robot de fer
    x, L = -0.63, []
    for k in range(8): e = H.uniform(0.024, 0.046); L.append((x + e / 2, e, H.uniform(0.165, 0.235), C[(k * 3 + 1) % 8], 0)); x += e + 0.0015
    rangs(o, L, 40); z = 0; xx = x + 0.15
    for k in range(5): e, l = H.uniform(0.024, 0.036), H.uniform(0.19, 0.235); m = C[(k * 3 + 2) % 8]; q = xx + H.uniform(-0.008, 0.008); mou(o, q - l / 2, 0.02, z, q + l / 2, 0.165 + 0.01 * (k % 2), z + e, 0.005, trio(m), k + 5, bosse=0.0012, pas=0.07); o.boite(q - l / 2 - 0.001, 0.028, z + 0.005, q - l / 2 + 0.004, 0.155, z + e - 0.005, "PapierOmbre", 0); o.boite(q - l * 0.25, 0.1635 + 0.01 * (k % 2), z + e * 0.3, q + l * 0.2, 0.167 + 0.01 * (k % 2), z + e * 0.7, ("Laiton", "Papier")[k % 2], 0); z += e + 0.001
    rangs(o, [(xx + 0.155 + 0.034 * k, 0.031, 0.225 - 0.018 * k, ("LivrePrune", "AfficheOrange", "LivreVert")[k], 0) for k in range(3)], 60)
    # Robot
    X, Y = 0.31, 0.11; t = trio("OrangeEmail"); mou(o, X - 0.032, Y - 0.024, 0.035, X + 0.032, Y + 0.024, 0.105, 0.006, t, 3, bosse=0.0008, pas=0.025); mou(o, X - 0.026, Y - 0.021, 0.112, X + 0.026, Y + 0.021, 0.153, 0.006, ("EtainClair", "Etain", "EtainClair"), 4, bosse=0.0008, pas=0.02); o.rond(X, Y, 0.103, 0.114, 0.012, 0.012, "Etain", 8)
    for s in (-1, 1): mou(o, X + s * 0.017 - 0.011, Y - 0.018, 0, X + s * 0.017 + 0.011, Y + 0.026, 0.037, 0.004, trio("Etain"), 5 + s, bosse=0.0006, pas=0.02); o.tube([(X + s * 0.034, Y, 0.093), (X + s * 0.05, Y + 0.004, 0.07), (X + s * 0.046, Y + 0.022, 0.052)], 0.0062, "Etain", 6); o.rond(X + s * 0.011, 0.133, Y + 0.02, Y + 0.0265, 0.0075, 0.0065, "NoteJaune", 8, "Y"); o.rond(X + s * 0.011, 0.133, Y + 0.026, Y + 0.0275, 0.003, 0.003, "Encre", 6, "Y")
    o.boite(X - 0.013, Y + 0.02, 0.119, X + 0.013, Y + 0.0225, 0.1225, "Encre", 0); o.boite(X - 0.019, Y + 0.023, 0.06, X + 0.019, Y + 0.0255, 0.092, "CremeEmail", 0); [o.rond(X + a, b, Y + 0.025, Y + 0.0285, 0.0045, 0.004, m, 7, "Y") for a, b, m in ((-0.01, 0.082, "RougeEmail"), (0.004, 0.082, "BleuEmail"), (-0.01, 0.069, "VoyantVert"))]; o.tube([(X, Y, 0.153), (X, Y, 0.176)], 0.0018, "Etain", 4); o.rond(X, Y, 0.174, 0.184, 0.005, 0.004, "RougeEmail", 7)
def planteelias(o):
    # Cactus en fleur, pot bleu
    def c(p): return "CremeEmail" if 0.034 < p.z < 0.048 and math.hypot(p.x, p.y) > 0.036 else ton(p, trio("BleuEmail"), 20, 2)
    fusion(o, bol(0.05, 0.07, c, "Terreau", 5, 11, 0.72)); maille(o, [Vector((0.044 * math.cos(k * math.pi / 5), 0.044 * math.sin(k * math.pi / 5), 0.061)) for k in range(10)], [("PapierOmbre", tuple(range(10)))])
    def cactus(M, r, h, g, n=8):
        d = Objet("t"); Z = [(0, 0.7), (0.15, 0.95), (0.45, 1.03), (0.75, 0.9), (0.92, 0.55), (1, 0.05)]; som = [Vector((r * k * (1 if q % 2 else 0.78) * math.cos(q * math.pi / n), r * k * (1 if q % 2 else 0.78) * math.sin(q * math.pi / n), h * t)) for t, k in Z for q in range(2 * n)]; m = 2 * n
        maille(d, som, [(("LivreVert", "Feuille2", "LivreVertClr")[1 if q % 2 else 0 if perlin(Vector((q, j, g))) < 0.1 else 2], (j * m + q, j * m + (q + 1) % m, j * m + m + (q + 1) % m, j * m + m + q)) for j in range(5) for q in range(m)])
        for j, (t, k) in enumerate(Z[1:5]):
            for q in range(1, m, 2): a = q * math.pi / n; p = Vector((r * k * math.cos(a), r * k * math.sin(a), h * t)); e = Vector((math.cos(a), math.sin(a), 0.4)); d.tube([p, p + e * 0.007], 0.0007, "CremeEmail", 3)
        pose_(o, d, M)
    cactus(TR(0, 0, 0.058), 0.03, 0.105, 2); cactus(TR(0.026, 0.004, 0.092) @ Matrix.Rotation(0.75, 4, "Y"), 0.0145, 0.045, 5, 6); cactus(TR(-0.024, 0.002, 0.08) @ Matrix.Rotation(-0.7, 4, "Y"), 0.013, 0.036, 7, 6)
    for q in range(7): a = q * 2 * math.pi / 7; e = Vector((math.cos(a), math.sin(a), 0)); s = Vector((-math.sin(a), math.cos(a), 0)); b = Vector((0, 0, 0.16)); L = [b, b + e * 0.013 + s * 0.006 + Vector((0, 0, 0.009)), b + e * 0.022 + Vector((0, 0, 0.012)), b + e * 0.013 - s * 0.006 + Vector((0, 0, 0.009))]; maille(o, L, [("PhotoRose2", (0, 3, 2, 1))]); maille(o, [p + Vector((0, 0, 0.001)) for p in L], [("PhotoRose1" if q % 2 else "CouetteRose", (0, 1, 2, 3))])
    o.rond(0, 0, 0.16, 0.169, 0.006, 0.004, "NoteJaune", 7)
