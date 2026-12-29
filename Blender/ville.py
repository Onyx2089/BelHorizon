"""La ville dehors. Un seul objet, « Ville », qui garde l'origine du plan."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ville_objets import *

o = Objet("Ville"); ville(o); o.fini()
enregistre("ville")
