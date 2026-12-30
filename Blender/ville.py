"""La ville dehors, à l'origine du plan : « Ville », « VilleCote » (fenêtres de gauche) et la galerie, allumée ou éteinte."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ville_objets import *

o, cote = Objet("Ville"), Objet("VilleCote"); ville(o, cote); o.fini(); cote.fini()
for nom, allume in (("VilleGalerie", True), ("VilleGalerieEteinte", False)): o = Objet(nom); galerie(o, allume); o.fini()
enregistre("ville")
