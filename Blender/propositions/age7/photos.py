"""Photos A et B, objets de la rue. Arguments : dossier Blender, sortie, objets."""
import sys, os, traceback
B, S, QUOI = sys.argv[-3:]; sys.path[:0] = [S, B]; sys.dont_write_bytecode = True
from age7 import *
sc = bpy.context.scene
NEUVES = dict(VertSauge=("#8a9f83", .1), RoseSombre=("#874a49",), MiroirPale=("#c5d5e2", .9), RoseSec=("#a9736a",), FeuilleSeche=("#8a7a4c",), LampeRose=("#ff9d86", 0, 1.1), LampeVerte=("#a8c77e", 0, 1.0), LibelleGris=("#8c8a86",), PhotoPeau1=("#ffd5a6",), PhotoPeau2=("#f2b683",), PhotoPeau3=("#d6905f",), PhotoPeau4=("#ad6a45",), PhotoCheveu1=("#7d5237",), PhotoCheveu2=("#573726",), PhotoCheveu3=("#33211b",), PhotoBlanc=("#fff6e3",), PhotoCreme=("#ecdcc0",), PhotoJoue=("#ec9670",), PhotoBouche=("#8c3530",), PhotoLueur1=("#ffd66e",), PhotoLueur2=("#f3b061",), PhotoLueur3=("#d07c45",), PhotoLueur4=("#98543f",), PhotoNuit1=("#5d4356",), PhotoNuit2=("#3d3a5c",), PhotoNuit3=("#2a2f4e",), PhotoRose1=("#f0a596",), PhotoRose2=("#dc8580",), PhotoRose3=("#b7646a",), PhotoMur1=("#f1dfb4",), PhotoMur2=("#e2cb9c",), PhotoMur3=("#ccb287",), PhotoCiel1=("#cfe6ee",), PhotoCiel2=("#a5cfe2",), PhotoChoco1=("#8d5a3e",), PhotoChoco2=("#74462f",), PhotoChoco3=("#583323",), FourCreme=("#e6dcc4", .5), Fonte=("#2f323a", .3), EmailBlanc=("#eceae2", .6), RougeEmail=("#b8392f", .5), Croute=("#b8743a", .1), CrouteSombre=("#935829", .1), CrouteClaire=("#d39252", .1), Mie=("#efd8a6",), Farine=("#f1e5cf",), VerreClair=("#c3d3d2", .7), Pates=("#e2b65a",), Cafe=("#4b3024",), Lentille=("#8b8646",))
NEUVES.update(AlteaNuit=("#1b3160", .15), AlteaBlanc=("#dfe6ee", .35), AlteaBleu=("#4f7bb3", .2), AlteaPale=("#a7c4e4", .1), NeonFroid=("#eef5ff", 0, 1.6), NeonVeille=("#cfe2ff", 0, 1.5), LigneAltea=("#5f9cf0", 0, 1.0), Vitre=("#9fc0dd", .9), VitreAuto=("#26344e", .8), OrangePasse=("#cf9a72",))
NEUVES = {**dict(MokaClair=("#e9deb8", .25), MokaSale=("#cfbd88", .2), MokaTache=("#bda673", .15), ToucheClaire=("#f3ecd6", .15), PapierOmbre=("#ddd3bb",), CrayonBois=("#d9b07c", .1), Gomme=("#d98a86",),
    TerreClaire=("#c27350", .05), TerreSombre=("#a25636", .05), MetalOmbre=("#949cab", .4), MetalUse=("#8d7f78", .2), Etain=("#a3a9b1", .5), EtainClair=("#bcc2c9", .5), EtainSombre=("#868d97", .5),
    CremeEmail=("#ece2cb", .5), OrangeEmail=("#d97e3a", .45), OrangeSombre=("#bf6829", .4), BleuEmail=("#446694", .5), BleuSombre=("#365379", .5), BleuClair=("#577cad", .5), Eclat=("#33363f", .2),
    BoisRadio=("#7a4a30", .3), BoisRadioSombre=("#653a26", .3), BoisRadioClair=("#8f5a3a", .3), Laiton=("#c9a15a", .5), CuirClair=("#8a5a3e", .15), PlaidOmbre=("#cfbf9f",), OrangePlastique=("#d8733a", .35), OrangePlastiqueClair=("#e58a4e", .35), OrangePlastiqueSombre=("#c2612c", .35),
    LampeClaire=("#ffcf98", 0, 1.3), LampeOmbre=("#f3a55c", 0, 1.1), LiegeSombre=("#946a40",), LiegeClair=("#bb8d5d",), LivreOcre=("#c08a3e", .1), LivrePrune=("#6d4a63", .1), PapierJauni=("#e4d3a8",), Carton=("#b48a5c",), CartonClair=("#c69d6e",), CartonSombre=("#9c744a",), EncreBleue=("#3f5f94",)), **NEUVES}
