"""Le garde d'Altéa, sur le squelette d'Elias. A : le veilleur (blouson, cravate, casquette plate). B : l'agent (gilet clair, casquette souple).
Reprend les mains, les jambes et le visage de Blender/elias.py, morceau par morceau."""
import os, sys
import outils
from outils import *
from mathutils import noise

BASE = os.path.dirname(os.path.abspath(outils.__file__))
_src = open(os.path.join(BASE, "elias.py"), encoding="utf-8").read().split("\n# ---------- ")
_part = {s.split(" ----------")[0].split(" :")[0]: "# " + s for s in _src[1:]}
perlin = lambda v: noise.noise(v, noise_basis="PERLIN_ORIGINAL")
TETE, _ = _part["Tête"].split("# Cheveux :")


class Garde:
    def __init__(self, nom):
        self.nom, self.g = nom, {"__name__": "corps", "__file__": os.path.join(BASE, "elias.py")}
        exec(compile(_src[0] + "\n# " + _part["Squelette"][2:], "squelette", "exec"), self.g)
        self.sq, self.c, self.t, self.r = self.g["sq"], self.g["corps"], self.g["tete"], []
        self.sq.name, self.c.nom, self.t.nom = nom, nom + "Corps", nom + "Tete"

    def reprend(self, code, noms):
        """Exécute un morceau d'Elias, puis change ses couleurs."""
        a, b = len(self.c.mats), len(self.t.mats); exec(compile(code, "elias", "exec"), self.g)
        for p, d in ((self.c, a), (self.t, b)): p.mats[d:] = [noms.get(m, m) for m in p.mats[d:]]

    def torse(self, anneaux, mat, plis, n=14):
        """anneaux : (z, demi-largeur, profondeur, centre). Sert ensuite de surface pour tout ce qui est posé dessus."""
        g = self.g; self.r = anneaux
        g["tissu"](self.c, [g["rond"]((0, cy, z), g["X"], g["DEVANT"], a, b, n, .86) for z, a, b, cy in anneaux], mat, g["buste"], lambda i, k: plis, True, (True, True), 4)

    def surface(self, x, z, dos, e):
        """Point du torse à x, z, écarté de e."""
        r = self.r; i = next((i for i in range(len(r) - 1) if r[i + 1][0] >= z), len(r) - 2); t = (z - r[i][0]) / (r[i + 1][0] - r[i][0])
        a, b, cy = [r[i][k] + (r[i + 1][k] - r[i][k]) * t for k in (1, 2, 3)]; q = 2 / .86
        return Vector((x, cy + (1 if dos else -1) * (b * max(0, 1 - min(1, abs(x) / a) ** q) ** (1 / q) + e), z))

    def bande(self, rangs, mat, e=.008, nx=4, dos=False, poids=None, ep=.012):
        """Pièce cousue sur le torse. rangs : (z, x1, x2), de bas en haut."""
        L = len(rangs); som = [self.surface(x1 + (x2 - x1) * j / nx, z, dos, d) for d in (e, e - ep) for z, x1, x2 in rangs for j in range(nx + 1)]
        N, w = L * (nx + 1), nx + 1; F = []
        for i in range(L - 1):
            for j in range(nx):
                a = i * w + j; q = (a, a + 1, a + w + 1, a + w); F += [q, tuple(N + k for k in q[::-1])]
        bord = [j for j in range(w)] + [i * w + nx for i in range(1, L)] + [(L - 1) * w + j for j in range(nx - 1, -1, -1)] + [i * w for i in range(L - 2, 0, -1)]
        F += [(p, N + p, N + q, q) for p, q in zip(bord, bord[1:] + bord[:1])]
        self.c.ajoute(som, F, mat, poids or self.g["buste"])

    def texte(self, mots, x, z, haut, mat, dos=False, e=.012):
        k = bpy.data.curves.new("t", "FONT"); k.body, k.size, k.resolution_u, k.align_x, k.align_y = mots, haut * 1.4, 1, "CENTER", "CENTER"
        ob = bpy.data.objects.new("t", k); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update()
        me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); c = self.c; d = len(c.som)
        for v in me.vertices:
            p = self.surface(x + v.co.x * (-1 if dos else 1), z + v.co.y, dos, e); c.som.append(p); c.poids.append(self.g["buste"](p))
        for f in me.polygons:
            t = [d + i for i in f.vertices]; n = (c.som[t[1]] - c.som[t[0]]).cross(c.som[t[2]] - c.som[t[0]]); c.fac.append(t if (n.y > 0) == dos else t[::-1]); c.mats.append(mat)
        bpy.data.objects.remove(ob); bpy.data.curves.remove(k); bpy.data.meshes.remove(me)

    def tour(self, o, an, mat, poids, n=12, puissance=1.0):
        """Volume tourné : (z, largeur, profondeur, centre)."""
        g = self.g; o.anneaux([g["rond"]((0, cy, z), g["X"], g["DEVANT"], a, b, n, puissance) for z, a, b, cy in an], mat, poids)

    def baton(self, o, p1, p2, r1, r2, mat, poids, n=8):
        a, b = Vector(p1), Vector(p2); d = (b - a).normalized(); u = d.orthogonal().normalized(); o.anneaux([self.g["rond"](p, u, d.cross(u), r, r, n) for p, r in ((a, r1), (b, r2))], mat, poids)

    def visiere(self, avance, chute, ouv, mat, z=1.722, a=.086, b=.115, ep=.007):
        """Croissant devant la casquette."""
        som, n = [], 10
        for d in (0, -ep):
            for k in range(n + 1):
                t = math.radians(-ouv + 2 * ouv * k / n); s = math.cos(t * 90 / ouv) ** .7 if abs(k * 2 - n) < n else 0
                p = Vector((math.sin(t) * a, .010 - math.cos(t) * b, z)); som += [p + Vector((0, .006, d)), p + Vector((math.sin(t) * avance * s * .25, -avance * s, d - chute * s - .010 * abs(math.sin(t)) * s))]
        F, m = [], 2 * (n + 1)
        for k in range(n):
            q = (2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2); F += [q, tuple(m + i for i in q[::-1]), (2 * k + 1, m + 2 * k + 1, m + 2 * k + 3, 2 * k + 3), (2 * k, 2 * k + 2, m + 2 * k + 2, m + 2 * k)]
        F += [(0, m, m + 1, 1), (2 * n, 2 * n + 1, m + 2 * n + 1, m + 2 * n)]; self.t.ajoute(som, F, mat, "Tete")

    def nuque(self, mat, bas, r=(.079, .114)):
        """Cheveux courts sous la casquette, d'une tempe à l'autre par l'arrière."""
        n, som = 12, []
        for k in range(n + 1):
            t = math.radians(80 + 200 * k / n); s, c = math.sin(t), -math.cos(t); u = max(0, c); j = .004 * (1 if k % 2 else -1)
            for z, e in ((1.735, 0), (1.690, .003), (bas + .045 * (1 - u) + j, 0), (1.700, -.02)): som.append(Vector((s * (r[0] + e), .010 + c * (r[1] + e - .010 * u * (z < 1.68)), z)))
        F = [(k * 4 + i, k * 4 + (i + 1) % 4, k * 4 + 4 + (i + 1) % 4, k * 4 + 4 + i) for k in range(n) for i in range(4)] + [(0, 1, 2, 3), (n * 4 + 3, n * 4 + 2, n * 4 + 1, n * 4)]
        self.t.ajoute(som, F, mat, "Tete")

    def fini(self, matiere, haut=1.0):
        for i, p in enumerate(self.t.som):
            k = 1 + .07 * max(0, min(1, (p.z - 1.5) / .05)); self.t.som[i] = Vector((p.x * k, .01 + (p.y - .01) * k, 1.55 + (p.z - 1.55) * k if p.z > 1.55 else p.z)) - Vector((0, 0, .030 * max(0, min(1, (p.z - 1.44) / .06))))
        for o, f in ((self.c, 5), (self.t, 11)):      # nuances au bruit de Perlin, une par facette
            for i, F in enumerate(o.fac):
                if o.mats[i] in UNIS: continue
                b = perlin(sum((o.som[k] for k in F), Vector()) / len(F) * f + Vector((3.1, 1.7, .4))); o.mats[i] += "Clr" if b > .15 else "Omb" if b < -.15 else ""
        for m in set(self.c.mats + self.t.mats): matiere(m)
        return self.c.fini(self.sq), self.t.fini(self.sq)


