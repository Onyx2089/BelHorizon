"""Outils communs aux scripts des pièces : matières, formes simples, murs et parquet, export pour Unity."""
import bpy, bmesh, math, os, random
from mathutils import Matrix, Vector

ICI = os.path.dirname(os.path.abspath(__file__))
SORTIE = os.path.join(ICI, "..", "Assets", "Belhorizon", "Modeles")

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version = 0
matieres = {}
for ligne in open(os.path.join(SORTIE, "couleurs.txt"), encoding="utf-8"):
    if "=" not in ligne or ligne[0] == "#": continue
    nom, reste = [x.strip() for x in ligne.split("=")]
    couleur, brillance, lumiere = [x.strip() for x in reste.split(";")]
    rgb = [int(couleur[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    m = bpy.data.materials.new(nom)
    m.diffuse_color = (*lin, 1)
    m.use_nodes = True
    p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    p.inputs["Base Color"].default_value = (*lin, 1)
    p.inputs["Roughness"].default_value = 1 - float(brillance)
    p.inputs["Emission Color"].default_value = (*lin, 1)
    p.inputs["Emission Strength"].default_value = float(lumiere)
    matieres[nom] = m


class Objet:
    def __init__(self, nom, place=(0, 0, 0)):
        self.nom, self.place, self.bm, self.mats = nom, place, bmesh.new(), []

    def _ajoute(self, bm, mat, matrice=None):
        if mat not in self.mats: self.mats.append(mat)
        for f in bm.faces: f.material_index = self.mats.index(mat); f.smooth = False
        if matrice is not None: bm.transform(matrice)
        me = bpy.data.meshes.new("t"); bm.to_mesh(me); bm.free()
        self.bm.from_mesh(me); bpy.data.meshes.remove(me)

    def boite(self, x1, y1, z1, x2, y2, z2, mat, biseau=0.008, tourne=0, axe="Z"):
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1)
        t = Vector((x2 - x1, y2 - y1, z2 - z1))
        bm.transform(Matrix.Diagonal((*t, 1)))
        b = min(biseau, min(t) * 0.3)
        if b > 0.0005: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=b, segments=1, affect="EDGES")
        c = Vector(((x1 + x2) / 2, (y1 + y2) / 2, (z1 + z2) / 2))
        self._ajoute(bm, mat, Matrix.Translation(c) @ Matrix.Rotation(math.radians(tourne), 4, axe))

    def rond(self, x, y, z1, z2, r1, r2, mat, n=10, axe="Z"):
        """Cylindre ou cône. axe Y : z1 et z2 sont alors des Y, et y est la hauteur."""
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r1, radius2=r2, depth=z2 - z1)
        if axe == "Z": m = Matrix.Translation((x, y, (z1 + z2) / 2))
        else: m = Matrix.Translation((x, (z1 + z2) / 2, y)) @ Matrix.Rotation(math.radians(-90), 4, "X")
        self._ajoute(bm, mat, m)

    def tube(self, points, r, mat, n=6):
        points = [Vector(p) for p in points]
        bm = bmesh.new()
        anneaux, cote = [], None
        for i, p in enumerate(points):
            sens = (points[min(i + 1, len(points) - 1)] - points[max(i - 1, 0)]).normalized()
            if cote is None: cote = sens.orthogonal().normalized()
            cote = (cote - sens * cote.dot(sens)).normalized()
            autre = sens.cross(cote)
            anneaux.append([bm.verts.new(p + (cote * math.cos(a) + autre * math.sin(a)) * r) for a in [2 * math.pi * k / n for k in range(n)]])
        for a, b in zip(anneaux, anneaux[1:]):
            for k in range(n): bm.faces.new((a[k], a[(k + 1) % n], b[(k + 1) % n], b[k]))
        bm.faces.new(anneaux[0][::-1]); bm.faces.new(anneaux[-1])
        self._ajoute(bm, mat)

    def faces(self, sommets, faces, mat, double=False):
        bm = bmesh.new()
        for tour in ([False, True] if double else [False]):
            v = [bm.verts.new(s) for s in sommets]
            for f in faces: bm.faces.new([v[i] for i in (f[::-1] if tour else f)])
        self._ajoute(bm, mat)

    def texte(self, mots, x, y, z, haut, mat, face, tourne=0):
        """Mots écrits dans le décor, centrés. haut : taille des lettres. face : côté d'où on les lit, « -X », « +Y »… ou « Z » au sol."""
        courbe = bpy.data.curves.new("t", "FONT")
        courbe.body, courbe.size, courbe.resolution_u, courbe.extrude = mots, haut * 1.4, 2, 0.0004
        courbe.align_x, courbe.align_y = "CENTER", "CENTER"
        ob = bpy.data.objects.new("t", courbe)
        bpy.context.scene.collection.objects.link(ob)
        bpy.context.view_layer.update()
        me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        bm = bmesh.new(); bm.from_mesh(me)
        bpy.data.objects.remove(ob); bpy.data.curves.remove(courbe); bpy.data.meshes.remove(me)
        droite = Vector({"+Y": (-1, 0, 0), "-Y": (1, 0, 0), "-X": (0, -1, 0), "+X": (0, 1, 0), "Z": (1, 0, 0)}[face])
        haute = Vector((0, 1, 0) if face == "Z" else (0, 0, 1))
        m = Matrix((droite, haute, droite.cross(haute))).transposed().to_4x4()
        self._ajoute(bm, mat, Matrix.Translation((x, y, z)) @ m @ Matrix.Rotation(math.radians(tourne), 4, "Z"))

    def fini(self):
        me = bpy.data.meshes.new(self.nom)
        self.bm.to_mesh(me); self.bm.free()
        for m in self.mats: me.materials.append(matieres[m])
        o = bpy.data.objects.new(self.nom, me)
        o.location = self.place
        bpy.context.scene.collection.objects.link(o)
        # Unity regarde vers +Z quand Blender regarde vers -Y : demi-tour au moment de l'export seulement.
        copie = bpy.data.objects.new(self.nom + "_export", me.copy())
        copie.data.transform(Matrix.Rotation(math.pi, 4, "Z"))
        bpy.context.scene.collection.objects.link(copie)
        bpy.ops.object.select_all(action="DESELECT")
        copie.select_set(True); bpy.context.view_layer.objects.active = copie
        bpy.ops.export_scene.fbx(filepath=os.path.join(SORTIE, self.nom + ".fbx"), use_selection=True, object_types={"MESH"},
            apply_unit_scale=True, apply_scale_options="FBX_SCALE_ALL", bake_space_transform=True, axis_forward="-Z", axis_up="Y",
            mesh_smooth_type="FACE", bake_anim=False, add_leaf_bones=False)
        faces = sum(len(p.vertices) - 2 for p in me.polygons)
        me2 = copie.data; bpy.data.objects.remove(copie); bpy.data.meshes.remove(me2)
        print("OBJET", self.nom, faces, "triangles")


