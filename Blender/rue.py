"""Crée les objets de la rue devant l'agence. Les dessins choisis par Arthur sont dans propositions/age6 à age10.
Lancer : blender -b --factory-startup -P Blender/rue.py [-- RuePlaces] : sans nom, tout est refait."""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [ICI, os.path.join(ICI, "propositions", "age7"), os.path.join(ICI, "propositions", "age8"), os.path.join(ICI, "propositions", "age9"), os.path.join(ICI, "propositions", "age10")]
SEULS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
from age7 import *
from age9 import *
from age10 import etages
from outils import SORTIE
from age6 import facade_a, porte_service, barre, BLCD, TR

def choisi(nom, f):
    if SEULS and nom not in SEULS: return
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
choisi("RuePoubelles", lambda o: sur(o, lambda d: poubelles(d, True), TR(0, 0, 0, 180)))
choisi("RueCoin", coin)
choisi("RueCloture", muret)
# Places de stationnement en pavés et bords des trottoirs, dans le repère de l'agence
def places_(o): places_b(o); bords(o)
choisi("RuePlaces", places_)
# Le reste, dans le même repère : la cour et l'agence sont à Altéa, tout le reste est en vieux Paris.
choisi("RueSol", lambda o: sols(o, True))
choisi("RueJardin", lambda o: jardin(o, True))
# Les deux étages au-dessus de l'agence, avec leur toit : seulement du décor.
choisi("RueToit", lambda o: etages(o, False))
JEU[0] = True
# Le bâtiment de droite est à part : il garde sa collision et son ombre.
choisi("RueBatiment", lambda o: immeubles(o, True, (8, 10)))
choisi("RueImmeubles", lambda o: immeubles(o, True, [g for g in range(len(IMMEUBLES)) if g not in (8, 10)]))
# Les fenêtres qui s'allument, posées par Unity : X, Z et hauteur de la vitre, puis du rideau, puis 1 si allumée au départ.
if not SEULS or {"RueBatiment", "RueImmeubles"} <= set(SEULS):
    with open(os.path.join(SORTIE, "rue-fenetres.txt"), "w", encoding="utf-8", newline="\n") as f:
        for v, r, a in FENETRES: f.write(" ".join("%.3f" % n for n in v + r) + " %d\n" % a)
    print("FENETRES", len(FENETRES), "allumées", sum(a for *_, a in FENETRES))
if not SEULS: enregistre("rue")