UNIS = {"Oeil", "AlteaBlancTexte", "VoyantVert", "Boucle", "LaitonBadge", "PlastiqueNoir"}
JAMBE = _part["Pantalon et bottes"]

def souliers(code):
    """Pantalon droit jusqu'à la chaussure, sans la tige des bottes."""
    code = code.replace("(.292,.100,.064,.071,.003)]", "(.292,.100,.068,.077,.007),(.205,.100,.066,.078,.007),(.130,.100,.069,.085,.009),(.088,.100,.066,.083,.001)]").replace(".010,.008,0)[i]", ".010,.008,.008,.008,.006,0)[i]")
    return "\n".join(l for l in code.split("\n") if "corps.anneaux([J(.300" not in l and "for z in (.225,.155)" not in l)

def ceinture(G, a, b, cy, mat, boucle):
    G.tour(G.c, [(.893, a - .006, b - .006, cy), (.897, a, b, cy), (.941, a, b, cy), (.945, a - .006, b - .006, cy)], mat, "Bassin", 12, .84)
    y = cy - b; G.g["prisme"](G.c, [(-.034, y + .003, .891), (.034, y + .003, .891), (.034, y + .003, .947), (-.034, y + .003, .947)], (0, -.013, 0), boucle, "Bassin")
    G.g["prisme"](G.c, [(-.020, y - .009, .903), (.020, y - .009, .903), (.020, y - .009, .935), (-.020, y - .009, .935)], (0, -.004, 0), mat, "Bassin")

