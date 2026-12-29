"""Le vrai tampon d'Hélène, A et B, sur sa commode. Repère : devant = -Y, posé en z = 0."""
from fleur import *
VIOLET = (ENCRE, ENCRE + "Omb", ENCRE + "Clr")
CAOUT = trio("OrangeSombre")
def corps(d, prof, g):
    """Tampon debout : semelle de caoutchouc en bas, bois tourné au-dessus."""
    tourne(d, [(0, .0004), (0, .0165), (.004, .0168)], CAOUT, g, .015, 14)
    tourne(d, prof, trio("BoisFonce"), g + 1, .035, 14)
def boite(d, r, h, g):
    """Boîte d'encre ronde, ouverte."""
    tourne(d, [(0, .0004), (0, r - .001), (.002, r), (h, r), (h + .001, r - .002), (h - .003, r - .003)], trio("Etain"), g, .012, 18)
    tourne(d, [(h - .004, r - .003), (h - .0025, r * .6), (h - .003, .0004)], VIOLET, g + 2, .03, 14, 30)
def objet_a(o):
    # Debout : poignée en forme de poire, à côté de sa boîte ronde et d'un papier d'essai
    corps(o, [(.004, .0195), (.011, .0205), (.016, .0185), (.021, .0095), (.03, .0072), (.041, .0098), (.053, .0162), (.064, .0185), (.074, .0155), (.08, .008), (.082, .0004)], 2)
    sur(o, lambda q: boite(q, .031, .015, 4), TR(-.068, .02, 0))
    sur(o, lambda q: tourne(q, [(0, .0004), (0, .032), (.011, .033), (.011, .031), (.002, .03), (.002, .0004)], trio("Etain"), 7, .012, 18), TR(-.107, -.012, .0238) @ R3(-24, "Y") @ R3(180, "X"))
    def essai(q):
        mou(q, -.046, -.034, 0, .046, .034, .0012, .0004, ("Papier", "PapierOmbre", "PhotoBlanc"), 5, bosse=.0002, pas=.03)
        for x, y, t, g in ((-.022, .008, -12, 2), (.021, -.008, 9, 6)): tampon(q, 1, lambda u, v: Vector((x + u, y + v, .0018)), TAILLE, t, g)
    sur(o, essai, TR(.022, -.072, 0, -8))
def objet_b(o):
    # Couché contre sa boîte : gros bouchon de bois taillé au couteau, la tulipe gravée se voit
    def boitier(q):
        mou(q, -.05, -.034, 0, .05, .034, .02, .003, trio("BleuEmail"), 3, bosse=.0006, pas=.03); mou(q, -.043, -.027, .0185, .043, .027, .0212, .001, VIOLET, 5, bosse=.0006, pas=.016)
        sur(q, lambda w: mou(w, -.05, 0, 0, .05, .068, .004, .0015, trio("BleuEmail"), 6, bosse=.0005, pas=.03), TR(0, .034, .0165) @ R3(76, "X"))
    sur(o, boitier, TR(-.03, .03, 0, 6))
    def bloc(q):
        tourne(q, [(0, .0004), (0, .0185), (.006, .019)], CAOUT, 2, .012, 16)
        tourne(q, [(.006, .0004), (.006, .0205), (.014, .021), (.03, .0175), (.05, .019), (.066, .0185), (.071, .014), (.071, .0004)], ("LiegeClair", "CartonClair", "LiegeClair"), 6, .05, 9)
        tuyau(q, [(.0205 * math.cos(k * math.pi / 7), .0205 * math.sin(k * math.pi / 7), .0265) for k in range(14)], .0022, trio("FilRouge"), 3, 5, ferme=True)
        tampon(q, 1, lambda u, v: Vector((-u, v, -.0007)), TAILLE, 0, 40)
    # Couché, la face vers l'avant, le corps vers l'arrière à droite
    M = TR(.03, -.062, .0212, -38) @ R3(-93, "X") @ R3(180)
    sur(o, bloc, M)
