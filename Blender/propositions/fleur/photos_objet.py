"""Photos A et B du vrai tampon, sur la commode d'Hélène."""
import sys, os
B, S, QUOI = sys.argv[-3:]; sys.path[:0] = [S, B]; sys.dont_write_bytecode = True
from fleur import *
def encre(nom, c):
    m = matieres[nom] = matieres["BleuSombre"].copy(); next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value = (*c, 1)
encre(ENCRE, (.105, .035, .19)); encre(ENCRE + "Omb", (.08, .026, .15)); encre(ENCRE + "Clr", (.14, .055, .24))
import objet
sc = bpy.context.scene
for x in list(sc.objects): bpy.data.objects.remove(x)
with bpy.data.libraries.load(f"{B}/chambre_helene.blend") as (a, b): b.objects = a.objects
for x in b.objects: sc.collection.objects.link(x)
R = []
for i, f in enumerate((objet.objet_a, objet.objet_b)):
    o = Objet("AB"[i]); sur(o, f, TR(9.97, 7.5, .9005, 180)); me = bpy.data.meshes.new("x"); o.bm.to_mesh(me); [me.materials.append(matieres[k]) for k in o.mats]; x = bpy.data.objects.new("x", me); sc.collection.objects.link(x); R.append(x)
    print("OBJET", "AB"[i], sum(len(p.vertices) - 2 for p in me.polygons), "triangles", [round(k, 3) for g in (min, max) for k in [g(w.co[c] for w in me.vertices) for c in range(3)]], flush=True)
VUES = [((10.0, 8.45, 1.62), (10.05, 7.45, .98), 26), ((9.97, 7.82, 1.2), (9.975, 7.515, .915), 44)]
sc.render.engine = "CYCLES"; sc.cycles.samples = 12; sc.render.use_persistent_data = True; sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = 900, 640; sc.view_settings.view_transform = "Standard"
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.4, .48, .66, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .5
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.clip_start = .01
for p, e in (((11.2, 8.9, 2.1), 38), ((9.4, 8.3, 1.9), 9)): l = bpy.data.lights.new("l", "POINT"); l.color, l.shadow_soft_size, l.energy = (1, .86, .68), .12, e; lo = bpy.data.objects.new("l", l); lo.location = p; sc.collection.objects.link(lo)
for i in (0, 1):
    R[i].hide_render, R[1 - i].hide_render = False, True
    for k, (d, v, f) in enumerate(VUES):
        cam.location = d; cam.data.lens = f; cam.rotation_euler = (Vector(v) - Vector(d)).to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = os.path.join(S, f"{QUOI}-{'ab'[i]}{k}.png"); bpy.ops.render.render(write_still=True)
print("PRET", QUOI, flush=True)
