"""Crée les plantes de l'appartement et les toilettes, dans le repère de son plan.
Lancer : blender -b --factory-startup -P Blender/plantes.py"""
import os, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from plantes_objets import *

for nom, dessins in (("PlantesCuisine", (plantes_fenetre, plantes_cotes)), ("PlanteHelene", (plante_helene,)), ("PlanteLavabo", (plante_lavabo,)), ("Toilettes", (toilettes,))):
    o = Objet(nom)
    for dessin in dessins: d = Objet("t"); dessin(d); fusion(o, d)
    print("BORNES", nom, [round(f(v.co[k] for v in o.bm.verts), 3) for k in range(3) for f in (min, max)], sum(len(p.verts) - 2 for p in o.bm.faces), "triangles")
    o.fini()
enregistre("plantes")
