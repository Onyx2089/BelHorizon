"""Objets de l'entrée choisis par Arthur sur photos. Toujours à facettes, au bruit de Perlin. Les images sont à plat."""
from bain_objets import *
from mathutils.bvhtree import BVHTree


def meubleentree(o):
    # Peint vert usé, un tiroir, une niche avec un vieil annuaire
    t = use(VERT, 6, 0.5)
    for a, b, c, d, e, f in ((-0.168, -0.16, 0.0, -0.14, 0.168, 0.68), (0.14, -0.16, 0.0, 0.168, 0.168, 0.68), (-0.15, 0.145, 0.07, 0.15, 0.165, 0.68), (-0.15, -0.155, 0.075, 0.15, 0.16, 0.1), (-0.15, -0.155, 0.41, 0.15, 0.16, 0.432)): mou(o, a, b, c, d, e, f, 0.005, t, int(a * 30 + c * 20) + 12, bosse=0.0015, pas=0.1)
    planche(o, -0.175, -0.175, 0.678, 0.175, 0.175, 0.71, "BoisClair", 5, 0.009, 0.1, 0.002); mou(o, -0.138, -0.17, 0.44, 0.138, -0.145, 0.67, 0.006, t, 3, bosse=0.0015, pas=0.08); d = Objet("t"); tourne(d, [(0, 0.014), (0.008, 0.012), (0.012, 0.021), (0.022, 0.024), (0.03, 0.017), (0.032, 0.0005)], trio("CremeEmail"), 3, 0.03, 9); pose_(o, d, TR(0, -0.169, 0.556) @ Matrix.Rotation(math.pi / 2, 4, "X") @ Matrix.Diagonal((1, 1, 0.75, 1)))
    for k, (h, m, a) in enumerate(((0.05, "NoteJaune", 4), (0.028, "LivreRouge", -5), (0.022, "BleuEmail", 9))): z = 0.1 + (0, 0.051, 0.08)[k]; sur(o, lambda q: (mou(q, -0.1, -0.125, 0, 0.1, 0.12, h, 0.003, trio(m), k + 2, bosse=0.0015, pas=0.08), q.boite(-0.094, -0.1262, 0.004, 0.1015, 0.1, h - 0.004, "PapierJauni", 0)), TR(0.01, 0, z, a))

def bolentree(o):
    # Émail bleu à fleurs crème, bord écaillé
    K = lambda p: "CremeEmail" if 0.024 < p.z < 0.034 and math.sin(math.atan2(p.y, p.x) * 7) > 0.1 else "Eclat" if p.z > 0.042 and perlin(p * 30) > 0.3 else ton(p, ("BleuEmail", "BleuSombre", "BleuClair"), 18, 3); fusion(o, bol(0.1, 0.056, K, "CremeEmail", 4, 14, 0.45)); fusion(o, [d := Objet("t"), maille(d, [Vector((0.009 * math.cos(a) * (1 + (k % 2)), 0.009 * math.sin(a) * (1 + (k % 2)), 0.0155)) for k in range(12) for a in [k * math.pi / 6]], [("BleuEmail", tuple(range(12)))])][0])

def combine(o, x, z1, z2, M, y=-0.05):
    h = z2 - z1; mou(o, x - 0.021, y - 0.032, z1 + 0.02, x + 0.021, y - 0.008, z2 - 0.02, 0.008, M, 3, bosse=0.0012, pas=0.05)
    for z in (z1, z2 - 0.055): mou(o, x - 0.029, y - 0.036, z, x + 0.029, y, z + 0.055, 0.011, M, int(z * 60) + 5, bosse=0.0015, pas=0.025)
def torsade(o, a, b, mat, tours=15, r=0.0065, chute=0.045):
    a, b = Vector(a), Vector(b); P = []
    for k in range(tours * 6 + 1): t = k / tours / 6; q = a.lerp(b, t); q.z -= chute * 4 * t * (1 - t); w = k * math.pi / 3; P.append(q + Vector((0, math.cos(w) * r, math.sin(w) * r)))
    o.tube(P, 0.0019, mat, 4)
def interphone(o):
    M = trio("CremeEmail"); mou(o, -0.14, -0.05, 0, 0.14, 0.002, 0.29, 0.012, M, 4, bosse=0.002, pas=0.055); combine(o, -0.095, 0.025, 0.268, trio("CremeEmail")); torsade(o, (-0.095, -0.062, 0.026), (0.005, -0.035, 0.004), "MetalFonce")
    # Crème jauni, écran bleu, trois touches rondes
    mou(o, -0.04, -0.06, 0.15, 0.125, -0.045, 0.268, 0.006, trio("MokaCadre"), 7, bosse=0.001, pas=0.05); q = Objet("q"); masse(q, courbef([(-0.066, -0.043), (0.066, -0.043), (0.066, 0.043), (-0.066, 0.043)], 1), lambda p: degrade(("PhotoCiel2", "PhotoBleue", "BleuEmail", "BleuSombre"), (0.043 - p.y) / 0.086, p, 2, 0.25, 20), 0, 0.017, 3); fo(q, [(-0.03, -0.043), (-0.03, 0.01), (0.02, 0.01), (0.02, -0.043)], ("BleuSombre", "PhotoNuit3", "BleuEmail"), 0.001, 0.02, 3); aplatir(o, q, lambda p: (p.x, p.y, p.z), lambda p: Vector((p.x + 0.0425, -0.0612, p.y + 0.209)))
    for k, m in enumerate(("Laiton", "Laiton", "RougeEmail")): bouton_y(o, -0.012 + k * 0.05, 0.105, -0.05, 0.0135, 0.008, trio(m), 9)
    for k in range(4): o.boite(0.03, -0.0515, 0.032 + k * 0.011, 0.115, -0.049, 0.037 + k * 0.011, "MokaCadre", 0)
    bouton_y(o, -0.014, 0.05, -0.05, 0.0065, 0.004, ("VoyantVert",) * 3, 7)