H, E = 2.6, 0.008  # plafond, épaisseur de l'habillage


def parquet(s, X1, X2, Y1, Y2):
    """Lames de bois au sol, et plafond."""
    largeur, x = 0.16, X1
    while x < X2 - 0.001:
        xf = min(x + largeur, X2)
        y = Y1 - random.uniform(0, 1.2)
        while y < Y2:
            yf = y + random.uniform(1.1, 1.9)
            a, b = max(y, Y1), min(yf, Y2)
            if b - a > 0.02: s.boite(x + 0.002, a + 0.002, 0.0005, xf - 0.002, b - 0.002, 0.007, random.choice(["Parquet1", "Parquet2", "Parquet3"]), 0)
            y = yf
        x = xf
    s.boite(X1, Y1, 0.0002, X2, Y2, 0.0058, "BoisFonce", 0)  # fond des joints
    s.boite(X1, Y1, H - 0.006, X2, Y2, H - 0.001, "Plafond", 0)


def pan(s, vertical, fixe, vers, debut, fin, trous, mur="BetonClair", joint="BetonJoint", plinthe="BoisFonce"):
    """Habillage d'un mur. vertical : le mur suit Y. vers : +1 ou -1, côté pièce. trous : (début, fin, bas, haut)."""
    def b(a1, z1, a2, z2, mat, e, d=0):
        if a2 - a1 < 0.005 or z2 - z1 < 0.005: return
        f1, f2 = sorted((fixe + vers * d, fixe + vers * e))
        if vertical: s.boite(f1, a1, z1, f2, a2, z2, mat, 0)
        else: s.boite(a1, f1, z1, a2, f2, z2, mat, 0)
    pos = debut
    morceaux = []
    for (a, z, bas, haut) in sorted(trous):
        morceaux.append((pos, a, 0, H)); morceaux.append((a, z, haut, H))
        if bas > 0: morceaux.append((a, z, 0, bas))
        pos = z
    morceaux.append((pos, fin, 0, H))
    for a, z, bas, haut in morceaux:
        b(a, bas, z, haut, mur, E)
        if bas == 0: b(a, 0, z, 0.09, plinthe, 0.022)
        if not joint: continue  # peint ou tapissé : pas de joints
        if bas < 1.3 < haut: b(a, 1.294, z, 1.306, joint, E + 0.001)
        k = math.ceil(a / 1.2) * 1.2  # joints de coffrage
        while k < z - 0.05:
            if k > a + 0.05: b(k - 0.006, max(bas, 0.09), k + 0.006, haut, joint, E + 0.001)
            k += 1.2


