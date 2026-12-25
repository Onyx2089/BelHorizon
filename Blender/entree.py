"""Crée les objets de l'entrée et les exporte pour Unity.
Lancer : blender -b --factory-startup -P Blender/entree.py"""
import math, os, random, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from outils import *

random.seed(11)

# ---------- La pièce ----------
X1, X2, Y1, Y2 = 4.1, 8.9, 3.1, 5.3
s = Objet("Entree")
parquet(s, X1, X2, Y1, Y2)
pan(s, True, X1, 1, Y1, Y2, [])
pan(s, True, X2, -1, Y1, Y2, [(3.9, 4.9, 0, 2.2)])
pan(s, False, Y1, 1, X1, X2, [(5, 6, 0, 2.2), (7.6, 8.6, 0, 2.2)])
pan(s, False, Y2, -1, X1, X2, [(5.4, 7.6, 0, 2.2)])
cadre(s, True, 9, 3.9, 4.9); cadre(s, False, 3, 5, 6)
s.fini()

# Porte d'entrée, ouverte à plat contre le mur, à droite du passage.
o = Objet("PorteEntree", (6.55, 3.165, 0))
o.boite(-0.47, -0.02, 0.012, 0.47, 0.02, 2.16, "PorteEntree", 0.006)
for z1, z2 in ((0.16, 0.92), (1.1, 2.0)):
    o.boite(-0.35, 0.016, z1, 0.35, 0.026, z2, "BoisFonce", 0.004); o.boite(-0.31, 0.02, z1 + 0.04, 0.31, 0.032, z2 - 0.04, "PorteEntree", 0.006)
o.boite(0.37, 0.018, 0.93, 0.43, 0.03, 1.12, "MetalClair", 0.004)
o.tube([(0.4, 0.028, 1.05), (0.4, 0.07, 1.05), (0.29, 0.07, 1.05)], 0.01, "MetalClair")
o.boite(0.385, 0.028, 0.965, 0.415, 0.034, 0.99, "PlastiqueNoir", 0)
o.rond(0, 1.5, 0.028, 0.045, 0.016, 0.014, "MetalClair", 8, "Y")
o.fini()

# Petit meuble dans le coin, sous l'interphone.
o = Objet("MeubleEntree", (4.425, 3.325, 0))
o.boite(-0.17, -0.17, 0.05, 0.17, 0.165, 0.68, "BoisFonce"); o.boite(-0.175, -0.175, 0.68, 0.175, 0.175, 0.71, "BoisClair", 0.006)
for x in (-0.14, 0.14):
    for y in (-0.14, 0.14): o.boite(x - 0.018, y - 0.018, 0, x + 0.018, y + 0.018, 0.06, "BoisFonce", 0)
o.boite(-0.15, 0.158, 0.39, 0.15, 0.174, 0.65, "BoisClair", 0.004); o.boite(-0.15, 0.158, 0.09, 0.15, 0.174, 0.37, "BoisClair", 0.004)
for z in (0.42, 0.33): o.boite(-0.03, 0.172, z, 0.03, 0.175, z + 0.012, "MetalClair", 0)
o.fini()

# Interphone fixé au mur, écran à hauteur des yeux (1,6 m). Le dos touche l'habillage du mur.
o = Objet("Interphone", (4.425, 3.108, 1.4))
o.boite(-0.14, -0.002, 0, 0.14, 0.05, 0.29, "Papier", 0.01)
o.boite(-0.125, 0.046, 0.025, -0.065, 0.078, 0.265, "Papier", 0.012)  # combiné
o.boite(-0.122, 0.074, 0.21, -0.068, 0.088, 0.255, "Papier", 0.006); o.boite(-0.122, 0.074, 0.035, -0.068, 0.088, 0.08, "Papier", 0.006)
o.tube([(-0.095, 0.062, 0.03), (-0.093, 0.062, -0.02), (-0.06, 0.055, -0.045), (-0.02, 0.045, -0.035), (0, 0.03, 0.005)], 0.005, "MetalFonce")
o.boite(-0.035, 0.047, 0.155, 0.12, 0.054, 0.26, "PlastiqueNoir", 0.003); o.boite(-0.025, 0.053, 0.163, 0.11, 0.0555, 0.252, "PhotoBleue", 0)
for i in range(3): o.boite(-0.03 + i * 0.05, 0.047, 0.09, 0.005 + i * 0.05, 0.055, 0.12, "MetalClair", 0.003)
o.boite(-0.03, 0.047, 0.045, -0.012, 0.054, 0.06, "VoyantVert", 0)
o.fini()

# Penderie creuse : les manteaux sont poussés sur les côtés, on passe au milieu.
o = Objet("Penderie", (8.1, 3.425, 0))
for x in (-1, 1):
    a, b = sorted((x * 0.7, x * 0.665)); o.boite(a, -0.325, 0, b, 0.325, 2.2, "BoisFonce", 0.006)
    a, b = sorted((x * 0.7, x * 0.645)); o.boite(a, 0.295, 0, b, 0.325, 2.2, "BoisClair", 0.004)
