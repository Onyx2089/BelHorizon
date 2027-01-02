"""Galerie marchande (mission 2) : tout le rez-de-chaussée, choix d'Arthur, et une esquisse de l'étage.
Les dessins sont dans propositions/. X et Y sont le X et le Z du plan « La place ».
GalerieMarche ne se voit pas : c'est ce que touche Elias (sol penché, meubles, murs, rampes des colimaçons, étage).
Lancer : blender -b --factory-startup -P Blender/galerie.py"""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [ICI] + [os.path.join(ICI, "propositions", d) for d in ("fleuriste", "place", "hall", "cafe", "jouets", "librairie", "livraisons", "technique", "escaliers")]
sys.dont_write_bytecode = True
import numpy as np
import fleuriste as f
from fleuriste import *
import place as p, hall, cafe, jouets, librairie, livraisons, technique, escaliers as e

CONNUES = {l.split("=")[0].strip() for l in open(os.path.join(SORTIE, "couleurs.txt"), encoding="utf-8") if "=" in l and l[0] != "#"}
def couleur_de(n):
    """Une couleur absente de couleurs.txt : on dit la ligne à y ajouter. Omb et Clr viennent de la couleur de base."""
    if n not in matieres: m = couleur_de(n[:-3]).copy(); m.name = n; k = {"Omb": .8, "Clr": 1.2}[n[-3:]]; matieres[n] = m; q = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs; q["Base Color"].default_value = (*[min(1, c * k) for c in q["Base Color"].default_value[:3]], 1)
    if n not in CONNUES:
        q = next(x for x in matieres[n].node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs; h = "".join("%02x" % round(255 * (c * 12.92 if c <= .0031308 else 1.055 * c ** (1 / 2.4) - .055)) for c in q["Base Color"].default_value[:3])
        print(f"COULEUR {n} = #{h} ; {round(1 - q['Roughness'].default_value, 2)} ; 0"); CONNUES.add(n)
    return matieres[n]

# ---------- Ce qui arrête Elias, lu dans les dessins ----------
PAS, X0, Y0 = .1, -.05, -.05; NX, NY = 242, 172
def hauteur(x, y): return -.85 * np.maximum(0, (14.7 - np.maximum(1.8, np.hypot(12 - x, 8.5 - y))) / 10.1) ** 1.3
def carte(o):
    """Pour chaque carré de 10 cm : le haut de ce qui gêne un homme debout, ou rien."""
    o.bm.verts.ensure_lookup_table(); T = np.array([[l.vert.co[:] for l in t] for t in o.bm.calc_loop_triangles()]); H = np.full((NX, NY), -9.0)
    n = np.ceil(np.maximum.reduce([np.linalg.norm(T[:, a] - T[:, b], axis=1) for a, b in ((0, 1), (1, 2), (2, 0))]) / .05).astype(int).clip(1, 400)
    for k in np.unique(n):
        t = T[n == k]; i, j = [g.ravel() for g in np.meshgrid(np.arange(k + 1), np.arange(k + 1))]; q = i + j <= k; a, b = (i[q] / k)[None, :, None], (j[q] / k)[None, :, None]
        for u in np.array_split(t, max(1, len(t) * a.size // 2000000)):
            P_ = (u[:, None, 0] * (1 - a - b) + u[:, None, 1] * a + u[:, None, 2] * b).reshape(-1, 3); h = P_[:, 2] - hauteur(P_[:, 0], P_[:, 1]); P_ = P_[(h > .3) & (h < 1.75)]
            x, y = ((P_[:, 0] - X0) / PAS).astype(int), ((P_[:, 1] - Y0) / PAS).astype(int); d = (x >= 0) & (x < NX) & (y >= 0) & (y < NY); np.maximum.at(H, (x[d], y[d]), P_[d, 2])
    return H
def pieces_de(H):
    """Les carrés de même hauteur, réunis en rectangles. Ce qui dépasse 1,5 m monte jusqu'au plafond."""
    X, Y = np.meshgrid(X0 + PAS * (np.arange(NX) + .5), Y0 + PAS * (np.arange(NY) + .5), indexing="ij"); Q = np.where(H < -8, -99, np.where(H - hauteur(X, Y) > 1.5, 27, np.ceil(H * 10))).astype(int); L = []
    for i in range(NX):
        for j in range(NY):
            q = Q[i, j]
            if q == -99: continue
            b = j
            while b + 1 < NY and Q[i, b + 1] == q: b += 1
            a = i
            while a + 1 < NX and (Q[a + 1, j:b + 1] == q).all(): a += 1
            Q[i:a + 1, j:b + 1] = -99; L.append((X0 + i * PAS, Y0 + j * PAS, -2, X0 + (a + 1) * PAS, Y0 + (b + 1) * PAS, q / 10))
    return L

TOUT, MARCHE = np.full((NX, NY), -9.0), np.full((NX, NY), -9.0)
def fini(nom, *dessins, marche=False):
    o = Objet(nom)
    for d in dessins: d(o)
    for m in o.mats: couleur_de(m)
    H = carte(o); np.maximum(TOUT, H, out=TOUT)
    if marche: np.maximum(MARCHE, H, out=MARCHE)
    o.fini(); sys.stdout.flush()

# Le sol de la boutique et de la place reste à part.
sols, nappe = [], f.nappe_
f.nappe_ = lambda o, *a, **k: sols.append((a, k))
fini("GalerieBoutique", lambda o: piece(o, True))
def meubles(o):
    garde = f.piece, f.porte
    f.piece = f.porte = lambda *a: None
    boutique(o, True)
    f.piece, f.porte = garde
fini("GalerieFleurs", meubles)
sol_boutique = sols[:]; f.nappe_ = nappe
FAITS = ((0, 15.4), (1, 8), (1, 14.6), (2, 7.9), (3, 9.2))
fini("GaleriePlace", lambda o: p.la_place(o, False, sol=False, hall=True, faits=FAITS, tremie=e.tremie(None)))
def sol(o):
    for a, k in sol_boutique: nappe(o, *a, **k)
# Deux sols : chacun a les lampes de sa pièce.
fini("GalerieSolBoutique", sol)
fini("GalerieSol", p.sol_ronds)
# La porte de la boutique est ouverte dans le hall : ce sont ses lampes qui l'éclairent.
fini("GalerieHall", lambda o: hall.le_hall(o, False, True), hall.porte_boutique, marche=True)
fini("GalerieCafe", lambda o: cafe.le_cafe(o, True, False), marche=True)
fini("GalerieJouets", lambda o: jouets.le_jouets(o, True, False), marche=True)
fini("GalerieLibrairie", lambda o: librairie.le_libraire(o, False, False), marche=True)
fini("GalerieLivraisons", lambda o: livraisons.les_livraisons(o, True), marche=True)
fini("GalerieTechnique", lambda o: technique.le_local(o, None, False), marche=True)
for n in (1, 2): fini(f"GalerieEscalier{n}", lambda o: e.un_escalier(o, None, n, False), marche=True)

# ---------- La marche ----------
E_ = p.ETAGE; m_ = "VilleSol"
def plein(o, P8):
    """Bloc convexe : quatre points du bas, quatre du haut, dans le même ordre."""
    b = bmesh.new(); v = [b.verts.new(q) for q in P8]
    for F in ((0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)): b.faces.new([v[i] for i in F])
    bmesh.ops.recalc_face_normals(b, faces=b.faces); o._ajoute(b, m_)
def rampe(o, n):
    """Le colimaçon : une pente en hélice, pleine dessous tant qu'on n'y tient pas debout, une rampe dehors, le poteau dedans."""
    c = e.cage(n); L = lambda u, v, z: Vector((c.x + u, c.y + c.s * v, z)); U, V, R = e.UC, e.VC, e.RC; t0, t1 = math.radians(45), math.radians(450)
    q = lambda r, t, z: L(U + r * math.cos(t), V + r * math.sin(t), z); zf = min(s(*q(r, t0, 0).xy) for r in (.4, R)); h = (E_ - zf) / 17; dt = (t1 - t0) / 16; Z = lambda t: zf + h * (1 + (t - t0) / dt); K = 34; A = [t0 - dt + (t1 - t0 + dt) * i / K for i in range(K + 1)]
    for a, b in zip(A, A[1:]):
        bas = lambda t: -1 if Z(b) - .2 < zf + 1.95 else Z(t) - .1
        plein(o, [q(.12, a, bas(a)), q(1.2, a, bas(a)), q(1.2, b, bas(b)), q(.12, b, bas(b)), q(.12, a, Z(a)), q(1.2, a, Z(a)), q(1.2, b, Z(b)), q(.12, b, Z(b))])
        if a >= t0 - .01: plein(o, [q(1.1, a, bas(a)), q(1.2, a, bas(a)), q(1.2, b, bas(b)), q(1.1, b, bas(b)), q(1.1, a, Z(a) + 1), q(1.2, a, Z(a) + 1), q(1.2, b, Z(b) + 1), q(1.1, b, Z(b) + 1)])
    for i in range(4): t = math.pi * i / 2; plein(o, [q(r, t + w, z) for z in (-1, 4) for r, w in ((.001, 0), (.2, 0), (.2, math.pi / 4), (.2, math.pi / 2))])
    def bloc(u1, v1, z1, u2, v2, z2): a, b = L(u1, v1, 0), L(u2, v2, 0); o.boite(min(a.x, b.x), min(a.y, b.y), z1, max(a.x, b.x), max(a.y, b.y), z2, m_, 0)
    # Recule de 30 cm : juste dessous, la tête passe de peu.
    bloc(-.1, V + .3, E_ - .02, U + .02, e.RVB + .02, E_); r = e.RUB
    for a in ((r, 0, r + .08, r + .08), (U + .02, r, r + .08, r + .08)): bloc(*a[:2], E_ - .3, *a[2:], E_ + 1)
    bloc(0, V + .3, E_, U - .12, V + .35, E_ + 1)
    bloc(-.12, -.12, 2.6, r + .1, 0, 5); bloc(-.1, 0, 2.6, 0, r, E_ + 1 if n == 2 else 5)
def marche(o):
    n1, n2 = 96, 68; o_ = [Vector((x / 4, y / 4, s(x / 4, y / 4))) for y in range(n2 + 1) for x in range(n1 + 1)]
    maille(o, o_, [(m_, (j * (n1 + 1) + i, j * (n1 + 1) + i + 1, (j + 1) * (n1 + 1) + i + 1, (j + 1) * (n1 + 1) + i)) for j in range(n2) for i in range(n1)])
    # Les colimaçons ont leur rampe à eux : on retire leurs marches de la carte.
    for n in (1, 2):
        c = e.cage(n); x, y = c.x + e.UC, c.y + c.s * e.VC; X, Y = np.meshgrid(X0 + PAS * (np.arange(NX) + .5), Y0 + PAS * (np.arange(NY) + .5), indexing="ij"); MARCHE[np.hypot(X - x, Y - y) < 1.17] = -9
    L = pieces_de(MARCHE); print("MARCHE", len(L), "blocs")
    for a in L: o.boite(*a, m_, 0)
    for n in (1, 2): rampe(o, n)
    # l'étage : planchers, murs du tour, balustrade
    x1, y1, x2, y2 = e.tremie(None); c = e.cage(1); u, v = c.x + e.RUB, c.y - e.RVB
    for a in ((0, 0, x1, p.YA), (x2, 0, 24, p.YA), (x1, y2, x2, p.YA), (0, p.YB, 24, 14), (0, p.YA, p.XA, p.YB), (p.XB, p.YA, 20, p.YB), (u, 14, 7, 17), (0, 14, u, v)): o.boite(*a[:2], E_ - .3, *a[2:], E_, m_, 0)
    for a in ((-.2, 0, 0, 17), (0, -.2, 24, 0), (7, 14, 24, 14.2), (20, 5, 20.2, 12), (20, 5, 24, 5.2), (20, 11.8, 24, 12), (24, 0, 24.2, 14), (7, 14, 7.2, 17), (0, 16.85, 7, 17.1)): o.boite(*a[:2], E_ - .3, *a[2:], 5.4, m_, 0)
    for a in ((p.XA, p.YA, p.XB, p.YA + .1), (p.XA, p.YB - .1, p.XB, p.YB), (p.XA, p.YA, p.XA + .1, p.YB), (p.XB - .1, p.YA, p.XB, p.YB)): o.boite(*a[:2], E_ - .3, *a[2:], E_ + 1.05, m_, 0)
o = Objet("GalerieMarche"); marche(o); o.fini()

# ---------- Peut-on aller partout ? Elias fait 30 cm de rayon ----------
B_ = TOUT > -8; D = np.zeros_like(B_); k = range(-3, 4)
for i in k:
    for j in k:
        if math.hypot(max(0, abs(i) - .5), max(0, abs(j) - .5)) * PAS < .3: D |= np.roll(np.roll(B_, i, 0), j, 1)
V_ = np.zeros_like(B_); pile = [(int((11.5 - X0) / PAS), int((3 - Y0) / PAS))]
while pile:
    i, j = pile.pop()
    if 0 <= i < NX and 0 <= j < NY and not V_[i, j] and not D[i, j]: V_[i, j] = True; pile += [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]
for nom, (a, b, c, d) in dict(Boutique=(0, 0, 9, 5), Place=(6, 5.2, 18, 12), Hall=(9, 0, 14, 5), Café=(14, 0, 19, 5), Jouets=(0, 5, 6, 12), Librairie=(5, 12, 13, 17), Livraisons=(13, 12, 24, 17), Technique=(18, 5, 24, 12), Escalier1=(0, 12, 5, 17), Escalier2=(19, 0, 24, 5)).items():
    z = np.s_[int((a - X0) / PAS):int((c - X0) / PAS), int((b - Y0) / PAS):int((d - Y0) / PAS)]; print("ACCES", nom, int(V_[z].sum()) / 100, "m2 atteints,", int((~D[z] & ~V_[z]).sum()) / 100, "m2 libres mais fermés")
if os.environ.get("CARTE"):
    with open(os.environ["CARTE"], "w") as g: g.write("\n".join("".join("." if V_[i, j] else "#" if B_[i, j] else "o" if D[i, j] else "?" for i in range(NX)) for j in range(NY - 1, -1, -1)))
