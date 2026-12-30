"""B reculée : la galerie prend la place de la petite résidence de brique, à gauche, à 20 m de la fenêtre."""
import galerie as G
from galerie import *
DX, DY = -4.5, 7.0
_g = V.gradins
def gradins(o, x, y, l, n, tons, r, chance=.32):
    # construite à part quand même : le hasard des autres immeubles ne bouge pas
    _g(Objet("vide") if (x, y) == (-3, 30) else o, x, y, l, n, tons, r, chance)
V.gradins = gradins
def arbre(o, x, y, h, g):
    if not -2 < x < 6: G._arbre(o, x, y, h, g)
V.arbre = arbre; V.lampadaire = G._lampadaire
def pose_galerie(o, allume):
    G.arcades(o, allume); o.bm.transform(Matrix.Translation((DX, DY, 0)))