def applique(o):
    lum = lambda p: ton(p, ("TulipeVerre", "TulipeOmbre", "TulipeClaire"), 16, 3, 0.1)
    # Tulipe de verre, bras de laiton
    sur(o, lambda d: tourne(d, [(0, 0.05), (0.008, 0.048), (0.014, 0.03), (0.024, 0.022), (0.026, 0.0005)], LAIT, 3, 0.02, 11), TR(0, 0, -0.03) @ Matrix.Rotation(math.pi / 2, 4, "X")); o.tube(courbe([(0, -0.02, -0.03), (0, -0.06, -0.075), (0, -0.115, -0.07), (0, -0.12, -0.02)], 0.018), 0.008, "Laiton", 7); couche(o, TR(0, -0.12, -0.03), [(0, 0.01), (0.01, 0.026), (0.026, 0.029), (0.03, 0.02), (0.031, 0.001)], LAIT, 2)
    n = 18; R = [(0, 0.024), (0.02, 0.052), (0.055, 0.068), (0.095, 0.064), (0.125, 0.071), (0.145, 0.088)]; som = [Vector((r * math.cos(2 * math.pi * k / n), -0.12 + r * math.sin(2 * math.pi * k / n), z + (0.011 * math.cos(k * 2 * math.pi / 3) if j == 5 else 0))) for j, (z, r) in enumerate(R) for k in range(n)]; F = [(j * n + k, j * n + (k + 1) % n, j * n + n + (k + 1) % n, j * n + n + k) for j in range(5) for k in range(n)]; maille(o, som, [("TulipeRose" if i // n == 4 else lum((som[f[0]] + som[f[2]]) / 2), f) for i, f in enumerate(F)]); maille(o, [Vector((p.x * 0.97, -0.12 + (p.y + 0.12) * 0.97, p.z)) for p in som], [("TulipeClaire", f[::-1]) for f in F])

def encadre(o, f, L, H, m, e=0.022, marge=0.0):
    """Cadre L x H autour d'une image à plat."""
    l, h = L - 2 * e + 0.006, H - 2 * e + 0.006; d = Objet("t"); affiche(d, (lambda p, a, b: (fo(p, R4(-a, -b, a, b), ("Papier", "PapierOmbre", "Papier"), 0, 0.05), f(p, a - marge, b - marge))) if marge else f, l, h); pose_(o, d, TR(0, -0.004, 0)); a, b = L / 2, H / 2
    for x1, z1, x2, z2 in ((-a, -b, a, -b + e), (-a, b - e, a, b), (-a, -b + e - 0.002, -a + e, b - e + 0.002), (a - e, -b + e - 0.002, a, b - e + 0.002)): planche(o, x1, -0.022, z1, x2, 0, z2, m, int(x1 * 40 + z1 * 30) + 30, 0.005, 0.05, 0.0012)
def erable(o, l, h):  # Grand arbre rouge sur sa colline
    ciel(o, l, h, ("PhotoCreme", "PhotoBlanc", "PhotoCiel1", "PhotoCiel2"), -0.4, 1.0, 0, 0.018, 3); fo(o, rondf(-0.065, 0.1, 0.018, n=9), "PhotoLueur1", 0.002, 0.012)
    fo(o, courbef([(-l, -0.05), (-0.05, -0.02), (0.02, -0.035), (l, -0.01), (l, -h), (-l, -h)], 1), ("VertSauge", "VertSaugeOmb", "VertSaugeClr"), 0.003, 0.02, 3, 30); fo(o, [(-l, -0.1), (-0.06, -0.075), (0.0, -0.062), (0.06, -0.072), (l, -0.095), (l, -h), (-l, -h)], ("ManteauOcre", "ManteauOcreOmb", "NoteJaune"), 0.004, 0.018, 5, 36)
    fo(o, courbef([(-0.012, -0.075), (0.014, -0.075), (0.007, -0.03), (0.01, 0.03), (-0.004, 0.03), (-0.006, -0.03)], 2), ("BoisFonce", "PhotoCheveu3", "BoisFonce"), 0.005, 0.012, 2)
    for p in ([(0.002, 0.0), (0.03, 0.03), (0.045, 0.05)], [(0.0, 0.01), (-0.025, 0.035), (-0.045, 0.045)]): trait(o, p, 0.0032, "BoisFonce", 0.005)
    H = random.Random(4)
    for i, (x, y, r) in enumerate(((-0.05, 0.05, 0.032), (0.05, 0.055, 0.034), (-0.028, 0.08, 0.036), (0.03, 0.088, 0.036), (0.0, 0.058, 0.036), (0.002, 0.108, 0.03))): fo(o, rondf(x, y, r, n=9, t=i), ("RougeEmail", "RougeEmailOmb", "AfficheOrange"), 0.006 + i * 0.0002, 0.0115, i, 60)
    for k in range(26): x, y = H.uniform(-0.09, 0.09), H.uniform(-0.14, 0.02) ; fo(o, etoile(x, y, 0.0036, k, 0.6), ("RougeEmail", "AfficheOrange", "NoteJaune")[k % 3], 0.008 + k * 0.00001, 0.03)
    trait(o, [(0.052, -0.083), (0.052, -0.068), (0.082, -0.068), (0.082, -0.083)], 0.0018, "BoisFonce", 0.009)
def ruelle(o, l, h):  # Ruelle sous la pluie, un réverbère, un chat
    ciel(o, l, h, ("PhotoNuit1", "PhotoNuit2", "PhotoNuit3"), -0.8, 1.0, 0, 0.014, 4); H = random.Random(3)
    for i, (a, b, t) in enumerate(((-l, -0.045, 0.06), (-0.05, -0.02, 0.03), (0.02, 0.055, 0.042), (0.05, l, 0.07))):
        fo(o, R4(a, -0.035, b, min(h, t)), ("PhotoNuit3", "BleuSombre", "PhotoNuit2"), 0.003 + i * 0.0002, 0.016, i, 50)
        for q in range(int((b - a) / 0.012)):
            for w in range(int((t + 0.02) / 0.016)):
                if H.random() < 0.45: x, y = a + 0.004 + q * 0.0115, t - 0.012 - w * 0.0155; fo(o, R4(x, y, x + 0.0055, y + 0.0075), ("PhotoLueur1", "PhotoLueur2")[(q + w) % 2], 0.005, 0.03)
    fo(o, R4(-l, -h, l, -0.035), ("PhotoNuit2", "PhotoNuit3", "PhotoNuit1"), 0.006, 0.013, 5, 60); fo(o, rondf(-0.004, -0.05, 0.034, 0.011, 10), ("PhotoLueur3", "PhotoLueur4", "PhotoLueur2"), 0.0065, 0.009, 3, 90); fo(o, rondf(-0.004, 0.029, 0.016, n=9), ("PhotoLueur3", "PhotoLueur4", "PhotoLueur3"), 0.0066, 0.009, 2); trait(o, [(-0.004, -0.045), (-0.004, 0.022)], 0.0014, "Encre", 0.007); fo(o, [(-0.0095, 0.024), (0.0015, 0.024), (0.0035, 0.034), (-0.0115, 0.034)], "PhotoBlanc", 0.008, 0.02); fo(o, [(-0.013, 0.034), (0.005, 0.034), (-0.004, 0.041)], "Encre", 0.008, 0.02)
    fo(o, courbef([(0.018, -0.05), (0.031, -0.05), (0.03, -0.038), (0.023, -0.031), (0.018, -0.036)], 2), "Encre", 0.008, 0.02); fo(o, rondf(0.0185, -0.0285, 0.0052, n=7), "Encre", 0.0085, 0.02); [fo(o, [(x, -0.026), (x + 0.004, -0.026), (x + 0.002, -0.0195)], "Encre", 0.0086, 0.02) for x in (0.0135, 0.0195)]; trait(o, [(0.031, -0.049), (0.039, -0.045), (0.038, -0.037)], 0.0012, "Encre", 0.008)
def oiseau(o, l, h):  # Rouge-gorge sur sa branche
    fo(o, R4(-l, -h, l, h), ("PhotoCreme", "Papier", "PhotoBlanc"), 0.0005, 0.018, 2, 26); trait(o, [(-l + 0.003, -0.035), (-0.04, -0.028), (0.0, -0.03), (0.05, -0.02), (l - 0.004, -0.012)], 0.0028, "BoisFonce", 0.002); trait(o, [(0.045, -0.021), (0.066, 0.004)], 0.0018, "BoisFonce", 0.002)
    for x, y, a in ((-0.06, -0.022, 1.9), (-0.055, -0.042, -1.2), (0.068, 0.014, 1.2), (0.078, -0.004, 0.6), (0.06, -0.028, -1.4), (0.052, 0.008, 2.4)): c, s = math.cos(a), math.sin(a); fo(o, courbef([(x - 0.009 * c, y - 0.009 * s), (x + 0.0045 * s, y - 0.0045 * c), (x + 0.011 * c, y + 0.011 * s), (x - 0.0045 * s, y + 0.0045 * c)], 2), ("LivreVert", "LivreVertOmb", "LivreVertClr"), 0.003, 0.007, 2, 120)
    fo(o, [(0.012, -0.012), (0.044, -0.03), (0.047, -0.022), (0.02, 0.004)], ("BoisFonce", "PhotoCheveu3", "BoisClairOmb"), 0.0035, 0.01); fo(o, courbef([(-0.022, 0.0), (-0.012, -0.024), (0.008, -0.026), (0.024, -0.01), (0.018, 0.012), (-0.002, 0.03), (-0.018, 0.022)], 3), ("PhotoCheveu1", "PhotoCheveu2", "BoisClair"), 0.004, 0.009, 3, 70); fo(o, courbef([(-0.023, 0.004), (-0.014, -0.02), (0.0, -0.02), (0.004, -0.002), (-0.006, 0.012), (-0.018, 0.018)], 3), ("AfficheOrange", "OrangeSombre", "AfficheOrange"), 0.005, 0.008, 4, 90); fo(o, rondf(-0.008, 0.024, 0.0145, 0.013, 9), ("PhotoCheveu1", "PhotoCheveu2", "PhotoCheveu1"), 0.0055, 0.008, 5, 90); fo(o, courbef([(-0.02, 0.024), (-0.013, 0.013), (-0.004, 0.012), (-0.008, 0.024)], 2), "AfficheOrange", 0.006, 0.01); fo(o, [(-0.021, 0.026), (-0.021, 0.02), (-0.032, 0.022)], "Encre", 0.0065, 0.02); fo(o, rondf(-0.013, 0.027, 0.0022, n=6, k=1), "Encre", 0.007, 0.02); [trait(o, [(x, -0.024), (x - 0.001, -0.032)], 0.0009, "Encre", 0.0045) for x in (-0.004, 0.004)]
def tab1(o): encadre(o, erable, 0.3, 0.4, "BoisFonce", 0.024, 0.022)
def tab2(o): encadre(o, ruelle, 0.26, 0.22, "BoisFonce", 0.018)
def tab3(o): encadre(o, oiseau, 0.26, 0.22, "BoisFonce", 0.018)
def portemanteau(o):
    # Planche moulurée, crochets de laiton à double tête
    planche(o, -0.35, -0.022, -0.035, 0.35, 0, 0.075, "BoisFonce", 3, 0.007, 0.1, 0.0018); planche(o, -0.33, -0.028, -0.018, 0.33, -0.015, 0.058, "BoisClair", 6, 0.005, 0.1, 0.0015)
    for x in (-0.25, 0, 0.25):
        sur(o, lambda d: tourne(d, [(0, 0.019), (0.004, 0.018), (0.007, 0.0005)], LAIT, 2, 0.03, 9), TR(x, -0.0275, 0.01) @ Matrix.Rotation(math.pi / 2, 4, "X"))
        o.tube(courbe([(x, -0.03, 0.005), (x, -0.052, -0.008), (x, -0.072, 0.0), (x, -0.078, 0.022)], 0.01), 0.0058, "Laiton", 6); o.tube(courbe([(x, -0.03, 0.018), (x, -0.062, 0.04), (x, -0.09, 0.068)], 0.014), 0.0058, "Laiton", 6)
        for y, z in ((-0.078, 0.026), (-0.093, 0.072)): sur(o, lambda d: tourne(d, [(-0.009, 0.0005), (-0.006, 0.0075), (0, 0.0095), (0.006, 0.0075), (0.009, 0.0005)], LAIT, 1, 0.02, 7), TR(x, y, z))

def sacentree(o):
    # Besace de toile verte, rabat, sangles de cuir
    T = VERT; mou(o, -0.155, -0.125, -0.64, 0.155, -0.012, -0.34, 0.03, T, 4, (0.012, 0.018, 0.0), 0.012, 0.006, pas=0.055, f=6)
    nu, nv = 10, 9
    def P(i, j): u, t = i / nu * 2 - 1, j / nv; s = t * 0.31; y, z = (-0.02 - s, -0.325 + 0.012 * math.sin(s * 20)) if s < 0.115 else (-0.137 - 0.017 * (1 - u * u) - 0.012 * math.sin(min(1, (s - 0.115) / 0.15) * math.pi / 2), -0.325 - (s - 0.115)); return Vector((u * (0.163 - 0.012 * t * t - 0.018 * (1 - t) ** 5), y + 0.006 * perlin(Vector((u * 2, t * 4, 3))), z + 0.006 * perlin(Vector((u * 2.5, t * 2, 7))) + (0.02 * u * u if j == nv else -0.014 * u * u if j == 0 else 0)))
    grille(o, P, nu, nv, lambda i, j, m: "LivreVertOmb" if j == nv - 1 or i in (0, nu - 1) else ton(m, ("LivreVertClr", "LivreVert", "VertSauge"), 9, 2)); 
    for x in (-0.08, 0.08): mou(o, x - 0.013, -0.176, -0.565, x + 0.013, -0.158, -0.43, 0.004, trio("Cuir"), 3, bosse=0.0015, pas=0.03); boucle(o, [Vector((x + a, -0.18, -0.52 + b)) for a, b in ((-0.018, -0.013), (0.018, -0.013), (0.018, 0.013), (-0.018, 0.013))], 0.0028, "Laiton", 5)
    m, r, y0 = "Cuir", 0.0085, -0.05
    b = -0.35; X = 0.135
    o.tube(courbe([(-X, y0 - 0.01, b), (-X * 0.82, y0, b * 0.55), (-0.025, -0.05, -0.03), (0, -0.053, 0.009), (0.025, -0.05, -0.03), (X * 0.82, y0, b * 0.55), (X, y0 - 0.01, b)], 0.03), r, m, 6)
def penderie(o):
    cote = lambda *a: planche(o, *a[:6], "BoisFonce", a[6], 0.006, 0.17, 0.002); face = lambda *a: planche(o, *a[:6], "BoisClair", a[6], 0.006, 0.15, 0.002); fil_ = "Laiton"
    for s in (-1, 1):
        a, b = sorted((s * 0.7, s * 0.667)); cote(a, -0.315, 0, b, 0.325, 2.205, 3 + s); a, b = sorted((s * 0.7, s * 0.64)); face(a, -0.325, 0, b, -0.293, 2.2, 7 + s); a, b = sorted((s * 0.667, s * 0.485)); face(a, 0.302, 0, b, 0.332, 2.2, 11 + s)
    face(-0.49, 0.302, 2.18, 0.49, 0.332, 2.202, 15); o.boite(-0.49, 0.302, 0.004, 0.49, 0.34, 0.0105, "BoisFonce", 0); cote(-0.7, -0.31, 2.2, 0.7, 0.325, 2.25, 17); face(-0.645, -0.322, 2.115, 0.645, -0.297, 2.2, 19); face(-0.7, -0.325, 2.198, 0.7, -0.29, 2.262, 21)
    for k in range(23): x = -0.66 + k * 0.06; mou(o, x - 0.018, -0.329, 2.212, x + 0.018, -0.318, 2.246, 0.004, trio("BoisFonce"), k, bosse=0.0006, pas=0.05)
    o.tube([(-0.67, 0, 2.02), (0.67, 0, 2.02)], 0.014, fil_, 8)
    for s in (-1, 1): sur(o, lambda d: tourne(d, [(0, 0.034), (0.008, 0.032), (0.018, 0.02), (0.02, 0.001)], trio(fil_), 2, 0.03, 9), TR(s * 0.667, 0, 2.02) @ Matrix.Rotation(-s * math.pi / 2, 4, "Y"))
def fond(o):
    """Le fond qui coulisse : 1 m de large, encoche pour le câble."""
    o.boite(-0.5, -0.004, 0.05, 0.5, 0.02, 2.198, "BoisFonce", 0); [o.boite(a, -0.004, 0.0015, b, 0.02, 0.05, "BoisFonce", 0) for a, b in ((-0.5, -0.24), (-0.16, 0.5))]
    t = use(trio("CremeEmail"), 8, 0.52)
    for k in range(6):
        a = -0.5 + k / 6; b = a + 1 / 6
        planche(o, a + 0.002, -0.019, 0.05, b - 0.002, 0.0, 2.198, "BoisClair", 30 + k, 0.004, 0.14, 0.0015)

def gaine(o, A, tons, bas=None, haut=None, f=16, g=0):
    n = len(A[0]); som = [Vector(p) for a in A for p in a]; F = []
    for j in range(len(A) - 1):
        for k in range(n):
            q = (j * n + k, j * n + (k + 1) % n, j * n + n + (k + 1) % n, j * n + n + k)
            for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3])) if (j + k) % 2 else ((q[0], q[1], q[3]), (q[1], q[2], q[3])): F.append((ton(sum((som[w] for w in q), Vector()) / 4 if callable(tons) else (som[t[0]] + som[t[1]] + som[t[2]]) / 3, tons, f, g), t))
    if bas: F.append((bas, tuple(range(n))[::-1]))
    if haut: F.append((haut, tuple(range(len(som) - n, len(som)))))
    maille(o, som, F)
