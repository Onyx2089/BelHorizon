"""Crée les objets du rez-de-chaussée, dans le repère de son plan.
Lancer : blender -b --factory-startup -P Blender/rez.py"""
import math, os, random, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Matrix, Vector
import outils
outils.H = 2.7  # plafond plus haut qu'à l'étage
from outils import *
from main import ecrit, feuille, plan, traits
import rez_objets as RO, rez_locaux as RL, rez_technique as RT
from murs_rez import murs_rez

random.seed(31)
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
murs_rez(s, "couloir", [(True, 0.1, 1, 2.5, 4.7, [(3, 4.2, 0, 2.2)]), (False, 2.5, 1, 0.1, 13.4, [(7, 8.2, 0, 2.2)]), (False, 4.7, -1, 0.1, 5.8, []), (False, 4.7, -1, 9.4, 13.4, [(10.9, 12.1, 0, 2.2)]),
    (True, 13.4, -1, 2.5, 4.7, [(3, 4.2, 0, 2.2)]), (True, 9.4, -1, 4.7, 7.8, []), (False, 7.8, -1, 5.7, 9.4, []), (True, 5.8, 1, 4.69, 5.108, [])])
# Bout du mur de l'escalier, et bord de l'étage
s.boite(5.7, 5.1, 0, 5.807, 5.108, 2.7, "RezGris", 0)
s.boite(5.688, 5.1, 2.69, 5.7, 7.8, 2.9, "BetonSombreJoint", 0)
cadre_metal(s, True, 0, 3, 4.2); cadre_metal(s, False, 2.4, 7, 8.2); cadre_metal(s, False, 4.8, 10.9, 12.1); cadre_metal(s, True, 13.5, 3, 4.2)
s.fini()

# ---------- Les trois locaux ----------
s = Objet("RezLocaux")
carrelage(s, 9.6, 13.4, 4.9, 7.8, 1.2, "BetonClair", "BetonClair", "BetonJoint")
murs_rez(s, "velos", [(True, 9.6, 1, 4.9, 7.8, []), (True, 13.4, -1, 4.9, 7.8, []), (False, 7.8, -1, 9.6, 13.4, []), (False, 4.9, 1, 9.6, 13.4, [(10.9, 12.1, 0, 2.2)])])
carrelage(s, 5.1, 9.9, 0.1, 2.3, 0.4, "CarreauBleu", "CarreauBleu", "JointClair")
murs_rez(s, "poubelles", [(True, 5.1, 1, 0.1, 2.3, []), (True, 9.9, -1, 0.1, 2.3, []), (False, 0.1, 1, 5.1, 9.9, []), (False, 2.3, -1, 5.1, 9.9, [(7, 8.2, 0, 2.2)])])
carrelage(s, 13.6, 17.9, 1.1, 5.9, 1.2, "BetonSombreJoint", "BetonSombreJoint", "MetalFonce")
murs_rez(s, "local", [(True, 13.6, 1, 1.1, 5.9, [(3, 4.2, 0, 2.2)]), (True, 17.9, -1, 1.1, 5.9, []), (False, 1.1, 1, 13.6, 17.9, []), (False, 5.9, -1, 13.6, 17.9, [])])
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

# ---------- Boîtes aux lettres ----------
def choisi(nom, place, f, tourne=0):
    """Objet de rez_objets.py, tourné vers sa pièce."""
    o = Objet(nom, place); RO.sur(o, f, Matrix.Rotation(math.radians(tourne), 4, "Z")); o.fini()
# Interphone de la sortie
choisi("BorneSortie", (0.35, 4.5, 0), RL.borne)
choisi("BoitesLettres", (2.5, 2.7, 0), RO.boites, 180)
# Celle des Morel déborde : personne ne la vide.
choisi("CourrierMorel", (2.5, 2.7, 0), RO.courrier, 180)
choisi("LuColis", (2.5, 2.7, 0), RO.avis, 180)
choisi("AfficheRez", (2, 4.692, 1.7), RO.afficheh)
choisi("LiegeRez", (5.3, 2.508, 1.65), RO.liege, 180)

# Double des clés, accroché à la fente de la boîte des Morel
o = Objet("CleMorel", (3.1575, 2.894, 0.922))
o.tube([(0.02 * math.cos(k * math.pi / 6), 0.012, 0.02 * math.sin(k * math.pi / 6)) for k in range(13)], 0.0028, "MetalClair", 5)
for dx, l, m in ((-0.012, 0.075, "Cuivre"), (0.014, 0.065, "MetalClair")):
    o.rond(dx, -0.035, 0.008, 0.013, 0.015, 0.015, m, 10, "Y"); o.boite(dx - 0.004, 0.0085, -0.045 - l, dx + 0.004, 0.0125, -0.045, m, 0)
    for k in range(3): o.boite(dx + 0.003, 0.0085, -0.045 - l + k * 0.012, dx + 0.011, 0.0125, -0.039 - l + k * 0.012, m, 0)