# Tour du fond : il cache le béton du mur
for a, b in ((-0.665, -0.485), (0.485, 0.665)): o.boite(a, -0.332, 0, b, -0.302, 2.2, "BoisClair", 0.002)
o.boite(-0.49, -0.332, 2.183, 0.49, -0.302, 2.2, "BoisClair", 0.002); o.boite(-0.49, -0.34, 0.004, 0.49, -0.302, 0.0105, "BoisFonce", 0)
o.boite(-0.7, -0.325, 2.2, 0.7, 0.325, 2.26, "BoisClair", 0.008)
o.boite(-0.665, 0.297, 2.12, 0.665, 0.322, 2.2, "BoisClair", 0.004)
o.tube([(-0.67, 0, 2.02), (0.67, 0, 2.02)], 0.014, "MetalClair", 8)
o.fini()

# Fond de la penderie : il coulisse dans le mur. Une encoche laisse passer le câble orange.
o = Objet("FondPenderie", (8.1, 3.07, 0))
o.boite(-0.5, -0.02, 0.05, 0.5, 0.005, 2.198, "BoisFonce", 0)
for a, b in ((-0.5, 0.16), (0.24, 0.5)): o.boite(a, -0.02, 0.0095, b, 0.005, 0.05, "BoisFonce", 0)
for i in range(5):
    a, b = -0.5 + i * 0.2, -0.3 + i * 0.2; o.boite(a + 0.002, 0, 0.05, b - 0.002, 0.019, 2.198, "BoisClair", 0.003)
o.fini()

o = Objet("Manteaux", (8.1, 3.425, 0))
def manteau(x, mat, bas, l=0.21, t=0):
    """Un manteau vu de côté depuis la pièce : épaules dans la profondeur de la penderie."""
    e = 0.045
    o.tube([(x, 0, 2.034), (x, 0.0, 1.97)], 0.005, "MetalClair", 5)
    o.tube([(x, -l + 0.03, 1.9), (x, 0, 1.965), (x, l - 0.03, 1.9)], 0.009, "BoisClair", 5)
    def coupe(z, ly, ex, d=0): return [(x - ex + d, -ly, z), (x + ex + d, -ly, z), (x + ex + d, ly, z), (x - ex + d, ly, z)]
    niveaux = [coupe(bas, l * 0.98, e * 1.25, t), coupe((bas + 1.5) / 2, l * 0.88, e * 0.95, t * 0.4), coupe(1.6, l * 0.95, e), coupe(1.88, l, e * 0.8), coupe(1.95, 0.07, e * 0.6)]
    som = [p for n in niveaux for p in n]
    fa = [(k * 4 + i, k * 4 + (i + 1) % 4, k * 4 + 4 + (i + 1) % 4, k * 4 + 4 + i) for k in range(4) for i in range(4)] + [(3, 2, 1, 0), (16, 17, 18, 19)]
    o.faces(som, fa, mat)
    for y in (-1, 1): o.tube([(x, y * (l - 0.01), 1.86), (x + t * 0.3, y * (l + 0.035), 1.6), (x + t * 0.5, y * (l + 0.03), 1.28)], 0.042, mat, 6)
    for i in range(3): o.boite(x + e * 0.4, l * 0.9, 1.3 + i * 0.17, x + e * 0.6, l + 0.004, 1.32 + i * 0.17, "Papier", 0)
manteau(-0.6, "ManteauBleu", 0.95); manteau(-0.49, "ManteauOcre", 0.72, 0.225, 0.01); manteau(-0.385, "ManteauGris", 1.0, 0.2, 0.02)
manteau(0.6, "Tissu", 0.85, 0.22); manteau(0.49, "ManteauVert", 0.75, 0.215, -0.01); manteau(0.385, "ManteauBleu", 1.05, 0.2, -0.02)
def chaussure(x, y, mat, haut=0.08):
    o.boite(x - 0.04, y - 0.12, 0.007, x + 0.04, y + 0.13, 0.025, "PlastiqueNoir", 0.004); o.boite(x - 0.038, y - 0.115, 0.022, x + 0.038, y + 0.01, 0.022 + haut, mat, 0.012); o.boite(x - 0.036, y - 0.02, 0.022, x + 0.036, y + 0.125, 0.075, mat, 0.015)
chaussure(-0.6, 0.12, "LivreRouge", 0.24); chaussure(-0.5, 0.14, "LivreRouge", 0.24); chaussure(0.51, 0.13, "ManteauOcre"); chaussure(0.6, 0.1, "ManteauOcre")
# Boîtes et valise sur la penderie
o.boite(-0.6, -0.25, 2.262, -0.08, 0.16, 2.44, "BoisFonce", 0.015, 3); o.boite(-0.39, 0.155, 2.34, -0.29, 0.19, 2.36, "MetalClair", 0.003, 3)
o.boite(0.12, -0.2, 2.262, 0.5, 0.14, 2.42, "Plaid", 0.006, -5); o.boite(0.11, -0.21, 2.4, 0.51, 0.15, 2.44, "Papier", 0.004, -5)
o.fini()