FORME = ((0.128, 0.022, 0.058), (0.112, 0.034, 0.074), (0.06, 0.0365, 0.08), (0.0, 0.035, 0.078), (-0.045, 0.039, 0.062), (-0.095, 0.0395, 0.05), (-0.128, 0.029, 0.04), (-0.142, 0.012, 0.024))
def soulier(o, tons, semelle, tige=0, lacets=None, bout=None, g=0, k=1.0):
    A = [[(-w, y, 0.022), (-w * 1.02, y, 0.022 + h * 0.45), (-w * 0.74, y, 0.022 + h * 0.84), (-w * 0.26, y, 0.022 + h), (w * 0.26, y, 0.022 + h), (w * 0.74, y, 0.022 + h * 0.84), (w * 1.02, y, 0.022 + h * 0.45), (w, y, 0.022)] for y, w, h in FORME]; A = [[Vector(p) + Vector((perlin(Vector((j, i * 0.7, g))), 0, perlin(Vector((j, i * 0.7, g + 4))))) * 0.0035 for i, p in enumerate(a)] for j, a in enumerate(A)]
    gaine(o, A, (lambda p: bout if p.y < -0.088 and p.z < 0.07 else ton(p, tons, 22, g)) if bout else tons, semelle, semelle, 22, g)
    C = [(w * 1.13 * s, y * 1.035) for s, L in ((-1, FORME), (1, FORME[::-1])) for y, w, h in L]; gaine(o, [[(x, y, z) for x, y in C][::-1] for z in (0.0, 0.026)], trio(semelle) if semelle in ("CremeEmail",) else (semelle,) * 3, semelle, semelle); o.boite(-0.03, 0.03, 0.0, 0.03, 0.125, 0.008, semelle, 0)
    if tige:
        E = [[(0.036 * r * math.cos(a), 0.066 + dy + 0.047 * r * math.sin(a), z) for a in [i * math.pi / 5 for i in range(10)]] for z, r, dy in ((0.05, 0.95, 0), (0.1, 1.0, 0.0), (0.1 + (tige - 0.1) * 0.5, 1.04, 0.004), (tige, 1.14, 0.002))]; E = [[Vector(p) + Vector((perlin(Vector((j * 0.9, i, g))), perlin(Vector((j * 0.9, i, g + 3))), 0)) * 0.006 for i, p in enumerate(a)] for j, a in enumerate(E)]; gaine(o, E, tons, None, "Encre", 14, g); boucle(o, E[-1], 0.0045, tons[1] if not callable(tons) else "Encre", 5)
        L = [(0.066 - 0.049 - 0.004, 0.085 + q * (tige - 0.1) / 4) for q in range(4)]
    else:
        E = [Vector((0.026 * math.cos(a), 0.068 + 0.044 * math.sin(a), 0.1035 + 0.008 * math.sin(a))) for a in [i * math.pi / 5 for i in range(10)]]; boucle(o, E, 0.006, tons[1], 5); maille(o, [p + Vector((0, 0, 0.001)) for p in E], [("Encre", tuple(range(10)))]); L = [(0.012 - q * 0.017, 0.1015 - q * 0.0055) for q in range(4)]
    if lacets:
        for q, (y, z) in enumerate(L): o.tube([(-0.02, y + 0.004, z), (0, y - 0.004 * (1 if tige else 0.3), z + 0.004), (0.02, y + 0.004, z)], 0.0026, lacets, 4)
        y, z = L[0] if not tige else L[-1]; [o.tube([(0, y, z + 0.004), (s * 0.018, y - 0.008, z + 0.014), (s * 0.026, y - 0.01, z), (s * 0.006, y - 0.006, z - 0.002)], 0.0022, lacets, 4) for s in (-1, 1)]