def lampe(G, x, y):
    for z1, z2, r1, r2, m in ((.775, .905, .017, .017, "PlastiqueNoir"), (.905, .930, .017, .027, "MetalFonce"), (.930, .958, .027, .027, "MetalFonce"), (.840, .872, .021, .021, "GantNoir")): G.baton(G.c, (x, y, z1), (x, y, z2), r1, r2, m, "Bassin")

def talkie(G, c, poids, antenne=.11, t=(.052, .034, .100)):
    x, y, z = c; G.c.boite(c, t, "PlastiqueNoir", poids); G.baton(G.c, (x + .015, y, z + t[2] / 2), (x + .015, y, z + t[2] / 2 + antenne), .006, .004, "PlastiqueNoir", poids, 6)
    s = 1 if y > 0 else -1; G.c.boite((x, y + s * t[1] / 2, z - .018), (t[0] * .7, .006, .034), "MetalFonce", poids); G.c.boite((x - .012, y + s * t[1] / 2, z + .026), (.010, .008, .008), "VoyantVert", poids)


def veilleur(matiere):
    G = Garde("GardeA"); c, t, g = G.c, G.t, G.g; N = "AlteaNuit"
    G.torse([(.936, .172, .138, -.004), (.950, .186, .152, -.006), (.985, .190, .160, -.010), (1.04, .200, .176, -.016), (1.11, .203, .184, -.020), (1.18, .204, .176, -.014), (1.26, .211, .158, .002), (1.33, .218, .146, .012), (1.395, .217, .132, .018), (1.442, .190, .113, .021), (1.474, .128, .090, .022)], N, .0042)
    G.bande([(.940, -.150, .150), (.982, -.156, .156)], "AlteaNuitOmb", .009, 8); G.bande([(.940, -.150, .150), (.982, -.156, .156)], "AlteaNuitOmb", .009, 8, True)
    # Chemise, cravate, revers
    G.bande([(1.275, -.004, .004), (1.34, -.026, .026), (1.40, -.046, .046), (1.462, -.058, .058)], "AlteaBlanc", .010, 4)
    G.bande([(1.272, -.004, .004), (1.300, -.017, .017), (1.40, -.013, .013), (1.432, -.010, .010)], "AlteaBleu", .017, 2); G.bande([(1.428, -.012, .012), (1.455, -.019, .019)], "AlteaBleu", .021, 2)
    for m in (-1, 1):
        G.bande([(1.245, *sorted((0, m * .006))), (1.33, *sorted((m * .020, m * .052))), (1.385, *sorted((m * .038, m * .092))), (1.40, *sorted((m * .044, m * .074))), (1.462, *sorted((m * .056, m * .086)))], "AlteaNuitClr", .017, 2)
        x1, x2 = sorted((m * .062, m * .128)); G.bande([(1.205, x1, x2), (1.292, x1, x2)], "AlteaNuitOmb", .007, 3); G.bande([(1.272, x1 - .004, x2 + .004), (1.298, x1 - .004, x2 + .004)], N, .014, 3)
        # épaulettes, deux traits clairs
        for d, w, h, mat in ((0, .098, .012, "AlteaNuitOmb"), (.024, .009, .017, "AlteaPale"), (.004, .009, .017, "AlteaPale")): c.boite((m * (.158 + d), .012, 1.468 - d * .50), (w, .056 if d == 0 else .058, h), mat, "Epaule." + ("G" if m > 0 else "D"), Matrix.Rotation(m * math.radians(27), 3, "Y"))
    G.bande([(z, -.005, .005) for z in (.945, 1.0, 1.06, 1.12, 1.18, 1.25)], "Boucle", .009, 1)
    G.bande([(1.318, .078, .112), (1.334, .070, .120), (1.352, .078, .112)], "LaitonBadge", .012, 2); G.bande([(1.316, -.128, -.066), (1.336, -.128, -.066)], "AlteaBlanc", .011, 2); G.texte("ALTÉA", -.097, 1.326, .011, "AlteaNuitTexte", False, .0125)
    # Col de chemise
    G.tour(c, [(1.452, .074, .070, .010), (1.478, .078, .074, .008), (1.506, .070, .066, .012), (1.500, .058, .054, .012)], "AlteaBlanc", "Poitrine", 10)
    ceinture(G, .176, .142, -.004, "GantNoir", "Boucle"); lampe(G, .150, .128); talkie(G, (-.142, .138, .925), "Bassin")
    # Trousseau de clés
    an = [Vector((.128 + .018 * math.sin(a), -.128, .878 + .018 * math.cos(a))) for a in [k * math.pi / 4 for k in range(8)]]
    for p, q in zip(an, an[1:] + an[:1]): G.baton(c, p, q, .0025, .0025, "Boucle", "Bassin", 5)
    for k, (dx, l) in enumerate(((-.014, .048), (0, .058), (.013, .044))): c.boite((.128 + dx, -.131 - k * .003, .862 - l / 2), (.009, .003, l), ("LaitonBadge", "Boucle", "LaitonBadge")[k], "Bassin", Matrix.Rotation(dx * 12, 3, "Y"))
    G.reprend(_part["Manches, mitaines"], {"Veste": N, "VesteOrange": "AlteaNuitOmb", "VesteOmbre": "AlteaPale", "Cuir": "Peau", "CuirFonce": "Peau"})
    G.reprend(souliers(JAMBE), {"Pantalon": "PantalonGarde", "Cuir": "GantNoir", "CuirFonce": "GantNoir", "Semelle": "Semelle"})
    # Visage : moustache et cheveux gris
    G.reprend("# " + TETE, {"Barbe": "Peau", "Sourcil": "CheveuxGris"}); G.nuque("CheveuxGris", 1.605)
    for m in (-1, 1): g["prisme"](t, [(0, -.107, 1.625), (m * .020, -.102, 1.622), (m * .038, -.087, 1.606), (m * .041, -.084, 1.592), (m * .024, -.098, 1.598), (0, -.106, 1.606)], (0, .024, 0), "CheveuxGris", "Tete")
    # Casquette plate à visière noire
    G.tour(t, [(1.706, .083, .112, .010), (1.710, .088, .118, .010), (1.746, .088, .118, .010), (1.750, .084, .113, .010)], "AlteaNuitOmb", "Tete", 12); G.tour(t, [(1.716, .0895, .1195, .010), (1.728, .0895, .1195, .010)], "AlteaPale", "Tete", 12)
    som = [g["rond"]((0, cy, z), g["X"], g["DEVANT"], a, b, 12) for z, a, b, cy in ((1.744, .087, .116, .010), (1.775, .112, .138, .008), (1.792, .113, .139, .008), (1.803, .100, .124, .008), (1.803, .05, .06, .008))]
    t.anneaux([[p + Vector((0, 0, -.13 * (p.y - .010) if i else 0)) for p in a] for i, a in enumerate(som)], N, "Tete"); G.visiere(.062, .024, 62, "PlastiqueNoir", 1.716)
    g["prisme"](t, [(-.016, -.128, 1.768), (0, -.127, 1.750), (.016, -.128, 1.768), (.012, -.131, 1.790), (-.012, -.131, 1.790)], (0, -.012, 0), "LaitonBadge", "Tete")
    return G.sq, *G.fini(matiere)


