"""python plans.py A|B|C : vérifie puis dessine un plan de la galerie dans docs/propositions."""
import sys, os
sys.stdout.reconfigure(encoding='utf-8')
from moteur import *
ICI = os.path.dirname(os.path.abspath(__file__)); SORTIE = os.path.join(ICI, '../../../docs/propositions')
AL, BO, TE, PO, ES, CA, MZ = (172, 160, 134), (178, 142, 112), (128, 126, 108), (164, 98, 92), (112, 120, 140), (160, 134, 112), (146, 150, 164)
B = BAS; H = 2.0
def P_(x, z, n='sol', **k): return (n, x, z, k)
def M_(x, z, **k): return P_(x, z, 'mezz', **k)

def A():
    s, m = Etage(26, 14), Etage(26, 14, (0, 7.6, 26, 14))
    s.pieces = [('Grande allée', 0, 4.5, 26, 9, AL, (20.6, 7.1)), ('Fleuriste', 0, 0, 6.5, 4.5, BO, (3.2, .6)), ('Café', 6.5, 0, 13, 4.5, CA, (8, .6)), ('Jouets', 13, 0, 19.5, 4.5, BO, (17.9, .6)), ('Livraisons', 19.5, 0, 26, 4.5, TE, (24.6, 3.6)),
        ('Vêtements', 0, 9, 6, 14, BO, (3, 12.3)), ('Escalier 1', 6, 9, 9, 14, ES, (7.5, 10.6)), ('Local technique', 9, 9, 17, 14, TE, (11.1, 12.2)), ('Librairie', 17, 9, 22, 14, BO, (19.5, 12.3)), ('Escalier 2', 22, 9, 26, 14, ES, (24.2, 10.6))]
    s.mur(0, 4.5, 26, 4.5, (2.5, 3.9), (9, 10.4), (15.5, 16.9), (22.2, 23.5)); s.mur(0, 9, 26, 9, (2.2, 3.6), (6.8, 8.2), (10, 11.2), (14.6, 15.8), (18.8, 20.2), (23.4, 24.6))
    s.mur(6.5, 0, 6.5, 4.5); s.mur(13, 0, 13, 4.5, (1.4, 2.6)); s.mur(19.5, 0, 19.5, 4.5, (1.4, 2.6))
    for x in (6, 9, 17, 22): s.mur(x, 9, x, 14)
    s.portes = [(0, 5.4, 0, 6.8, 'entree'), (22, 0, 23.4, 0, 'entree'), (23.4, 9, 24.6, 9, 'reseau')]
    s.meubles = [(5.6, 6.1, 2.4, .7, B, 'cache'), (12.2, 6.1, 2.4, .7, B, 'cache'), (18.9, 6.1, 2.4, .7, B, 'cache'),
        (8.6, 2.6, 2.2, .8, B, 'cache'), (15.6, 2.9, 2.0, .8, B, 'cache'), (13.2, 11.2, 1.8, .7, B, 'cache'), (21.6, 3.2, 1.6, .8, B, 'cache'), (2.9, 2.4, 1.8, 1, B, 'cache'), (3, 10.8, 2, .8, B, 'cache'), (19.6, 10.8, 2, .8, B, 'cache'),
        (13, 13.65, 1.2, .6, 1.8, 'elec'), (25.6, 1.6, .6, 1.1, 1.8, 'pirate'), (25.6, 6.6, .6, 1.1, 1.8, 'pirate'), (.5, 13.4, .7, .7, 1, 'pirate'), (12.4, 3.6, .8, 1.4, .9, 'table'), (18.7, 3.4, 1, 1.4, .9, 'table')]
    s.signes = [(12.4, 3.7, 'code'), (18.7, 3.5, 'badge')]; s.escaliers = [(6.2, 11.3, 8.8, 13.8), (22.4, 11.3, 25.4, 13.8)]
    s.gardes = [dict(pts=[(2.6, 7.7), (23.4, 7.7)], arrets=[(2.6, 7.7), (23.4, 7.7)], ici=(12.9, 7.7), cap=90)]
    s.cams = [dict(nom='CAM-01', pos=(6.3, 8.75), dirs=(135, 215))]
    s.caches = [(5.6, 5.35), (12.2, 5.35), (18.9, 5.35), (8.6, 1.8), (15.6, 2.1), (13.2, 12), (21.6, 2.4)]
    s.etiquettes = [(1.4, 6.1, 'Entrée', 'o'), (22.7, .5, 'Service', 'o'), (13.9, 7.2, 'Garde', 'b'), (5, 8.45, 'CAM-01', 'w'), (12.1, 2.6, 'Code', 'j'), (18.6, 2.4, 'Badge', 'w'), (13.0, 13.1, 'Armoire électrique', 'j'), (24.3, 1.3, 'Armoire réseau', 'v'), (24.5, 5.7, 'Distributeur', 'v'), (1.5, 13.4, 'Radio', 'v'), (24, 9.45, 'P-03', 'v')]
    m.pieces = [('Vide sur l’allée', 0, 7.6, 26, 9, AL, None), ('Coursive', 0, 9, 26, 11.2, MZ, (4, 10.1)), ('Bureau du chef', 0, 11.2, 6, 14, CA, (3, 13.3)), ('Escalier 1', 6, 11.2, 9, 14, ES, None), ('Réserve', 9, 11.2, 12, 14, TE, (10.5, 12.6)), ('Poste de sécurité', 12, 11.2, 22, 14, PO, (15.2, 13.2)), ('Escalier 2', 22, 11.2, 26, 14, ES, None)]
    m.vides = [(0, 7.6, 26, 9)]; m.mur(0, 11.2, 26, 11.2, (2.4, 3.6), (6.3, 8.7), (16, 17.2), (22.6, 25.4))
    for x in (6, 9, 12, 22): m.mur(x, 11.2, x, 14)
    m.portes = [(16, 11.2, 17.2, 11.2, 'code')]; m.escaliers = s.escaliers
    m.meubles = [(20.9, 13.3, 1.4, .8, 1.8, 'pirate'), (1, 13, 1.2, .8, .9, 'pirate'), (10.4, 9.75, 1.6, .6, B, 'cache'), (20.8, 9.75, 1.6, .6, B, 'cache')]
    m.cams = [dict(nom='CAM-02', pos=(13.2, 11), dirs=(95, 130))]
    m.caches = [(10.4, 10.6), (22.2, 10.6)]
    m.etiquettes = [(13.2, 10.4, 'CAM-02', 'w'), (19.2, 13.3, 'Clé à copier', 'v'), (16.6, 11.75, 'P-02', 'r'), (1.1, 12.2, 'PC', 'v'), (13, 8.2, 'Vide sur l’allée', 'n')]
    t = [dict(nom='Chemin du courant', pts=[P_(.7, 6.1), P_(5.6, 5.35), P_(9.7, 4), P_(11.5, 3.6), P_(15.6, 2.1), P_(17.8, 3.4), P_(18.9, 5.35), P_(13.2, 12), P_(12.6, 12.9), P_(7.5, 10, sans=['CAM-01']), M_(7.5, 10.7), M_(16.6, 10.7, sans=['CAM-02']), M_(20.7, 12.4)]),
         dict(nom='Chemin du réseau', pts=[P_(22.7, .7), P_(24.9, 1.9), P_(21.6, 2.4), P_(15.6, 2.1), P_(11.5, 3.6), P_(21.6, 2.4), P_(22.8, 4), P_(24, 10.3), M_(24, 10.7), M_(16.6, 10.7, sans=['CAM-02']), M_(20.7, 12.4)])]
    c = dict(armoire=('sol', 13, 12.9), cache=None, route=[('sol', 12.6, 12.9), ('sol', 7.5, 10), ('mezz', 7.5, 10.7), ('mezz', 16.6, 10.7)])
    return 'La grande allée', '1 garde, 2 caméras, une longue allée droite', dict(sol=s, mezz=m), t, ['Garde : aller-retour dans l’allée. Tu avances de vitrine en vitrine, dans son dos', 'Courant : code au café, badge aux jouets, coupure, puis escalier 1', 'Réseau : arrière-boutiques et escalier 2, sans croiser l’allée sauf une fois'], c, False