def paire(o, x, y, tours, f):
    for s, a in zip((-1, 1), tours): sur(o, f, TR(x + s * 0.05, y + 0.012 * s, 0, a))
def chaussures(o, gauche=True, droite=True):
    """Gauche : x = 0 ; droite : x = 0,3 pour la photo. Place réelle donnée par l'intégration."""
    R, B = ("RougeEmail", "RougeEmailOmb", "LivreRouge"), ("BleuEmail", "BleuSombre", "BleuClair")
    if gauche: paire(o, 0, 0, (4, -7), lambda d: soulier(d, R, "PlastiqueNoir", 0.27, None, None, 3))
    if droite: paire(o, 0.3, 0, (-3, 8), lambda d: soulier(d, OCRE, "CuirFonce", 0, "CuirFonce", None, 4))

def boitechauss(o):
    # Carton, couvercle bleu posé de travers, papier de soie
    M = trio("Carton"); mou(o, -0.18, -0.16, 0, 0.18, 0.16, 0.145, 0.004, M, 3, bosse=0.002, pas=0.08); H = random.Random(4)
    for k in range(9): a = H.uniform(-0.15, 0.15); s = (-1, 1)[k % 2]; maille(o, [Vector((a - 0.04, s * 0.155, 0.143)), Vector((a + 0.045, s * 0.155, 0.143)), Vector((a + 0.03, s * 0.183, 0.128 + H.uniform(-0.01, 0.01))), Vector((a - 0.015, s * 0.19, 0.112 + H.uniform(-0.01, 0.012)))][::s], [("PhotoBlanc", (0, 1, 2)), ("PhotoCreme", (0, 2, 3))])
    sur(o, lambda d: mou(d, -0.188, -0.168, 0, 0.188, 0.168, 0.042, 0.005, B_(), 5, bosse=0.002, pas=0.075), TR(0.004, 0, 0.138, 3) @ Matrix.Rotation(0.035, 4, "Y")); y = -0.1625
    o.boite(-0.075, y - 0.0012, 0.03, 0.075, y + 0.004, 0.105, "Papier", 0); o.boite(-0.065, y - 0.0022, 0.085, 0.03, y, 0.094, "Encre", 0); [o.boite(-0.065, y - 0.002, 0.042 + q * 0.013, 0.02 - q * 0.02, y, 0.0455 + q * 0.013, "LibelleGris", 0) for q in range(3)]; o.boite(0.04, y - 0.002, 0.04, 0.066, y, 0.072, "OrangeEmail", 0)
