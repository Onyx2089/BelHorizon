"""Photos du reste de la rue. Arguments : dossier Blender, sortie, objet. AGE9=a ou b pour une seule proposition."""
import os, sys
S = sys.argv[-2]; sys.path[:0] = [S, os.path.join(S, "..", "age8"), os.path.join(S, "..", "age7"), sys.argv[-3]]
tete, boucle_ = open(os.path.join(S, "..", "age7", "photos.py"), encoding="utf-8").read().split("for q in QUOI.split", 1)
from age9 import *
exec(tete)
NEUVES.update(Bitume=("#3d414b", .08), BitumeNeuf=("#343a48", .1), PeintureRoute=("#d9dbe0", .1), Granit=("#a2a5ad", .1), Pave=("#7d808b", .1), PaveBlanc=("#dadbd9", .1), JointPave=("#3a3c44",),
    BetonSoir=("#858d9e", .05), BetonBleu=("#71809c", .05), BetonRose=("#94888f", .05), BetonBande=("#a7aebb", .05), RideauFer=("#7b8494", .3), VitreNuit=("#1b2742", .7), DalleNeuve=("#b4bbc8", .1), DalleJoint=("#808898",),
    PierreParis1=("#b3a68f", .05), PierreParis2=("#a49a8c", .05), PierreParis3=("#bfae92", .05), PierreClaire=("#cbbfa9", .05), Zinc=("#66748a", .4), ZincClair=("#7f8da2", .4), BriqueParis=("#94614f", .05), Volet=("#8794a0", .1), Asphalte=("#666a75", .05), AsphalteNeuf=("#4d515c", .05))
def commun(o):
    """Ce qui est déjà choisi : agence, voitures, places en pavés, réverbère, mur de la cour, fourgon, benne."""
    facade_a(o); o.boite(.02, .12, 0, 17, 10, 3.09, "AlteaPale", 0); toit_altea(o)
    places_b(o); bords(o)
    for x, y, f in VOITURES: sur(o, f, TR(x, y, H_ROUTE))
    sur(o, muret, TR(12.75, -5)); sur(o, reverbere, TR(3.6, -4.55)); sur(o, coin, TR(7.1, -.115))
    sur(o, camionnette, TR(14.75, -1.35)); sur(o, lambda d: poubelles(d, True), TR(15.7, -4.3, 0, 180))
VUES = [((-9.5, -12.2, 5.6), (7, -6.5, .2), 24), ((6.6, -3.4, 1.65), (-4, -14, 3), 20), ((7.2, -4.4, 1.65), (15.5, -2.2, 1.2), 20), ((-7.5, -8.5, 7.2), (6, 3, 2.2), 22)]
D = {"exterieur": (exterieur, commun, VUES, (0, 0, 9), 0)}
ECLAIRAGE = {"exterieur": (((.1, .15, .36), .8, [(3.6, -4.1, 4.05, CHAUD, 260, .5), (12, -9, 9, LUNE, 1500, 7), (-3, -9, 9, LUNE, 1300, 7), (10.4, -.6, 2.3, LUNE, 40, .4)]),) * 2}
sc.cycles.samples = int(os.environ.get("ECH", 24)); sc.render.resolution_percentage = int(os.environ.get("TAILLE", 100))
SEUL = os.environ.get("AGE9")
if SEUL: boucle_ = boucle_.replace('for i in ((0, 1) if "--a" not in sys.argv else (0,)):', "for i in ((%d,)):" % "ab".index(SEUL))
exec("for q in QUOI.split" + boucle_)
