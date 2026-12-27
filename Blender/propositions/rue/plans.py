"""python plans.py : vérifie puis dessine les trois plans de la rue devant l'agence, dans docs/propositions.
Repère de l'agence, en mètres : façade sur z = 0, la rue est du côté des z négatifs."""
import os, sys, math
from collections import deque
from PIL import Image, ImageDraw, ImageFont
sys.stdout.reconfigure(encoding="utf-8")
SORTIE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../docs/propositions")
X1, X2, Z1, Z2, K, S = -7, 27, -15, 5.5, 54, 2
HAUT, BAS, BORD = 190, 175, 32
W, HH = int((X2 - X1) * K) + 2 * BORD, int((Z2 - Z1) * K) + HAUT + BAS
NUIT, BLANC, DOUX = "#141d33", "#ffffff", "#a9b8da"
ROUTE, TROT, MUR, AGENCE, IMM = "#3b4255", "#8d93a0", "#cbd0d8", "#33508c", "#5a6072"
VERT, ORANGE, ROSE, HAIE, BOIS, JAUNE, ALT = "#5fe39a", "#ff9a45", "#ff7ac0", "#5e8562", "#a07a55", "#ffd84f", "#4f7bb3"
ENTREE, SERVICE = (2, -.6), (10.4, -.6)

# sols : rectangles (x1, z1, x2, z2, couleur). zone : où Elias peut marcher. durs : obstacles visibles. inv : murs invisibles
def commun(zt): return [(X1, zt, X2, 0, TROT), (X1, zt - 6, X2, zt, ROUTE), (X1, zt - 8.6, X2, zt - 6, TROT), (X1, Z1, X2, zt - 8.6, IMM)]
A = dict(nom="La rue droite", sous="La voiture est garée devant l'agence, les deux portes sur le même trottoir",
    sols=commun(-3), droite=(17, 0, 27, 5.5), zone=[(-.4, -2.9, 14, 0)], voiture=(4.4, -4.9, 8.6, -3.1), depart=(6.5, -2.4),
    durs=[(-1.2, -3, -.4, 0, HAIE, "Haie"), (14, -3, 14.7, 0, "barriere", "Travaux")],
    autos=[(-2.2, -4.9, 2, -3.1), (10.2, -4.9, 14.4, -3.1), (16.2, -4.9, 20.4, -3.1)],
    inv=[(-.4, -3, 14, -3), (-.4, -3, -.4, 0), (14, -3, 14, 0)], lampes=[(3.6, -2.7), (12, -2.7)], passage=None,
    notes=["Tu sors de la voiture : tu vois tout de suite les deux portes", "Le plus petit et le plus rapide à faire", "Peu de surprise : la porte de service n'est pas cachée"])
B = dict(nom="En face de l'agence", sous="La voiture est garée de l'autre côté, tu observes la façade puis tu traverses",
    sols=commun(-3), droite=(17, 0, 27, 5.5), zone=[(-.4, -2.9, 14, 0), (5, -9.1, 8, -2.9), (1, -11.5, 13, -9.1)], voiture=(8.6, -8.9, 12.8, -7.1), depart=(10.7, -9.6),
    durs=[(-1.2, -3, -.4, 0, HAIE, "Haie"), (14, -3, 14.7, 0, "barriere", "Travaux"), (.3, -11.6, 1, -9, "barriere", "Travaux"), (13, -11.6, 13.8, -9, HAIE, "Haie")],
    autos=[(-.4, -4.9, 3.8, -3.1), (9.2, -4.9, 13.4, -3.1), (15, -4.9, 19.2, -3.1)],
    inv=[(-.4, -3, 5, -3), (8, -3, 14, -3), (-.4, -3, -.4, 0), (14, -3, 14, 0), (5, -9, 5, -3), (8, -9, 8, -3), (1, -9, 5, -9), (8, -9, 13, -9), (1, -11.6, 1, -9), (13, -11.6, 13, -9)], lampes=[(3.9, -10.6), (12, -2.7)], passage=(5, -9, 8, -3),
    notes=["Belle vue d'arrivée : toute la façade, enseigne et vitrine allumées", "Tu choisis ta porte avant de traverser", "Deux trottoirs et une route à décorer : le plus long à faire"])
