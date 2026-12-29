"""Pièce secrète, propositions A (atelier de réparation) et B (refuge d'Hélène). Repère de l'appartement, en mètres.
Places inchangées : bureau, ordinateur, carnet, petit meuble, fer à souder, lampe, câble orange."""
from rez_technique import *
from murs import Mur, semis, rose2, feuille2, tige2
from plantes_objets import SECHE, BRUNE, OLIVE
def trio(n): return tuple(m if m in matieres else n for m in (n, n + "Omb", n + "Clr"))  # certaines couleurs n'ont pas de nuances
X1, X2, Y1, Y2 = 7.3, 11.1, 0.2, 2.9
TROU = (7.6, 8.6, 0, 2.2)
OUEST, EST, SUD, NORD = (True, X1, 1, Y1, Y2, []), (True, X2, -1, Y1, Y2, []), (False, Y1, 1, X1, X2, []), (False, Y2, -1, X1, X2, [TROU])
VERS_SUD, VERS_EST, VERS_OUEST = R3(180), R3(-90), R3(90)   # un dessin qui regarde -Y, posé sur ce mur
def q4(a, b, c, d): return [(a, b), (c, b), (c, d), (a, d)]
def hexa(x, y, r, n=7): return [(x + r * math.cos(2 * math.pi * k / n), y + r * math.sin(2 * math.pi * k / n)) for k in range(n)]
def caisse(o, x1, y1, z1, x2, y2, z2, m, g, r=0.008, pas=0.1, b=0.003): mou(o, x1, y1, z1, x2, y2, z2, r, trio(m), g, bosse=b, pas=pas)

# ---------- La coque : béton armé ----------
def coque(o, b):
    M = "RezNu" if not b else "BetonNu"
    for k, q in enumerate((OUEST, EST, SUD, NORD)):
        pan(o, *q, mur="BetonSombre", joint=None, plinthe="BetonSombreJoint"); m = Mur(o, *q)
        if not b:  # planches de coffrage marquées dans le béton
            for i in range(13):
                z = i * 0.2; m.fond(max(z, 0.05), z + 0.2, trio(("RezNu", "RezNu", "RezParpaing")[(i * 5 + k * 3) % 3]), 0.34, g=i * 3.7)
                if i: m.motifs([("BetonSombre", q4(m.a, z - 0.003, m.b, z + 0.002))])
                v = m.a + 0.3 + (0.7 + 1.37 * i) % (m.b - m.a - 0.6)
                if i % 2: m.motifs([("RezNuOmb", q4(v - 0.002, z + 0.003, v + 0.002, z + 0.196))])  # un seul bout de planche, une rangée sur deux
        else:  # grands panneaux, trous de coffrage
            m.fond(0.05, H, trio(M), 0.32, g=k)
            m.motifs([("BetonSombreJoint", q4(m.a, 1.296, m.b, 1.304))] + [("BetonSombreJoint", q4(v - 0.004, 0.05, v + 0.004, H)) for v in (m.a + 1.2 * i for i in range(1, 4)) if v < m.b - 0.1])
        m.motifs([("+BetonSombreJoint", hexa(v, z, 0.02)) for v in (m.a + 0.35 + 1.2 * i for i in range(4)) if v < m.b for z in (0.62, 1.94)])
    S = trio("RezNu" if b else "RezParpaing")
    def sol(z, haut): return lambda i, j: Vector((X1 + (X2 - X1) * (i + (0.3 * perlin(Vector((i * 1.7, j * 1.3, 4))) if 0 < i < 13 else 0)) / 13, (Y1 + (Y2 - Y1) * ((9 - j if haut else j) + (0.3 * perlin(Vector((i * 1.3, j * 1.7, 9))) if 0 < j < 9 else 0)) / 9), z))
    grille(o, sol(0.004, False), 13, 9, S, 1.9, 3, double=False); grille(o, sol(H - 0.006, True), 13, 9, ("BetonSombre", "BetonSombreJoint", "BetonSombre"), 1.6, 5, double=False)
    for x1, x2, z1, z2 in ((7.6, 7.61, 0, 2.2), (8.59, 8.6, 0, 2.2), (7.6, 8.6, 2.19, 2.2)): o.boite(x1, 2.9, z1, x2, 3.1, z2, "BetonSombre", 0)
    o.boite(7.6, 2.88, 0.0005, 8.6, 3.12, 0.0085, "MetalFonce", 0)

# ---------- Commun : ordinateur, fer à souder, carnet, lampe ----------
def ordinateur(o):
    d = Objet("o"); N = ("PlastiqueNoir", "PlastiqueNoir", "MetalFonce")
    mou(d, -0.2, -0.16, 0, 0.2, 0.12, 0.022, 0.006, N, 3, bosse=0.002, pas=0.07)
    for l in range(4):
        for c in range(10): touche(d, -0.155 + c * 0.0345, -0.03 + l * 0.034, 0.0215, 0.029, 0.027, 0.005, trio("MetalFonce")[(c * 3 + l) % 3], l)
    mou(d, -0.05, -0.135, 0.019, 0.05, -0.062, 0.024, 0.002, trio("MetalFonce"), 5, bosse=0.0008, pas=0.05)
    e = Objet("e"); mou(e, -0.2, -0.007, 0, 0.2, 0.007, 0.272, 0.005, N, 6, bosse=0.002, pas=0.07)
    def P(i, j): return Vector((-0.183 + 0.366 * i / 8, -0.0095, 0.018 + 0.238 * j / 5))
    grille(e, P, 8, 5, ("EcranBleu",) * 3, double=False)
    for i, l in enumerate((0.16, 0.24, 0.1, 0.2, 0.14)): z = 0.222 - i * 0.036; e.faces([(-0.16, -0.0105, z), (-0.16 + l, -0.0105, z), (-0.16 + l, -0.0105, z + 0.01), (-0.16, -0.0105, z + 0.01)], [(0, 1, 2, 3)], "TapisFond")
    pose_(d, e, TR(0, 0.115, 0.02) @ R3(-16, "X")); pose_(o, d, TR(10.05, 1.9, 0.75))