lin = lambda x: x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
def matiere(n):
    if n not in matieres:
        if n in NEUVES: h, *r = NEUVES[n]; m = matieres["Tissu"].copy(); c = [lin(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5)]; br = r[0] if r else 0; em = r[1] if len(r) > 1 else 0
        else: k = {"Omb": .76, "Clr": 1.24}[n[-3:]]; m = matiere(n[:-3]).copy(); br = None
        p = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
        if br is None: c = [min(1, x * k) for x in p.inputs["Base Color"].default_value[:3]]
        else: p.inputs["Roughness"].default_value = 1 - br
        p.inputs["Base Color"].default_value = (*c, 1); p.inputs["Emission Color"].default_value = (*c, 1); p.inputs["Emission Strength"].default_value = NEUVES[n][2] if n in ("NeonFroid", "NeonVeille", "LigneAltea") else p.inputs["Emission Strength"].default_value; m.name = n; matieres[n] = m; p.inputs['Alpha'].default_value = .2 if n == 'Vitre' else 1
    return matieres[n]
def pose(nom, f):
    o = Objet(nom); f(o); me = bpy.data.meshes.new(nom); o.bm.to_mesh(me)
    for m in o.mats: me.materials.append(matiere(m))
    x = bpy.data.objects.new(nom, me); sc.collection.objects.link(x); return x, sum(len(p.vertices) - 2 for p in me.polygons)
def table(o):
    for i in range(12): o.boite(-1.6, -1.4 + i * 0.24 + 0.001, -0.03, 1.6, -1.4 + (i + 1) * 0.24 - 0.001, 0, "BoisClair", 0.003)
def sol(o): parquet(o, -2.4, 2.4, -2.4, 2.4); bmesh.ops.delete(o.bm, geom=[v for v in o.bm.verts if v.co.z > 2.55], context="VERTS")
def drap(o): grille(o, lambda i, j: Vector((-0.8 + i * 0.1, -0.8 + j * 0.1, -0.001)), 16, 16, ("CouetteBleue", "BleuSombre", "CouetteBleue"), 5, 2)
def murf(o): pan(o, False, 0, -1, -2, 2, [(-0.75, 0.75, 0.9, 2.2)]); fenetre(o, False, 0, 1, -0.75, 0.75, 1, None)
def murp(o): pan(o, False, 0.008, -1, -2, 2, [], mur="Papier", joint="PapierOmbre")
def murp(o): o.boite(-2, 0, -1.6, 2, 0.05, 2, "BetonClair", 0)
def solp(o): parquet(o, -1.6, 1.6, -1.6, 1.6)

def salle(o, y=0.5, bas="PeintureBleue", mur="BetonSombre", sol=("BetonSombre", "Marche", "BetonSombreJoint"), h=1.1, t=0.6):
    o.boite(-3, y, 0, 3, y + 0.05, 2.7, mur, 0); o.boite(-3, y - 0.004, 0.09, 3, y, h, bas, 0); o.boite(-3, y - 0.008, h, 3, y, h + 0.03, "Papier", 0); carrelage(o, -3, 3, -3, y, t, *sol)
    bmesh.ops.delete(o.bm, geom=[v for v in o.bm.verts if v.co.z > 2.55 and v.co.y < y - 0.2], context="VERTS")
AG = dict(bas="AlteaPale", mur="AlteaBlanc", sol=("CarreauClair", "MetalClair", "JointClair"), h=1.0, t=0.5)
def place(o, x, y, f, t=0, b=False): sur(o, lambda q: f(q, b), TR(x, y, 0, t))
MURS = ((0, 0, 1.2, 0), (4.5, 0, 9.8, 0), (11, 0, 17, 0), (17, 0, 17, 10), (0, 10, 17, 10), (0, 0, 0, 10), (5, 0, 5, 3.7), (5, 5, 5, 7.2), (5, 8.6, 5, 10), (0, 5.5, 5, 5.5), (5, 3.5, 8.7, 3.5), (10, 3.5, 12, 3.5), (12, 0, 12, 3.8), (12, 5, 12, 8.1), (12, 9.3, 12, 10), (12, 5.5, 17, 5.5))
MEUBLES = ((3, 3.15, panneau), (.7, 3.4, banquette, 90, True), (.65, .7, plante, 0, True), (6.6, 5.7, cloison, 180), (9.6, 5.7, cloison, 180), (10.6, 8.2, cloison, -90), (6.9, 9.35, bureau), (11.25, 9.65, armoire), (2.4, 9.6, etagere), (8.1, 1.9, comptoir), (5.8, .55, cafe, 180), (15.1, 8.65, bureau_chef), (12.85, 9.6, placard), (16.45, 2.6, serveur_a, -90))
def agence(o):
    """L'agence meublée, murs coupés à 1,1 m pour voir le sol."""
    for x1, y1, x2, y2 in MURS: o.boite(x1 - .1, y1 - .1, 0, x2 + .1, y2 + .1, 1.1, "AlteaBlanc", 0)
    o.boite(2.8, -.1, 0, 4.5, .1, .5, "AlteaBlanc", 0); o.boite(-1, -1, -.1, 18, 11, -.02, "BetonSombre", 0)
    for a in MEUBLES: place(o, *a)