def B_(): return ("BleuEmail", "BleuSombre", "BleuClair")

def valise(o):
    M, C, L = (trio("Cuir"), trio("CuirFonce"), LAIT); mou(o, -0.26, -0.18, 0, 0.26, 0.2, 0.17, 0.022, M, 4, (0, 0, 0.006), 0.004, 0.002, pas=0.075, f=6); boucle(o, [Vector((x, y, 0.098)) for x, y in [(-0.245 + 0.49 * k / 8, -0.183) for k in range(9)] + [(0.263, -0.16 + 0.34 * k / 5) for k in range(6)] + [(0.245 - 0.49 * k / 8, 0.203) for k in range(9)] + [(-0.263, 0.18 - 0.34 * k / 5) for k in range(6)]], 0.005, C[0], 5)
    for sx in (-1, 1):
        for sy in (-0.18, 0.2):
            for z in (0.0, 0.17): mou(o, sx * 0.264 - 0.031 * (sx > 0) - 0.0 * sx, sy - (0.006 if sy < 0 else 0.028), z - (0.002 if z == 0 else 0.028), sx * 0.264 + 0.031 * (sx < 0), sy + (0.028 if sy < 0 else 0.006), z + (0.03 if z == 0 else 0.006), 0.009, C, int(sx * 3 + sy * 20 + z * 30) + 12, bosse=0.0012, pas=0.03)
    o.tube(courbe([(-0.055, -0.185, 0.085), (-0.05, -0.215, 0.088), (0, -0.226, 0.09), (0.05, -0.215, 0.088), (0.055, -0.185, 0.085)], 0.018), 0.0095, C[0], 7)
    for s in (-1, 1):
        mou(o, s * 0.15 - 0.016, -0.187, 0.002, s * 0.15 + 0.016, 0.206, 0.181, 0.004, C, 7 + s, bosse=0.0012, pas=0.07); boucle(o, [Vector((s * 0.15 + a, -0.192, 0.1 + b)) for a, b in ((-0.022, -0.017), (0.022, -0.017), (0.022, 0.017), (-0.022, 0.017))], 0.0032, "Laiton", 5)
    d = Objet("d")  # étiquettes de voyage sur le dessus, à plat
    fo(d, [(-0.09, -0.07), (0.01, -0.05), (-0.005, 0.02), (-0.105, 0.0)], ("Papier", "PapierOmbre", "Papier"), 0, 0.03); fo(d, [(-0.085, -0.06), (0.002, -0.043), (-0.004, -0.018), (-0.09, -0.035)], "BleuClair", 0.001, 0.05); fo(d, [(-0.078, -0.033), (-0.05, -0.008), (-0.03, -0.024)], "PhotoNuit2", 0.002, 0.05); fo(d, rondf(0.055, 0.08, 0.042, n=11), ("AfficheOrange", "OrangeSombre", "AfficheOrange"), 0, 0.03); fo(d, rondf(0.055, 0.08, 0.032, n=11), "PhotoBlanc", 0.001, 0.03); fo(d, etoile(0.055, 0.08, 0.024), "RougeEmail", 0.002, 0.05); aplatir(o, d, lambda p: (p.x, p.y, p.z), lambda p: Vector((p.x, p.y, 0.1835)))