def fer(o):
    mou(o, 9.3, 2.05, 0.75, 9.42, 2.17, 0.812, 0.012, trio("MetalFonce"), 2, bosse=0.004, pas=0.04); sur(o, lambda q: tourne(q, [(0, 0.017), (0.01, 0.015), (0.012, 0.0004)], trio("OrangeEmail"), 2, 0.03, 8), TR(9.335, 2.05, 0.782) @ FACE)
    tuyau(o, [(9.385, 2.09, 0.82), (9.41, 2.03, 0.846), (9.43, 1.985, 0.866)], 0.0045, trio("Etain"), 1, 6); tuyau(o, [(9.43, 1.985, 0.866), (9.45, 1.94, 0.886), (9.475, 1.885, 0.91)], 0.0115, trio("LivreRouge"), 3, 7, 0.14)
    tuyau(o, [(9.385 + 0.022 * math.cos(k * 0.9), 2.092 + 0.022 * math.sin(k * 0.9), 0.812 + k * 0.0035) for k in range(15)], 0.0026, trio("Etain"), 4, 5)
def platine(o, x, y, t, g):
    d = Objet("p"); mou(d, -0.13, -0.105, 0, 0.13, 0.105, 0.007, 0.002, ("Feuille1", "Feuille1Omb", "Feuille1Clr"), g, bosse=0.001, pas=0.045)
    for u, v, l, p, h, m in ((-0.06, 0.04, 0.03, 0.02, 0.014, "PlastiqueNoir"), (0.03, -0.02, 0.026, 0.026, 0.012, "PlastiqueNoir"), (0.08, 0.055, 0.016, 0.03, 0.02, "MetalClair"), (-0.075, -0.055, 0.022, 0.014, 0.018, "Cuivre"), (0.07, -0.07, 0.03, 0.012, 0.014, "OrangeEmail")): mou(d, u - l, v - p, 0.006, u + l, v + p, 0.007 + h, 0.002, trio(m), g + 1, bosse=0.001, pas=0.04)
    for k, (u, v) in enumerate(((0.0, 0.07), (0.022, 0.075), (-0.02, -0.07))): sur(d, lambda q: tourne(q, [(0, 0.009), (0.022, 0.009), (0.024, 0.0004)], trio("BleuEmail"), k, 0.03, 7), TR(u, v, 0.006))
    pose_(o, d, TR(x, y, 0.7505, t))
def carnetouvert(o):
    d = Objet("c"); mou(d, -0.135, -0.095, 0, 0.135, 0.095, 0.006, 0.002, trio("LivreRouge"), 2, bosse=0.001, pas=0.05)
    f = lambda u, v, h: Vector((u, v, 0.007 + 0.009 * math.sin(math.pi * min(1, abs(u) / 0.126)) ** 0.7 + 0.001 * perlin(Vector((u * 30, v * 30, 2))) + h))
    for s in (-1, 1): grille(d, lambda i, j: f(s * (0.001 + 0.125 * (i if s > 0 else 8 - i) / 8), -0.088 + 0.176 * j / 5, 0), 8, 5, ("Papier", "PapierOmbre", "PhotoBlanc"), 16, s)
    for k in range(6): d.tube([f(u, 0.055 - k * 0.022 + 0.0015 * perlin(Vector((u * 90, k, 1))), 0.0012) for u in (-0.108, -0.09, -0.07, -0.05, -0.028 - (k % 3) * 0.008)], 0.0014, "Encre", 4)
    d.tube([f(0.066 + 0.022 * math.cos(k * math.pi / 8), 0.022 * math.sin(k * math.pi / 8), 0.0014) for k in range(17)], 0.0017, "FilRouge", 4)
    for k in range(4):  # quatre clés autour du cercle
        a = k * math.pi / 2 + 0.8; c, s = math.cos(a), math.sin(a); L = lambda r, w: f(0.066 + r * c - w * s, r * s + w * c, 0.0014)
        d.tube([L(0.05 + 0.008 * math.cos(t * math.pi / 4), 0.008 * math.sin(t * math.pi / 4)) for t in range(9)], 0.0014, "Encre", 4); d.tube([L(0.042, 0), L(0.028, 0)], 0.0014, "Encre", 4); d.tube([L(0.031, 0), L(0.031, 0.006)], 0.0014, "Encre", 4)
    pose_(o, d, TR(10.87, 1.79, 0.7505, 5))
def lampe(o, b):
    d = Objet("l"); z = 1.95; tuyau(d, [(0, 0, H - 0.012), (0.002, 0.002, 2.4), (0, 0, z + 0.2)], 0.005, trio("PlastiqueNoir"), 1, 5); sur(d, lambda q: tourne(q, [(0, 0.05), (0.02, 0.045), (0.028, 0.012)], trio("BoisFonce" if b else "MetalFonce"), 2, 0.03, 10), TR(0, 0, H - 0.006) @ R3(180, "X"))
    if not b:  # abat-jour de tôle émaillée orange, ampoule dessous
        tourne(d, [(z + 0.055, 0.186), (z + 0.055, 0.19), (z + 0.062, 0.19), (z + 0.115, 0.135), (z + 0.16, 0.07), (z + 0.215, 0.045), (z + 0.225, 0.0004)], metal("OrangeEmail", 3, 0.5), 2, 0.02, 13); tourne(d, [(z + 0.055, 0.188), (z + 0.11, 0.128), (z + 0.15, 0.06), (z + 0.155, 0.0004)][::-1], ("CremeEmail", "ToucheClaire", "CremeEmail"), 4, 0.02, 13); tourne(d, [(z + 0.02, 0.0004), (z + 0.03, 0.03), (z + 0.06, 0.042), (z + 0.1, 0.026), (z + 0.14, 0.02)], ("LampePapier",) * 3, 2, 0.02, 9)
    else:  # abat-jour de papier plissé
        n = 26; L = [(z, 0.19), (z + 0.02, 0.187), (z + 0.1, 0.15), (z + 0.19, 0.085), (z + 0.21, 0.08)]
        grille(d, lambda i, j: Vector((L[j][1] * (1 + (0.045 if i % 2 else -0.045)) * math.cos(2 * math.pi * (i % n) / n), L[j][1] * (1 + (0.045 if i % 2 else -0.045)) * math.sin(2 * math.pi * (i % n) / n), L[j][0] + 0.006 * perlin(Vector((i * 0.8, j, 3))))), n, 4, ("LampePapier", "LampeOmbre", "LampeClaire"), 9, 2)
    pose_(o, d, TR(9.7, 1.75, 0))