C = dict(nom="La cour de service", sous="Entrée sur la rue éclairée, porte de service au fond d'une petite cour sombre",
    sols=commun(-5), droite=(17, -5, 27, 5.5), zone=[(-.4, -4.9, 8.1, 0), (8.1, -7.2, 11.4, -5), (8.5, -5, 17, 0), (7.4, -6.9, 8.5, -4.9)], voiture=(2.8, -6.9, 7, -5.1), depart=(5.6, -4.4),
    durs=[(-1.2, -5, -.4, 0, HAIE, "Haie"), (8.1, -3, 8.5, 0, MUR, ""), (11.4, -5.2, 17, -4.8, MUR, ""), (8.5, -5.1, 11.4, -4.9, "#59617a", ""), (12.6, -4.5, 16.8, -2.6, "camion", "Camionnette"), (14.9, -1.1, 16.8, -.2, BOIS, "Poubelles")],
    autos=[(-2.4, -6.9, 1.8, -5.1), (12.6, -6.9, 16.8, -5.1), (18.2, -6.9, 22.4, -5.1)],
    inv=[(-.4, -5, 8.5, -5), (-.4, -5, -.4, 0)], lampes=[(3.6, -4.7), (9, -.25)], passage=None,
    notes=["Deux ambiances : rue claire à gauche, cour sombre à droite", "Le bâtiment de droite avance et ferme la cour : peu de murs invisibles", "L'ouverture dans le mur donne envie d'aller voir, sans rien expliquer"])
C["zone"] = [(-.4, -4.9, 8.1, 0), (8.1, -4.9, 8.5, -3), (8.5, -4.9, 17, 0)]

def libre(p, x, z, r=.3):
    dedans = lambda a, b: any(q[0] <= a <= q[2] and q[1] <= b <= q[3] for q in p["zone"])
    if not all(dedans(x + r * math.cos(k * .785), z + r * math.sin(k * .785)) for k in range(8)): return False
    boites = [d[:4] for d in p["durs"]] + p["autos"] + [p["voiture"], (11.42, -.3, 11.78, 0)]
    return all(math.hypot(max(a - x, 0, x - c), max(b - z, 0, z - d)) >= r for a, b, c, d in boites)
def chemin(p, a, b, pas=.1):
    I = lambda q: (round(q[0] / pas), round(q[1] / pas)); a, b = I(a), I(b); D, vu = {a: 0}, {a: None}
    import heapq; T = [(0, a)]
    while T:
        d, u = heapq.heappop(T)
        if u == b: break
        if d > D[u]: continue
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                v = (u[0] + i, u[1] + j); e = d + math.hypot(i, j) * pas
                if v != u and e < D.get(v, 1e9) and libre(p, v[0] * pas, v[1] * pas): D[v] = e; vu[v] = u; heapq.heappush(T, (e, v))
    assert b in vu, (p["nom"], "chemin bloqué", b)
    L, u = [], b
    while u: L.append((u[0] * pas, u[1] * pas)); u = vu[u]
    return D[b], L[::-1]
def verifie(p):
    assert libre(p, *p["depart"]), (p["nom"], "départ pris")
    p["trajets"] = [chemin(p, p["depart"], q) for q in (ENTREE, SERVICE)] ; d, _ = chemin(p, SERVICE, ENTREE)
    # Vu de dedans ? caméra (4,75 ; 5,2) porte 5,5 m, garde sur z = 7,9 porte 7 m
    G = [(x / 10, z / 10) for x in range(-70, 270) for z in range(-150, 0) if libre(p, x / 10, z / 10)]
    cam = min(math.hypot(x - 4.75, z - 5.2) for x, z in G); gar = min(math.hypot(max(1.8 - x, 0, x - 9.2), z - 7.9) for x, z in G)
    print(p["nom"], ": entrée %.1f m (%.0f s), service %.1f m (%.0f s), d'une porte à l'autre %.1f m, surface %.0f m²" % (p["trajets"][0][0], p["trajets"][0][0] / 3, p["trajets"][1][0], p["trajets"][1][0] / 3, d, len(G) / 100), "| caméra au plus près %.2f m (porte 5,5), garde %.2f m (porte 7)" % (cam, gar))
    assert cam > 5.5 and gar > 7

