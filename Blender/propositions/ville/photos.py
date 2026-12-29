"""Photos A et B de la ville, avec la nuit du jeu. Arguments : dossier Blender, sortie, vue (salon, fenetre ou pres)."""
import sys, os
B, S, QUOI = sys.argv[-3:]; sys.path[:0] = [S, B]; sys.dont_write_bytecode = True
from ville import *
sc = bpy.context.scene
VUES = {"salon": [((7.0, 9.3, 1.65), (6.55, 12, 1.62), 20), ((7.45, 11.0, 1.65), (6.9, 12, 1.68), 18)], "fenetre": [((6.5, 12.2, 1.65), (7.5, 40, 5), 20), ((6.5, 12.2, 1.65), (16, 40, 4.5), 38)], "cote": [((6.5, 12.2, 1.65), (-14, 34, 4), 20), ((6.5, 12.2, 1.65), (28, 32, 4), 20)]}[QUOI]
if QUOI == "salon":
    with bpy.data.libraries.load(f"{B}/salon.blend") as (a, b): b.objects = [n for n in a.objects if n != "Ville"]
    for x in b.objects:
        if x and x.type == "MESH": sc.collection.objects.link(x)
R = []
for i in (0, 1):
    o = Objet("AB"[i]); ville(o, bool(i)); me = bpy.data.meshes.new("AB"[i]); o.bm.to_mesh(me); [me.materials.append(matieres[m]) for m in o.mats]; x = bpy.data.objects.new("AB"[i], me); sc.collection.objects.link(x); R.append(x); print("OBJET", "AB"[i], sum(len(p.vertices) - 2 for p in me.polygons), "triangles", flush=True)
sc.render.engine = "CYCLES"; sc.cycles.samples = 8; sc.cycles.max_bounces = 2; sc.render.use_persistent_data = True; sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = 900, 640; sc.view_settings.view_transform = "Standard"
# la nuit du jeu : ambiance plate, ciel uni, lune derrière la ville
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; t = w.node_tree; f = t.nodes["Background"]; f.inputs[0].default_value = (.15, .19, .31, 1); f.inputs[1].default_value = 1
c = t.nodes.new("ShaderNodeBackground"); c.inputs[0].default_value = (.0021, .0056, .0232, 1); m = t.nodes.new("ShaderNodeMixShader"); p = t.nodes.new("ShaderNodeLightPath"); t.links.new(p.outputs["Is Camera Ray"], m.inputs[0]); t.links.new(f.outputs[0], m.inputs[1]); t.links.new(c.outputs[0], m.inputs[2]); t.links.new(m.outputs[0], t.nodes["World Output"].inputs[0])
l = bpy.data.lights.new("lune", "SUN"); l.color, l.energy = (.27, .46, 1), 1.7; lo = bpy.data.objects.new("lune", l); lo.rotation_euler = Vector((-.242, -.793, -.559)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(lo)
if QUOI == "salon": l = bpy.data.lights.new("l", "POINT"); l.color, l.shadow_soft_size, l.energy = (1, .72, .45), .3, 22; lo = bpy.data.objects.new("l", l); lo.location = (5.2, 8.6, 1.9); sc.collection.objects.link(lo)
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.clip_start = .01; cam.data.clip_end = 300
for i in (0, 1):
    R[i].hide_render, R[1 - i].hide_render = False, True
    for k, (d, v, fo) in enumerate(VUES):
        cam.location = d; cam.data.lens = fo; cam.rotation_euler = (Vector(v) - Vector(d)).to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = os.path.join(S, f"{QUOI}-{'ab'[i]}{k}.png"); bpy.ops.render.render(write_still=True)
print("PRET", QUOI, flush=True)
