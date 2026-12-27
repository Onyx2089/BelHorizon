"""Crée les objets de la rue devant l'agence. Les dessins choisis par Arthur sont dans propositions/age6 et age7.
Lancer : blender -b --factory-startup -P Blender/rue.py"""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [ICI, os.path.join(ICI, "propositions", "age7")]
from age7 import *
from age6 import facade_a, porte_service, barre, BLCD, TR

def choisi(nom, f):
    o = Objet(nom, (0, 0, 0)); f(o); o.fini()
def battant(o, x1, x2):
    """Cadre d'un battant de la porte automatique, centré. La vitre est déjà dans Unity."""
    c = (x1 + x2) / 2; w, h = (x2 - x1) / 2, 2.4
    for q in ((-w, 0, -w + .06, h), (w - .06, 0, w, h), (-w + .06, 0, w - .06, .1), (-w + .06, h - .07, w - .06, h)): barre(o, *q, BLCD, 3, -.025, .025, .004)

# Façade, dans le repère de l'agence ; ce qui bouge est à part.
choisi("RueFacade", lambda o: facade_a(o, True))
def porte(o): d = Objet("v"); porte_service(d, .05, -.01); pose_(o, d, TR(-10.4, 0, 0))
choisi("RuePorteService", porte)
choisi("RueBattant", lambda o: battant(o, 0, .8))
# Voitures, avant vers la gauche
choisi("RueVoitureElias", lambda o: voiture(o, True))
for k, nom in enumerate(("RueBreak", "RueBerline", "RueBenne")): choisi(nom, lambda o: voitures(o, False, k))
choisi("RueCamionnette", camionnette)
# Trottoir et cour
choisi("RueReverbere", reverbere)
choisi("RuePoubelles", lambda o: poubelles(o, True))
choisi("RueCoin", coin)
choisi("RueCloture", cloture)
enregistre("rue")
