"""Crée les objets du rez-de-chaussée, dans le repère de son plan.
Lancer : blender -b --factory-startup -P Blender/rez.py"""
import math, os, random, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Matrix, Vector
import outils
outils.H = 2.7  # plafond plus haut qu'à l'étage
from outils import *
from main import ecrit, feuille, plan, traits

random.seed(31)
MUR = ("BetonSombre", "BetonSombreJoint", "MetalFonce")


def bande(s, vertical, fixe, vers, a, b, trous=(), mat="PeintureBleue", z1=0.09, z2=1.1):
    """Bas du mur peint, avec un liseré clair."""
    f1, f2 = sorted((fixe, fixe + vers * (E + 0.003))); g1, g2 = sorted((fixe, fixe + vers * (E + 0.006)))
    pos = a
    for p, q in sorted(trous) + [(b, b)]:
        if p - pos > 0.01:
            if vertical: s.boite(f1, pos, z1, f2, p, z2, mat, 0); s.boite(g1, pos, z2, g2, p, z2 + 0.03, "Papier", 0)
            else: s.boite(pos, f1, z1, p, f2, z2, mat, 0); s.boite(pos, g1, z2, p, g2, z2 + 0.03, "Papier", 0)
        pos = q


def cadre_metal(s, vertical, axe, a, b):
    """Tour de passage en métal, et seuil."""
    def bo(p, q, z1, z2, prof, mat="MetalFonce"):
        if vertical: s.boite(axe - prof, p, z1, axe + prof, q, z2, mat, 0.003)
        else: s.boite(p, axe - prof, z1, q, axe + prof, z2, mat, 0.003)
    bo(a - 0.05, a + 0.025, 0, 2.25, 0.118); bo(b - 0.025, b + 0.05, 0, 2.25, 0.118); bo(a - 0.05, b + 0.05, 2.175, 2.25, 0.121)
    bo(a, b, 0, 0.009, 0.1, "NezMarche")


# ---------- Couloir et pied de l'escalier ----------
s = Objet("RezCouloir")
carrelage(s, 0.1, 13.4, 2.5, 4.7, 0.6, "BetonSombre", "Marche", "BetonSombreJoint")
carrelage(s, 5.7, 9.4, 4.7, 7.8, 0.6, "Marche", "BetonSombre", "BetonSombreJoint")
pan(s, True, 0.1, 1, 2.5, 4.7, [(3, 4.2, 0, 2.2)], *MUR); bande(s, True, 0.1, 1, 2.5, 4.7, [(2.95, 4.25)])
pan(s, False, 2.5, 1, 0.1, 13.4, [(7, 8.2, 0, 2.2)], *MUR); bande(s, False, 2.5, 1, 0.1, 13.4, [(6.95, 8.25)])
pan(s, False, 4.7, -1, 0.1, 5.8, [], *MUR); bande(s, False, 4.7, -1, 0.1, 5.8)
pan(s, False, 4.7, -1, 9.4, 13.4, [(10.9, 12.1, 0, 2.2)], *MUR); bande(s, False, 4.7, -1, 9.4, 13.4, [(10.85, 12.15)])
pan(s, True, 13.4, -1, 2.5, 4.7, [(3, 4.2, 0, 2.2)], *MUR); bande(s, True, 13.4, -1, 2.5, 4.7, [(2.95, 4.25)])
pan(s, True, 9.4, -1, 4.7, 7.8, [], *MUR); bande(s, True, 9.4, -1, 4.7, 7.8)
pan(s, False, 7.8, -1, 5.7, 9.4, [], *MUR); bande(s, False, 7.8, -1, 5.7, 9.4)
# Bout du mur de l'escalier, et bord de l'étage
s.boite(5.8, 4.692, 0, 5.808, 5.108, 2.7, "BetonSombre", 0); s.boite(5.7, 5.1, 0, 5.808, 5.108, 2.7, "BetonSombre", 0)
s.boite(5.8, 4.689, 0.09, 5.811, 5.108, 1.1, "PeintureBleue", 0); s.boite(5.8, 4.686, 1.1, 5.814, 5.108, 1.13, "Papier", 0)
s.boite(5.688, 5.1, 2.69, 5.7, 7.8, 2.9, "BetonSombreJoint", 0)
cadre_metal(s, True, 0, 3, 4.2); cadre_metal(s, False, 2.4, 7, 8.2); cadre_metal(s, False, 4.8, 10.9, 12.1); cadre_metal(s, True, 13.5, 3, 4.2)
s.fini()

