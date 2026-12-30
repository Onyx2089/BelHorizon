"""Photos de l'agence, suite. Arguments : [--a] dossier Blender, sortie, objet. Un objet à la fois."""
import os, sys
S = sys.argv[-2]; R_ = lambda n: os.path.join(S, "..", n)
sys.path[:0] = [S] + [R_("age%d" % k) for k in (10, 9, 8, 7)] + [sys.argv[-3]]
tete, boucle_ = open(os.path.join(R_("age7"), "photos.py"), encoding="utf-8").read().split("for q in QUOI.split", 1)
from age11 import *
exec(tete)
exec(open(os.path.join(R_("age9"), "photos.py"), encoding="utf-8").read().split("exec(tete)")[1].split("def commun")[0])
_t = open(os.path.join(R_("age5"), "photos.py"), encoding="utf-8").read(); exec(_t[min(_t.index(x) for x in ("MURS =", "def place(", "MEUBLES =")):_t.index("# éclairage de chaque choix")])
corrige()
def ferme(o): nuit(o); lampes(o, True); plafond(o)
def rien(o, b=False): o.boite(0, 0, -5, .01, .01, -4.99, "Etain", 0)
FROID, CHAUD, LUNE = (.85, .93, 1), (1, .72, .42), (.55, .68, 1)
NUIT_ = lambda *L: (((.12, .17, .36), .5, list(L)),) * 2
P = (8, 4, 2.9); ARCH = NUIT_((2.6, 7.4, 2.85, FROID, 95, 1.2))
D = {"boite12a": (lambda o, b: boite12(o), ferme, [((3.9, 7.9, 1.65), (.3, 7.4, .95), 24), ((1.12, 7.36, 1.5), (.36, 7.47, .68), 32)], P, 0),
     "boite12b": (lambda o, b: boite12(o, True), ferme, [((2.6, 6.5, 1.65), (4.0, 9.7, .85), 24), ((4.4, 8.7, 1.5), (4.54, 9.66, .68), 32)], P, 0),
     "prises": (prises, ferme, [((8.7, 7.9, 1.65), (7.5, 9.8, .35), 26), ((8.1, 6.9, 1.65), (10.1, 9.9, .2), 24), ((5.4, 4.2, 1.65), (7.0, 4.4, .1), 20), ((11.6, 6.4, 1.65), (11.6, 7.9, .1), 22),
        ((13.0, 8.2, 1.65), (14.5, 9.6, .3), 24), ((6.9, 1.9, 1.65), (6.35, .2, .35), 26), ((9.0, 8.6, 1.65), (10.9, 9.8, .5), 28), ((2.9, 1.7, 1.65), (4.8, 2.2, .5), 20)], P, 0),
     "porte": (porte_etage_cadenas, ferme, [((7.3, 7.4, 1.65), (5.6, 9.9, 1.2), 26), ((5.85, 9.1, 1.5), (5.7, 9.9, 1.3), 30)], P, 0),
     "horloges": (rien, ferme, [((9.6, 7.6, 1.65), (9.7, 9.9, 1.75), 26), ((7.2, 1.3, 1.65), (6.9, 3.4, 1.8), 34)], P, 0),
     "papiers": (cinq, table, [((0, 0, 1.0), (0, 0.0001, 0), 60)], P, 0)}
B_ = NUIT_((8.4, 6.6, 2.85, FROID, 130, 1.2), (6.9, 9.0, 1.4, CHAUD, 5, .2))
ECLAIRAGE = {"boite12a": ARCH, "boite12b": ARCH, "porte": B_, "papiers": (((.8, .85, 1), .55, [(-.6, .4, 1.4, (1, .96, .9), 9, .8)]),) * 2,
    "horloges": NUIT_((8.4, 6.6, 2.85, FROID, 130, 1.2), (6.9, 1.5, 2.85, FROID, 60, 1)),
    "prises": NUIT_((8.4, 6.6, 2.85, FROID, 130, 1.2), (6.9, 9.0, 1.4, CHAUD, 5, .2), (6.9, 1.5, 2.85, FROID, 60, 1), (14.5, 7.4, 2.85, FROID, 90, 1.2), (3, 1.6, 2.85, FROID, 70, 1))}
if QUOI == "phares":
    _9 = open(os.path.join(R_("age9"), "photos.py"), encoding="utf-8").read(); exec("def commun" + _9.split("def commun", 1)[1].split("VUES =")[0]); exec(_9[_9.index("ECLAIRAGE = "):_9.index("sc.cycles")])
    ECLAIRAGE["phares"] = ECLAIRAGE["exterieur"]; D["phares"] = (rien, commun, [((-5.6, -8.6, 1.65), (-1.2, -6.1, .5), 24), ((1.2, -7.9, 1.5), (4.2, -6.0, .6), 26)], (0, 0, 9), 0)
sc.cycles.samples = int(os.environ.get("ECH", 8))
if QUOI == "papiers": sc.render.resolution_x, sc.render.resolution_y = 1800, 1340; sc.cycles.samples = 24
if "VUE" in os.environ: f_, s_, v_, *r_ = D[QUOI]; D[QUOI] = (f_, s_, [v_[int(os.environ["VUE"])]], *r_)
_couleurs = {}
_pose = pose
def pose(nom, f):
    x = _pose(nom, f)
    if nom != "support": print("COULEURS", nom, " ".join(sorted(m.name for m in x[0].data.materials)))
    return x
exec("for q in QUOI.split" + boucle_)