def bobine(o, x, y, m, g, z=0.75, r=0.05, h=0.062):
    sur(o, lambda q: (tourne(q, [(0, 0.0004), (0, r), (0.007, r), (0.007, r * 0.8), (h - 0.007, r * 0.8), (h - 0.007, r), (h, r), (h, r * 0.3), (h - 0.012, 0.0004)], lambda p: ton(p, trio("BoisClair"), 9, g) if p.z < 0.008 or p.z > h - 0.0085 else ton(p, trio(m), 30, g), g, 0.02, 12)), TR(x, y, z))

# ---------- Croquis au mur : dessins à plat, sans texte ----------
def fondp(d, a, b, m, g=0): fo(d, q4(-a, -b, a, b), m, 0, 0.05, g, 12)
def croq_moka(d, a, b):
    fondp(d, a, b, ("Papier", "PapierOmbre", "PhotoBlanc"), 2); r = 0.0022
    for P in ([(-0.07, -0.07), (0.05, -0.07), (0.05, 0.05), (-0.07, 0.05), (-0.07, -0.07)], [(0.05, -0.07), (0.085, -0.04), (0.085, 0.075), (0.05, 0.05)], [(-0.07, 0.05), (-0.03, 0.075), (0.085, 0.075)], [(-0.055, -0.01), (0.005, -0.01), (0.005, 0.035), (-0.055, 0.035), (-0.055, -0.01)], [(0.018, 0.03), (0.042, 0.03)], [(0.018, 0.018), (0.042, 0.018)], [(-0.055, -0.035), (0.0, -0.035)], [(-0.055, -0.048), (0.0, -0.048)], [(0.03, -0.045), (0.06, -0.1), (0.1, -0.105)]): trait(d, P, r, "Encre", 0.02)
    fo(d, q4(-0.05, -0.005, 0, 0.03), ("OrangeEmail", "OrangeSombre", "OrangeEmailClr"), 0.01, 0.02, 1)
def croq_circuit(d, a, b):
    fondp(d, a, b, trio("CartePlan"), 4)
    for P in ([(-0.09, 0.1), (-0.09, -0.02), (-0.03, -0.02), (-0.03, -0.1)], [(-0.05, 0.1), (-0.05, 0.03), (0.04, 0.03), (0.04, -0.05), (0.09, -0.05)], [(0.0, 0.1), (0.0, 0.07), (0.08, 0.07), (0.08, 0.0)], [(-0.09, -0.07), (0.0, -0.07), (0.0, -0.11)]): trait(d, P, 0.0022, "PhotoBlanc", 0.02)
    for x, y in ((-0.09, -0.02), (0.04, 0.03), (0.09, -0.05), (0.08, 0.0), (-0.09, -0.07)): fo(d, hexa(x, y, 0.008), "PhotoBlanc", 0.03, 0.02)
    for x, y in ((-0.05, 0.06), (0.04, -0.01)): fo(d, q4(x - 0.014, y - 0.02, x + 0.014, y + 0.02), "PhotoBlanc", 0.03, 0.02); fo(d, q4(x - 0.009, y - 0.015, x + 0.009, y + 0.015), trio("CartePlan"), 0.04, 0.02)
def croq_antenne(d, a, b):
    fondp(d, a, b, ("PapierJauni", "PapierOmbre", "Papier"), 6)
    for P in ([(-0.045, -0.1), (0, 0.07), (0.045, -0.1)], [(-0.034, -0.06), (0.034, -0.06)], [(-0.024, -0.02), (0.024, -0.02)], [(-0.034, -0.06), (0.024, -0.02)], [(-0.024, -0.02), (0.013, 0.02)], [(-0.09, -0.1), (0.09, -0.1)]): trait(d, P, 0.0022, "Encre", 0.02)
    for s in (-1, 1):
        for r in (0.03, 0.05, 0.07): trait(d, [(s * r * math.cos(t), 0.075 + r * math.sin(t)) for t in (-0.6, -0.2, 0.2, 0.6)], 0.0024, "FilRouge", 0.02)
def fleurdess(n, c1, c2):
    def f(d, a, b):
        fondp(d, a, b, ("Papier", "PapierOmbre", "PhotoBlanc"), n); trait(d, [(0.0, 0.03), (0.006, -0.02), (-0.004, -0.06), (0.002, -0.115)], 0.003, "FeuilleRose", 0.01)
        for s, y in ((-1, -0.05), (1, -0.02), (1, -0.085)): fo(d, [(0, y), (s * 0.03, y + 0.022), (s * 0.065, y + 0.02), (s * 0.034, y - 0.002)], trio("FeuilleRose"), 0.02, 0.02, n)
        for k in range(n): t = 2 * math.pi * k / n + 0.3; c, s = math.cos(t), math.sin(t); P = [(0.008, 0), (0.026, 0.018), (0.05, 0.015), (0.056, 0), (0.05, -0.015), (0.026, -0.018)]; fo(d, [(u * c - v * s, 0.045 + u * s + v * c) for u, v in P], trio(c1 if k % 2 else c2), 0.03, 0.02, k)
        fo(d, hexa(0, 0.045, 0.013), trio("NoteJaune"), 0.05, 0.01)
    return f