# ---------- Les trois locaux ----------
s = Objet("RezLocaux")
carrelage(s, 9.6, 13.4, 4.9, 7.8, 1.2, "BetonClair", "BetonClair", "BetonJoint")
pan(s, True, 9.6, 1, 4.9, 7.8, []); pan(s, True, 13.4, -1, 4.9, 7.8, []); pan(s, False, 7.8, -1, 9.6, 13.4, []); pan(s, False, 4.9, 1, 9.6, 13.4, [(10.9, 12.1, 0, 2.2)])
bande(s, False, 7.8, -1, 9.6, 13.4, mat="AfficheOrange", z2=0.95)
carrelage(s, 5.1, 9.9, 0.1, 2.3, 0.4, "CarreauBleu", "CarreauBleu", "JointClair")
pan(s, True, 5.1, 1, 0.1, 2.3, []); pan(s, True, 9.9, -1, 0.1, 2.3, []); pan(s, False, 0.1, 1, 5.1, 9.9, []); pan(s, False, 2.3, -1, 5.1, 9.9, [(7, 8.2, 0, 2.2)])
faience(s, True, 5.1, 1, 0.1, 2.3, 0.09, 1.59, "CarreauVert", "JointClair"); faience(s, True, 9.9, -1, 0.1, 2.3, 0.09, 1.59, "CarreauVert", "JointClair")
faience(s, False, 0.1, 1, 5.1, 9.9, 0.09, 1.59, "CarreauVert", "JointClair")
carrelage(s, 13.6, 17.9, 1.1, 5.9, 1.2, "BetonSombreJoint", "BetonSombreJoint", "MetalFonce")
pan(s, True, 13.6, 1, 1.1, 5.9, [(3, 4.2, 0, 2.2)], *MUR); pan(s, True, 17.9, -1, 1.1, 5.9, [], *MUR); pan(s, False, 1.1, 1, 13.6, 17.9, [], *MUR); pan(s, False, 5.9, -1, 13.6, 17.9, [], *MUR)
s.fini()

# ---------- Sortie : porte de métal, serrure du réseau ----------
o = Objet("PorteSortie", (0, 3.6, 0))
o.boite(-0.03, -0.572, 0.012, 0.03, 0.572, 2.172, "MetalFonce", 0.004)
for c in (-1, 1):
    a, b = sorted((c * 0.028, c * 0.04)); o.boite(a, -0.47, 0.14, b, 0.47, 0.92, "MetalClair", 0.004); o.boite(a, -0.47, 1.2, b, 0.47, 2.04, "MetalClair", 0.004)
    a, b = sorted((c * 0.036, c * 0.044)); o.boite(a, -0.2, 1.32, b, 0.2, 1.94, "PlastiqueNoir", 0.003)
    a, b = sorted((c * 0.043, c * 0.046)); o.boite(a, -0.17, 1.35, b, 0.17, 1.91, "PhotoBleue", 0)
    for y in (-0.085, 0, 0.085): a, b = sorted((c * 0.045, c * 0.048)); o.boite(a, y - 0.003, 1.35, b, y + 0.003, 1.91, "MetalFonce", 0)
for y in (-0.42, 0.42): o.boite(0.03, y - 0.03, 1.0, 0.075, y + 0.03, 1.1, "PlastiqueNoir", 0.004)
o.tube([(0.075, -0.45, 1.05), (0.075, 0.45, 1.05)], 0.016, "MetalClair", 8)
o.boite(0.036, 0.33, 1.3, 0.07, 0.5, 1.6, "PlastiqueNoir", 0.006)
o.fini()
o = Objet("SortieCadenas", (0, 3.6, 0))
o.boite(0.069, 0.375, 1.39, 0.077, 0.455, 1.455, "VoyantRouge", 0.003)
o.tube([(0.073, 0.39, 1.452), (0.073, 0.39, 1.49), (0.073, 0.402, 1.507), (0.073, 0.428, 1.507), (0.073, 0.44, 1.49), (0.073, 0.44, 1.452)], 0.006, "VoyantRouge", 5)
o.fini()

# Ouverte : l'anse est relevée, et le vert remplace le rouge.
o = Objet("SortieCadenasOuvert", (0, 3.6, 0))
o.boite(0.069, 0.375, 1.39, 0.077, 0.455, 1.455, "VoyantVert", 0.003)
o.tube([(0.073, 0.44, 1.452), (0.073, 0.44, 1.51), (0.073, 0.428, 1.527), (0.073, 0.402, 1.527), (0.073, 0.39, 1.51), (0.073, 0.39, 1.485)], 0.006, "VoyantVert", 5)
o.fini()

o = Objet("BorneSortie", (0.35, 4.5, 0))
o.boite(-0.13, -0.11, 0, 0.13, 0.13, 0.03, "MetalFonce", 0.004); o.boite(-0.07, -0.05, 0.02, 0.07, 0.09, 0.7, "MetalFonce", 0.01)
o.boite(-0.17, -0.13, 0.66, 0.17, 0.15, 0.96, "Papier", 0.014)
o.boite(-0.14, -0.137, 0.78, 0.06, -0.126, 0.93, "PlastiqueNoir", 0.003); o.boite(-0.125, -0.14, 0.795, 0.045, -0.134, 0.915, "PhotoBleue", 0)
for i in range(3): o.boite(0.085, -0.139, 0.8 + i * 0.045, 0.135, -0.127, 0.83 + i * 0.045, "MetalClair", 0.003)
for i in range(4): o.boite(-0.13 + i * 0.045, -0.134, 0.7, -0.105 + i * 0.045, -0.128, 0.75, "MetalFonce", 0)
o.boite(0.1, -0.137, 0.71, 0.12, -0.128, 0.73, "VoyantVert", 0)
o.fini()