def cadre(s, vertical, axe, a, b):
    c, d, e = 0.03, 0.125, 0.06
    def bo(p, q, z1, z2, prof):
        if vertical: s.boite(axe - prof, p, z1, axe + prof, q, z2, "BoisClair", 0.004)
        else: s.boite(p, axe - prof, z1, q, axe + prof, z2, "BoisClair", 0.004)
    bo(a - e, a + c, 0, 2.2 + e, d); bo(b - c, b + e, 0, 2.2 + e, d); bo(a - e, b + e, 2.2 - c, 2.2 + e, d + 0.004)
    bo(a, b, 0, 0.009, 0.1)


def carrelage(s, X1, X2, Y1, Y2, taille, m1, m2, joint, plafond="Plafond"):
    """Carreaux au sol en damier, et plafond. m1 = m2 pour un sol uni."""
    s.boite(X1, Y1, 0.0002, X2, Y2, 0.0055, joint, 0)
    for i in range(math.ceil((X2 - X1) / taille)):
        for j in range(math.ceil((Y2 - Y1) / taille)):
            x, y = X1 + i * taille, Y1 + j * taille
            xf, yf = min(x + taille, X2), min(y + taille, Y2)
            if xf - x > 0.02 and yf - y > 0.02: s.boite(x + 0.003, y + 0.003, 0.0005, xf - 0.003, yf - 0.003, 0.007, m2 if (i + j) % 2 else m1, 0)
    s.boite(X1, Y1, H - 0.006, X2, Y2, H - 0.001, plafond, 0)


def faience(s, vertical, fixe, vers, a, b, z1, z2, mat, joint, taille=0.3):
    """Carreaux sur un mur, de a à b."""
    def p(a1, h1, a2, h2, m, e):
        f1, f2 = sorted((fixe, fixe + vers * e))
        if vertical: s.boite(f1, a1, h1, f2, a2, h2, m, 0)
        else: s.boite(a1, f1, h1, a2, f2, h2, m, 0)
    p(a, z1, b, z2, mat, E + 0.004)
    k = a + taille
    while k < b - 0.03: p(k - 0.004, z1, k + 0.004, z2, joint, E + 0.005); k += taille
    k = z1 + taille
    while k < z2 - 0.03: p(a, k - 0.004, b, k + 0.004, joint, E + 0.005); k += taille