def police(t, gras=True): return ImageFont.truetype("arialbd.ttf" if gras else "arial.ttf", t * S)
def dessine(lettre, p):
    im = Image.new("RGB", (W * S, HH * S), NUIT); d = ImageDraw.Draw(im, "RGBA")
    P = lambda x, z: ((BORD + (x - X1) * K) * S, (HAUT + (Z2 - z) * K) * S)
    def R(x1, z1, x2, z2, c, r=0, **k): a, b = P(x1, z2), P(x2, z1); d.rounded_rectangle((*a, *b), r * S, c, **k)
    def tirets(a, b, c, e, l=.32, t=.2):
        n = math.dist(a, b); u = 0
        while u < n: q = [a[i] + (b[i] - a[i]) * u / n for i in (0, 1)]; v = min(u + l, n); s = [a[i] + (b[i] - a[i]) * v / n for i in (0, 1)]; d.line([P(*q), P(*s)], c, e * S); u += l + t
    def etiq(x, z, s, c="#262c40", m=BLANC, t=19):
        f = police(t); a, b = P(x, z); w = d.textlength(s, f) / 2 + 9 * S; h = (t * .5 + 7) * S; d.rounded_rectangle((a - w, b - h, a + w, b + h), 6 * S, c); d.text((a, b), s, m, f, "mm")
    for q in p["sols"]: R(*q)
    for x in range(X1, X2 + 1):  # dalles des trottoirs
        for q in p["sols"]:
            if q[4] == TROT: d.line([P(x, q[1]), P(x, q[3])], "#7f8592", 2 * S)
    zr = p["sols"][1]; m = (zr[1] + zr[3]) / 2; tirets((X1, m), (X2, m), "#c9ced8", 4, 1.2, 1)
    R(X1, 0, 0, Z2, "#4c6b52"); etiq(-3.5, 2.6, "Jardin fermé")
    for q in p["zone"]: R(*q, "#5fe39a44")
    if p["passage"]:
        a, b, c, e = p["passage"]; z = b + .3
        while z < e - .3: R(a + .15, z, c - .15, z + .5, "#e8ecf2"); z += 1
        R(a, b, c, e, "#5fe39a44")
    # agence, inchangée
    R(0, 0, 17, Z2, AGENCE)
    for a, b, c, e in ((0, -.1, 1.2, .1), (4.5, -.1, 9.8, .1), (11, -.1, 17, .1), (-.1, -.1, .1, Z2), (16.9, -.1, 17.1, Z2), (4.9, 0, 5.1, 3.7), (4.9, 5, 5.1, Z2), (5, 3.4, 8.7, 3.6), (10, 3.4, 12, 3.6), (11.9, 0, 12.1, 3.8), (11.9, 5, 12.1, Z2)): R(a, b, c, e, MUR)
    R(2.8, -.06, 4.5, .06, "#bfe0ff"); d.text(P(2.5, 2.6), "Accueil", "#dfe8fb", police(20), "mm"); d.text(P(8.5, 1.8), "Pause", "#dfe8fb", police(20), "mm"); d.text(P(14.5, 2.6), "Serveur", "#dfe8fb", police(20), "mm"); etiq(8.5, 4.6, "Agence Altéa, intérieur inchangé")
    a, b, c, e = p["droite"]; R(a, b, c, e, "#7b7f8c"); [d.line([P(x, b), P(min(x + (e - b), c), min(e, b + c - x))], "#8b909d", 3 * S) for x in range(int(a), int(c))]; R(a, b, a + .15, e, MUR); R(a, b, c, b + .2, MUR); etiq(21.8, 2.6, "Bâtiment collé, fermé")
    etiq(21.8, Z1 + .7, "Immeubles d'en face, décor"); etiq(-4.3, m + .8, "Rue")
    def auto(q, c, vitre="#1c2437"):
        a, b, x, y = q; R(a + .08, b - .08, x + .08, y - .08, "#00000055", 14); R(a, b, x, y, c, 14); R(a + .95, b + .2, a + 1.45, y - .2, vitre, 5); R(x - 1.0, b + .2, x - .6, y - .2, vitre, 5); R(a + 1.6, b + .25, x - 1.15, y - .25, "#ffffff22", 5)
    for q in p["autos"]: auto(q, "#6b7388")
    auto(p["voiture"], ORANGE)
    for a, b, c, e, m_, n in p["durs"]:
        if m_ == "barriere":
            R(a, b, c, e, "#f2f2f2"); z = b
            while z < e: R(a, z, c, min(z + .3, e), "#e05a4a"); z += .6
        elif m_ == "camion": R(a, b, c, e, "#dfe6ee", 8); R(a + .15, b + .15, a + .75, e - .15, "#1c2437", 5); R(a + 1.2, b + .2, c - .2, e - .2, ALT, 5)
        else: R(a, b, c, e, m_, 5)
        if n: etiq((a + c) / 2 - (1.3 if n in ("Haie", "Travaux") and a < 5 else -1.6 if n in ("Haie", "Travaux") else 0), (b + e) / 2, n, t=17)
    for x, z in p["lampes"]:
        a, b = P(x, z)
        for r, c in ((95, "#ffd88a22"), (55, "#ffd88a30")): d.ellipse((a - r * S, b - r * S, a + r * S, b + r * S), c)
        d.ellipse((a - 8 * S, b - 8 * S, a + 8 * S, b + 8 * S), JAUNE, "#3a2f10", 2 * S)
    for q in p["inv"]:
        tirets(q[:2], q[2:], ROSE, 6); n = math.dist(q[:2], q[2:]); k = max(1, int(n / 2.5))
        for i in range(k): u = (i + .5) / k; a, b = P(q[0] + (q[2] - q[0]) * u, q[1] + (q[3] - q[1]) * u); r = 7 * S; d.line((a - r, b - r, a + r, b + r), ROSE, 4 * S); d.line((a - r, b + r, a + r, b - r), ROSE, 4 * S)
    for _, L in p["trajets"]:
        u = 0; pts = L[::1]
        for i in range(0, len(pts) - 3, 6): d.line([P(*pts[i]), P(*pts[min(i + 3, len(pts) - 1)])], "#0e3a24", 11 * S); d.line([P(*pts[i]), P(*pts[min(i + 3, len(pts) - 1)])], VERT, 7 * S)
        a, b = P(*L[-1]); r = 15 * S; d.polygon([(a, b - r), (a - r * .8, b + r * .5), (a + r * .8, b + r * .5)], VERT, "#0e3a24")
    R(1.2, -.13, 2.8, .13, ORANGE, 3); R(9.8, -.13, 11, .13, ORANGE, 3); R(11.42, -.36, 11.78, -.1, VERT, 3)
    etiq(2, .62, "Entrée", ORANGE, "#1d2233"); etiq(10.1, .62, "Porte de service", ORANGE, "#1d2233"); etiq(13.1, -.62, "Boîtier", VERT, "#1d2233")
    a, b = P(*p["depart"]); r = 14 * S; d.ellipse((a - r, b - r, a + r, b + r), "#0f7a47", BLANC, 3 * S); d.text((a, b), "E", BLANC, police(18), "mm")
    q = p["voiture"]; etiq((q[0] + q[2]) / 2, (q[3] + .42 if lettre == "B" else q[1] - .42), "Voiture d'Elias", ORANGE, "#1d2233")
    if lettre == "C": etiq(9.95, -5.5, "Portail fermé"); etiq(10.3, -4.35, "Passage ouvert"); etiq(13.6, -2.0, "Cour de service")
    t = lambda x, y, s, c, n, g=True, k="la": d.text((x * S, y * S), s, c, police(n, g), k)
    d.rectangle((0, 0, W * S, HAUT * S), NUIT); d.rectangle((0, (HH - BAS) * S, W * S, HH * S), NUIT)
    t(BORD, 28, f"Rue, plan {lettre} : {p['nom']}", BLANC, 38); t(BORD, 80, p["sous"], DOUX, 23, False); t(W - BORD, 40, "un carreau de trottoir = 1 m de large", DOUX, 20, False, "ra")
    x = BORD
    for s, f in (("Où Elias peut marcher", "#3f7f66"), ("Mur invisible", ROSE), ("Trajet possible", VERT), ("Départ d'Elias", "#0f7a47"), ("Entrées, voiture", ORANGE), ("Boîtier à pirater", VERT), ("Réverbère", JAUNE)):
        y = 142; b = (x * S, (y - 12) * S, (x + 24) * S, (y + 12) * S)
        if s == "Mur invisible": d.line((b[0], b[1], b[2], b[3]), f, 5 * S); d.line((b[0], b[3], b[2], b[1]), f, 5 * S)
        elif s in ("Départ d'Elias", "Réverbère"): d.ellipse(b, f)
        elif s == "Trajet possible": d.polygon([((x + 12) * S, b[1]), (b[0], b[3]), (b[2], b[3])], f)
        else: d.rounded_rectangle(b, 4 * S, f)
        t(x + 33, y, s, BLANC, 20, False, "lm"); x += 33 + d.textlength(s, police(20, False)) / S + 32
    for i, s in enumerate(p["notes"]): t(BORD, HH - BAS + 28 + i * 42, "•  " + s, BLANC, 23, False)
    for i, s in enumerate(("Voiture → entrée : %.0f m" % p["trajets"][0][0], "Voiture → service : %.0f m" % p["trajets"][1][0], "Ni garde ni caméra ne voit dehors")): t(W - BORD, HH - BAS + 28 + i * 42, s, DOUX, 21, False, "ra")
    f = os.path.join(SORTIE, f"rue-plan-{lettre}.png"); im.resize((W, HH), Image.LANCZOS).save(f); print("PLAN", f)
for l, p in (("A", A), ("B", B), ("C", C)): verifie(p); dessine(l, p)