# ---------- Boîtes aux lettres ----------
o = Objet("BoitesLettres", (2.5, 2.7, 0))
for x in (-1.3, 0, 1.3): o.boite(x - 0.03, -0.14, 0, x + 0.03, 0.12, 0.32, "MetalFonce", 0.003)
o.boite(-1.48, -0.185, 0.3, 1.48, 0.165, 1.19, "MetalFonce", 0.008)
NOMS = ("Garnier", "Diallo", "Petit", "Lopez", "Roche", "Costa", "Vidal", "Nguyen", "Faure", "Simon", "Traoré", "Morel", "Bernard", "Haddad", "Martin", "Renaud")
for i in range(8):
    for j in range(2):
        x, z = -1.45 + i * 0.3635, 0.335 + j * 0.425
        o.boite(x, 0.16, z, x + 0.345, 0.182, z + 0.405, "MetalClair", 0.005)
        o.boite(x + 0.05, 0.18, z + 0.31, x + 0.295, 0.1845, z + 0.335, "PlastiqueNoir", 0)
        o.boite(x + 0.05, 0.18, z + 0.2, x + 0.17, 0.1845, z + 0.24, "Papier" if random.random() < 0.8 else "NoteJaune", 0)
        o.texte(NOMS[i * 2 + j], x + 0.11, 0.1855, z + 0.219, 0.02, "Encre", "+Y")
        o.boite(x + 0.285, 0.18, z + 0.12, x + 0.305, 0.187, z + 0.14, "PlastiqueNoir", 0.002)
        if random.random() < 0.3: o.boite(x + 0.08, 0.175, z + 0.312, x + 0.25, 0.215, z + 0.322, "Papier", 0, 12, "X")
o.fini()

# Celle des Morel déborde : personne ne la vide.
o = Objet("CourrierMorel", (2.5, 2.7, 0))
x, z = -1.45 + 5 * 0.3635, 0.335 + 0.425
for k, (dx, l, avance, t, m) in enumerate(((0.05, 0.13, 0.27, 14, "Papier"), (0.09, 0.15, 0.25, 6, "DrapBlanc"), (0.14, 0.14, 0.29, 20, "NoteJaune"), (0.07, 0.17, 0.26, 26, "Papier"), (0.16, 0.12, 0.24, 2, "CartePlan"))):
    o.boite(x + dx, 0.15, z + 0.305 + k * 0.007, x + dx + l, avance, z + 0.309 + k * 0.007, m, 0, -t, "X")
for k, (dx, y, t, m) in enumerate(((0.02, 0.0, 9, "Papier"), (0.1, 0.03, -14, "DrapBlanc"), (0.06, -0.02, 24, "Papier"), (0.15, 0.02, 4, "NoteJaune"))): o.boite(x + dx, y - 0.06, 1.191 + k * 0.006, x + dx + 0.2, y + 0.07, 1.196 + k * 0.006, m, 0, t)
for dx, y, t, m in ((0.0, 0.33, 30, "Papier"), (0.22, 0.42, -18, "DrapBlanc")): o.boite(x + dx, y, 0.0085, x + dx + 0.2, y + 0.12, 0.0115, m, 0, t)
o.fini()

# Double des clés, accroché à la fente de la boîte des Morel
o = Objet("CleMorel", (3.11, 2.89, 1.06))
o.tube([(0.02 * math.cos(k * math.pi / 6), 0.012, 0.02 * math.sin(k * math.pi / 6)) for k in range(13)], 0.0028, "MetalClair", 5)
for dx, l, m in ((-0.012, 0.075, "Cuivre"), (0.014, 0.065, "MetalClair")):
    o.rond(dx, -0.035, 0.008, 0.013, 0.015, 0.015, m, 10, "Y"); o.boite(dx - 0.004, 0.0085, -0.045 - l, dx + 0.004, 0.0125, -0.045, m, 0)
    for k in range(3): o.boite(dx + 0.003, 0.0085, -0.045 - l + k * 0.012, dx + 0.011, 0.0125, -0.039 - l + k * 0.012, m, 0)
o.boite(-0.038, 0.014, -0.085, -0.018, 0.017, -0.035, "AfficheOrange", 0.001)
o.fini()

# ---------- Ascenseur en panne : portes mal fermées, mot scotché ----------
o = Objet("AscenseurBas", (9.0, 5.8, 0))
o.boite(-0.36, -0.7, 0, 0.392, 0.7, 2.4, "MetalFonce", 0.01); o.boite(-0.385, -0.56, 0, -0.35, 0.56, 2.16, "MetalClair", 0.006)
o.boite(-0.3885, -0.5, 0.03, -0.38, 0.5, 2.1, "PlastiqueNoir", 0)
for a, b in ((-0.5, -0.045), (0.02, 0.5)): o.boite(-0.395, a, 0.03, -0.386, b, 2.1, "Marche", 0.003); o.boite(-0.3975, a + 0.06, 0.2, -0.392, b - 0.06, 1.95, "MetalClair", 0)
o.boite(-0.375, -0.2, 2.21, -0.355, 0.2, 2.32, "PlastiqueNoir", 0.003)
o.boite(-0.402, 0.1, 1.36, -0.3985, 0.38, 1.66, "NoteJaune", 0, 3, "X")
for i in range(5): o.boite(-0.4035, 0.14, 1.59 - i * 0.042, -0.4015, 0.34 if i < 4 else 0.24, 1.598 - i * 0.042, "Encre", 0, 3, "X")
# Avis d'Altéa, sur l'autre porte
o.boite(-0.4015, -0.43, 1.36, -0.3985, -0.11, 1.8, "DrapBlanc", 0, 0.6, "X"); o.boite(-0.4025, -0.43, 1.71, -0.4, -0.11, 1.8, "TapisFond", 0, 0.6, "X")
o.texte("ALTÉA", -0.4032, -0.27, 1.755, 0.04, "DrapBlanc", "-X"); o.texte("FERMÉ\nPOUR TRAVAUX", -0.4022, -0.27, 1.615, 0.026, "Encre", "-X"); o.texte("Reprise : bientôt", -0.4022, -0.27, 1.46, 0.021, "Encre", "-X")
for y in (0.1, 0.38): o.boite(-0.4045, y - 0.03, 1.645, -0.401, y + 0.03, 1.665, "Plaid", 0, 20, "X")
o.fini()