def aumurest(o, dess, l, h, y, z, t, g, P="FilRouge"): sur(o, lambda q: aumur(q, dess, l, h, 0, 0, t, 0.014, g, 0, punaises=((0, h / 2 - 0.015, P),)), TR(X2 - 0.0125, y, z) @ VERS_EST)

# ---------- A : l'atelier de réparation ----------
def outil(o, x, z, l, m, g, M="Etain"):
    tuyau(o, [(x, 0, z), (x + 0.001, 0, z + l * 0.5), (x, 0, z + l)], 0.0055, trio(M), g, 5); manche(o, (x, 0, z + 0.01), (x, 0, z - 0.115), 0.0165, m, g); mou(o, x - 0.009, -0.004, z + l - 0.006, x + 0.009, 0.004, z + l + 0.012, 0.002, trio(M), g, bosse=0.0008, pas=0.03)
    tuyau(o, [(x - 0.018, 0.012, z + 0.03), (x - 0.018, -0.012, z + 0.03), (x + 0.018, -0.012, z + 0.03), (x + 0.018, 0.012, z + 0.03)], 0.0028, trio("MetalClair"), g, 4)
def panneau(o):
    """Panneau d'outils, dessiné vers -Y, centré en x = 0, z de 1,0 à 1,75."""
    for k in range(5): z = 1.0 + k * 0.15; mou(o, -1.0 + 0.006 * (k % 2), -0.004, z + 0.0015, 1.0 - 0.008 * (k % 3 == 1), 0.02, z + 0.1485, 0.005, veines(trio("BoisClair"), 0, k * 4 + 1), k, bosse=0.003, pas=0.12)
    for x in (-0.93, 0.93): mou(o, x - 0.028, -0.014, 0.99, x + 0.028, 0.0, 1.76, 0.005, veines(trio("BoisFonce"), 2, 3), 7, bosse=0.002, pas=0.1); [vis_(o, x, -0.014, z) for z in (1.04, 1.38, 1.71)]
    d = Objet("d")
    for i, (l, m) in enumerate(((0.2, "RougeEmail"), (0.15, "RougeEmail"), (0.22, "OrangeEmail"), (0.12, "OrangeEmail"), (0.17, "BleuEmail"))): outil(d, 0.8 - i * 0.115, 1.38, l, m, i * 3)
    tuyau(d, [(0.14, 0, 1.2), (0.142, 0, 1.4), (0.14, 0, 1.6)], 0.015, veines(trio("BoisFonce"), 2, 5), 3, 7, 0.12); mou(d, 0.06, -0.022, 1.585, 0.2, 0.018, 1.632, 0.008, metal("MetalFonce", 2), 4, bosse=0.003, pas=0.035)  # marteau
    pose_(o, d, TR(0, -0.03, 0)); sur(o, lambda q: pince(q, 0, 0, 90, "RougeEmail", 2), TR(-0.06, -0.012, 1.48) @ FACE)
    d = Objet("s"); mou(d, -0.17, -0.002, 0.0, 0.17, 0.002, 0.07, 0.001, trio("EtainClair"), 3, bosse=0.001, pas=0.05); [d.faces([(-0.17 + k * 0.02, 0.0018, 0.002), (-0.15 + k * 0.02, 0.0018, 0.002), (-0.16 + k * 0.02, 0.0018, -0.013)], [(0, 1, 2)], "EtainClair", True) for k in range(17)]; mou(d, -0.27, -0.011, -0.012, -0.16, 0.011, 0.085, 0.008, veines(trio("BoisFonce"), 2, 8), 5, bosse=0.003, pas=0.035); pose_(o, d, TR(-0.32, -0.02, 1.13, 0) @ R3(4, "Y"))
    for x, z, r, m, g in ((-0.42, 1.52, 0.095, "OrangeEmail", 1), (-0.68, 1.5, 0.08, "BleuEmail", 4)):
        sur(o, lambda q: anneaux(q, 0, 0, 0, r, 4, 0.0095, m, g), TR(x, -0.006, z) @ FACE); tuyau(o, [(x, 0, z + r - 0.012), (x, -0.075, z + r - 0.012), (x, -0.08, z + r + 0.012)], 0.0045, trio("Etain"), g, 5)
    for k, (x, l) in enumerate(((0.62, 0.17), (0.5, 0.14), (0.4, 0.12))): sur(o, lambda q: cle(q, 0, 0, 90, l, k), TR(x, -0.005, 1.13) @ FACE)
def machine(o, x, l, p, h, m, g, ecran_=True):
    """Vieille machine crème de la famille de Moka, vue depuis -Y."""
    d = Objet("m"); mou(d, -l / 2, -p / 2, 0, l / 2, p / 2, h, 0.014, (m, "MokaSale" if m == "MokaCreme" else m + "Omb", "MokaClair" if m == "MokaCreme" else m + "Clr"), g, bosse=0.004, pas=0.08)
    y = -p / 2
    if ecran_: mou(d, -l * 0.4, y - 0.01, h * 0.3, l * 0.16, y + 0.01, h * 0.86, 0.006, ("MokaCadre",) * 3, g, bosse=0.002, pas=0.05); mou(d, -l * 0.34, y - 0.014, h * 0.38, l * 0.1, y, h * 0.78, 0.004, ("PlastiqueNoir", "PlastiqueNoir", "MetalFonce"), g + 1, bosse=0.002, pas=0.05)
    for k in range(4): mou(d, l * 0.22, y - 0.004, h * (0.36 + 0.12 * k), l * 0.42, y + 0.004, h * (0.36 + 0.12 * k) + 0.012, 0.002, "PlastiqueNoir", k, bosse=0.0008, pas=0.05)
    sur(d, lambda q: tourne(q, [(0, 0.014), (0.012, 0.012), (0.014, 0.0004)], trio("OrangeEmail"), g, 0.03, 8), TR(l * 0.32, y, h * 0.2) @ FACE)
    pose_(o, d, TR(x, 0, 0))
