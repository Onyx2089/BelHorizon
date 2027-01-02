"""Photos A et B de la boutique d'Hélène. Arguments : dossier Blender, sortie, objet."""
import sys, os
B, S, QUOI = sys.argv[-3:]; sys.path[:0] = [S, B]; sys.dont_write_bytecode = True
from fleuriste import *
sc = bpy.context.scene
def matiere(n):
    if n not in matieres:
        k = {"Omb": .8, "Clr": 1.2}[n[-3:]]; m = matiere(n[:-3]).copy(); m.name = n; p = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED"); c = [min(1, x * k) for x in p.inputs["Base Color"].default_value[:3]]
        p.inputs["Base Color"].default_value = (*c, 1); p.inputs["Emission Color"].default_value = (*c, 1); matieres[n] = m
    return matieres[n]
e_ = matieres["MiroirPale"].copy(); matieres["EauSol"] = e_; q_ = next(x for x in e_.node_tree.nodes if x.type == "BSDF_PRINCIPLED"); q_.inputs["Base Color"].default_value = (.10, .13, .17, 1); q_.inputs["Roughness"].default_value = .06; q_.inputs["Alpha"].default_value = .55; q_.inputs["Emission Strength"].default_value = 0
def pose(nom, f):
    o = Objet(nom); f(o); me = bpy.data.meshes.new(nom); o.bm.to_mesh(me); [me.materials.append(matiere(k)) for k in o.mats]; x = bpy.data.objects.new(nom, me); sc.collection.objects.link(x); print("OBJET", nom, sum(len(p.vertices) - 2 for p in me.polygons), "triangles", flush=True); return x
pose("place", place)
VUES = [((1.9, .55, 1.5), (7.2, 4.4, .1), 19), ((5.6, .6, 1.1), (6.9, 5, .25), 19), ((8.5, 4.3, .95), (3.6, 1.55, .55), 18), ((6.9, 2.9, .75), (8.7, 4.8, -.6), 26), ((5.45, 3.5, .35), (5.3, 4.72, .1), 30), ((2.35, 3.25, 1.2), (1.0, 4.05, .93), 40)]
sc.render.engine = "CYCLES"; sc.cycles.samples = int(os.environ.get("ECH", 14)); sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = 900, 640; sc.view_settings.view_transform = "Standard"
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.12, .17, .36, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .6
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.clip_start = .01
CHAUD, FROID = (1, .76, .48), (.7, .82, 1)
def feu(p, c, e, t):
    l = bpy.data.lights.new("l", "POINT"); l.color, l.shadow_soft_size, l.energy = c, t, e; x = bpy.data.objects.new("l", l); x.location = p; sc.collection.objects.link(x); return x
feu((12, 6.4, 3.8), FROID, 260, .5); feu((7, 9, 3.8), FROID, 160, .5); feu((10.2, 2, 1.8), FROID, 60, .3)
for i in ((1,) if "--tous" not in sys.argv else (0, 1)):
    x = pose("AB"[i], lambda o: boutique(o, bool(i)))
    L = [feu((a, b, c), CHAUD, e, .12) for a, b, c, e in (((1, 3.6, 1.85, 42), (3.6, 2.9, 1.75, 42), (6.4, 2.9, 1.6, 48)) if not i else ((1.2, 2.9, 1.8, 75), (4.4, 1.9, 1.8, 75), (7.4, 3.0, 1.65, 80)))] + [feu((4.5, 2, 2.35), (1, .9, .75), 90 if i else 45, .8)]
    for k, (d, v, f) in enumerate(VUES):
        if str(k) not in os.environ.get("VUES", "012345"): continue
        cam.location = d; cam.data.lens = f; cam.rotation_euler = (Vector(v) - Vector(d)).to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = os.path.join(S, f"{QUOI}-{'ab'[i]}{k}.png"); bpy.ops.render.render(write_still=True)
    for q in [x] + L: bpy.data.objects.remove(q)
print("PRET", QUOI, flush=True)
