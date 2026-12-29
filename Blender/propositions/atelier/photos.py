"""Photos A et B de la pièce secrète, avec le vrai câble orange et la vraie prise. Arguments : dossier Blender, sortie, vue (piece ou detail)."""
import sys, os
B, S, QUOI = sys.argv[-3:]; sys.path[:0] = [S, B]; sys.dont_write_bytecode = True
from atelier import *
sc = bpy.context.scene
for x in list(sc.objects): bpy.data.objects.remove(x)
for f, noms in (("atelier", ("CableAtelier",)), ("prises", ("PrisesAtelier",))):
    with bpy.data.libraries.load(f"{B}/{f}.blend") as (a, b): b.objects = [n for n in a.objects if n in noms]
    for x in b.objects: sc.collection.objects.link(x)
VUES = {"piece": [((7.72, 2.62, 1.65), (10.5, 1.15, 1.1), 17), ((8.75, 2.45, 1.6), (9.5, .3, 1.42), 19)], "detail": [((9.0, .75, 1.6), (10.5, 2.0, .85), 22), ((10.4, .75, 1.65), (7.7, 1.55, .7), 20)], "gros": [((9.95, 1.2, 1.25), (10.35, 1.95, .8), 26), ((10.2, 1.8, 1.62), (11.1, 1.95, 1.45), 26)]}[QUOI]
R = []
if QUOI == "gros":  # témoin : la page arrachée que le jeu pose ici
    t = Objet("t"); mou(t, -0.1, -0.13, 0, 0.1, 0.13, 0.002, 0.0005, ("Papier", "PapierOmbre", "PhotoBlanc"), 3, bosse=0.0005, pas=0.06); me = bpy.data.meshes.new("t"); t.bm.to_mesh(me); [me.materials.append(matieres[m]) for m in t.mats]; x = bpy.data.objects.new("t", me); x.location = (10.62, 1.69, 0.752); sc.collection.objects.link(x)
for i in (0, 1):
    o = Objet("AB"[i]); piece(o, bool(i)); me = bpy.data.meshes.new("AB"[i]); o.bm.to_mesh(me); [me.materials.append(matieres[m]) for m in o.mats]; x = bpy.data.objects.new("AB"[i], me); sc.collection.objects.link(x); R.append(x); print("OBJET", "AB"[i], sum(len(p.vertices) - 2 for p in me.polygons), "triangles", [round(k, 2) for v in ([min(w.co[c] for w in me.vertices) for c in range(3)], [max(w.co[c] for w in me.vertices) for c in range(3)]) for k in v], flush=True)
sc.render.engine = "CYCLES"; sc.cycles.samples = 12; sc.render.use_persistent_data = True; sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = 900, 640; sc.view_settings.view_transform = "Standard"
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.3, .38, .58, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .45
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.clip_start = .01
for p, e, r in (((9.7, 1.75, 1.88), 42, .1), ((8.6, 1.6, 2.3), 16, .3)): l = bpy.data.lights.new("l", "POINT"); l.color, l.shadow_soft_size, l.energy = (1, .86, .68), r, e; lo = bpy.data.objects.new("l", l); lo.location = p; sc.collection.objects.link(lo)
for i in (0, 1):
    R[i].hide_render, R[1 - i].hide_render = False, True
    for k, (d, v, f) in enumerate(VUES):
        cam.location = d; cam.data.lens = f; cam.rotation_euler = (Vector(v) - Vector(d)).to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = os.path.join(S, f"{QUOI}-{'ab'[i]}{k}.png"); bpy.ops.render.render(write_still=True)
print("PRET", QUOI, flush=True)