def etagereA(o):
    """Étagère haute, vers -Y : planche à z = 2,0, vieilles machines."""
    planche(o, -1.7, -0.15, 1.975, 1.7, 0.145, 2.01, "BoisFonce", 3, bosse=0.003, pas=0.14)
    for x in (-1.45, -0.05, 1.4): caisse(o, x - 0.015, -0.12, 1.945, x + 0.015, 0.145, 1.977, "MetalFonce", 2, 0.004); tuyau(o, [(x, 0.13, 1.76), (x, 0.0, 1.86), (x, -0.11, 1.95)], 0.009, trio("MetalFonce"), 2, 5)
    d = Objet("d"); machine(d, 1.36, 0.42, 0.24, 0.3, "MokaCreme", 2); carton(d, 0.88, 0.36, 0.24, 0.22, 3, t=3); machine(d, 0.42, 0.4, 0.24, 0.24, "MetalClair", 6, False); machine(d, -0.36, 0.45, 0.25, 0.32, "MokaCreme", 9); carton(d, -0.85, 0.34, 0.24, 0.25, 5, t=-4); machine(d, -1.36, 0.36, 0.23, 0.22, "BleuEmail", 4, False)
    [bobine(d, 0.08 - 0.05 * k, -0.02 + 0.06 * (k % 2), m, k, 0.0, 0.05, 0.07) for k, m in ((0, "OrangeEmail"), (1, "Cuivre"))]
    anneaux(d, 0.42, 0, 0.243, 0.085, 3, 0.009, "PlastiqueNoir", 4); pose_(o, d, TR(0, 0, 2.011))
def bureauA(o):
    d = Objet("b"); W, F = trio("BoisClair"), trio("BoisFonce")
    for k in range(5): y = -0.35 + k * 0.14; mou(d, -0.925 + 0.008 * (k % 2), y + 0.001, 0.692, 0.925 - 0.008 * (k % 3), y + 0.139, 0.75, 0.005, lambda p, k=k: "BoisFonce" if perlin(p * 9 + Vector((k * 3, 1, 0))) > 0.5 else veines(W, 0, k * 5)(p), k, bosse=0.0018, pas=0.11)
    for x in (-0.855, 0.855):
        for y in (-0.28, 0.28): mou(d, x - 0.045, y - 0.045, 0, x + 0.045, y + 0.045, 0.695, 0.01, veines(F, 2, int(x * 9 + y * 20)), 3, bosse=0.004, pas=0.12)
        mou(d, x - 0.03, -0.26, 0.09, x + 0.03, 0.26, 0.16, 0.008, veines(F, 1, 4), 5, bosse=0.003, pas=0.1)
    for y in (-0.31, 0.285): mou(d, -0.82, y, 0.6, 0.82, y + 0.03, 0.695, 0.006, veines(F, 0, 7), 8, bosse=0.003, pas=0.12)
    for k in range(4): y = -0.29 + k * 0.146; mou(d, -0.9, y, 0.155, 0.9, y + 0.14, 0.19, 0.006, veines(W, 0, k * 4 + 2), k + 11, bosse=0.003, pas=0.14)
    e = Objet("e"); carton(e, -0.52, 0.46, 0.4, 0.29, 7, t=4, ouvert=True); [mou(e, -0.7 + k * 0.12, -0.12 + 0.05 * (k % 2), 0.05, -0.62 + k * 0.12, 0.1, 0.27 + 0.03 * (k % 3), 0.004, trio(m), k, bosse=0.003, pas=0.06) for k, m in enumerate(("BleuEmail", "MetalClair", "PlastiqueNoir"))]
    q = Objet("q"); machine(q, 0, 0.46, 0.4, 0.31, "MokaCreme", 5); pose_(e, q, TR(0.1, 0, 0, -3)); caisse(e, 0.45, -0.2, 0, 0.8, 0.2, 0.26, "RougeEmail", 6, 0.012); tuyau(e, courbe([(0.5, 0, 0.255), (0.52, 0, 0.3), (0.73, 0, 0.3), (0.75, 0, 0.255)], 0.05), 0.008, trio("Etain"), 1, 6); [caisse(e, x - 0.02, -0.21, 0.17, x + 0.02, -0.198, 0.23, "Etain", 3, 0.003, 0.04, 0.001) for x in (0.53, 0.72)]
    pose_(d, e, TR(0, 0, 0.192)); pose_(o, d, TR(10.125, 1.9, 0))
    platine(o, 9.6, 1.77, 12, 2); [bobine(o, 10.5 + k * 0.13, 2.13, m, k) for k, m in enumerate(("OrangeEmail", "BleuEmail", "LivreVert"))]
    sur(o, lambda q: tournevis(q, 0, 0, 0, "OrangeEmail", 2, 0.17), TR(10.08, 1.625, 0.751, 4)); sur(o, lambda q: pince(q, 0, 0, 0, "RougeEmail", 2), TR(10.36, 1.7, 0.751, 80)); sur(o, lambda q: scotch_(q, 0, 0, "PlastiqueNoir", 2), TR(9.86, 1.62, 0.751))
