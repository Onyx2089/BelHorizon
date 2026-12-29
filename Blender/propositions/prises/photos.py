"""Photos A et B des prises et des fils, dans les vraies pièces. Arguments : dossier Blender, sortie, vue."""
import sys, os
B, S, QUOI = sys.argv[-3:]; sys.path[:0] = [S, B]; sys.dont_write_bytecode = True
from prises import *
sc = bpy.context.scene
VUES = {  # pièces, dessins, deux vues (oeil, cible, focale)
 "lampe": (("salon",), (salon_lampe,), [((5.6, 7.7, 1.5), (4.65, 5.6, .35), 30), ((5.15, 6.2, .55), (4.75, 5.52, .16), 34)]),
 "moka": (("salon",), (salon_moka,), [((7.6, 9.2, 1.6), (7.3, 11.6, .55), 24), ((7.75, 10.75, .75), (8.1, 11.85, .15), 34)]),
 "chambres": (("chambre_elias", "chambre_helene"), (elias, helene), [((1.75, 5.0, 1.45), (2.45, 3.2, .5), 30), ((11.2, 8.0, 1.35), (12.75, 8.95, .4), 32)]),
 "atelier": (("atelier",), (atelier,), [((8.3, 2.0, 1.5), (9.6, 2.5, .4), 26), ((9.75, 2.72, 1.15), (9.4, 2.2, .72), 34)])}
pieces, dessins, vues = VUES[QUOI]
for p in pieces:
    with bpy.data.libraries.load(f"{B}/{p}.blend") as (a, b): b.objects = [n for n in a.objects if n not in ("Ville", "TableauFinal", "TrouveLettre", "TrouveCassette") and not n.startswith("Cadenas")]
    for x in b.objects:
        if x and x.type == "MESH": sc.collection.objects.link(x)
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
    for k, (d, v, fo) in enumerate(vues):
        cam.location = d; cam.data.lens = fo; cam.rotation_euler = (Vector(v) - Vector(d)).to_track_quat("-Z", "Y").to_euler()
        c = Vector(v) + (Vector(d) - Vector(v)) * .7; lo.location = (c.x, c.y, 2.35); lo.rotation_euler = (Vector(v) - lo.location).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(S, f"{QUOI}-{'ab'[i]}{k}.png"); bpy.ops.render.render(write_still=True)
print("PRET", QUOI, flush=True)
