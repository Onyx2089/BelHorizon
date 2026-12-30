"""Photos A et B, suite de l'agence. Arguments : dossier Blender, sortie, objets."""
import os, sys
S = sys.argv[-2]; sys.path[:0] = [S, os.path.join(S, "..", "age9"), os.path.join(S, "..", "age8"), os.path.join(S, "..", "age7"), sys.argv[-3]]
tete, boucle_ = open(os.path.join(S, "..", "age7", "photos.py"), encoding="utf-8").read().split("for q in QUOI.split", 1)
from age10 import *
exec(tete)
exec(open(os.path.join(S, "..", "age9", "photos.py"), encoding="utf-8").read().split("exec(tete)")[1].split("def commun")[0])
_t = open(os.path.join(S, "..", "age5", "photos.py"), encoding="utf-8").read(); exec(_t[min(_t.index(x) for x in ("MURS =", "def place(", "MEUBLES =")):_t.index("# éclairage de chaque choix")])
def dedans(o):
    """L'agence telle qu'elle est dans le jeu, la nuit."""
    nuit(o); lampes(o, True)
def ferme(o): dedans(o); plafond(o)
def cp(o, b): sur(o, lambda q: porte_serveur(q, b), TR(12, 4.4, 0, -90))
FROID, CHAUD, LUNE = (.85, .93, 1), (1, .72, .42), (.55, .68, 1)
NUIT_ = lambda *L: (((.12, .17, .36), .5, list(L)),) * 2
D = {"porte": (cp, ferme, [((8.0, 5.0, 1.65), (12, 4.4, 1.25), 24), ((13.9, 4.0, 1.6), (12.1, 4.4, 1.15), 22)], (8, 4, 2.9), 0),
     "camera": (camera_accueil, ferme, [((2.0, 1.6, 1.65), (4.7, 5.2, 2.2), 26), ((3.95, 4.05, 2.1), (4.75, 5.2, 2.66), 42)], (8, 4, 2.9), 0)}
ECLAIRAGE = {"porte": NUIT_((8.4, 6.6, 2.85, FROID, 130, 1.2), (14.4, 2.7, 2.85, FROID, 90, 1.2), (10, 4.3, 2.85, FROID, 40, .8)), "camera": NUIT_((2.5, 1.5, 2.85, FROID, 90, 1.2), (3, 3.6, 2.2, LUNE, 25, 1))}
D["porteetage"] = (lambda o, b: sur(o, lambda q: porte_etage(q, b), TR(*ETAGE, 0)), ferme, [((8.2, 5.0, 1.65), (5.9, 9.8, 1.3), 24), ((5.75, 7.9, 1.6), (5.6, 9.9, 1.2), 24)], (8, 4, 2.9), 0)
D["salle"] = (salle_serveur, ferme, [((12.25, 1.9, 1.65), (15.3, 4.9, 1.05), 18), ((12.5, 4.6, 1.65), (16.3, 1.5, .9), 18)], (8, 4, 2.9), 0)
D["pleine"] = (salle_pleine, ferme, [((12.25, 4.45, 1.65), (15.6, 2.7, 1.2), 16), ((15.55, 4.4, 1.65), (16.1, 1.2, 1.0), 16), ((15.9, 1.0, 1.65), (12.6, 2.4, 1.2), 16), ((13.05, .95, 1.65), (16.6, 2.6, 1.1), 16)], (8, 4, 2.9), 0)
ECLAIRAGE["pleine"] = NUIT_((14.4, 2.7, 2.85, FROID, 150, 1.8))
D["cafechef"] = (chef_cafe, ferme, [((12.5, 8.6, 1.65), (15.9, 6.2, .85), 20), ((14.2, 7.5, 1.6), (16.0, 5.9, .9), 20)], (8, 4, 2.9), 0)
ECLAIRAGE["cafechef"] = NUIT_((14.5, 7.2, 2.85, FROID, 100, 1.2), (14.6, 8.6, 1.35, CHAUD, 9, .15))
D["chaise"] = (chaise_chef, ferme, [((12.6, 6.3, 1.65), (15.3, 8.4, .7), 24), ((13.8, 6.3, 1.4), (15.1, 7.8, .5), 30)], (8, 4, 2.9), 0)
ECLAIRAGE["porteetage"] = NUIT_((8.4, 6.6, 2.85, FROID, 130, 1.2), (6.9, 9.0, 1.4, CHAUD, 5, .2)); ECLAIRAGE["salle"] = NUIT_((14.4, 2.7, 2.85, FROID, 120, 1.4)); ECLAIRAGE["chaise"] = NUIT_((14.5, 7.2, 2.85, FROID, 90, 1.2), (14.6, 8.6, 1.35, CHAUD, 9, .15))
if QUOI == "etages":
    _9 = open(os.path.join(S, "..", "age9", "photos.py"), encoding="utf-8").read(); exec("def commun" + _9.split("def commun", 1)[1].split("VUES =")[0].replace("; toit_altea(o)", "")); exec(_9[_9.index("ECLAIRAGE = "):_9.index("sc.cycles")])
    def rue_(o): commun(o); exterieur(o, True)
    ECLAIRAGE["etages"] = ECLAIRAGE["exterieur"]; plafond = lambda o: None
    D["etages"] = (etages, rue_, [((-6.5, -13.2, 5.2), (6.5, 0, 4.2), 20), ((1.0, -4.6, 1.65), (10.5, 0, 4.4), 15), ((4.6, -4.4, 1.65), (-7, 4, 3.2), 18), ((8.3, -4.5, 1.65), (15.5, -1, 3.6), 16)], (0, 0, 9), 0)
sc.cycles.samples = int(os.environ.get("ECH", 8))
SEUL = os.environ.get("AGE9")
if SEUL: boucle_ = boucle_.replace('for i in ((0, 1) if "--a" not in sys.argv else (0,)):', "for i in ((%d,)):" % "ab".index(SEUL))
exec("for q in QUOI.split" + boucle_)