def meubleA(o):
    """Servante rouge à quatre tiroirs, façade vers +X."""
    d = Objet("m"); R = metal("RougeEmail", 5, 0.44); mou(d, -0.19, -0.19, 0.06, 0.19, 0.19, 0.72, 0.012, R, 3, bosse=0.004, pas=0.09); mou(d, -0.2, -0.2, 0.71, 0.2, 0.2, 0.75, 0.01, trio("MetalFonce"), 5, bosse=0.002, pas=0.08)
    for k, h in enumerate((0.19, 0.15, 0.13, 0.11)): z = 0.08 + sum((0.19, 0.15, 0.13, 0.11)[:k]) + 0.01 * k; mou(d, -0.172, -0.2, z, 0.172, -0.18, z + h, 0.006, R, k * 3, bosse=0.002, pas=0.07); caisse(d, -0.11, -0.212, z + h - 0.035, 0.11, -0.196, z + h - 0.015, "Etain", k, 0.004, 0.06, 0.001)
    for x in (-0.15, 0.15):
        for y in (-0.15, 0.15): sur(d, lambda q: tourne(q, [(-0.014, 0.0004), (-0.014, 0.024), (0, 0.031), (0.014, 0.024), (0.014, 0.0004)], trio("PlastiqueNoir"), 1, 0.03, 9), TR(x, y, 0.031) @ R3(90, "Y"))
    e = Objet("e"); cle(e, 0.02, -0.08, 20, 0.17, 3); scotch_(e, -0.09, 0.08, "OrangeEmail", 2); tournevis(e, 0.08, 0.06, 80, "BleuEmail", 3, 0.15); pose_(d, e, TR(0, 0, 0.751)); pose_(o, d, TR(7.6, 1.6, 0) @ VERS_OUEST)
def piece_a(o):
    coque(o, False); bureauA(o); meubleA(o)
    d = Objet("d"); panneau(d); pose_(o, d, TR(9.6, Y1 + 0.032, 0) @ VERS_SUD); d = Objet("d"); etagereA(d); pose_(o, d, TR(9.2, Y1 + 0.158, 0) @ VERS_SUD)
    aumurest(o, croq_moka, 0.25, 0.27, 1.62, 1.5, 3, 2); aumurest(o, croq_circuit, 0.25, 0.28, 1.95, 1.42, -4, 4, "NoteJaune"); aumurest(o, croq_antenne, 0.23, 0.28, 2.28, 1.53, 2, 7)

# ---------- B : le refuge d'Hélène ----------
def papierpeint(o):
    """Restes du papier peint de sa chambre, un lé après l'autre sur le béton du fond."""
    for k, (z1, z2) in enumerate(((0.06, 2.28), (0.06, 2.12), (0.06, 2.34), (0.06, 1.94), (0.06, 2.2))):
        a = Y1 + 0.02 + k * 0.532; m = Mur(o, True, X2, -1, a, min(a + 0.528, Y2 - 0.02)); m.fond(z1, z2, trio("MurRose"), 0.27, 0.0125 + 0.0002 * (k % 2), g=2); m.motifs(semis(m, 0.27, 0.36, rose2), z1, z2, 0.0132)
        # Bord du haut déchiré : l'envers du papier retombe
        n = 6; L = [Vector((X2 - 0.0135, m.a + (m.b - m.a) * i / n, z2 + 0.012 * perlin(Vector((i * 1.7, k, 2))))) for i in range(n + 1)]; B = [p + Vector((-0.012 - 0.03 * abs(perlin(Vector((i * 0.9, k, 5)))), 0, -0.03 - 0.08 * abs(perlin(Vector((i * 1.1, k, 8)))))) for i, p in enumerate(L)]
        grille(o, lambda i, j: (L if j else B)[i], n, 1, trio("DosPapier"), 14, k)
def bouquet(o, x, z, long, c, g, n=9):
    """Bouquet sec, tête en bas, pendu à un fil. Vers -Y."""
    r = random.Random(g); T = trio(c); tuyau(o, [(x, 0, z), (x, 0, z - 0.05)], 0.0022, trio("PapierJauni"), g, 4); tuyau(o, [(x + 0.017 * math.cos(k), 0.017 * math.sin(k), z - 0.055 - 0.0008 * k) for k in range(20)], 0.003, trio("PapierJauni"), g, 4)
    for k in range(n):
        a = k * 2.4; e = Vector((math.cos(a), 0.6 * math.sin(a), 0)); l = long * r.uniform(0.75, 1); b = Vector((x, 0, z - 0.055)); f = b + e * long * 0.3 * (0.35 + 0.65 * ((k * 5) % n) / n) + Vector((0, 0, -l))
        o.tube([b + Vector((0, 0, 0.055)) - e * 0.02, b, b.lerp(f, 0.5) + e * 0.008, f], 0.0025, "Paillasson" if k % 3 else "FeuilleOlive", 4)
        fleur(o, f, (e.x * 0.7, e.y * 0.7 - 0.25, -1), 0.034 * r.uniform(0.8, 1.15), 7, (T[0], T[1], T[2]), "FeuilleBrune", 0.6)
        for s in (0.45, 0.68): feuille(o, b.lerp(f, s), e + Vector((0, 0, -0.9)), 0.055, 0.013, 0.7, (OLIVE, SECHE)[k % 2], k + g)
def boite_(o, x, l, h, m, g, y=0.0, p=0.2):
    mou(o, x - l / 2, y - p / 2, 0, x + l / 2, y + p / 2, h, 0.006, trio(m), g, bosse=0.004, pas=0.07); mou(o, x - l / 2 - 0.006, y - p / 2 - 0.006, h - 0.045, x + l / 2 + 0.006, y + p / 2 + 0.006, h + 0.006, 0.005, trio(m), g + 2, bosse=0.002, pas=0.07)
    mou(o, x - 0.045, y - p / 2 - 0.0035, h * 0.3, x + 0.045, y - p / 2 + 0.002, h * 0.3 + 0.045, 0.001, ("Papier", "PapierOmbre", "PhotoBlanc"), g, bosse=0.001, pas=0.04)