def fenetre(s, vertical, axe, dehors, a, b, montants=1, rideau="Rideau"):
    """Cadre, appui et rideaux. dehors : +1 ou -1, côté extérieur du mur."""
    F = "CadreFenetre"
    def p(a1, d1, z1, a2, d2, z2, m, bi=0.008):
        e1, e2 = sorted((axe + dehors * d1, axe + dehors * d2))
        if vertical: s.boite(e1, a1, z1, e2, a2, z2, m, bi)
        else: s.boite(a1, e1, z1, a2, e2, z2, m, bi)
    p(a, -0.07, 0.9, a + 0.06, 0.05, 2.2, F); p(b - 0.06, -0.07, 0.9, b, 0.05, 2.2, F); p(a, -0.07, 2.14, b, 0.05, 2.2, F); p(a, -0.07, 0.9, b, 0.05, 0.95, F)
    for i in range(montants):
        x = a + (b - a) * (i + 1) / (montants + 1); p(x - 0.022, -0.05, 0.93, x + 0.022, 0.04, 2.17, F)
    p(a - 0.07, -0.2, 0.87, b + 0.07, 0.02, 0.9, "BoisClair")
    pt = (lambda t, d, z: (axe + dehors * d, t, z)) if vertical else (lambda t, d, z: (t, axe + dehors * d, z))
    if not rideau: return
    s.tube([pt(a - 0.25, -0.17, 2.36), pt(b + 0.25, -0.17, 2.36)], 0.012, "BoisFonce")
    for x1, x2 in ((a - 0.2, a + 0.12), (b - 0.12, b + 0.2)):
        n = 7
        haut = [pt(x1 + (x2 - x1) * i / n, -0.2 + (0.05 if i % 2 else 0), 2.35) for i in range(n + 1)]
        bas = [(q[0], q[1], 0.93) for q in haut]
        s.faces(haut + bas, [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)], rideau, True)


def livres(o, vertical, fixe, a, b, z, haut, prof, mats=("LivreBleu", "LivreVert", "LivreRouge", "Papier", "Plaid", "MokaOmbre")):
    """Rangée de livres posée en z. fixe : le fond ; prof : profondeur, signée."""
    y = a
    while True:
        l = random.uniform(0.025, 0.055)
        if y + l > b: break
        h = haut * random.uniform(0.72, 1); d1, d2 = sorted((fixe, fixe + prof * random.uniform(0.85, 1)))
        if vertical: o.boite(d1, y, z, d2, y + l, z + h, random.choice(mats), 0.003)
        else: o.boite(y, d1, z, y + l, d2, z + h, random.choice(mats), 0.003)
        y += l + 0.003


def abat_jour(o, x, y, z, profil, mat="LampePapier", n=10):
    """Volume de papier tourné autour d'un axe vertical. profil : (hauteur, rayon)."""
    som = [(x + r * math.cos(2 * math.pi * k / n), y + r * math.sin(2 * math.pi * k / n), z + h) for h, r in profil for k in range(n)]
    d = len(profil) - 1
    o.faces(som, [(a * n + k, a * n + (k + 1) % n, (a + 1) * n + (k + 1) % n, (a + 1) * n + k) for a in range(d) for k in range(n)] + [tuple(range(n))[::-1], tuple(d * n + k for k in range(n))], mat)


def creux(o, x, y, z1, z2, r1, r2, mat, dedans=None, n=12, ep=0.005):
    """Récipient ouvert : paroi, bord et fond intérieur. r1 en bas, r2 en haut."""
    profil = [(r1, z1), (r2, z2), (r2 - ep, z2), (r1 - ep, z1 + ep)]
    som = [(x + r * math.cos(2 * math.pi * k / n), y + r * math.sin(2 * math.pi * k / n), z) for r, z in profil for k in range(n)]
    def bande(a): return [(a * n + k, a * n + (k + 1) % n, (a + 1) * n + (k + 1) % n, (a + 1) * n + k) for k in range(n)]
    o.faces(som, [tuple(range(n))[::-1]] + bande(0) + bande(1), mat)
    o.faces(som, bande(2) + [tuple(3 * n + k for k in range(n))], dedans or mat)


def suspension(nom, x, y, z, mat="LampePapier"):
    """Lampe pendue au plafond. z : bas de l'abat-jour."""
    o = Objet(nom, (x, y, 0))
    o.rond(0, 0, H - 0.03, H - 0.006, 0.05, 0.05, "BoisFonce", 10); o.tube([(0, 0, H - 0.02), (0, 0, z + 0.2)], 0.005, "PlastiqueNoir", 5)
    abat_jour(o, 0, 0, z, [(0, 0.17), (0.05, 0.19), (0.14, 0.15), (0.21, 0.05)], mat)
    o.fini()


def enregistre(nom):
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ICI, nom + ".blend"), compress=True)
    print("PRET", nom)