def agent(matiere):
    G = Garde("GardeB"); c, t, g = G.c, G.t, G.g; W = "AlteaBlanc"
    base = [(.936, .160, .116, .004), (.985, .164, .120, .004), (1.05, .168, .124, .004), (1.12, .176, .128, .006), (1.20, .194, .134, .010), (1.28, .212, .138, .012), (1.34, .222, .138, .015), (1.395, .220, .130, .018), (1.442, .194, .113, .021), (1.474, .130, .092, .022)]
    G.torse(base, "PullNuit", .003)
    G.torse([(z, a + .013, b + .015, cy) for z, a, b, cy in ((1.0, .165, .121, .004), *base[2:-1], (1.466, .142, .096, .022))], W, .0036)
    # Fermeture, bandes, poches, écussons
    zs = (1.005, 1.08, 1.15, 1.22, 1.30, 1.38, 1.44); G.bande([(z, -.009, .009) for z in zs], "AlteaNuit", .007, 1)
    for dos in (False, True):
        G.bande([(1.140, -.176, .176), (1.185, -.186, .186)], "AlteaNuit", .008, 10, dos); G.bande([(1.153, -.176, .176), (1.172, -.182, .182)], "Reflet", .011, 10, dos)
        G.bande([(1.002, -.158, .158), (1.022, -.160, .160)], "AlteaNuit", .007, 8, dos)
    for m in (-1, 1):
        x1, x2 = sorted((m * .040, m * .128)); G.bande([(1.035, x1, x2), (1.118, x1, x2)], W, .012, 3); G.bande([(1.098, x1 - .004, x2 + .004), (1.124, x1 - .004, x2 + .004)], "AlteaPale", .017, 3)
    G.bande([(1.268, -.142, -.040), (1.312, -.142, -.040)], "AlteaNuit", .010, 3); G.texte("ALTÉA", -.091, 1.290, .021, "AlteaBlancTexte", False, .0125)
    G.bande([(1.268, -.158, .158), (1.345, -.162, .162)], "AlteaNuit", .010, 10, True); G.texte("SÉCURITÉ", 0, 1.306, .038, "AlteaBlancTexte", True, .0135)
    # Micro à l'épaule et son fil
    p = G.surface(.118, 1.345, False, .022); c.boite(p, (.036, .026, .058), "PlastiqueNoir", "Poitrine"); c.boite(p + Vector((0, -.014, .010)), (.022, .004, .020), "MetalFonce", "Poitrine"); c.boite(p + Vector((0, -.014, -.016)), (.008, .005, .008), "VoyantVert", "Poitrine")
    fil = [p + Vector((0, 0, -.028)), G.surface(.128, 1.262, False, .017), G.surface(.110, 1.215, False, .017), G.surface(.096, 1.178, False, .004)]      # il rentre sous la bande du gilet
    for a, b in zip(fil, fil[1:]): G.baton(c, a, b, .0042, .0042, "PlastiqueNoir", g["buste"], 5)
    G.tour(c, [(1.455, .086, .080, .012), (1.480, .076, .070, .012), (1.522, .070, .065, .013), (1.522, .058, .053, .013)], "PullNuit", "Poitrine", 10)
    ceinture(G, .170, .126, .004, "GantNoir", "MetalFonce"); lampe(G, .142, .112); talkie(G, (-.140, .118, .925), "Bassin", .08)
    c.boite((.118, -.112, .905), (.058, .034, .070), "GantNoir", "Bassin"); c.boite((-.112, -.114, .912), (.050, .030, .052), "GantNoir", "Bassin")
    G.reprend(_part["Manches, mitaines"], {"Veste": "PullNuit", "VesteOrange": "PullNuit", "VesteOmbre": "PullNuit", "Cuir": "GantNoir", "CuirFonce": "MetalFonce", "Peau": "GantNoir"})
    for m, l in ((1, "G"), (-1, "D")):      # bande claire autour du bras
        M = lambda q: Vector((q.x * m, q.y, q.z)); A = lambda d, r: g["rond"](M(g["EPAULE"] + g["SENS"] * d), M(g["DEHORS"]), g["DEVANT"], r, r + .009, 8, .92); c.anneaux([A(.140, .074), A(.143, .078), A(.166, .077), A(.169, .073)], "Reflet", "Bras." + l)
    G.reprend(JAMBE, {"Pantalon": "PantalonGarde", "Cuir": "GantNoir", "CuirFonce": "PlastiqueNoir"})
    for m, l in ((1, "G"), (-1, "D")): c.boite((m * .182, .004, .70), (.024, .092, .125), "PantalonGarde", "Cuisse." + l); c.boite((m * .186, .004, .752), (.026, .098, .026), "GantNoir", "Cuisse." + l)
    G.reprend("# " + TETE, {"Barbe": "BarbeBrune", "Sourcil": "CheveuxNoir", "Peau": "PeauBrune"}); G.nuque("CheveuxNoir", 1.625)
    # Oreillette
    G.baton(t, (.076, .006, 1.655), (.092, -.002, 1.655), .010, .008, "PlastiqueNoir", "Tete", 7)
    # Le fil passe derrière l'oreille, suit la mâchoire et entre dans le col
    fil = [(.090, .004, 1.660), (.086, .024, 1.652), (.0690, .035, 1.628), (.0580, .041, 1.602), (.0480, .040, 1.574), (.0485, .034, 1.545), (.0490, .032, 1.500)]
    for a, b in zip(fil, fil[1:]): G.baton(t, a, b, .0024, .0024, W, "Tete", 5)
    # Casquette souple, devant clair
    dome = [(1.708, .086, .116, .010), (1.735, .089, .119, .010), (1.768, .083, .111, .010), (1.795, .062, .083, .010), (1.808, .030, .040, .010)]
    G.tour(t, dome, "AlteaNuit", "Tete", 12); G.tour(t, [(1.806, .009, .009, .010), (1.815, .007, .007, .010)], "AlteaPale", "Tete", 7); G.visiere(.080, .018, 58, "AlteaNuitOmb", 1.717, .086, .116)
    som = [Vector((a * math.sin(math.radians(k)) * 1.04, cy - b * math.cos(math.radians(k)) * 1.04 - d, z)) for d in (0, -.012) for z, a, b, cy in ((1.722, .088, .118, .010), (1.745, .087, .117, .010), (1.768, .083, .111, .010), (1.784, .072, .096, .010)) for k in (-34, -17, 0, 17, 34)]
    F = []
    for i in range(3):
        for j in range(4): q = (i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5); F += [q, tuple(20 + k for k in q[::-1])]
    b_ = [0, 1, 2, 3, 4, 9, 14, 19, 18, 17, 16, 15, 10, 5]; t.ajoute(som, F + [(p, 20 + p, 20 + q, q) for p, q in zip(b_, b_[1:] + b_[:1])], W, "Tete")
    for a, b in (((0, 1.730), (0, 1.768)), ((-.013, 1.756), (0, 1.769)), ((.013, 1.756), (0, 1.769)), ((-.010, 1.7475), (.010, 1.7475)), ((0, 1.7385), (.010, 1.7385)), ((0, 1.7315), (.010, 1.7315))):
        P = lambda q: Vector((q[0], -.1165 + max(0, q[1] - 1.745) * .32, q[1])); G.baton(t, P(a), P(b), .0021, .0021, "AlteaBleu", "Tete", 5)      # la clé d'Altéa
    return G.sq, *G.fini(matiere)