def vetement(o, bas, ourlet, tons, manche=0.66, bois="BoisClair", details=(), g=0, plis=0.2, epaule=0.19, col="V"):
    o.tube([(0, 0.0185 * math.cos(a), 0.0185 * math.sin(a)) for a in [math.pi * (1.05 - q * 0.16) for q in range(8)]] + [(0, 0.004, -0.024), (0, 0, -0.06)], 0.003, "MetalFonce", 5); o.tube([(0, -0.17, -0.124), (0, -0.07, -0.078), (0, 0, -0.062), (0, 0.07, -0.078), (0, 0.17, -0.124)], 0.0085, bois, 6); n, m = (18, max(3, round((bas - 0.2) / 0.11))) if not callable(tons) else (24, round((bas - 0.2) / 0.031)); E = epaule
    L = [(-0.088, 0.058, 0.027), (-0.105, 0.125, 0.033), (-0.138, E, 0.036), (-0.2, E + 0.004, 0.043)] + [(-0.2 - (bas - 0.2) * (q + 1) / m, E + 0.004 + (ourlet - E) * lisse(max(0, (q + 1) / m * 1.25 - 0.25)) - 0.014 * math.sin(math.pi * (q + 1) / m), 0.043 + 0.006 * (q + 1) / m) for q in range(m)]; A = []
    for z, w, e in L:
        t = lisse((-z - 0.25) / 0.6); a = []
        for k in range(n): u = 2 * math.pi * k / n; x = e * math.copysign(abs(math.sin(u)) ** 0.75, math.sin(u)); p = Vector((x * (1 + plis * t * math.sin(u * 6 + g + z * 1.5) - 0.1 * t), w * math.cos(u), z)); a.append(p + Vector((perlin(Vector((p.y * 9, z * 7, g + (1 if x > 0 else 5)))) * 0.007, perlin(Vector((z * 6, u, g))) * 0.007, 0.012 * perlin(Vector((u * 1.5, g, 2))) if z == L[-1][0] else 0)))
        A.append(a)
    B = [a[::-1] for a in A]; d = Objet("c"); gaine(d, B, tons, "Encre", None, 9, g); arbre = BVHTree.FromBMesh(d.bm)
    if manche:
        for s in (-1, 1):
            h = manche; K = [Vector((0.0, s * (E - 0.018), -0.142)), Vector((0.0, s * (E + 0.018), -0.24)), Vector((0.003, s * (E + 0.026), -0.24 - (h - 0.24) * 0.4)), Vector((0.008, s * (E + 0.02), -0.24 - (h - 0.24) * 0.75)), Vector((0.012, s * (E + 0.012), -h))]; Q = []
            if callable(tons): K = [K[0]] + courbe(K[1:], 0.031)
            for j, c in enumerate(K): r = 0.032 if j == 0 else 0.037 - 0.006 * j / len(K); Q.append([c + Vector((r * 0.95 * math.cos(q * math.pi / 4), r * 0.9 * math.sin(q * math.pi / 4), (0.02 * -s * math.sin(q * math.pi / 4)) if j == 0 else 0)) * (1) + Vector((perlin(Vector((j, q * 0.8, g))), perlin(Vector((j, q * 0.8, g + 6))), 0)) * 0.006 for q in range(8)][::-1])
            gaine(d, [a[::-1] for a in Q[::-1]][::1], tons, "Encre", None, 9, g + s)
    S = lambda y, z, e=0.004: (lambda h: h + Vector((e, 0, 0)) if h else Vector((0.045 + e, y, z)))(arbre.ray_cast(Vector((0.4, y, z)), Vector((-1, 0, 0)))[0])
    def pan_(P, mat, e=0.007, nn=6):
        """Pièce de tissu qui suit le vêtement : P = quatre coins (y, z)."""
        a, b, c, f = [Vector(p) for p in P]; G = lambda i, j: S(*(a.lerp(b, i / nn).lerp(f.lerp(c, i / nn), j / nn)), e); grille(d, G, nn, nn, trio(mat) if isinstance(mat, str) else mat, 14, g)
    for q in details:
        if q[0] == "bouton": [sur(d, lambda w: tourne(w, [(-0.003, 0.0105), (0.003, 0.0105), (0.0045, 0.007), (0.0046, 0.0005)], trio(q[1]), 1, 0.02, 8), Matrix.Translation(S(q[2], z)) @ Matrix.Rotation(math.pi / 2, 4, "Y")) for z in q[3]]
        elif q[0] == "poche": [pan_([(s * q[2] - q[3], q[4] - q[5]), (s * q[2] + q[3], q[4] - q[5]), (s * q[2] + q[3], q[4]), (s * q[2] - q[3], q[4])], q[1], 0.007, 3) for s in ((-1, 1) if q[2] else (1,))]
        elif q[0] == "revers": [pan_([(s * 0.005, q[2]), (s * 0.012, q[2]), (s * 0.095, -0.15), (s * 0.05, -0.1)], q[1], 0.009, 4) for s in (-1, 1)]
        elif q[0] == "ligne": d.tube([S(0.004 * math.sin(k * 2), -0.11 - (bas - 0.125) * k / 9, 0.002) for k in range(10)], 0.0032, q[1], 4)
        elif q[0] == "ceinture": boucle(d, [Vector(((e := 0.047) * math.copysign(abs(math.sin(a)) ** 0.75, math.sin(a)) * 1.12, (E - 0.004) * math.cos(a), q[2])) for a in [k * math.pi / 10 for k in range(20)]], 0.013, q[1], 6); boucle(d, [S(a, q[2] + b, 0.016) for a, b in ((-0.02, -0.018), (0.02, -0.018), (0.02, 0.018), (-0.02, 0.018))], 0.0035, "Laiton", 5)
        elif q[0] == "brandebourg": [(sur(d, lambda w: manche_(w, z), Matrix.Translation(S(0, z, 0.006))), d.tube([S(-0.05, z, 0.004), S(0, z + 0.004, 0.007), S(0.05, z, 0.004)], 0.0028, "PhotoCreme", 4)) for z in q[1]]
        elif q[0] == "capuche": mou(d, -0.075, -0.095, -0.21, -0.02, 0.095, -0.07, 0.025, tons if not callable(tons) else trio("ManteauVert"), 4, (0.012, 0, 0.01), 0.012, 0.004, pas=0.05); [pan_([(s * 0.008, -0.2), (s * 0.03, -0.2), (s * 0.1, -0.11), (s * 0.055, -0.095)], q[1], 0.012, 4) for s in (-1, 1)]
        elif q[0] == "fourrure":
            for k in range(26): a = k * 2 * math.pi / 26; mou(d, 0.036 * math.sin(a) - 0.016, 0.083 * math.cos(a) - 0.018, -0.12 - 0.012 * abs(math.cos(a)), 0.036 * math.sin(a) + 0.016, 0.083 * math.cos(a) + 0.018, -0.082 - 0.012 * abs(math.cos(a)), 0.012, trio(q[1]), k, bosse=0.006, pas=0.05)
        elif q[0] == "pois":
            H = random.Random(g + 3)
            for k in range(q[3] if len(q) > 3 else 26): y, z = E * 0.85 * (2 * (k * 0.7549 % 1) - 1), -0.17 - (bas - 0.2) * (k * 0.5698 % 1); p = S(y, z, 0.0035); r = q[2]; maille(d, [p] + [p + Vector((0, r * w * math.cos(a), r * w * math.sin(a))) for i in range(10) for w, a in [((1, 0.55 if q[1] != "rond" else 1)[i % 2], i * math.pi / 5 + k)]], [(q[4 + k % (len(q) - 4)], (0, i + 1, (i + 1) % 10 + 1)) for i in range(10)])
        elif q[0] == "bas": boucle(d, [p * 1.0 + Vector((0, 0, 0.004)) for p in A[-1]], q[2], q[1], 5)
        elif q[0] == "coltub": boucle(d, [Vector((p.x * 1.1, p.y * 1.05, p.z + 0.004)) for p in A[0]], q[2], q[1], 6)
    pose_(o, d, Matrix.Identity(4))