def B_():
    s, m = Etage(24, 17), Etage(24, 17)
    s.pieces = [('La place', 6, 5, 18, 12, AL, (12, 11.4)), ('Fleuriste', 0, 0, 9, 5, BO, (1.6, .7)), ('Hall', 9, 0, 14, 5, AL, (11.5, 2.6)), ('Café', 14, 0, 19, 5, CA, (15, .7)), ('Escalier 2', 19, 0, 24, 5, ES, (22.4, .6)), ('Jouets', 0, 5, 6, 12, BO, (1.3, 6)), ('Local technique', 18, 5, 24, 12, TE, (21, 11.3)),
        ('Escalier 1', 0, 12, 5, 17, ES, (3.7, 16.4)), ('Librairie', 5, 12, 13, 17, BO, (6.5, 16.3)), ('Livraisons', 13, 12, 24, 17, TE, (18.5, 16.3))]
    s.mur(0, 5, 24, 5, (6.7, 8.1), (9.8, 13.2), (15.4, 16.8), (21, 22.2)); s.mur(0, 12, 24, 12, (2, 3.2), (8, 9.4), (14.6, 16)); s.mur(6, 5, 6, 12, (7.9, 9.3)); s.mur(18, 5, 18, 12, (9.2, 10.4))
    s.mur(9, 0, 9, 5, (1.4, 2.6)); s.mur(14, 0, 14, 5, (1.4, 2.6)); s.mur(19, 0, 19, 5, (3.2, 4.4)); s.mur(5, 12, 5, 17); s.mur(13, 12, 13, 17, (14.4, 15.6))
    s.portes = [(10.6, 0, 12.4, 0, 'entree'), (24, 13.8, 24, 15.2, 'entree')]
    s.meubles = [(12, 8.5, 3, 2.2, 2.4, 'haut'), (3.6, 3, 2.2, .9, B, 'cache'), (16.8, 3.4, 2.0, .8, B, 'cache'), (4.3, 8.6, .8, 2.2, B, 'cache'), (20.2, 8.7, .8, 2, B, 'cache'), (8.7, 13.6, 2.2, .8, B, 'cache'), (15.3, 13.6, 2.2, .8, B, 'cache'),
        (23.6, 8.2, .6, 1.2, 1.8, 'elec'), (12.5, 16.5, .7, .7, 1.8, 'pirate'), (18.6, .6, .7, .9, 1.8, 'pirate'), (.5, 10.8, .7, .8, 1, 'pirate'), (1, 3.6, 1, 1.6, .9, 'table')]
    s.signes = [(1, 3.6, 'badge')]; s.escaliers = [(.3, 14.2, 2.8, 16.8), (19.6, .3, 21.4, 2.9)]
    s.gardes = [dict(pts=[(8, 6.4), (8, 10.4), (16, 10.4), (16, 6.4)], boucle=1, arrets=[(8, 10.4), (16, 6.4)], ici=(8, 8.4), cap=0)]
    s.caches = [(3.6, 2.1), (16.8, 2.5), (3.4, 8.6), (21.1, 8.7), (8.7, 14.5), (15.3, 14.5)]
    s.etiquettes = [(11.5, .55, 'Entrée', 'o'), (23, 14.5, 'Service', 'o'), (12, 8.5, 'Kiosque', 'n'), (8.9, 8.9, 'Garde 1', 'b'), (1.9, 4.4, 'Badge', 'w'), (22.4, 7.1, 'Armoire électrique', 'j'), (11.1, 16.0, 'Armoire réseau', 'v'), (17.6, 1.4, 'Distributeur', 'v'), (1.6, 10.8, 'Radio', 'v')]
    m.pieces = [('Coursive nord', 0, 12, 24, 14, MZ, (3.7, 12.6)), ('Escalier 1', 0, 14, 7, 17, ES, None), ('Poste de sécurité', 7, 14, 17, 17, PO, (9.3, 16.2)), ('Réserve', 17, 14, 24, 17, TE, (20.5, 15.6)), ('Galerie ouest', 0, 5, 6, 12, MZ, (2.9, 6.3)), ('', 6, 5, 18, 12, MZ, None), ('Coursive est', 18, 5, 20, 12, MZ, None), ('Bureau du chef', 20, 5, 24, 12, CA, (22, 11.3)), ('Terrasse', 0, 0, 24, 5, MZ, (11, 2.5))]
    m.vides = [(6, 5, 18, 12)]; m.mur(7, 14, 24, 14, (11.4, 12.6)); m.mur(7, 14, 7, 17); m.mur(17, 14, 17, 17); m.mur(20, 5, 20, 12, (7.4, 8.6)); m.mur(20, 5, 24, 5); m.mur(20, 12, 24, 12); m.escaliers = s.escaliers
    m.portes = [(11.4, 14, 12.6, 14, 'code')]
    m.meubles = [(16, 16.3, 1.2, .8, 1.8, 'pirate'), (23.3, 9.6, .8, 1.6, .9, 'pirate'), (21.6, 9.4, .8, 1.8, B, 'cache'), (6.4, 13.2, .7, 1.3, B, 'cache'), (17.6, 3.6, .8, 2, B, 'cache')]
    m.signes = [(23.3, 9.9, 'code')]
    m.gardes = [dict(pts=[(19, 5.6), (19, 13), (10, 13)], arrets=[(19, 5.6), (10, 13)], ici=(15.5, 13), cap=270)]
    m.cams = [dict(nom='CAM-01', pos=(16.7, 13.8), dirs=(262, 235))]
    m.caches = [(5.6, 13.4), (22.5, 9.4), (16.8, 3.6)]
    m.etiquettes = [(16.8, 12.6, 'Garde 2', 'b'), (18, 13.7, 'CAM-01', 'w'), (12, 14.5, 'P-02', 'r'), (14.6, 16.3, 'Clé à copier', 'v'), (22.6, 8.2, 'Code et PC', 'j'), (12, 8.5, 'Vide sur la place', 'n')]
    t = [dict(nom='Chemin du courant', pts=[P_(11.5, 1), P_(3.6, 2.1), P_(1.9, 2.6), P_(3.6, 2.1), P_(11.5, 1.8), P_(16.8, 2.5), P_(22.3, 3.4), M_(22.3, 3.4), M_(16.8, 3.6), M_(22.5, 9.4), M_(16.8, 3.6), M_(22.3, 3.4), P_(22.3, 3.4), P_(22.9, 8.2), P_(22.3, 3.4), M_(22.3, 3.4), M_(12, 13.4, sans=['CAM-01']), M_(15.8, 15.4)]),
         dict(nom='Chemin du réseau', pts=[P_(23.3, 14.5), P_(15.3, 14.5), P_(11.8, 16), P_(8.7, 14.5), P_(3.4, 8.6), P_(3.6, 13.4), M_(3.4, 14), M_(5.6, 13.4), M_(22.5, 9.4), M_(12, 13.4, sans=['CAM-01']), M_(15.8, 15.4)])]
    c = dict(armoire=('sol', 22.9, 8.2), cache=None, route=[('sol', 22.7, 7.4), ('sol', 22.3, 3.4), ('mezz', 22.3, 3.4), ('mezz', 12, 13.4)])
    return 'La place', '2 gardes, 1 caméra, une place carrée et deux escaliers opposés', dict(sol=s, mezz=m), t, ['Garde 1 tourne autour du kiosque : le kiosque te cache, tu tournes avec lui', 'Garde 2 surveille l’étage : le code est à un bout, la clé à l’autre', 'Courant : l’armoire est sous le bureau du chef. Réseau : par la librairie'], c, True

