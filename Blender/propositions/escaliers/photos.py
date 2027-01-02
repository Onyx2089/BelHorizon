"""Photos A et B des escaliers. Arguments : dossier Blender, sortie, objet. Variables : ECH, VUES, AB."""
import sys, os
B, S, QUOI = sys.argv[-3:]; sys.path[:0] = [S, B]; sys.dont_write_bytecode = True
from escaliers import *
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
F_.porte = porte_boutique
# Escalier 2 depuis le local technique ; depuis le coin opposé ; du haut des marches ; escalier 1 depuis les jouets
VUES = [((22.3, 4.75, 1.4), (20.4, .9, 1.25), 14), ((23.5, 2.4, 1.45), (20.0, 1.7, 1.2), 14), ((19.7, 4.3, 4.6), (20.3, 1.0, 2.3), 14), ((2.9, 12.45, 1.3), (1.5, 15.9, 1.3), 14),
        # au pied, regard vers le haut ; première marche et pente ; la plaque
        ((20.9, 3.6, 1.2), (20.2, .6, 2.9), 14), ((22.9, 3.6, .7), (20.6, 2.9, -.25), 18), ((23.0, 1.3, 1.2), (21.1, .8, 1.0), 20)]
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
feu((12, 8.5, 5.2), FROID, 190, 1.2)
feu((KX, KY, 4.35), CHAUD, 90, .15)
for u in FERMES[1:3]: feu(P(0, u, .62, 1.45), CHAUD, 34, .08); feu(P(1, u, .62, 1.45), CHAUD, 34, .08)
feu((12.6, -3.8, 2.9), CHAUD, 60, .2)
for i in (0, 1, 2):   # c : le choix, colimaçon dans la cage de pierre
    if "abc"[i] not in os.environ.get("AB", "c"): continue
    V = (False, True, None)[i]
    y = pose("Place", lambda o: la_place(o, False, hall=True, faits=((0, 15.4), (2, 7.9), (1, 8), (3, 9.2)), tremie=tremie(V)))
    x = pose("ABC"[i], lambda o: les_escaliers(o, V)); L = [feu(p, CHAUD, e, .12) for p, e in (((22.5, 3.6, 1.78), 115), ((3.5, 13.4, 1.78), 115), ((20.25, .75, 3.6), 60), ((1.25, 16.25, 3.6), 60))]
    for k, (d, v, f) in enumerate(VUES):
        if str(k) not in os.environ.get("VUES", "0123"): continue
        cam.location = d; cam.data.lens = f; cam.rotation_euler = (Vector(v) - Vector(d)).to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = os.path.join(S, f"{QUOI}-{'abc'[i]}{k}.png"); bpy.ops.render.render(write_still=True)
    for q in [x, y] + L: bpy.data.objects.remove(q)
print("PRET", QUOI, flush=True)
