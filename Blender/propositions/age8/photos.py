"""Photos A et B des places de stationnement. Reprend le studio de age7."""
import os, sys
S = sys.argv[-2]; sys.path[:0] = [os.path.join(S, "..", "age7"), S, sys.argv[-3]]
tete, boucle_ = open(os.path.join(S, "..", "age7", "photos.py"), encoding="utf-8").read().split("for q in QUOI.split", 1)
from age8 import *
exec(tete)
NEUVES.update(Bitume=("#3d414b", .08), PeintureRoute=("#d9dbe0", .1), Granit=("#a2a5ad", .1), Pave=("#7d808b", .1), PaveBlanc=("#dadbd9", .1), JointPave=("#3a3c44",))
def quartier(o):
    """La rue sans ses places : agence, trottoirs, voitures, réverbère, immeubles."""
    facade_a(o); o.boite(0, .1, 0, 17, .12, 3, "AlteaPale", 0)

    nappe(o, -14, BORD_RUE + .28, 34, -.1, -.012, trio("BetonSombre"), .7, 2); nappe(o, -14, -.1, 0, 8, -.012, trio("BetonSombre"), .7, 2); nappe(o, -30, EN_FACE - 2.6, 48, EN_FACE - .28, -.012, trio("BetonSombre"), .8, 5)
    o.boite(-3, -.1, 0, -.1, .1, 1.8, "BetonNu", 0); o.boite(17.1, -4.7, 0, 34, 8, 7.5, "BetonSombreJoint", 0)
    for x1, x2, h in ((-30, -18, 11), (-18, -7, 8), (-7, 5, 13), (5, 14, 9), (14, 27, 12), (27, 48, 8.5)):
        o.boite(x1, EN_FACE - 9, 0, x2, EN_FACE - 2.6, h, "BetonSombreJoint", 0)
        for i in range(int((x2 - x1) / 2.2)):
            for j in range(int(h / 2.8)):
                if (i * 5 + j * 3 + int(h)) % 4 == 0: x = x1 + 1 + i * 2.2; o.boite(x, EN_FACE - 2.6, 2 + j * 2.8, x + .9, EN_FACE - 2.57, 3.2 + j * 2.8, "LampeOmbre", 0)
    for x, y, f in VOITURES: sur(o, f, TR(x, y, H_ROUTE))
    sur(o, cloture, TR(12.75, -4.8)); sur(o, reverbere, TR(3.6, -4.55))
    sur(o, camionnette, TR(14.7, -3.4)); sur(o, coin, TR(7.1, -.115))
D = {"places": (places, quartier, [((-6.5, -11.6, 4.6), (6.5, -5.9, -.6), 26), ((8.1, -3.3, 1.65), (.2, -7.2, -.1), 24)], (0, 0, 9), 0)}
ECLAIRAGE = {"places": (((.1, .15, .36), .8, [(3.6, -4.1, 4.05, CHAUD, 260, .5), (12, -9, 9, LUNE, 1500, 7), (-3, -9, 9, LUNE, 1300, 7)]),) * 2}
sc.cycles.samples = 24
exec("for q in QUOI.split" + boucle_)