# ---------- Vélos ----------
def velo(nom, x, cadre, selle, y=7.3, petit=False):
    o = Objet(nom, (x, y, 0))
    R = 0.33
    def cercle(cx, r, ep, mat, n=16): o.tube([(cx + r * math.cos(2 * math.pi * k / n), 0, R + r * math.sin(2 * math.pi * k / n)) for k in range(n + 1)], ep, mat, 5)
    for cx in (-0.5, 0.5):
        cercle(cx, R - 0.02, 0.02, "PlastiqueNoir"); cercle(cx, R - 0.05, 0.009, "MetalClair")
        for k in range(5):
            a = math.pi * k / 5; d = Vector((math.cos(a), 0, math.sin(a))) * (R - 0.05); m = Vector((cx, 0, R)); o.tube([m - d, m + d], 0.003, "MetalClair", 4)
        o.tube([(cx, -0.05, R), (cx, 0.05, R)], 0.02, "MetalFonce", 8)
    pedalier, haut, guidon = (-0.08, 0, 0.29), (-0.2, 0, 0.78), (0.36, 0, 0.8)
    for a, b in ((pedalier, haut), (pedalier, (0.38, 0, 0.72)), (haut, guidon), ((-0.5, 0, R), pedalier), ((-0.5, 0, R), (-0.19, 0, 0.74))): o.tube([a, b], 0.017, cadre, 7)
    o.tube([(0.5, 0, R), (0.42, 0, 0.6), (0.34, 0, 0.9)], 0.016, cadre, 7)
    o.tube([(-0.2, 0, 0.76), (-0.22, 0, 0.88)], 0.012, "MetalClair", 6); o.boite(-0.35, -0.065, 0.88, -0.1, 0.065, 0.925, selle, 0.015)
    o.tube([(0.3, -0.15, 0.94), (0.35, -0.12, 0.945), (0.35, 0.12, 0.945), (0.3, 0.15, 0.94)], 0.011, "MetalClair", 6)
    for y in (-0.145, 0.145): o.boite(0.24, y - 0.016, 0.925, 0.32, y + 0.016, 0.957, "PlastiqueNoir", 0.006)
    o.rond(-0.08, 0.29, -0.045, -0.03, 0.09, 0.09, "MetalFonce", 14, "Y")
    for c in (-1, 1): o.tube([(-0.08, c * 0.05, 0.29), (-0.08 + c * 0.11, c * 0.06, 0.29 - c * 0.12)], 0.01, "MetalFonce", 5); o.boite(-0.12 + c * 0.11, min(c * 0.06, c * 0.13), 0.275 - c * 0.12, -0.04 + c * 0.11, max(c * 0.06, c * 0.13), 0.3 - c * 0.12, "PlastiqueNoir", 0.004)
    # Panier, béquille
    o.boite(0.42, -0.11, 0.72, 0.66, 0.11, 0.735, "BoisClair", 0)
    for y in (-0.11, 0.11): o.boite(0.42, y - 0.006, 0.72, 0.66, y + 0.006, 0.88, "BoisClair", 0)
    for q in (0.42, 0.66): o.boite(q - 0.006, -0.11, 0.72, q + 0.006, 0.11, 0.88, "BoisClair", 0)
    o.tube([(-0.2, 0.03, 0.3), (-0.26, 0.14, 0.004)], 0.008, "MetalFonce", 5)
    if petit:
        # Celui d'Elias enfant, contre le mur, avec l'étiquette d'Hélène
        o.bm.transform(Matrix.Rotation(math.radians(90), 4, "Z") @ Matrix.Scale(0.62, 4))
        def papier(u, v):
            # Elle pend de travers à sa ficelle, et le papier s'est enroulé avec les années.
            a = math.radians(-17); y, z = u * math.cos(a) - v * math.sin(a), u * math.sin(a) + v * math.cos(a)
            bombe = 0.02 * math.sin(u * 17 + 0.6) + 0.55 * max(0, -v - 0.03) ** 1.3 * (1 + 6 * max(0, u)) + 0.3 * max(0, u - 0.06)
            return Vector((-0.125 - bombe, 0.145 - y, 0.44 + z))
        feuille(o, papier, 0.25, 0.16, "MokaOmbre", 10, {(0, 0), (1, 0), (0, 1), (9, 9), (4, 0)})
        devant = lambda u, v: papier(u, v) + Vector((-0.0012, 0, 0))
        def tache(cu, cv, r, m): o.faces([devant(cu, cv)] + [devant(cu + r * math.cos(k * 0.785) * (0.8 + 0.3 * (k % 2)), cv + r * 0.8 * math.sin(k * 0.785)) for k in range(8)], [(0, k + 1, (k + 1) % 8 + 1) for k in range(8)], m)
        tache(0.075, -0.035, 0.028, "Paillasson"); tache(-0.085, 0.045, 0.018, "Liege")
        encre = lambda u, v: papier(u, v) + Vector((-0.0026, 0, 0))
        ecrit(o, "Elias", lambda u, v: encre(u - 0.02, v + 0.028), 0.026, 0.0045, "BoisFonce", 4)
        ecrit(o, "ne pas jeter", lambda u, v: encre(u + 0.006, v - 0.028), 0.019, 0.0036, "BoisFonce", 9)
        coin = papier(-0.105, 0.065); o.tube([coin, coin + Vector((0.004, 0.006, 0.035)), (-0.1, 0.21, 0.585), (-0.085, 0.2, 0.6)], 0.0022, "Paillasson", 4)
    o.fini()
