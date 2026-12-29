"""Crée les objets de l'atelier secret, choix A d'Arthur, dans le repère du plan de l'appartement.
Lancer : blender -b --factory-startup -P Blender/atelier.py"""
import os, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from atelier_objets import *
from perlin import cable, lisse

# Nom du modèle, son point de pose dans Unity, son dessin
for nom, pose, dessin in (("Atelier", (0, 0, 0), coque), ("AtelierObjets", (0, 0, 0), murs_atelier), ("BureauAtelier", (10.125, 1.9, 0), bureau_atelier), ("Ordinateur", (10.05, 1.9, 0.75), ordinateur),
                          ("MeubleAtelier", (7.6, 1.6, 0), servante), ("LuCarnet", (0, 0, 0), carnetouvert), ("SuspensionAtelier", (9.7, 1.75, 0), lampe)):
    o = Objet(nom, pose); d = Objet("t"); dessin(d); pose_(o, d, Matrix.Translation(-Vector(pose)))
    print("BORNES", nom, [round(f(v.co[k] for v in o.bm.verts), 3) for k in range(3) for f in (min, max)], sum(len(p.verts) - 2 for p in o.bm.faces), "triangles")
    o.fini()

# Fin du câble de Moka : de la penderie à l'établi. Il passe droit dans l'encoche, puis serpente un peu.
o = Objet("CableAtelier")
cable(o, [(8.3, 3.58, 0.02), (8.3, 3.0, 0.024), (8.32, 2.65, 0.02), (8.5, 2.48, 0.02), (8.95, 2.45, 0.02), (9.2, 2.38, 0.03), (9.26, 2.29, 0.2), (9.28, 2.27, 0.68), (9.32, 2.22, 0.775), (9.55, 2.13, 0.765), (9.8, 2.08, 0.765), (9.87, 2.0, 0.767)],
    lambda p: lisse((2.85 - p.y) / 0.25) * lisse((9.15 - p.x) / 0.2), (0.38,))
o.fini()
enregistre("atelier")
