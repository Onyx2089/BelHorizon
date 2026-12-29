"""Photos A et B du tampon fleur. Arguments : dossier Blender, sortie, vue (lettres ou autres)."""
import sys, os
B, S, QUOI = sys.argv[-3:]; sys.path[:0] = [S, B]; sys.dont_write_bytecode = True
if QUOI == "objet": exec(compile(open(os.path.join(S, "photos_objet.py"), encoding="utf8").read(), "photos_objet.py", "exec")); sys.exit()
from fleur import *
m = matieres["BleuSombre"].copy(); matieres[ENCRE] = m
for n in m.node_tree.nodes:
    if n.type == "BSDF_PRINCIPLED": n.inputs["Base Color"].default_value = (.105, .035, .19, 1)
sc = bpy.context.scene
for x in list(sc.objects): bpy.data.objects.remove(x)
def ajoute(nom, f, M=None):
    o = Objet(nom); f(o); me = bpy.data.meshes.new(nom); o.bm.to_mesh(me); [me.materials.append(matieres[k]) for k in o.mats]; x = bpy.data.objects.new(nom, me)
    if M: x.matrix_world = M
    sc.collection.objects.link(x); return x
ajoute("table", table); P = {"lettres": ((lettre, TR(-.1, .05, 0, 6)), (page, TR(.13, -.01, 0, -7))), "autres": ((carte, TR(-.13, 0, 0, 7)), (carnet, TR(.08, 0, 0, -4)))}[QUOI]
VUES = {"lettres": [((0, -.34, .44), (.0, .015, 0), 42), ((-.17, -.09, .17), (-.155, .0, 0), 50)], "autres": [((0, -.3, .36), (0, 0, 0), 42), ((-.1, -.13, .16), (-.09, -.03, 0), 42)]}[QUOI]
R = [[ajoute("AB"[i] + f.__name__, lambda o: f(o, i), M) for f, M in P] for i in (0, 1)]
for i in (0, 1): print("OBJET", "AB"[i], sum(len(p.vertices) - 2 for x in R[i] for p in x.data.polygons), "triangles")
sc.render.engine = "CYCLES"; sc.cycles.samples = 12; sc.render.use_persistent_data = True; sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = 900, 640; sc.view_settings.view_transform = "Standard"
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.45, .52, .68, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .55
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.clip_start = .01
l = bpy.data.lights.new("l", "POINT"); l.color, l.shadow_soft_size, l.energy = (1, .86, .68), .08, 9; lo = bpy.data.objects.new("l", l); lo.location = (-.35, .35, .7); sc.collection.objects.link(lo)
for i in (0, 1):
    for x in R[i]: x.hide_render = False
    for x in R[1 - i]: x.hide_render = True
    for k, (d, v, f) in enumerate(VUES):
        cam.location = d; cam.data.lens = f; cam.rotation_euler = (Vector(v) - Vector(d)).to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = os.path.join(S, f"{QUOI}-{'ab'[i]}{k}.png"); bpy.ops.render.render(write_still=True)
print("PRET", QUOI, flush=True)