def manche_(w, z): manche(w, (0, -0.022, 0), (0, 0.022, 0), 0.006, 0.006, "BoisClair", 2)
def raye(a, b, pas=0.05, part=0.5): return lambda p: ton(p, a if (p.z / pas) % 1 < part else b, 12, 2)
def carreaux(p): i, j = (p.y / 0.06) % 1 < 0.5, (p.z / 0.06) % 1 < 0.5; return "RougeEmailOmb" if i and j else "LivreRouge" if i or j else "CremeEmail"
MB, MO, MV, MG = trio("ManteauBleu"), OCRE, trio("ManteauVert"), trio("ManteauGris")
GARDE = [  # laines et cotons, couleurs douces
    dict(bas=1.12, ourlet=0.215, tons=MB, g=1, details=(("ligne", "ManteauBleuOmb"), ("revers", "ManteauBleu", -0.36), ("bouton", "Laiton", 0.03, (-0.42, -0.55, -0.68)), ("bouton", "Laiton", -0.03, (-0.42, -0.55, -0.68)), ("poche", "ManteauBleuOmb", 0.11, 0.05, -0.72, 0.035))),
    dict(bas=0.72, ourlet=0.2, tons=carreaux, g=2, manche=0.62, details=(("ligne", "CremeEmail"), ("bouton", "PhotoBlanc", 0, (-0.2, -0.3, -0.4, -0.5, -0.6)), ("coltub", "LivreRouge", 0.012))),
    dict(bas=1.18, ourlet=0.21, tons=MO, g=3, details=(("ligne", "ManteauOcreOmb"), ("revers", "ManteauOcreClr", -0.34), ("ceinture", "CuirFonce", -0.62), ("poche", "ManteauOcreOmb", 0.11, 0.05, -0.76, 0.12))),
    dict(bas=0.98, ourlet=0.235, tons=ROSE, g=4, manche=0.3, plis=0.34, epaule=0.165, details=(("pois", "rond", 0.0095, 34, "PhotoBlanc"), ("ceinture", "CremeEmail", -0.5), ("coltub", "CremeEmail", 0.009))),
    dict(bas=0.95, ourlet=0.21, tons=VERT, g=5, details=(("capuche", "LivreVertClr"), ("ligne", "LivreVertOmb"), ("brandebourg", (-0.3, -0.44, -0.58)), ("poche", "LivreVertClr", 0.11, 0.055, -0.66, 0.13))),
    dict(bas=0.7, ourlet=0.195, tons=raye(trio("CremeEmail"), ("BleuEmail", "BleuSombre", "BleuClair"), 0.062, 0.6), g=6, manche=0.64, plis=0.1, details=(("bas", "BleuSombre", 0.012), ("coltub", "BleuSombre", 0.011))),
    dict(bas=1.2, ourlet=0.215, tons=trio("Cuir"), g=7, details=(("fourrure", "Plaid"), ("ligne", "CuirFonce"), ("bouton", "CuirFonce", 0.025, (-0.32, -0.5, -0.68)), ("poche", "CuirFonce", 0.11, 0.055, -0.7, 0.035))),
    dict(bas=0.9, ourlet=0.21, tons=MG, g=8, details=(("ligne", "ManteauGrisOmb"), ("revers", "ManteauGrisClr", -0.42), ("bouton", "Encre", 0.0, (-0.46, -0.58)), ("poche", "ManteauGrisOmb", 0.11, 0.05, -0.62, 0.035)))]