def rangee_(o, x, n, g, k=1.0):
    r = random.Random(g); M = ("LivreRouge", "LivreVert", "LivreOcre", "LivreBleu", "LivrePrune")
    for i in range(n): e = r.uniform(0.022, 0.04); h = k * r.uniform(0.17, 0.225); mou(o, x, -0.075, 0, x + e, 0.075, h, 0.004, trio(M[(i * 3 + g) % 5]), i + g, bosse=0.002, pas=0.06); caisse(o, x + 0.004, -0.0775, h * 0.7, x + e - 0.004, -0.07, h * 0.7 + 0.018, "PapierJauni", i, 0.001, 0.04, 0.0004); x += e + 0.002
    return x
def bocal(o, x, y, r, h, m, g):
    sur(o, lambda q: (tourne(q, [(0, 0.0004), (0.004, r * 0.9), (0.012, r), (h * 0.75, r), (h * 0.88, r * 0.8)], lambda p: ton(p, trio(m), 40, g) if p.z < h * 0.6 else ton(p, ("MiroirPale", "Miroir", "MiroirClr"), 12, g), g, 0.02, 10), tourne(q, [(h * 0.86, r * 0.86), (h, r * 0.86), (h * 1.01, 0.0004)], trio("Laiton"), g, 0.03, 10)), TR(x, y, 0))
def etageresB(o):
    """Trois étagères de bois sur équerres, vers -Y : archives et bocaux de graines, bouquets dessous."""
    for k, (x1, x2, z, p) in enumerate(((-1.55, 1.55, 1.985, 0.28), (-0.35, 1.3, 1.55, 0.2))):
        planche(o, x1, 0.145 - p, z, x2, 0.145, z + 0.028, "BoisClair", k * 5 + 2, bosse=0.003, pas=0.13)
        for x in (x1 + 0.2, (x1 + x2) / 2, x2 - 0.2): tuyau(o, courbe([(x, 0.135, z - 0.16), (x, 0.09, z - 0.09), (x, 0.145 - p + 0.03, z - 0.012)], 0.05), 0.007, trio("Fonte"), k, 5); tuyau(o, [(x, 0.137, z - 0.17), (x, 0.137, z)], 0.007, trio("Fonte"), k, 5)
    d = Objet("d"); [boite_(d, x, l, h, m, g) for x, l, h, m, g in ((1.3, 0.38, 0.24, "Carton", 2), (0.88, 0.36, 0.2, "VertSauge", 5), (0.44, 0.4, 0.26, "Carton", 8), (0.0, 0.34, 0.2, "RoseSec", 3), (-1.28, 0.42, 0.24, "Carton", 9))]; rangee_(d, -1.0, 12, 4); q = Objet("q"); machine(q, -0.42, 0.34, 0.22, 0.25, "MokaCreme", 4); fusion(d, q); pose_(o, d, TR(0, 0, 2.014))
    d = Objet("d"); x = rangee_(d, 0.42, 11, 1, 0.92); x = rangee_(d, 0.88, 9, 7, 0.95); [bocal(d, 0.3 - k * 0.115, -0.0, 0.044, 0.13 + 0.02 * (k % 2), m, k) for k, m in enumerate(("FeuilleBrune", "LivreOcre", "RoseSec", "FeuilleOlive", "Terreau"))]; pose_(o, d, TR(0, 0.045, 1.579))
    # Fil tendu, bouquets la tête en bas
    tuyau(o, [(-1.55 + 0.1 * k, 0.03, 1.74 - 0.03 * math.sin(math.pi * k / 11)) for k in range(12)], 0.003, trio("PapierJauni"), 2, 4); [sur(o, lambda q: tourne(q, [(0, 0.006), (0.12, 0.006), (0.125, 0.0004)], trio("Laiton"), 1, 0.03, 6), TR(x, 0.145, 1.74) @ FACE) for x in (-1.55, -0.45)]
    d = Objet("d"); [bouquet(d, x, 1.725, l, c, g) for x, l, c, g in ((-1.4, 0.3, "RoseSec", 2), (-1.13, 0.36, "LivreOcre", 5), (-0.86, 0.31, "PhotoRose1", 8), (-0.6, 0.35, "RoseSec", 11))]; pose_(o, d, TR(0, 0.03, 0))