LINT = ((2.8, 0, 4.5, 0, 0, .5), (1.2, 0, 4.5, 0, 2.4, 3), (9.8, 0, 11, 0, 2.2, 3), (5, 3.7, 5, 5, 2.2, 3), (5, 7.2, 5, 8.6, 2.2, 3), (8.7, 3.5, 10, 3.5, 2.2, 3), (12, 3.8, 12, 5, 2.2, 3), (12, 8.1, 12, 9.3, 2.2, 3))
def pleine(o):
    """L'agence meublée, murs entiers et décors choisis, sans plafond."""
    for x1, y1, x2, y2, z1, z2 in [(*m, 0, 3) for m in MURS] + list(LINT):
        v = x1 == x2; o.boite(x1 - .1 * v, y1 - .1 * (not v), z1, x2 + .1 * v, y2 + .1 * (not v), z2, "AlteaBlanc", 0)
    o.boite(-1, -1, -.1, 18, 11, -.02, "BetonSombre", 0); sol_agence(o, True)
    for a in MEUBLES + ((4.888, 1.85, decor, -90), (9.25, 9.888, murs_, 0, True), (.112, 7.4, mursarch, 90), (6.9, 3.388, murspause), (15.1, 9.888, murs_chef), (14.4, .112, murs_serveur, 180, True)): place(o, *a)
def nuit(o): pleine(o); murs_altea(o, True)
def plafond(o): o.boite(-.1, -.1, 3, 17.1, 10.1, 3.1, "AlteaBlanc", 0)
def rue(o):
    """La rue et l'agence derrière la vitre, sans la façade."""
    for x1, y1, x2, y2 in MURS: o.boite(x1 - .1, max(y1 - .1, -.085), 0, x2 + .1, y2 + .1, 3, "AlteaBlanc", 0)
    for x1, y1, x2, y2, z1, z2 in LINT[:3]: o.boite(x1, -.085, z1, x2, .1, z2, "AlteaBlanc", 0)
    o.boite(.1, .1, -.1, 16.9, 9.9, 0, "BetonClair", 0); o.boite(.1, .1, 3, 16.9, 9.9, 3.05, "AlteaBlanc", 0)
    for a in MEUBLES[:3]: place(o, *a)
    nappe(o, -4, -2.6, 17, -.1, 0, trio("BetonClair"), .6, 2); nappe(o, -4, -5, 17, -2.6, 0, trio("BetonClair"), .6, 3); nappe(o, -4, -14, 24, -5, -.12, trio("BetonSombre"), .8, 4); o.boite(-4, -5.15, -.14, 24, -5, .005, "BetonNu", 0)
    nappe(o, -4, -.1, -.1, 6, .002, trio("FeuilleOlive"), .5, 5); o.boite(-4, -.1, 0, -.1, .05, 1.8, "BetonNu", 0)
    o.boite(17, -5, 0, 24, 8, 7, "BetonNu", 0)