def C():
    s, m = Etage(26, 15), Etage(26, 15, (0, 3.2, 26, 10))
    s.pieces = [('Allée des vitrines', 0, 0, 26, 4.5, AL, (20.4, 3.9)), ('Fleuriste', 0, 4.5, 5.5, 10, BO, (1.6, 9.3)), ('Jouets', 5.5, 4.5, 11, 10, BO, (6.8, 5.3)), ('Escalier 1', 11, 4.5, 14, 10, ES, (12.5, 9.6)), ('Librairie', 14, 4.5, 19.5, 10, BO, (15.3, 9.3)), ('Escalier 2', 19.5, 4.5, 22.5, 10, ES, (21, 5.5)), ('Café', 22.5, 4.5, 26, 10, CA, (24.9, 5.3)),
        ('Couloir de service', 0, 10, 26, 12.2, TE, (3.6, 10.6)), ('Livraisons', 0, 12.2, 5, 15, TE, (3.6, 14.4)), ('Local technique', 5, 12.2, 12, 15, TE, (6.5, 14.4)), ('Vestiaire', 12, 12.2, 19, 15, CA, (13.2, 14.4)), ('Poste de sécurité', 19, 12.2, 26, 15, PO, (20.9, 14.3))]
    s.mur(0, 4.5, 26, 4.5, (2, 3.4), (11.8, 13.2), (15.6, 17), (23.3, 24.6)); s.mur(0, 10, 26, 10, (8, 9.2), (17.6, 18.8), (20.4, 21.6), (24.2, 25.4)); s.mur(0, 12.2, 26, 12.2, (2, 3.4), (5.6, 6.8), (10.2, 11.4), (15, 16.2), (22.4, 23.6))
    s.mur(5.5, 4.5, 5.5, 10, (6.6, 7.8))
    for x in (11, 14, 19.5, 22.5): s.mur(x, 4.5, x, 10)
    for x in (5, 12, 19): s.mur(x, 12.2, x, 15)
    s.portes = [(0, .7, 0, 2.1, 'entree'), (0, 13, 0, 14.4, 'entree'), (22.4, 12.2, 23.6, 12.2, 'code')]
    s.meubles = [(5.4, 1.7, 2.4, .7, B, 'cache'), (10.4, 1.7, 2.4, .7, B, 'cache'), (15.4, 1.7, 2.4, .7, B, 'cache'), (20.6, 1.7, 2.4, .7, B, 'cache'), (2.9, 6.4, 2, .8, B, 'cache'), (8.4, 8.2, 2.2, .8, B, 'cache'), (18.5, 8.4, 1.7, .8, B, 'cache'), (24.7, 8, 1.7, .8, B, 'cache'), (24.2, 6.2, 2, .7, B, 'cache'), (17.1, 5.75, .5, 1.7, 2, 'haut'),
        (2.4, 13.8, 1.8, .6, B, 'cache'), (8.5, 13.1, 2.2, .7, B, 'cache'), (15.4, 13.7, 1.8, .6, B, 'cache'),
        (9, 14.65, 1.2, .6, 1.8, 'elec'), (25.5, 13.6, .8, 1.4, 1.8, 'pirate'), (25.6, 2, .6, 1, 1.8, 'pirate'), (.5, 11.1, .6, .7, 1, 'pirate'), (18.4, 14.2, .8, 1, .9, 'table'), (15, 7, 1.2, 1, .9, 'table'), (10.5, 5.2, .7, .9, 1.8, 'pirate')]
    s.signes = [(18.4, 14.2, 'badge'), (15, 7, 'code')]; s.escaliers = [(11.2, 6.6, 13.8, 9.1), (19.7, 6.6, 22.3, 9)]
    s.gardes = [dict(pts=[(2.6, 3.4), (23.6, 3.4)], arrets=[(2.6, 3.4), (23.6, 3.4)], ici=(9, 3.4), cap=90), dict(pts=[(1.8, 11.1), (24.6, 11.1)], arrets=[(1.8, 11.1), (24.6, 11.1)], ici=(18, 11.1), cap=270)]
    s.caches = [(5.4, .9), (10.4, .9), (15.4, .9), (20.6, .9), (2.9, 7.3), (8.4, 7.3), (18.4, 7.4), (24.6, 7.1), (2.4, 14.5), (8.4, 13.9), (15.4, 14.4)]
    s.etiquettes = [(1.3, 1.4, 'Entrée', 'o'), (1.0, 13.7, 'Service', 'o'), (9, 2.8, 'Garde 1', 'b'), (18.2, 11.75, 'Garde 2', 'b'), (17.4, 14.6, 'Badge', 'w'), (15, 6.2, 'Code', 'j'), (10.6, 14.0, 'Armoire électrique', 'j'), (9.2, 5.3, 'Armoire réseau', 'v'), (24.2, 13.6, 'Clé à copier', 'v'), (24.3, 1.2, 'Distributeur', 'v'), (1.5, 11.5, 'Radio', 'v'), (23, 12.7, 'P-02', 'r')]
    m.pieces = [('', 0, 3.2, 26, 4.5, AL, None), ('Coursive', 0, 4.5, 26, 6.5, MZ, (3, 5.9)), ('Bureau du chef', 0, 6.5, 11, 10, CA, (2, 9.3)), ('Escalier 1', 11, 6.5, 14, 10, ES, None), ('Réserve', 14, 6.5, 19.5, 10, TE, (16.7, 8.4)), ('Escalier 2', 19.5, 6.5, 22.5, 10, ES, None), ('Terrasse', 22.5, 4.5, 26, 10, MZ, (24.3, 8.6))]
    m.vides = [(0, 3.2, 26, 4.5)]; m.mur(0, 6.5, 19.5, 6.5, (8.4, 9.6), (11.3, 13.7)); m.mur(11, 6.5, 11, 10); m.mur(14, 6.5, 14, 10); m.mur(19.5, 6.5, 19.5, 10); m.mur(22.5, 6.5, 22.5, 10); m.escaliers = s.escaliers
    m.meubles = [(5.4, 9.4, 2, .8, .9, 'pirate'), (15, 5.1, 1.4, .6, B, 'cache')]
    m.cams = [dict(nom='CAM-01', pos=(19.2, 6.3), dirs=(262, 235))]
    m.caches = [(9.9, 7.6)]
    m.etiquettes = [(18.6, 5.75, 'CAM-01', 'w'), (5.4, 8.6, 'PC : prise réseau', 'v'), (13, 3.8, 'Vide sur l’allée', 'n')]
    t = [dict(nom='Chemin du courant', pts=[P_(.7, 13.7), P_(2.4, 14.5), P_(8.4, 7.3), P_(8.4, 13.9), P_(15.4, 14.4), P_(17.6, 13.6), P_(15.4, 14.4), P_(18.4, 7.4), P_(15, 7.9), P_(18.4, 7.4), P_(8.4, 13.9), P_(23, 11.7), P_(24.7, 13.6)]),
         dict(nom='Chemin du haut', pts=[P_(.7, 1.4), P_(5.4, .9), P_(10.4, .9), P_(15.4, .9), P_(15, 7.9), P_(18.4, 7.4), P_(12.5, 5.6), M_(12.5, 5.6), M_(9.9, 7.6), M_(5.4, 8.6), M_(9.9, 7.6), M_(21, 5.6, sans=['CAM-01']), P_(21, 9.5), P_(23, 11.7), P_(24.7, 13.6)])]
    c = dict(armoire=('sol', 9, 13.9), garde=1, cache=None, route=[('sol', 8.4, 13.9), ('sol', 23, 11.7)])
    return 'Les coulisses', '2 gardes, 1 caméra, une allée devant et un couloir derrière', dict(sol=s, mezz=m), t, ['Un garde devant, un garde derrière : tu passes de l’un à l’autre par les boutiques', 'Courant : par le couloir. Badge au vestiaire, coupure, puis poste de sécurité', 'Haut : par la coursive. Tu redescends juste devant le poste'], c, False

n = sys.argv[1]; titre, sous, et, tr, notes, c, cote = {'A': A, 'B': B_, 'C': C}[n]()
verifier(titre, et, tr, c)
planche(os.path.join(SORTIE, f'galerie-plan-{n}.png'), f'Plan {n} : {titre}', sous, et, tr, notes, cote)
