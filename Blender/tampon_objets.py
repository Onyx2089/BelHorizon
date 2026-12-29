"""Le vrai tampon d'Hélène, en liège, couché devant sa boîte d'encre ouverte. Repère : devant = -Y, posé en z = 0."""
from atelier_objets import *
from tampon_helene import ENCRE, encrer


def boite_encre(o):
    def boitier(q):
        mou(q, -0.05, -0.034, 0, 0.05, 0.034, 0.02, 0.003, trio("BleuEmail"), 3, bosse=0.0006, pas=0.03); mou(q, -0.043, -0.027, 0.0185, 0.043, 0.027, 0.0212, 0.001, trio(ENCRE), 5, bosse=0.0006, pas=0.016)
        sur(q, lambda w: mou(w, -0.05, 0, 0, 0.05, 0.068, 0.004, 0.0015, trio("BleuEmail"), 6, bosse=0.0005, pas=0.03), TR(0, 0.034, 0.0165) @ R3(76, "X"))
    sur(o, boitier, TR(-0.03, 0.03, 0, 6))
def tampon_liege(o):
    """Bouchon de liège, ficelle rouge, semelle de caoutchouc. Le joueur le prend pour le regarder."""
    def bloc(q):
        tourne(q, [(0, 0.0004), (0, 0.0185), (0.006, 0.019)], trio("OrangeSombre"), 2, 0.012, 16)
        tourne(q, [(0.006, 0.0004), (0.006, 0.0205), (0.014, 0.021), (0.03, 0.0175), (0.05, 0.019), (0.066, 0.0185), (0.071, 0.014), (0.071, 0.0004)], ("LiegeClair", "CartonClair", "LiegeClair"), 6, 0.05, 9)
        tuyau(q, [(0.0205 * math.cos(k * math.pi / 7), 0.0205 * math.sin(k * math.pi / 7), 0.0265) for k in range(14)], 0.0022, trio("FilRouge"), 3, 5, ferme=True)
        encrer(q, lambda u, v: Vector((-u, v, -0.0007)), g=40)
    sur(o, bloc, TR(0.03, -0.062, 0.0212, -38) @ R3(-93, "X") @ R3(180))