o = Objet("EntreeObjets")
# Paillasson
o.boite(5.12, 3.2, 0.006, 5.88, 3.66, 0.02, "Paillasson", 0.004); o.boite(5.17, 3.25, 0.012, 5.83, 3.61, 0.0215, "TapisFond", 0)
# Cadres au mur, à droite du passage vers le salon
for x, z, l, h, m in ((7.98, 1.62, 0.3, 0.4, "CartePlan"), (8.42, 1.7, 0.26, 0.22, "PhotoGrise"), (8.42, 1.41, 0.26, 0.22, "PhotoBleue")):
    o.boite(x - l / 2, 5.268, z - h / 2, x + l / 2, 5.291, z + h / 2, "BoisFonce", 0.004); o.boite(x - l / 2 + 0.02, 5.264, z - h / 2 + 0.02, x + l / 2 - 0.02, 5.27, z + h / 2 - 0.02, "Papier", 0)
    o.boite(x - l / 2 + 0.055, 5.262, z - h / 2 + 0.055, x + l / 2 - 0.055, 5.266, z + h / 2 - 0.055, m, 0)
# Bol sur le petit meuble, avec le trousseau de clés
cx, cy, cz = 4.43, 3.36, 0.71
creux(o, cx, cy, cz, cz + 0.05, 0.065, 0.105, "CarreauBleu", "Email", 16)
o.tube([(cx + 0.02 + 0.017 * math.cos(a * math.pi / 6), cy + 0.03 + 0.017 * math.sin(a * math.pi / 6), cz + 0.018) for a in range(13)], 0.0022, "MetalClair", 5)
for angle, l, m in ((200, 0.055, "MetalClair"), (250, 0.06, "Cuivre")):
    d = Vector((math.cos(math.radians(angle)), math.sin(math.radians(angle)), 0)); p = Vector((cx + 0.02, cy + 0.03, cz + 0.014)) + d * 0.026
    o.rond(p.x, p.y, p.z - 0.002, p.z + 0.002, 0.012, 0.012, m, 8); q = p + d * (l / 2)
    o.boite(q.x - l / 2, q.y - 0.0035, q.z - 0.0015, q.x + l / 2, q.y + 0.0035, q.z + 0.0015, m, 0, angle)
    t = p + d * (l - 0.012) + Vector((-d.y, d.x, 0)) * 0.006; o.boite(t.x - 0.006, t.y - 0.004, t.z - 0.0015, t.x + 0.006, t.y + 0.004, t.z + 0.0015, m, 0, angle)
o.boite(cx + 0.022, cy - 0.022, cz + 0.012, cx + 0.052, cy + 0.02, cz + 0.017, "NoteJaune", 0.001, 25)
# Porte-manteau et sac : une seule lanière, posée dans le crochet
o.boite(4.108, 4.15, 1.6, 4.13, 4.85, 1.68, "BoisClair", 0.004)
for y in (4.25, 4.5, 4.75): o.tube([(4.125, y, 1.64), (4.155, y, 1.632), (4.176, y, 1.638), (4.184, y, 1.662)], 0.007, "MetalClair", 6)
o.tube([(4.18, 4.655, 1.27), (4.178, 4.69, 1.44), (4.168, 4.728, 1.6), (4.16, 4.739, 1.638), (4.158, 4.75, 1.647), (4.16, 4.761, 1.638), (4.168, 4.772, 1.6), (4.178, 4.81, 1.44), (4.18, 4.845, 1.27)], 0.008, "ManteauVert", 6)
o.boite(4.12, 4.6, 1.0, 4.24, 4.9, 1.32, "ManteauVert", 0.02); o.boite(4.225, 4.62, 1.16, 4.25, 4.88, 1.31, "ManteauVert", 0.008); o.boite(4.246, 4.735, 1.17, 4.256, 4.765, 1.2, "MetalClair", 0.002)
o.fini()

# Applique : un abat-jour en papier, sur le mur qui donne vers le salon.
o = Objet("Applique", (4.75, 5.292, 1.85))
o.boite(-0.05, -0.02, -0.07, 0.05, 0, 0.07, "BoisFonce", 0.006); o.tube([(0, -0.01, 0), (0, -0.1, -0.02), (0, -0.12, 0.02)], 0.009, "MetalClair")
N = 10; profil = [(-0.02, 0.055), (0.1, 0.085), (0.16, 0.08)]
som = [(r * math.cos(2 * math.pi * k / N), -0.12 + r * math.sin(2 * math.pi * k / N), z) for z, r in profil for k in range(N)]
o.faces(som, [(a * N + k, a * N + (k + 1) % N, (a + 1) * N + (k + 1) % N, (a + 1) * N + k) for a in range(2) for k in range(N)] + [tuple(range(N))[::-1], tuple(2 * N + k for k in range(N))], "LampePapier")
o.fini()

enregistre("entree")
