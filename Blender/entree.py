"""Crée les objets de l'entrée et les exporte pour Unity.
Lancer : blender -b --factory-startup -P Blender/entree.py"""
import math, os, random, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from outils import *
from entree_objets import *

random.seed(11)

# ---------- La pièce ----------
X1, X2, Y1, Y2 = 4.1, 8.9, 3.1, 5.3
s = Objet("Entree")
parquet(s, X1, X2, Y1, Y2)
pan(s, True, X1, 1, Y1, Y2, [])
pan(s, True, X2, -1, Y1, Y2, [(3.9, 4.9, 0, 2.2)])
pan(s, False, Y1, 1, X1, X2, [(5, 6, 0, 2.2), (7.6, 8.6, 0, 2.2)])
pan(s, False, Y2, -1, X1, X2, [(5.4, 7.6, 0, 2.2)])
cadre(s, True, 9, 3.9, 4.9); cadre(s, False, 3, 5, 6)
s.fini()

def pose(o, f, x, y, z, tour=0): sur(o, f, TR(x, y, z, tour))

# Porte d'entrée. Dessinée ouverte, à plat contre le mur, à droite du passage : fermée, elle fait un demi-tour.
o = Objet("PorteEntree", (6.55, 3.165, 0))
o.boite(-0.47, -0.02, 0.026, 0.47, 0.02, 2.16, "PorteEntree", 0.006)
for z1, z2 in ((0.16, 0.92), (1.1, 2.0)):
    o.boite(-0.35, 0.016, z1, 0.35, 0.026, z2, "BoisFonce", 0.004); o.boite(-0.31, 0.02, z1 + 0.04, 0.31, 0.032, z2 - 0.04, "PorteEntree", 0.006)
o.boite(0.37, 0.018, 0.93, 0.43, 0.03, 1.12, "MetalClair", 0.004)
o.tube([(0.4, 0.028, 1.05), (0.4, 0.07, 1.05), (0.29, 0.07, 1.05)], 0.01, "MetalClair")
o.boite(0.385, 0.028, 0.965, 0.415, 0.034, 0.99, "PlastiqueNoir", 0)
o.rond(0, 1.5, 0.028, 0.045, 0.016, 0.014, "MetalClair", 8, "Y")
o.fini()

# Petit meuble dans le coin, sous l'interphone.
o = Objet("MeubleEntree", (4.425, 3.325, 0))
pose(o, meubleentree, 0, 0, 0, 180)
o.fini()

# Interphone fixé au mur, écran à hauteur des yeux (1,6 m). Le dos touche l'habillage du mur.
o = Objet("Interphone", (4.425, 3.108, 1.4))
pose(o, interphone, 0, 0, 0, 180)
o.fini()

# Dressing creux : les vêtements sont au milieu. Écartés, ils laissent passer.
o = Objet("Penderie", (8.1, 3.425, 0))
pose(o, penderie, 0, 0, 0, 180)
o.fini()

# Fond de la penderie : il coulisse dans le mur. Une encoche laisse passer le câble orange.
o = Objet("FondPenderie", (8.1, 3.07, 0))
pose(o, fond, 0, 0, 0, 180)
o.fini()

# Chaussures en bas, sur les côtés ; valise et boîte à chaussures sur le dessus
o = Objet("DressingObjets", (8.1, 3.425, 0))
pose(o, lambda d: chaussures(d, True, False), 0.55, 0.1, 0.007, 180); pose(o, lambda d: chaussures(d, False, True), -0.25, 0.1, 0.007, 180)
pose(o, valise, -0.34, -0.03, 2.263, 177); pose(o, boitechauss, 0.31, -0.04, 2.263, 185)
o.fini()

# Les huit vêtements, un par un : Unity les fait glisser sur la tringle. Origine sur la tringle, épaules dans la profondeur.
for i, q in enumerate(GARDE):
    o = Objet(f"Vetement{i + 1}", (8.1 + 0.4375 - 0.125 * i, 3.425, 2.02))
    pose(o, lambda d: vetement(d, **q), 0, 0, 0, 180)
    o.fini()

o = Objet("EntreeObjets")
# Paillasson
o.boite(5.12, 3.2, 0.006, 5.88, 3.66, 0.02, "Paillasson", 0.004); o.boite(5.17, 3.25, 0.012, 5.83, 3.61, 0.0215, "TapisFond", 0)
# Trois tableaux, à droite du passage vers le salon
pose(o, tab1, 7.98, 5.291, 1.62); pose(o, tab2, 8.42, 5.291, 1.7); pose(o, tab3, 8.42, 5.291, 1.41)
# Bol vide sur le petit meuble, porte-manteau et sac
pose(o, bolentree, 4.43, 3.35, 0.71); pose(o, portemanteau, 4.108, 4.5, 1.64, 90); pose(o, sacentree, 4.108, 4.75, 1.64, 90)
o.fini()

# Applique : une tulipe de verre, sur le mur qui donne vers le salon.
o = Objet("Applique", (4.75, 5.292, 1.85))
applique(o)
o.fini()

enregistre("entree")
