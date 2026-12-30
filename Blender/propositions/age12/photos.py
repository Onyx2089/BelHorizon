"""Photos A et B : plafond de l'agence, téléphone et ordinateur d'Elias. Arguments : dossier Blender, sortie, objets."""
import os, sys
S = sys.argv[-2]; sys.path[:0] = [S] + [os.path.join(S, "..", "age%d" % n) for n in (10, 9, 8, 7)] + [sys.argv[-3]]
tete, boucle_ = open(os.path.join(S, "..", "age7", "photos.py"), encoding="utf-8").read().split("for q in QUOI.split", 1)
from age12 import *
exec(tete)
exec(open(os.path.join(S, "..", "age9", "photos.py"), encoding="utf-8").read().split("exec(tete)")[1].split("def commun")[0])
_t = open(os.path.join(S, "..", "age5", "photos.py"), encoding="utf-8").read(); exec(_t[min(_t.index(x) for x in ("MURS =", "def place(", "MEUBLES =")):_t.index("# éclairage de chaque choix")])
# Couleurs de l'interface : pour la photo seulement
UI = dict(UiNuit="#07112a", UiPlan="#0b1a3e", UiFiche="#11244f", UiTrait="#a9c3f2", UiTexte="#eef3ff", UiVert="#5fe39a", UiOrange="#ff9a45", UiGris="#7484a8")
for n, h in UI.items():
    NEUVES[n] = (h, 0, 1.0); p = next(x for x in matiere(n).node_tree.nodes if x.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (0, 0, 0, 1); p.inputs["Emission Strength"].default_value = .95
def dedans(o): nuit(o); lampes(o, True); camera_accueil(o, CAM_B)
CAM_B = True  # le choix retenu
FROID, CHAUD, LUNE = (.85, .93, 1), (1, .72, .42), (.55, .68, 1)
NUIT_ = lambda *L: (((.12, .17, .36), .5, list(L)),) * 2
def etabli(o): table(o); o.boite(-1.6, .75, -.1, 1.6, .8, 1.4, "PeintureBleue", 0)
def appui(o): etabli(o); planche(o, -.13, .032, 0, .13, .06, .1, "BoisFonce", 3, pas=.05)
def deux_tel(o, b):
    for x, t in ((-.055, 0), (.055, 180)): sur(o, lambda q: telephone_elias(q, b), TR(x, 0, .003) @ R3(-12, "X") @ R3(t) @ TR(0, 0, .391 * ECH_TEL))
def ordi_table(o, b):
    s = ECH_ORDI; sur(o, lambda q: ordinateur_elias(q, b), TR(0, 0, .36 * s))
    P = lambda x, y, z: (x * s, y * s, (z + .36) * s)
    mou(o, *P(.545, .03, -.349), *P(.6, .067, -.314), .002, trio("Papier"), 3, bosse=.0003, pas=.01); tuyau(o, [P(.595, .048, -.332), P(.66, .05, -.334), P(.76, .09, -.345), P(.95, .13, -.35), P(1.3, .3, -.35), P(2.2, .5, -.35)], .0032, trio("CableOrange"), 2, 7)
D = {"plafond": (plafond_altea, dedans, [((.5, .5, 1.65), (4.2, 5.6, 2.6), 20), ((5.5, 4.3, 1.65), (9.6, 9.0, 2.72), 18)], (8, 4, 2.9), 0),
     "telephone": (deux_tel, appui, [((0, -.52, .13), (0, 0, .082), 66), ((.26, -.46, .17), (.01, 0, .08), 66)], (0, -1, 1), 0),
     "ordinateur": (ordi_table, etabli, [((0, -.62, .25), (0, 0, .085), 44), ((.52, .62, .36), (.03, 0, .09), 42)], (0, -1, 1), 0)}
OBJ = NUIT_((-.7, -.8, .9, CHAUD, 9, .3), (.8, -.6, 1.0, LUNE, 7, .6), (.5, .6, .8, CHAUD, 5, .3))
ECLAIRAGE = {"plafond": NUIT_((2.5, 1.5, 2.55, FROID, 60, 1.2), (3, 3.6, 1.2, LUNE, 40, 1.5), (8.4, 6.6, 2.55, FROID, 80, 1.2), (8.5, 6.6, .9, LUNE, 40, 2)), "telephone": OBJ, "ordinateur": OBJ}
sc.cycles.samples = int(os.environ.get("ECH", 8))
exec("for q in QUOI.split" + boucle_)