def bureauB(o):
    """Bureau d'administration en tôle vert sauge, deux blocs de tiroirs, dessus en bois."""
    d = Objet("b"); V = metal("VertSauge", 4, 0.47); mou(d, -0.925, -0.35, 0.715, 0.925, 0.35, 0.75, 0.008, veines(trio("BoisClair"), 0, 3), 2, bosse=0.0015, pas=0.12); mou(d, -0.915, -0.342, 0.68, 0.915, 0.342, 0.716, 0.005, V, 3, bosse=0.002, pas=0.14)
    for s in (-1, 1):
        x = s * 0.66; mou(d, x - 0.24, -0.32, 0.09, x + 0.24, 0.32, 0.685, 0.01, V, s + 4, bosse=0.004, pas=0.12); mou(d, x - 0.225, -0.3, 0, x + 0.225, 0.3, 0.095, 0.006, trio("PlastiqueNoir"), 2, bosse=0.002, pas=0.14)
        for k, (z, h) in enumerate(((0.105, 0.26), (0.375, 0.14), (0.525, 0.14))): y = -0.335 - (0.03 if s < 0 and k == 2 else 0); mou(d, x - 0.222, y, z, x + 0.222, -0.31, z + h, 0.007, metal("VertSauge", k * 3 + s + 7, 0.45), k, bosse=0.003, pas=0.08); caisse(d, x - 0.06, y - 0.014, z + h * 0.55, x + 0.06, y + 0.002, z + h * 0.55 + 0.02, "Laiton", k, 0.004, 0.05, 0.001); caisse(d, x - 0.035, y - 0.003, z + h * 0.2, x + 0.035, y + 0.002, z + h * 0.2 + 0.024, "PapierJauni", k, 0.001, 0.05, 0.0004)
    mou(d, -0.42, 0.29, 0.25, 0.42, 0.31, 0.69, 0.004, V, 8, bosse=0.003, pas=0.12); pose_(o, d, TR(10.125, 1.9, 0))
    platine(o, 9.6, 1.77, 12, 2); q = Objet("q"); cahier(q, 10.56, 2.06, 0.7505, 0.2, 0.26, 0.026, 8, trio("LivreVert"), 3); cahier(q, 10.565, 2.065, 0.778, 0.18, 0.24, 0.02, -6, trio("LivreOcre"), 5); fusion(o, q)
    # Presse à fleurs : deux planchettes, sangle, une fleur qui sèche sur sa feuille
    d = Objet("d"); affiche(d, lambda w, a, h: (fondp(w, a, h, ("Papier", "PapierOmbre", "PhotoBlanc"), 3)), 0.19, 0.24, False); pose_(o, d, TR(10.385, 1.7, 0.751, 84) @ R3(90)); d = Objet("d"); fleur(d, (0.045, 0.0, 0.009), (0, 0, 1), 0.034, 7, trio("RoseSec"), "LivreOcre", 0.12); d.tube([(0.04, 0, 0.006), (-0.02, 0.006, 0.006), (-0.085, -0.004, 0.006)], 0.0024, "FeuilleOlive", 4); [feuille(d, (u, 0, 0.008), Vector((0.5, s, 0.02)), 0.045, 0.012, 0.15, OLIVE, k) for k, (u, s) in enumerate(((-0.01, 1), (-0.04, -1)))]; pose_(o, d, TR(10.385, 1.7, 0.751, 84))
    sur(o, lambda q: (tourne(q, [(0, 0.0004), (0, 0.036), (0.05, 0.038), (0.095, 0.035), (0.095, 0.029), (0.06, 0.028)], trio("BleuEmail"), 2, 0.03, 10), [tuyau(q, [(0.01 * math.cos(k), 0.01 * math.sin(k), 0.03), (0.024 * math.cos(k * 1.4), 0.024 * math.sin(k * 1.4), 0.16 + 0.012 * (k % 3))], 0.0045, trio(m), k, 6) for k, m in enumerate(("OrangeEmail", "PlastiqueNoir", "LivreRouge", "BoisClair"))]), TR(10.78, 2.12, 0.7505))
def meubleB(o):
    """Petit meuble de graines : douze tiroirs de bois, façade vers +X."""
    d = Objet("m"); F = veines(trio("BoisFonce"), 2, 3); mou(d, -0.19, -0.18, 0.05, 0.19, 0.19, 0.725, 0.008, F, 3, bosse=0.003, pas=0.1); mou(d, -0.2, -0.2, 0.72, 0.2, 0.2, 0.75, 0.007, veines(trio("BoisFonce"), 0, 6), 5, bosse=0.002, pas=0.08)
    for x in (-0.15, 0.15):
        for y in (-0.14, 0.15): sur(d, lambda q: tourne(q, [(0, 0.014), (0.055, 0.024), (0.056, 0.0004)], trio("BoisFonce"), 2, 0.04, 7), TR(x, y, 0))
    for i in range(3):
        for j in range(4): x, z = -0.118 + i * 0.118, 0.075 + j * 0.16; mou(d, x - 0.054, -0.195, z, x + 0.054, -0.17, z + 0.15, 0.005, veines(trio("BoisClair"), 0, i * 3 + j), i + j, bosse=0.002, pas=0.05); sur(d, lambda q: tourne(q, [(0, 0.006), (0.008, 0.012), (0.017, 0.009), (0.019, 0.0004)], trio("Laiton"), 1, 0.03, 7), TR(x, -0.195, z + 0.05) @ FACE); caisse(d, x - 0.03, -0.198, z + 0.09, x + 0.03, -0.192, z + 0.122, "PapierJauni", i + j, 0.001, 0.04, 0.0004)
    q = Objet("q"); boite_(q, 0, 0.27, 0.12, "RoseSec", 3, 0.0, 0.2); pose_(d, q, TR(0.02, 0.02, 0.751, 8)); pose_(o, d, TR(7.6, 1.6, 0) @ VERS_OUEST)
def tapisB(o):
    """Tapis tressé ovale, à plat."""
    M = ("RoseSec", "CremeEmail", "VertSauge", "RoseSec", "LivreOcre", "CremeEmail", "VertSauge", "RoseSec"); n = 34; N = len(M)
    def P(i, j): a = 2 * math.pi * (i % n) / n; k = max(0.0001, j / N) * (1 + 0.03 * perlin(Vector((math.cos(a) * 1.5, math.sin(a) * 1.5, 3)))); return Vector((8.52 + 0.6 * k * math.cos(a), 1.22 + 0.72 * k * math.sin(a), 0.0065 + 0.007 * (1 - (j == N)) + 0.002 * perlin(Vector((i * 0.9, j * 1.3, 1)))))
    grille(o, lambda i, j: P(i, N - j), n, N, lambda i, j, p: ton(p, trio(M[N - 1 - j]), 14, j), double=False)
def piece_b(o):
    coque(o, True); papierpeint(o); bureauB(o); meubleB(o); tapisB(o)
    d = Objet("d"); etageresB(d); pose_(o, d, TR(9.35, Y1 + 0.158, 0) @ VERS_SUD)
    aumurest(o, fleurdess(6, "RoseSec", "PhotoRose1"), 0.2, 0.27, 1.62, 1.5, 3, 2, "Laiton"); aumurest(o, croq_circuit, 0.25, 0.28, 1.95, 1.42, -4, 4, "NoteJaune"); aumurest(o, fleurdess(8, "LivreOcre", "NoteJaune"), 0.2, 0.27, 2.27, 1.53, 2, 7, "Laiton")
def commun(o, b): ordinateur(o); fer(o); carnetouvert(o); lampe(o, b)
def piece(o, b): (piece_b if b else piece_a)(o); commun(o, b)