velo("VeloGauche", 10.65, "CouetteBleue", "CuirFonce"); velo("VeloDroite", 12.55, "CarreauVert", "PlastiqueNoir"); velo("VeloPetit", 13.17, "AfficheOrange", "PlastiqueNoir", 5.95, True)

# ---------- Poubelles ----------
def bac(nom, x, mat, leve=0):
    o = Objet(nom, (x, 0.625, 0))
    lx = 0.46
    bas, haut = (lx - 0.07, 0.36), (lx, 0.44)
    som = [(sx * a, sy * b, z) for (a, b), z in ((bas, 0.09), (haut, 0.95)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    o.faces(som, [(3, 2, 1, 0), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], mat)
    o.boite(-lx - 0.02, -0.455, 0.92, lx + 0.02, 0.455, 0.965, mat, 0.008); o.boite(-lx - 0.01, -0.45, 0.968 + leve, lx + 0.01, 0.462, 1.03 + leve, "MetalFonce", 0.015, 3 if leve else 0, "X")
    for c in (-1, 1): o.boite(c * 0.3 - 0.05, 0.44, 0.86, c * 0.3 + 0.05, 0.475, 0.9, "PlastiqueNoir", 0.006)
    o.boite(-0.17, 0.405, 0.52, 0.17, 0.418, 0.74, "Papier", 0, -5, "X")
    for sx in (-1, 1):
        for y in (-0.27, 0.27): o.boite(sx * 0.3 - 0.02, y - 0.055, 0, sx * 0.3 + 0.02, y + 0.055, 0.1, "PlastiqueNoir", 0.02)
    if leve: o.boite(-0.3, 0.1, 0.94, 0.05, 0.4, 1.0, "BoisClair", 0.004, 6)
    o.fini()
bac("BacGauche", 5.7, "ManteauVert"); bac("BacMilieu", 7.0, "PeintureBleue", 0.04); bac("BacDroite", 8.3, "ManteauOcre")

# Lettres envoyées à Altéa, toutes revenues
o = Objet("CartonLettres", (9.35, 0.5, 0))
o.boite(-0.25, -0.18, 0.008, 0.25, 0.18, 0.02, "Paillasson", 0)
for a, b, c, d in ((-0.25, -0.18, 0.25, -0.172), (-0.25, 0.172, 0.25, 0.18), (-0.25, -0.18, -0.242, 0.18), (0.242, -0.18, 0.25, 0.18)): o.boite(a, b, 0.008, c, d, 0.24, "Paillasson", 0)
for i in range(16):
    x = -0.225 + i * 0.028; h = 0.25 + 0.014 * ((i * 5) % 4)
    o.boite(x, -0.15, 0.03, x + 0.006, 0.15, h, ("Papier", "DrapBlanc", "Plaid")[i % 3], 0, 10, "Y")
def lettre(x, y, z, t): o.boite(x - 0.12, y - 0.075, z, x + 0.12, y + 0.075, z + 0.004, "DrapBlanc", 0, t); o.boite(x - 0.09, y - 0.02, z + 0.004, x + 0.06, y + 0.02, z + 0.0052, "FilRouge", 0, t)
lettre(0.02, 0.0, 0.296, 12); lettre(-0.08, 0.04, 0.302, -20)
o.fini()
o = Objet("LettreAuSol", (9.45, 0.8, 0))
lettre(0, 0, 0.009, 28); o.texte("RETOUR", 0, 0, 0.0165, 0.026, "DrapBlanc", "Z", 208)
o.fini()

# ---------- Local technique ----------
o = Objet("Compteurs", (15.5, 5.515, 0))
o.boite(-1.09, -0.3, 0, 1.09, 0.36, 0.08, "PlastiqueNoir", 0); o.boite(-1.1, -0.33, 0.08, 1.1, 0.365, 1.4, "MetalClair", 0.01)
for i in range(4):
    x = -1.05 + i * 0.53
    o.boite(x, -0.35, 0.14, x + 0.5, -0.328, 0.64, "MetalFonce", 0.005); o.boite(x + 0.43, -0.36, 0.36, x + 0.46, -0.348, 0.46, "PlastiqueNoir", 0.003)
    for k in range(4): o.boite(x + 0.08, -0.3525, 0.2 + k * 0.03, x + 0.3, -0.349, 0.21 + k * 0.03, "PlastiqueNoir", 0)
    o.boite(x + 0.04, -0.345, 0.72, x + 0.46, -0.328, 1.32, "Papier", 0.005)
    o.rond(x + 0.25, 1.12, -0.358, -0.343, 0.125, 0.13, "MetalFonce", 16, "Y"); o.rond(x + 0.25, 1.12, -0.361, -0.355, 0.105, 0.105, "DrapBlanc", 16, "Y")
    a = 0.6 + i * 0.9; o.tube([(x + 0.25, -0.363, 1.12), (x + 0.25 + 0.08 * math.cos(a), -0.363, 1.12 + 0.08 * math.sin(a))], 0.004, "FilRouge", 4)
    o.boite(x + 0.13, -0.35, 0.8, x + 0.37, -0.343, 0.88, "PlastiqueNoir", 0.002)
    for k in range(5): o.boite(x + 0.145 + k * 0.044, -0.352, 0.815, x + 0.175 + k * 0.044, -0.349, 0.865, "Papier", 0)
o.fini()

o = Objet("EtabliLocal", (15.2, 1.415, 0))
o.boite(-1.0, -0.28, 0.76, 1.0, 0.28, 0.81, "BoisClair", 0.006)
for x in (-0.94, 0.94):
    for y in (-0.23, 0.23): o.boite(x - 0.03, y - 0.03, 0, x + 0.03, y + 0.03, 0.77, "MetalFonce", 0.003)
o.boite(-0.94, -0.24, 0.2, 0.94, 0.24, 0.23, "MetalFonce", 0.003)
for x, l, h, m in ((-0.7, 0.4, 0.3, "Paillasson"), (-0.2, 0.36, 0.22, "BoisClair"), (0.45, 0.5, 0.34, "Paillasson")): o.boite(x - l / 2, -0.19, 0.23, x + l / 2, 0.18, 0.23 + h, m, 0.006); o.boite(x - 0.03, -0.192, 0.229 + h, x + 0.03, 0.182, 0.233 + h, "Plaid", 0)
o.boite(-0.75, -0.12, 0.81, -0.3, 0.1, 0.94, "LivreRouge", 0.012); o.tube([(-0.62, -0.01, 0.935), (-0.62, -0.01, 0.985), (-0.43, -0.01, 0.985), (-0.43, -0.01, 0.935)], 0.009, "MetalClair", 6)
o.tube([(0.15 + 0.09 * math.cos(k * 0.7), 0.02 + 0.09 * math.sin(k * 0.7), 0.82 + k * 0.0018) for k in range(28)], 0.008, "CableOrange", 5)
o.tube([(0.5, 0.1, 0.82), (0.72, 0.04, 0.82)], 0.011, "MetalClair", 6); o.tube([(0.5, 0.1, 0.82), (0.41, 0.125, 0.82)], 0.017, "AfficheOrange", 6)
o.fini()

# Armoire réseau : porte ajourée, baies et voyants verts. Prise de branchement sur le devant.
o = Objet("ArmoireRez", (17.55, 3.6, 0))
o.boite(-0.3, -0.78, 0, 0.34, 0.78, 0.07, "PlastiqueNoir", 0); o.boite(-0.32, -0.8, 0.07, 0.34, 0.8, 1.6, "MetalFonce", 0.012)
for c in (-1, 1):
    a, b = sorted((c * 0.02, c * 0.76)); o.boite(-0.335, a, 0.12, -0.318, b, 1.55, "MetalClair", 0.005); a, b = sorted((c * 0.07, c * 0.71)); o.boite(-0.34, a, 0.5, -0.333, b, 1.49, "PlastiqueNoir", 0.003)
    for i in range(7):
        z = 0.55 + i * 0.13; o.boite(-0.344, a + 0.03, z, -0.339, b - 0.03, z + 0.085, "MetalFonce", 0.002)
        for k in range(9):
            y = a + 0.07 + k * 0.058
            if random.random() < 0.6: o.boite(-0.347, y, z + 0.05, -0.343, y + 0.022, z + 0.066, "VoyantVert", 0)
            else: o.boite(-0.346, y, z + 0.03, -0.343, y + 0.034, z + 0.062, "PlastiqueNoir", 0)
    for k in range(5): o.boite(-0.3385, a + 0.06, 0.18 + k * 0.05, -0.334, b - 0.06, 0.2 + k * 0.05, "MetalFonce", 0)
for z in (0.42, 1.3): o.boite(-0.349, -0.016, z - 0.05, -0.33, 0.016, z + 0.05, "PlastiqueNoir", 0.004)
o.fini()

# ---------- Ce qui est fixé aux murs et au plafond ----------
P = 2.7
def hublot(o, x, y, mat="LampeFroide"):
    o.rond(x, y, P - 0.05, P - 0.006, 0.15, 0.17, "MetalFonce", 14); abat_jour(o, x, y, P - 0.09, [(0, 0.09), (0.03, 0.125), (0.045, 0.13)], mat, 14)
# Un objet par groupe de lumières : chacun s'éteint à part.
o = Objet("RezLampeCouloir")
for x, y in ((2.2, 3.6), (7.6, 3.6), (12.2, 3.6), (7.4, 6.4)): hublot(o, x, y)
o.fini()
o = Objet("RezLampePoubelles"); hublot(o, 7.5, 1.2); o.fini()
o = Objet("RezLampeVelos"); hublot(o, 11.5, 6.3, "LampePapier"); o.fini()
o = Objet("RezLampeLocal")
o.boite(14.7, 3.52, P - 0.07, 16.7, 3.68, P - 0.006, "MetalClair", 0.006); o.boite(14.75, 3.55, P - 0.09, 16.65, 3.65, P - 0.068, "LampeFroide", 0.004)
o.fini()
o = Objet("RezObjets")
# Affiche d'Altéa à l'entrée, et une réponse au stylo
o.boite(1.65, 4.683, 1.2, 2.35, 4.691, 2.2, "DrapBlanc", 0); o.boite(1.69, 4.68, 1.43, 2.31, 4.685, 2.16, "TapisFond", 0)
for x, h, m in ((1.75, 0.2, "PeintureBleue"), (1.86, 0.3, "CartePlan"), (1.98, 0.24, "PeintureBleue"), (2.1, 0.34, "CartePlan"), (2.21, 0.18, "PeintureBleue")):
    o.boite(x - 0.045, 4.677, 1.43, x + 0.045, 4.682, 1.43 + h * 0.85, m, 0)
    for k in range(int(h / 0.06) - 1): o.boite(x - 0.025, 4.675, 1.455 + k * 0.06, x + 0.025, 4.678, 1.48 + k * 0.06, "Coussin", 0)
o.texte("BELHORIZON", 2, 4.678, 2.03, 0.06, "DrapBlanc", "-Y"); o.texte("pense à vous.", 2, 4.678, 1.92, 0.048, "DrapBlanc", "-Y"); o.texte("ALTÉA", 2, 4.678, 1.81, 0.03, "CartePlan", "-Y")
ecrit(o, "Qu'elle pense aussi", plan((1.96, 4.6815, 1.372), "-Y", 2.5), 0.031, 0.0042, "LivreBleu", 3)
ecrit(o, "à l'ascenseur.", plan((2.06, 4.6815, 1.283), "-Y", 4), 0.031, 0.0042, "LivreBleu", 8)
traits(o, [[(-0.12, 0.002), (-0.03, -0.004), (0.05, 0.003), (0.125, 0.001)], [(0.12, -0.007), (0.02, -0.011), (-0.06, -0.009)]], plan((2.09, 4.6815, 1.248), "-Y", 4), 0.0036, "LivreBleu")
# Fissure du local, et vieux ruban
def fissure(points, largeur):
    # Une seule bande : les morceaux partagent leurs coins. Plus fine aux deux bouts, un peu irrégulière.
    g = random.Random(int(points[0][0] * 100)); p = [Vector((*points[0], 0.0082))]
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        a, b = Vector((x1, y1, 0.0082)), Vector((x2, y2, 0.0082)); travers = Vector((-(b - a).y, (b - a).x, 0)).normalized()
        p += [a.lerp(b, t) + travers * g.uniform(-0.018, 0.018) for t in (0.35, 0.7)] + [b]
    n = len(p); bords = []
    for i, c in enumerate(p):
        s1, s2 = (c - p[i - 1]).normalized() if i else None, (p[i + 1] - c).normalized() if i < n - 1 else None
        s = ((s1 or s2) + (s2 or s1)).normalized(); t = Vector((-s.y, s.x, 0)); l = largeur / 2 * min(1, 0.12 + 4 * min(i, n - 1 - i) / n) * g.uniform(0.75, 1.2)
        bords += [c - t * l, c + t * l]
    o.faces(bords, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n - 1)], "Encre")