o.boite(-0.038, 0.014, -0.085, -0.018, 0.017, -0.035, "AfficheOrange", 0.001)
o.fini()

# ---------- Ascenseur en panne : portes mal fermées, mot scotché ----------
choisi("AscenseurBas", (9.0, 6.05, 0), lambda o: RO.ascenseur(o, feuilles=(), grand=True), -90)
# Les deux feuilles à part : Elias les prend en main pour les lire.
choisi("LuTravaux", (9.0, 6.05, 0), lambda o: RO.feuille_scotchee(o, 0, RO.FEUILLES_BAS[0], -0.5), -90)
choisi("LuAscenseur", (9.0, 6.05, 0), lambda o: RO.feuille_scotchee(o, 1, RO.FEUILLES_BAS[1], -0.5), -90)

# ---------- Vélos ----------
# Le guidon passe juste devant le mur. Le petit, contre le mur est : celui d'Elias enfant, avec l'étiquette d'Hélène.
choisi("VeloGauche", (10.65, 7.46, 0), lambda o: RL.velo(o, "BleuEmail", "CuirClair", 1))
choisi("VeloDroite", (12.55, 7.46, 0), lambda o: RL.velo(o, "CarreauVert", "PlastiqueNoir", 5))
choisi("VeloPetit", (13.17, 5.95, 0), RL.velopetit, -90)
choisi("LuVelo", (13.17, 5.95, 0), RL.etiquettevelo, -90)
choisi("PorteCasques", (9.608, 6.15, 1.66), RL.portevelos, 90)

# ---------- Poubelles ----------
for k, (nom, x) in enumerate((("BacGauche", 5.7), ("BacMilieu", 7.0), ("BacDroite", 8.3))): choisi(nom, (x, 0.625, 0), lambda o: RL.bac(o, k), 180)
choisi("Robinet", (9.892, 1.4, 0), RL.robinet, -90)
# Lettres envoyées à Altéa, toutes revenues
choisi("CartonLettres", (9.35, 0.5, 0), RL.cartonlettres, 180)
choisi("LuLettres", (9.35, 0.5, 0), RL.lettrerendue, 180)
choisi("LettreAuSol", (9.4, 0.92, 0), RL.lettresol, 180)

# ---------- Local technique ----------
choisi("Compteurs", (15.5, 5.515, 0), RT.compteurs)
choisi("EtabliLocal", (15.2, 1.415, 0), RT.etabli, 180)
choisi("CartonsLocal", (15.2, 1.415, 0.232), RT.cartons, 180)
choisi("OutilsLocal", (15.2, 1.415, 0.812), RT.outils_, 180)
# Armoire réseau : la prise de branchement est sur le devant
choisi("ArmoireRez", (17.55, 3.6, 0), RT.serveur, -90)

# ---------- Ce qui est fixé aux murs et au plafond ----------
P = 2.7
def lampes(nom, places, chaud=False):
    """Un objet par groupe de lumières : chacun s'éteint à part."""
    o = Objet(nom); [RO.sur(o, lambda q: RT.lampe_(q, chaud), Matrix.Translation((x, y, P - 0.004))) for x, y in places]; o.fini()
lampes("RezLampeCouloir", ((2.2, 3.6), (7.6, 3.6), (12.2, 3.6), (7.4, 6.4)))
lampes("RezLampePoubelles", ((7.5, 1.2),)); lampes("RezLampeVelos", ((11.5, 6.3),), True)
o = Objet("RezLampeLocal"); RO.sur(o, RT.neon, Matrix.Translation((15.7, 3.6, P - 0.004))); o.fini()
# Tuyaux de l'immeuble, d'un bout à l'autre du couloir, et câbles vers le serveur
o = Objet("RezPlafond"); RO.sur(o, lambda q: RT.tuyaux(q, 0.1, 13.4), Matrix.Translation((0, 4.62, P - 0.004)))
RO.sur(o, lambda q: RT.chemin(q, 13.608, 17.3, 17.55, 1.6 - P), Matrix.Translation((0, 3.6, P - 0.004))); RO.sur(o, lambda q: RT.montants(q, 1.39 - P), Matrix.Translation((15.5, 5.7, P - 0.004))); o.fini()
o = Objet("RezObjets")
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
o.fini()
choisi("Extincteur", (9.6, 2.508, 0), RL.extincteur, 180)
enregistre("rez")
