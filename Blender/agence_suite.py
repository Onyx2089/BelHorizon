"""Suite des objets de l'agence Altéa, dans le même repère que agence.py. Les dessins choisis par Arthur sont dans propositions/age10 à age12.
Lancer : blender -b --factory-startup -P Blender/agence_suite.py [-- AgenceSalleServeur] : sans nom, tout est refait."""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [ICI] + [os.path.join(ICI, "propositions", "age%d" % k) for k in (7, 8, 9, 10, 11, 12)]
SEULS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
from age10 import *
import age11, age12

def choisi(nom, place, f, tourne=0):
    if SEULS and nom not in SEULS: return
    o = Objet(nom, (*place, 0)); sur(o, f, R3(tourne)); o.fini()

choisi("AgencePorteServeur", (12, 4.4), lambda o: porte_serveur(o, False), -90)
# La caméra : le support reste au plafond, la tête tourne dans Unity. L'objectif regarde vers l'avant (Z dans Unity).
choisi("AgenceCameraSupport", (0, 0), lambda o: camera_support(o, True))
choisi("AgenceCameraTete", (0, 0), lambda o: camera_tete(o, True), 180)
choisi("AgencePorteEtage", ETAGE, lambda o: (porte_etage(o, True), age11.cadenas_etage(o)))
choisi("AgenceSalleServeur", (0, 0), salle_pleine)
choisi("AgenceChaiseVisiteur", (0, 0), lambda o: chaise_chef(o, True))
choisi("AgenceCafeChef", (0, 0), lambda o: cafe_chef(o, False))
choisi("AgencePlafond", (0, 0), lambda o: age12.plafond_altea(o, False))
choisi("AgencePrises", (0, 0), age11.prises)
# La boîte 12, et ses papiers à part : chacun vient devant les yeux. Son origine est au milieu du papier, penché comme dans la boîte.
BOITE = TR(age11.BOITE_B[0], age11.BOITE_B[1], 0)
choisi("AgenceBoite12", (0, 0), lambda o: sur(o, age11.boite12_b, BOITE))
for nom, f in (("LettreHelene", age11.lettre_helene), ("LettreLaverie", age11.lettre_laverie), ("LettreKiosque", age11.lettre_kiosque), ("LettreEnfants", age11.lettre_enfants), ("LettreChef", age11.mot_chef)):
    M = BOITE @ age11.PLACES_B[f]; choisi(nom, M.translation[:2], lambda o: sur(o, f, M.to_3x3().to_4x4())); print("PLACE", nom, *("%.4f" % n for n in M.translation))
# Les outils d'Elias, en points d'interface / 1000, écran à y = 0. L'écran lui-même est dans Unity.
age12.ecran_ = lambda *a: None
choisi("TelephoneElias", (0, 0), lambda o: age12.tel_(o, False))
choisi("OrdinateurElias", (0, 0), lambda o: age12.ordi_(o, False))
if not SEULS: enregistre("agence-suite")