fissure([(13.62, 2.25), (13.9, 2.7), (14.15, 2.78), (14.35, 3.1), (14.62, 3.24), (14.85, 3.6), (15.3, 3.72), (15.45, 4.05), (15.95, 4.2), (16.2, 4.6), (16.75, 4.75), (17.0, 5.2)], 0.028)
fissure([(14.35, 3.1), (14.5, 2.75), (14.85, 2.6), (14.95, 2.3)], 0.014); fissure([(15.45, 4.05), (15.4, 4.4), (15.6, 4.75)], 0.014)
def ruban(x, y, l, h, angle, mat, graine, z=0.0095):
    """Bande collée en travers de la fissure : bouts déchirés, un coin qui se décolle."""
    g = random.Random(graine); a = math.radians(angle); d, e = Vector((math.cos(a), math.sin(a), 0)), Vector((-math.sin(a), math.cos(a), 0)); c = Vector((x, y, z)); n = 5
    gauche = [c + d * (-l / 2 + g.uniform(-0.014, 0.014)) + e * h * (k / n - 0.5) for k in range(n + 1)]; droit = [c + d * (l / 2 + g.uniform(-0.014, 0.014)) + e * h * (k / n - 0.5) for k in range(n + 1)]
    gm = [p + d * 0.07 for p in gauche]; dm = [p - d * 0.07 for p in droit]
    for k in range(n + 1): gauche[k].z += 0.006; droit[k].z += 0.03 * (k / n) ** 2
    for A, B in ((gauche, gm), (gm, dm), (dm, droit)): o.faces(A + B, [(k, n + 1 + k, n + 2 + k, k + 1) for k in range(n)], mat, True)
