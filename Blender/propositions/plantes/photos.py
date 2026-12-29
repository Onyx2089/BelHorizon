"""Photos A et B des toilettes, de la fuite et des plantes, dans les vraies pièces. Arguments : dossier Blender, sortie, vue."""
import sys, os
B, S, QUOI = sys.argv[-3:]; sys.path[:0] = [S, B]; sys.dont_write_bytecode = True
from plantes import *
sc = bpy.context.scene
VUES = {  # pièces, dessin, vues de A, vues de B (oeil, cible, focale)
 "toilettes": (("salle_de_bain",), (toilettes,), [((9.75, 6.1, 1.6), (10.15, 3.3, .75), 22), ((10.75, 4.55, 1.15), (10.05, 3.35, .5), 26)], [((9.75, 6.1, 1.6), (10.15, 3.3, 1.0), 22), ((10.85, 4.75, 1.35), (10.05, 3.3, .85), 22)]),
 "fuite": (("salle_de_bain",), (fuite,), [((10.3, 5.6, 1.65), (12.3, 3.8, .7), 26), ((12.05, 4.45, 1.05), (12.62, 3.62, .52), 32)], [((10.5, 4.6, 1.65), (12.6, 5.65, .95), 26), ((11.85, 5.2, 1.3), (12.56, 5.65, .85), 34)]),
 "cuisine": (("cuisine",), (cuisine,), [((3.6, 8.2, 1.7), (1.0, 11.0, 1.2), 20), ((2.6, 10.6, 1.45), (.4, 8.3, .6), 24)], [((3.4, 8.3, 1.7), (1.6, 11.6, 1.05), 24), ((2.05, 10.7, 1.35), (1.85, 11.62, 1.02), 30)]),
 "fenetre": (("cuisine",), (cuisine2,), [((3.95, 9.95, 1.65), (.1, 9.9, 1.35), 19), ((1.55, 10.15, 1.6), (.12, 9.88, 1.3), 26)], [((3.95, 9.95, 1.65), (.1, 9.9, 1.35), 19), ((1.6, 10.15, 1.6), (.12, 9.88, 1.5), 24)]),
 "choisie": (("cuisine",), (cuisine_choisie,), [((3.95, 9.95, 1.65), (.1, 9.9, 1.35), 19), ((2.6, 10.6, 1.45), (.4, 8.3, .7), 24)], [((1.6, 10.15, 1.6), (.12, 9.88, 1.5), 24), ((2.3, 9.7, 1.7), (1.75, 11.7, 1.95), 24)]),
 "helene": (("chambre_helene",), (helene,), [((11.3, 8.2, 1.65), (10.2, 11.6, 1.1), 24), ((10.65, 10.1, 1.4), (9.97, 11.56, .75), 26)], [((11.3, 8.2, 1.65), (10.2, 11.6, 1.35), 24), ((10.6, 10.05, 1.45), (9.95, 11.5, 1.5), 26)])}
pieces, dessins, *vues = VUES[QUOI]
for p in pieces:
    with bpy.data.libraries.load(f"{B}/{p}.blend") as (a, b): b.objects = [n for n in a.objects if n not in ("Ville", "TableauFinal", "TrouveLettre", "TrouveCassette") and not n.startswith("Cadenas")]
    for x in b.objects:
        if x and x.type == "MESH": sc.collection.objects.link(x)
if QUOI in ("fenetre", "choisie"):  # le mur percé remplace l'ancien, et la ville du salon est tournée derrière, comme chez Elias
    for x in list(sc.objects):
        if x.name == "Cuisine": bpy.data.objects.remove(x)
    s = Objet("CuisineNeuve"); mur_ouvert(s); me = bpy.data.meshes.new("n"); s.bm.to_mesh(me); [me.materials.append(matieres[m]) for m in s.mats]; sc.collection.objects.link(bpy.data.objects.new("CuisineNeuve", me))
    with bpy.data.libraries.load(f"{B}/salon.blend") as (a, b): b.objects = ["Ville"]
    v = b.objects[0]; sc.collection.objects.link(v); v.matrix_world = TR(12, -1.2, 0, 90) @ v.matrix_world; bpy.context.view_layer.update(); print("OBJET ville", [tuple(round(k, 1) for k in v.matrix_world @ Vector(c)) for c in v.bound_box][::6])
def pose(nom, b):
    o = Objet(nom)
    for f in dessins: f(o, b)
    me = bpy.data.meshes.new(nom); o.bm.to_mesh(me)
    for m in o.mats: me.materials.append(matieres[m])
    x = bpy.data.objects.new(nom, me); sc.collection.objects.link(x); return x, sum(len(p.vertices) - 2 for p in me.polygons)
R = [pose("A", False), pose("B", True)]; print("OBJET", QUOI, "A", R[0][1], "B", R[1][1], "triangles", flush=True)
sc.render.engine = "CYCLES"; sc.cycles.samples = 10; sc.render.use_persistent_data = True; sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = 900, 640; sc.view_settings.view_transform = "Standard"
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.3, .38, .58, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .5
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.clip_start = .01
l = bpy.data.lights.new("l", "AREA"); l.color, l.size, l.energy = (1, .9, .76), .8, 26; lo = bpy.data.objects.new("l", l); sc.collection.objects.link(lo)
for i in (0, 1):
    R[i][0].hide_render, R[1 - i][0].hide_render = False, True
    for k, (d, v, fo) in enumerate(vues[i]):
        cam.location = d; cam.data.lens = fo; cam.rotation_euler = (Vector(v) - Vector(d)).to_track_quat("-Z", "Y").to_euler()
        c = Vector(v) + (Vector(d) - Vector(v)) * .7; lo.location = (c.x, c.y, 2.35); lo.rotation_euler = (Vector(v) - lo.location).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(S, f"{QUOI}-{'ab'[i]}{k}.png"); bpy.ops.render.render(write_still=True)
print("PRET", QUOI, flush=True)
