"""Ascenseur actuel et ascenseur agrandi, bouton d'appel sur sa façade. Arguments : dossier Blender, sortie, étage (bas ou haut)."""
import sys, os
B, S, QUOI = sys.argv[-3:]; sys.path[:0] = [B]; sys.dont_write_bytecode = True
import math, random, bpy
from mathutils import Matrix, Vector
import outils
outils.H = 2.7
from outils import *
import rez_objets as RO
# L'ascenseur est au même endroit aux deux étages. Avant : centre 5,8 en bas et 1,0 en haut (décalés de 10 cm). Après : 6,05 et 1,15.
if QUOI == "bas":
    piece, place, y0, y1, haut, feuilles = "rez", 9.0, 5.8, 6.05, 2.695, RO.FEUILLES_BAS
    cache = ("AscenseurBas", "LuTravaux", "LuAscenseur")
    vues = [((6.2, 5.0, 1.65), (9.0, 6.1, 1.3), 21), ((7.55, 6.3, 1.5), (8.55, 6.75, 1.2), 26)]
else:
    piece, place, y0, y1, haut, feuilles = "palier", 6.69, 1.0, 1.15, 2.595, RO.FEUILLES_HAUT
    cache = ("Ascenseur",)
    vues = [((4.5, 1.7, 1.6), (6.7, 1.15, 1.3), 19), ((5.1, 1.5, 1.5), (6.2, 1.95, 1.2), 26)]
sc = bpy.context.scene
with bpy.data.libraries.load(f"{B}/{piece}.blend") as (a, b): b.objects = [n for n in a.objects if n not in cache]
for x in b.objects:
    if x and x.type == "MESH": sc.collection.objects.link(x)
def pose(nom, y, **k):
    o = Objet(nom); RO.sur(o, lambda q: RO.ascenseur(q, haut, feuilles, **k), Matrix.Translation((place, y, 0)) @ Matrix.Rotation(math.radians(-90), 4, "Z"))
    me = bpy.data.meshes.new(nom); o.bm.to_mesh(me)
    for m in o.mats: me.materials.append(matieres[m])
    x = bpy.data.objects.new(nom, me); sc.collection.objects.link(x); v = [p.co for p in me.vertices]
    print("OBJET", nom, [round(min(p[i] for p in v), 2) for i in range(3)], [round(max(p[i] for p in v), 2) for i in range(3)], flush=True); return x
R = [pose("Avant", y0), pose("Apres", y1, grand=True)]
sc.render.engine = "CYCLES"; sc.cycles.samples = 12; sc.render.use_persistent_data = True; sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = 900, 640; sc.view_settings.view_transform = "Standard"
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.3, .38, .58, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .5
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.clip_start = .01
l = bpy.data.lights.new("l", "AREA"); l.color, l.size, l.energy = (1, .95, .88), .8, 45; lo = bpy.data.objects.new("l", l); sc.collection.objects.link(lo)
for i in (0, 1):
    R[i].hide_render, R[1 - i].hide_render = False, True
    for k, (d, v, fo) in enumerate(vues):
        cam.location = d; cam.data.lens = fo; cam.rotation_euler = (Vector(v) - Vector(d)).to_track_quat("-Z", "Y").to_euler()
        lo.location = (d[0], d[1], 2.4); lo.rotation_euler = (Vector(v) - lo.location).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(S, f"{QUOI}-{'ab'[i]}{k}.png"); bpy.ops.render.render(write_still=True)
print("PRET", QUOI, flush=True)