for x, y, l, h, t, m, z in ((13.91, 2.7, 0.34, 0.09, -58, "Plaid", 0.0095), (14.27, 2.96, 0.32, 0.09, -30, "BetonClair", 0.0095), (14.7, 3.37, 0.36, 0.09, -20, "Plaid", 0.0095), (14.78, 3.47, 0.3, 0.09, -52, "BetonClair", 0.0105),
                            (15.4, 3.94, 0.34, 0.09, -20, "Plaid", 0.0095), (15.75, 4.14, 0.32, 0.09, -80, "BetonClair", 0.0095), (16.12, 4.44, 0.34, 0.09, -28, "Plaid", 0.0095)): ruban(x, y, l, h, t, m, int(x * 100), z)
# Une bande plus large, écrite au feutre, à lire en entrant
ruban(15.08, 3.66, 0.86, 0.17, -77, "Plaid", 5, 0.0105)
ecrit(o, "provisoire", plan((15.075, 3.66, 0.0118), "Z", -77), 0.062, 0.011, "Encre", 6)
# Tuyaux de l'immeuble, le long du plafond, et câbles vers l'armoire
for y, r, m in ((4.6, 0.035, "MetalClair"), (4.5, 0.022, "Cuivre")): o.tube([(0.12, y, P - 0.12), (5.75, y, P - 0.12)], r, m, 8); o.tube([(9.45, y, P - 0.12), (13.4, y, P - 0.12)], r, m, 8)
for x in (1.2, 3, 4.8, 10.2, 12.6): o.boite(x - 0.015, 4.46, P - 0.17, x + 0.015, 4.695, P - 0.155, "MetalFonce", 0); o.boite(x - 0.015, 4.46, P - 0.16, x + 0.015, 4.475, P - 0.006, "MetalFonce", 0)
for i, y in enumerate((3.3, 3.42, 3.8, 3.92)): o.tube([(17.6, y, 1.59), (17.6, y, 2.35), (17.6, y, 2.45 + i * 0.03), (17.5, y, 2.5 + i * 0.03), (13.62, y, 2.5 + i * 0.03)], 0.012, ("CouetteBleueClair", "MetalClair", "PlastiqueNoir", "CouetteBleueClair")[i], 6)
for x in (14.2, 17): o.boite(x - 0.02, 3.2, 2.47, x + 0.02, 4.02, 2.485, "MetalFonce", 0); [o.boite(x - 0.02, y, 2.47, x + 0.02, y + 0.015, P - 0.006, "MetalFonce", 0) for y in (3.2, 4.005)]
for i in range(4): x = 14.7 + i * 0.53; o.tube([(x, 5.7, 1.39), (x, 5.7, P - 0.006)], 0.026, "Cuivre" if i % 2 else "MetalClair", 8)
# Tableau d'affichage et extincteur du couloir
o.boite(4.6, 2.506, 1.25, 6.0, 2.535, 2.05, "BoisFonce", 0.005); o.boite(4.65, 2.53, 1.3, 5.95, 2.54, 2.0, "Liege", 0)
for x, z, l, h, m, t in ((4.75, 1.62, 0.22, 0.3, "Papier", 2), (5.05, 1.4, 0.2, 0.26, "NoteJaune", -4), (5.08, 1.72, 0.24, 0.2, "AfficheOrange", 3), (5.42, 1.5, 0.3, 0.4, "DrapBlanc", -1), (5.77, 1.38, 0.14, 0.14, "NoteJaune", 6)):
    o.boite(x, 2.539, z, x + l, 2.543, z + h, m, 0, t, "Y")
    for k in range(int(h / 0.06) - 1): o.boite(x + 0.03, 2.542, z + h - 0.06 - k * 0.045, x + l - (0.03 if k % 3 else 0.07), 2.5445, z + h - 0.053 - k * 0.045, "Encre", 0, t, "Y")
    o.rond(x + l / 2, z + h - 0.02, 2.54, 2.552, 0.009, 0.007, "FilRouge", 6, "Y")
