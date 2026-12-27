"""Photos du garde A et B, dans l'agence de nuit. Arguments : dossier Blender, sortie, objets."""
import sys, os
B, S, QUOI = sys.argv[-3:]; sys.path[:0] = [S, os.path.join(S, "..", "age5"), B]; sys.dont_write_bytecode = True
code = open(os.path.join(S, "..", "age5", "photos.py"), encoding="utf-8").read().split("for q in QUOI.split")[0]
exec(compile(code.replace("B, S, QUOI = sys.argv[-3:]; sys.path[:0] = [S, B]; ", ""), "age5", "exec"))
NEUVES.update(PullNuit=("#26334f",), PantalonGarde=("#252b3a",), GantNoir=("#23252d", .1), CheveuxGris=("#8d8f96",), CheveuxNoir=("#2b2326",), PeauBrune=("#a66f4c", .1), BarbeBrune=("#7e533b", .05), LaitonBadge=("#d3ab5c", .5), AlteaBlancTexte=("#f2f7fd",), AlteaNuitTexte=("#1b3160",), Reflet=("#cfe0f2", .6))
from garde import veilleur, agent
def tourne(sq, os_, axe, deg):
    p = sq.pose.bones[os_]; h = p.head.copy(); p.matrix = Matrix.Translation(h) @ Matrix.Rotation(math.radians(deg), 4, axe) @ Matrix.Translation(-h) @ p.matrix; bpy.context.view_layer.update()
def marche(sq):
    """Un pas, les bras le long du corps, la tête un peu tournée."""
    bpy.context.view_layer.objects.active = sq; bpy.context.view_layer.update()
    for c, m in (("G", 1), ("D", -1)):
        tourne(sq, "Bras." + c, "Y", 29 * m); tourne(sq, "Bras." + c, "X", 16 * m); tourne(sq, "AvantBras." + c, "X", -22)
        for i in range(1, 5): tourne(sq, f"Doigt{i}a.{c}", "Y", 24 * m); tourne(sq, f"Doigt{i}b.{c}", "Y", 30 * m)
        tourne(sq, "Cuisse." + c, "X", -17 * m); tourne(sq, "Tibia." + c, "X", 8 if m > 0 else 24); tourne(sq, "Pied." + c, "X", 4 if m > 0 else 2)
    tourne(sq, "Tete", "Z", 12)
def bouge(objs, x, y, t):
    objs[0].location = (x, y, 0); objs[0].rotation_euler = (0, 0, math.radians(t)); bpy.context.view_layer.update()
G = [f(matiere) for f in (veilleur, agent)]
for g in G: marche(g[0])
pose("support", nuit); toit, _ = pose("plafond", plafond); toit.visible_diffuse = toit.visible_shadow = toit.visible_glossy = False
c, fo, L = ECLAIRAGE["lumiere"][1]; fond = w.node_tree.nodes["Background"]; fond.inputs[0].default_value = (*c, 1); fond.inputs[1].default_value = fo * 1.5; l.energy = 0
def lum(x, y, z, c, e, t): li = bpy.data.lights.new("lampe", "AREA"); li.color, li.energy, li.size = c, e, t; ob = bpy.data.objects.new("lampe", li); ob.location = (x, y, z); sc.collection.objects.link(ob); return ob
for a in L: lum(*a)
# vues : place du garde (x, y, rotation), caméra, cible, focale, lampe d'appoint
VUES = [((8.2, 7.4, 20), (8.1, 4.75, 1.30), (8.2, 7.4, .92), 34), ((8.2, 7.4, 20), (8.75, 6.05, 1.62), (8.2, 7.4, 1.5), 42), ((8.2, 7.4, 205), (8.1, 4.75, 1.30), (8.2, 7.4, .92), 34), ((8.2, 7.9, 60), (10.6, 4.35, 1.0), (8.0, 7.9, 1.0), 20)]
if os.environ.get("CHOIX") == "B": VUES[1:1] = [((8.2, 7.4, 20), (9.0, 6.75, 1.62), (8.2, 7.38, 1.60), 60)]
sc.cycles.samples = 14; app = lum(0, 0, 0, (.8, .88, 1), 45, 1.4)
for i, g in enumerate(G):
    if "AB"[i] not in os.environ.get("CHOIX", "AB"): continue
    for x in G[1 - i][1:]: x.hide_render = True
    for x in g[1:]: x.hide_render = False
    pts = [x.matrix_world @ Vector(p) for x in g[1:] for p in x.bound_box]; print("HAUT", "AB"[i], max(q.co.z for x in g[1:] for q in x.data.vertices))
    for k, (pl, d, v, f) in enumerate(VUES):
        bouge(g, *pl); cam.location = d; cam.data.lens = f; cam.rotation_euler = (Vector(v) - Vector(d)).to_track_quat("-Z", "Y").to_euler()
        app.location = Vector(d) + Vector((-1.0, .3, 1.0)); app.rotation_euler = (Vector(v) - app.location).to_track_quat("-Z", "Y").to_euler(); app.data.energy = 45 * .6 if k < len(VUES) - 1 else 6
        sc.render.filepath = os.path.join(S, f"garde-{'ab'[i]}{k}.png"); bpy.ops.render.render(write_still=True)
import shutil
if os.environ.get("CHOIX") == "B":      # le choix seul : face, oreille, dos, vue du joueur
    for n, k in (("a0", 0), ("b0", 1), ("a1", 3), ("b1", 4)): shutil.copy(os.path.join(S, f"garde-b{k}.png"), os.path.join(os.environ["DOS"], f"choix-{n}.png")); shutil.copy(os.path.join(S, f"garde-b{k}.png"), os.path.join(S, f"garde-{n}.png"))
print("PRET garde", flush=True)