def dehors(o): nappe(o, -7, -7, 7, 7, 0, trio("BetonClair"), .5, 2)
def rue_(o): nappe(o, -13, -9, 13, 12, 0, trio("BetonClair"), .6, 2)
def coin_(o): dehors(o); m = Mur(o, False, 0, -1, -7, 7, ()); m.fond(0, 3, trio("BetonNu"), .5); o.boite(-7, 0.002, 0, 7, .1, 3, "BetonNu", 0)
def cour_(o): dehors(o); m = Mur(o, False, .48, -1, -7, 7, ()); m.fond(0, 3, trio("BetonNu"), .5); o.boite(-7, .482, 0, 7, .58, 3, "BetonNu", 0)
CHAUD, LUNE = (1, .76, .5), (.55, .68, 1)
V = [(-2.4, 3, 4.2, CHAUD, 300, .8), (5, 5, 6, LUNE, 420, 5)]; C = [(-1.6, -2.6, 3.8, CHAUD, 210, .8), (4, -6, 6, LUNE, 420, 5)]
ECLAIRAGE = {q: (((.1, .15, .36), .5, L),) * 2 for q, L in dict(voitures=[(-7, 5, 4.2, CHAUD, 230, 1.5), (1, 5, 4.2, CHAUD, 230, 1.5), (9, 5, 6, LUNE, 500, 5)], cloture=[(-1.6, 3.2, 3.8, CHAUD, 230, .8), (4, 5, 6, LUNE, 420, 5)], voiture=V, camionnette=V, reverbere=[(0, .45, 3.75, CHAUD, 120, .2), (4, 5, 6, LUNE, 420, 5)], poubelles=C, coin=C).items()}
D = {"voitures": (voitures, rue_, [((-11.6, 7.6, 2.9), (-1.6, 0, .3), 34), ((11.6, 7.2, 2.9), (1.8, 0, .3), 34)], (0, 0, 9), 0),
 "cloture": (cloture, dehors, [((1.2, 5.2, 1.65), (-.2, 0, 1.25), 24), ((-1.0, 2.7, 1.6), (-2.1, 0, 1.2), 28)], (0, 0, 9), 0),
 "voiture": (voiture, dehors, [((-3.5, 3.5, 1.65), (0, 0, .75), 30), ((3.1, 3.1, 1.65), (.1, 0, .8), 30)], (0, 0, 9), 0),
 "camionnette": (camionnette, dehors, [((-3.9, 4.1, 1.65), (0, 0, .95), 28), ((1.0, 4.3, 1.65), (.1, 0, 1.0), 26)], (0, 0, 9), 0),
 "reverbere": (reverbere, dehors, [((-2.4, 4.6, 1.65), (0, .1, 2.2), 22), ((-1.1, 2.7, 1.9), (0, .3, 4.0), 40)], (0, 0, 9), 0),
 "poubelles": (poubelles, cour_, [((-1.5, -3.2, 1.65), (0, 0, .55), 32), ((.9, -1.8, 1.5), (.1, 0, .6), 28)], (0, 0, 9), 0),
 "coin": (coin, coin_, [((-1.0, -3.6, 1.65), (.1, 0, .85), 27), ((1.4, -2.3, 1.6), (.75, 0, .95), 27)], (0, 0, 9), 0)}
sc.render.engine = "CYCLES"; sc.cycles.samples = 10; sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = 900, 640; sc.view_settings.view_transform = "Standard"
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.3, 0.38, 0.58, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.5
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.clip_start = 0.01
l = bpy.data.lights.new("l", "AREA"); l.color, l.size = (0.93, 0.96, 1), 6; lo = bpy.data.objects.new("l", l); sc.collection.objects.link(lo)
for q in QUOI.split(","):
    f, sup, vues, lp, en = D[q]
    try: s, _ = pose("support", sup); R = [pose(q, lambda o: f(o, b)) for b in ((False, True) if "--a" not in sys.argv else (False, False))]
    except Exception:
        traceback.print_exc()
        for x in [x for x in bpy.data.objects if x.type == "MESH"]: bpy.data.objects.remove(x)
        continue
    print("OBJET", q, "A", R[0][1], "B", R[1][1], "triangles", flush=True); l.energy = en; lo.location = lp; lo.rotation_euler = (Vector(vues[0][1]) - Vector(lp)).to_track_quat("-Z", "Y").to_euler()
    toit = None
    for i in ((0, 1) if "--a" not in sys.argv else (0,)):
        R[i][0].hide_render, R[1 - i][0].hide_render = False, True
        if q in ECLAIRAGE:
            for x in [x for x in bpy.data.objects if x.name.startswith("lampe")]: bpy.data.objects.remove(x)
            c, fo, L = ECLAIRAGE[q][i]; fond = w.node_tree.nodes["Background"]; fond.inputs[0].default_value = (*c, 1); fond.inputs[1].default_value = fo
            for x, y, z, c, e, t in L:
                li = bpy.data.lights.new("lampe", "AREA"); li.color, li.energy, li.size = c, e, t; ob = bpy.data.objects.new("lampe", li); ob.location = (x, y, z); sc.collection.objects.link(ob)
        for k, (d, v, fo) in enumerate(vues):
            cam.location = d; cam.data.lens = fo; cam.rotation_euler = (Vector(v) - Vector(d)).to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = os.path.join(S, f"{q}-{'ab'[i]}{k}.png"); bpy.ops.render.render(write_still=True)
    for x in (s, R[0][0], R[1][0]): bpy.data.objects.remove(x)
    print("PRET", q, flush=True)
