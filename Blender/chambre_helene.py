"""Crée les objets : la chambre d'Hélène.
Lancer : blender -b --factory-startup -P Blender/chambre_helene.py"""
import math, os, random, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from outils import *
from helene_objets import *
from murs import murs
from tampon_objets import boite_encre, tampon_liege

random.seed(23)

X1, X2, Y1, Y2 = 9.1, 12.9, 7.1, 11.9
s = Objet("ChambreHelene")
parquet(s, X1, X2, Y1, Y2)
murs(s, "chambre_helene")
def pose(o, f, x, y, z, tour=0): sur(o, f, TR(x, y, z, tour))
fenetre(s, False, 12, 1, 10.35, 11.85, 1, None); pose(s, rideauxh, 11.1, 12, 0)
s.fini()

o = Objet("Bibliotheque", (9.31, 11.3, 0))
pose(o, biblio, 0, 0, 0, -90)
o.fini()

# Lit : tête à droite
o = Objet("LitHelene", (11.925, 10.75, 0))
pose(o, lith, 0, 0, 0, -90)
o.fini()

o = Objet("Chevet", (12.475, 9.3, 0))
pose(o, chevet, 0, 0, 0, -90)
o.fini()

o = Objet("CommodeHelene", (10.2, 7.425, 0))
commode(o)
o.fini()

o = Objet("HeleneObjets")
# Livre ouvert et lampe à vitrail sur le chevet
pose(o, livresh, 12.33, 9.14, 0.6, -90); pose(o, lampeh, 12.62, 9.5, 0.6, 20)
# Miroir cassé au-dessus de la commode, ses éclats dessous, la photo, le coffret et le bouquet fané
pose(o, miroirh, 10.2, 7.11, 1.55, 180); pose(o, cadreh, 9.65, 7.38, 0.9, 170); pose(o, boiteh, 10.32, 7.41, 0.9, 6); pose(o, fleursh, 10.74, 7.4, 0.9); pose(o, boite_encre, 9.97, 7.5, 0.9005, 180)
# Tableau au-dessus du lit, et tapis
pose(o, tableauh, 12.891, 10.75, 1.65, -90)
o.boite(9.75, 8.1, 0.006, 11.75, 9.6, 0.014, "Plaid", 0); o.boite(9.85, 8.2, 0.01, 11.65, 9.5, 0.017, "CouetteRose", 0)
for y in (8.45, 9.25): o.boite(9.85, y - 0.02, 0.012, 11.65, y + 0.02, 0.0185, "Plaid", 0)
o.fini()
# Le tampon fleur, à part : Elias le prend pour le regarder
o = Objet("LuTampon", (9.97, 7.5, 0.9005)); pose(o, tampon_liege, 0, 0, 0, 180); o.fini()
enregistre("chambre_helene")
