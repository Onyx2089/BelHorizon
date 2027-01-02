"""Photos A et B de la place. Arguments : dossier Blender, sortie, objet. Variables : ECH, VUES, AB."""
import sys, os
B, S, QUOI = sys.argv[-3:]; sys.path[:0] = [S, B]; sys.dont_write_bytecode = True
from place import *
sc = bpy.context.scene
def matiere(n):
    if n not in matieres:
        if n[-3:] not in ("Omb", "Clr"): raise KeyError(n)
        k = {"Omb": .8, "Clr": 1.2}[n[-3:]]; m = matiere(n[:-3]).copy(); m.name = n; p = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED"); c = [min(1, x * k) for x in p.inputs["Base Color"].default_value[:3]]
        p.inputs["Base Color"].default_value = (*c, 1); p.inputs["Emission Color"].default_value = (*c, 1); matieres[n] = m
    return matieres[n]
e_ = matieres["MiroirPale"].copy(); matieres["EauSol"] = e_; q_ = next(x for x in e_.node_tree.nodes if x.type == "BSDF_PRINCIPLED"); q_.inputs["Base Color"].default_value = (.10, .13, .17, 1); q_.inputs["Roughness"].default_value = .06; q_.inputs["Alpha"].default_value = .55; q_.inputs["Emission Strength"].default_value = 0
def pose(nom, f):
    o = Objet(nom); f(o); me = bpy.data.meshes.new(nom); o.bm.to_mesh(me); [me.materials.append(matiere(k)) for k in o.mats]; x = bpy.data.objects.new(nom, me); sc.collection.objects.link(x); print("OBJET", nom, sum(len(p.vertices) - 2 for p in me.polygons), "triangles", flush=True); return x
pose("Boutique", lambda o: boutique(o, True))
# En sortant de chez Hélène ; du fond vers la boutique ; de l'étage ; le pied du kiosque ; depuis le hall ; depuis le café
VUES = [((7.3, 5.5, .95), (12.4, 9.0, .75), 17), ((13.2, 11.4, .75), (7.6, 5.0, .75), 17), ((16.9, 12.12, 4.75), (10.6, 7.4, -1.2), 18), ((8.5, 7.5, .35), (10.9, 8.7, -.6), 24), ((11.5, 5.4, .68), (11.9, 9, 1.5), 15), ((16.9, 6.3, .75), (11.6, 8.7, 1.05), 20)]
sc.render.engine = "CYCLES"; sc.cycles.samples = int(os.environ.get("ECH", 14)); sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = 900, 640; sc.view_settings.view_transform = "Standard"
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.10, .16, .38, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .4
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.clip_start = .01
CHAUD, FROID = (1, .72, .42), (.62, .76, 1)
def feu(p, c, e, t, sorte="POINT"):
    l = bpy.data.lights.new("l", sorte); l.color, l.energy = c, e
    if sorte == "POINT": l.shadow_soft_size = t
    else: l.angle = t
    x = bpy.data.objects.new("l", l); x.location = p; sc.collection.objects.link(x); return x
lune = feu((0, 0, 9), FROID, 1.6, .02, "SUN"); lune.rotation_euler = Vector((.35, .28, -1)).to_track_quat("-Z", "Y").to_euler()
for a, b, c, e in ((1.2, 2.9, 1.8, 75), (4.4, 1.9, 1.8, 75), (7.4, 3.0, 1.65, 90)): feu((a, b, c), CHAUD, e, .12)
feu((12, 8.5, 5.2), FROID, 190, 1.2)
for i in (0, 1):
    if "ab"[i] not in os.environ.get("AB", "ab"): continue
    x = pose("AB"[i], lambda o: la_place(o, bool(i))); L = [feu((KX, KY, 3.85 if i else 4.35), CHAUD, 90, .15)]
    for k in (0, 1):
        for u in FERMES[1:3]: L.append(feu(P(k, u, .62, 1.45), CHAUD, 34, .08))
    for k, u, z in ((2, 5.36, 2.05), (2, 11.86, 2.05), (3, 7.2, 1.6), (3, 11.2, 1.6)) if i else ((2, 6.0, 1.95), (2, 11.2, 1.95), (3, 7.2, 1.95), (3, 11.2, 1.95)): L.append(feu(P(k, u, .62, z - .05), CHAUD, 26, .08))
    for k, (d, v, f) in enumerate(VUES):
        if str(k) not in os.environ.get("VUES", "012345"): continue
        cam.location = d; cam.data.lens = f; cam.rotation_euler = (Vector(v) - Vector(d)).to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = os.path.join(S, f"{QUOI}-{'ab'[i]}{k}.png"); bpy.ops.render.render(write_still=True)
    for q in [x] + L: bpy.data.objects.remove(q)
print("PRET", QUOI, flush=True)