o.rond(9.6, 2.6, 0.75, 1.2, 0.07, 0.07, "FilRouge", 12); o.rond(9.6, 2.6, 1.2, 1.27, 0.07, 0.025, "FilRouge", 12); o.boite(9.57, 2.57, 1.27, 9.63, 2.63, 1.32, "PlastiqueNoir", 0.004); o.boite(9.56, 2.506, 0.9, 9.64, 2.54, 1.15, "MetalFonce", 0)
o.tube([(9.62, 2.62, 1.29), (9.69, 2.63, 1.2), (9.69, 2.63, 0.95)], 0.009, "PlastiqueNoir", 5)
# Bouton d'appel de l'ascenseur, robinet et balai du local à poubelles, casques des vélos
o.boite(9.375, 6.62, 1.0, 9.393, 6.7, 1.22, "MetalClair", 0.003); [o.boite(9.368, 6.645, z - 0.015, 9.378, 6.675, z + 0.015, "PlastiqueNoir", 0.002) for z in (1.07, 1.15)]
o.tube([(9.88, 1.4, 0.7), (9.8, 1.4, 0.7), (9.78, 1.4, 0.64)], 0.014, "Cuivre", 8); o.boite(9.8, 1.37, 0.73, 9.84, 1.43, 0.745, "FilRouge", 0.003)
o.boite(9.608, 5.4, 1.62, 9.63, 6.9, 1.7, "BoisClair", 0.004)
for y, m in ((5.6, "AfficheOrange"), (6.15, "CouetteBleueClair"), (6.7, "MokaCreme")): o.tube([(9.62, y, 1.66), (9.7, y, 1.66), (9.71, y, 1.69)], 0.008, "MetalFonce", 5); o.rond(9.72, y, 1.45, 1.52, 0.115, 0.1, m, 10); o.rond(9.72, y, 1.52, 1.59, 0.1, 0.045, m, 10)
o.fini()
enregistre("rez")
