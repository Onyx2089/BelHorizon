"""Photos A et B du café. Arguments : dossier Blender, sortie, objet. Variables : ECH, VUES, AB."""
import sys, os
B, S, QUOI = sys.argv[-3:]; sys.path[:0] = [S, B]; sys.dont_write_bytecode = True
from cafe import *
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
F_.porte = porte_boutique  # ouverte, comme le passage du plan
pose("Hall", lambda o: le_hall(o, False, cafe=True))
pose("Place", lambda o: la_place(o, False, hall=True, faits=((0, 15.4),)))
# Depuis la porte du hall ; depuis la place ; accroupi derrière le comptoir ; depuis l'escalier
VUES = [((14.3, 1.45, 1.1), (17.6, 3.6, .2), 15), ((16.0, 5.3, .75), (16.9, 0, .45), 15), ((15.9, 2.2, .75), (18.9, .9, .4), 16), ((18.75, 3.5, 1.15), (14.2, 3.0, .0), 15),
        # de près : panneau, pied de la porte de la place, machine, distributeur
        ((17.7, 4.0, 1.25), (17.9, 5, 1.3), 18), ((16.3, 4.2, -.1), (15.2, 5.2, -.5), 20), ((16.6, 1.3, 1.05), (16.1, .1, .8), 22), ((17.2, 1.0, .9), (18.4, .6, .6), 22)]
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
feu((11.57, 2.05, 1.6), CHAUD, 80, .14)
feu((12, 8.5, 5.2), FROID, 190, 1.2)
feu((KX, KY, 4.35), CHAUD, 90, .15)
for u in FERMES[1:3]: feu(P(0, u, .62, 1.45), CHAUD, 34, .08); feu(P(1, u, .62, 1.45), CHAUD, 34, .08)
feu((12.6, -3.8, 2.9), CHAUD, 60, .2)
for i in (0, 1):
    if "ab"[i] not in os.environ.get("AB", "ab"): continue
    x = pose("AB"[i], lambda o: le_cafe(o, bool(i))); L = [feu((a, b, c), CHAUD, e, .12) for a, b, c, e in (((14.95, 2.6, 1.72, 34), (16.3, 3.4, 1.74, 45), (17.4, 3.4, 1.74, 45), (17.0, 1.2, 1.9, 25)) if i else ((14.95, 2.6, 1.72, 34), (16.8, 2.05, 1.72, 34), (17.6, 4.2, 1.72, 34)))]
    L.append(feu((18.0, .6, 1.0), FROID, 6, .1))
    for k, (d, v, f) in enumerate(VUES):
        if str(k) not in os.environ.get("VUES", "0123"): continue
        cam.location = d; cam.data.lens = f; cam.rotation_euler = (Vector(v) - Vector(d)).to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = os.path.join(S, f"{QUOI}-{'ab'[i]}{k}.png"); bpy.ops.render.render(write_still=True)
    for q in [x] + L: bpy.data.objects.remove(q)
print("PRET", QUOI, flush=True)
