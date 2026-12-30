"""Crée les objets de l'agence Altéa, dans le repère de son plan. Les dessins choisis par Arthur sont dans propositions/age1 à age5.
Lancer : blender -b --factory-startup -P Blender/agence.py [-- AgenceSol] : sans nom, tout est refait."""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [ICI, os.path.join(ICI, "propositions", "age5")]
SEULS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
from age5 import *

def choisi(nom, place, f, tourne=0, b=False):
    """Objet choisi, tourné vers sa pièce. b : proposition B."""
    if SEULS and nom not in SEULS: return
    o = Objet(nom, (*place, 0)); sur(o, lambda q: f(q, b), R3(tourne)); o.fini()

# Accueil. Le décor fait face à la banquette.
choisi("AgencePanneau", (3, 3.15), panneau)
choisi("AgenceBanquette", (0.7, 3.4), banquette, 90, True)
choisi("AgencePlante", (0.65, 0.7), plante, 0, True)
choisi("AgenceMurAccueil", (4.888, 1.85), decor, -90)
# Bureaux. Le dos des cloisons, avec l'enseigne, est tourné vers les visiteurs.
choisi("AgenceCloison", (6.6, 5.7), cloison, 180)
choisi("AgenceCloisonDroite", (10.6, 8.2), cloison, -90)
choisi("AgenceBureau", (6.9, 9.35), bureau)
choisi("AgenceArmoire", (11.25, 9.65), armoire)
choisi("AgenceMurBureaux", (9.25, 9.888), murs_, 0, True)
# Archives
choisi("AgenceEtagere", (2.4, 9.6), etagere)
choisi("AgenceMurArchives", (0.112, 7.4), mursarch, 90)
# Pause
choisi("AgenceComptoir", (8.1, 1.9), comptoir)
choisi("AgenceCafe", (5.8, 0.55), cafe, 180)
choisi("AgenceMurPause", (6.9, 3.388), murspause)
# Chef et serveur
choisi("AgenceBureauChef", (15.1, 8.65), bureau_chef)
choisi("AgencePlacard", (12.85, 9.6), placard)
choisi("AgenceServeur", (16.45, 2.6), serveur_a, -90)
choisi("AgenceMurChef", (15.1, 9.888), murs_chef)
choisi("AgenceMurServeur", (14.4, 0.112), murs_serveur, 180, True)
# Toute l'agence : sol, fresque des murs, lampes. Les décors ci-dessus se posent à 12 mm du mur, devant la fresque.
choisi("AgenceSol", (0, 0), sol_agence, 0, True)
choisi("AgenceMurs", (0, 0), murs_altea, 0, True)
choisi("AgenceLampes", (0, 0), lampes, 0, True)
if not SEULS: enregistre("agence")
