"""Plans 2D de la galerie (mission 2) : dessin à l'échelle et vérification des chemins, cachettes et rondes."""
import heapq, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

P = 0.1            # pas de la grille, en mètres
MUR, BAS = 3.0, 1.1
OEIL, OEIL_CAM = 1.65, 2.6
ACCROUPI, DEBOUT = 0.6, 1.5     # hauteurs visées par les regards (VisibiliteElias)
ESCALIER = 7.0     # mètres de marche ajoutés par un étage

class Etage:
    def __init__(s, W, H, zone=None):
        s.W, s.H, s.zone = W, H, zone or (0, 0, W, H)
        s.pieces, s.murs, s.meubles, s.portes, s.signes, s.vides, s.escaliers = [], [], [], [], [], [], []
        s.gardes, s.cams, s.caches, s.etiquettes = [], [], [], []
    def mur(s, x1, z1, x2, z2, *trous):
        """Mur droit ; chaque trou est (début, fin) le long du mur."""
        v = x1 == x2; a, b = (z1, z2) if v else (x1, x2)
        for d, f in sorted(trous) + [(b, b)]:
            if d > a: s.murs.append((x1, a, x1, d) if v else (a, z1, d, z1))
            a = f
    def grille(s):
        nx, nz = int(round(s.W / P)), int(round(s.H / P))
        h = np.zeros((nx, nz))
        X, Z = np.meshgrid((np.arange(nx) + .5) * P, (np.arange(nz) + .5) * P, indexing='ij')
        def bloc(x1, z1, x2, z2, v):
            m = (X >= x1) & (X <= x2) & (Z >= z1) & (Z <= z2); h[m] = np.maximum(h[m], v)
        x1, z1, x2, z2 = s.zone
        h[(X < x1) | (X > x2) | (Z < z1) | (Z > z2)] = MUR
        for a, b, c, d in s.murs: bloc(a - .1, b - .1, c + .1, d + .1, MUR)
        for cx, cz, sx, sz, haut, *_ in s.meubles: bloc(cx - sx/2, cz - sz/2, cx + sx/2, cz + sz/2, haut)
        for v in s.vides: bloc(*v, 0.02)          # vide : on voit au-dessus, on n'y marche pas
        for a, b, c, d in s.rambardes(): bloc(a - .08, b - .08, c + .08, d + .08, BAS)
        for q in s.escaliers: bloc(*q, .02)
        s.h = h.copy()
        for a, b, c, d, sorte in s.portes: bloc(a - .1, b - .1, c + .1, d + .1, MUR)   # portes fermées pour les regards
        s.h, h = h, s.h
        plein = np.pad(h > 0, 3, constant_values=True); g = np.zeros_like(plein)
        for i in range(-3, 4):
            for j in range(-3, 4):
                if i*i + j*j <= 9: g |= np.roll(np.roll(plein, i, 0), j, 1)
        s.libre = ~g[3:-3, 3:-3]
    def rambardes(s):
        r = []
        for a, b, c, d in s.vides:
            r += [q for q, ok in (((a, b, a, d), a > .1), ((c, b, c, d), c < s.W - .1), ((a, b, c, b), b > s.zone[1] + .1), ((a, d, c, d), d < s.zone[3] - .1)) if ok]
        return r
    def voit(s, ox, oz, oh, px, pz, ph):
        """Ligne de vue (tableaux) entre un œil et des points."""
        px, pz = np.broadcast_arrays(np.asarray(px, float), np.asarray(pz, float))
        t = np.linspace(0.02, .985, 90).reshape((-1,) + (1,) * px.ndim)
        x, z, y = ox + (px - ox) * t, oz + (pz - oz) * t, oh + (ph - oh) * t
        i = np.clip((x / P).astype(int), 0, s.h.shape[0] - 1); j = np.clip((z / P).astype(int), 0, s.h.shape[1] - 1)
        return ~(s.h[i, j] > y).any(0)
    def chemin(s, a, b):
        A, B = [(int(p[0] / P), int(p[1] / P)) for p in (a, b)]
        for n, c in ((a, A), (b, B)):
            if not s.libre[c]: raise ValueError(f'point bloqué {n}')
        q, vu, d = [(0, A)], {A: None}, {A: 0}
        while q:
            _, c = heapq.heappop(q)
            if c == B: break
            for i, j in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
                n = (c[0] + i, c[1] + j)
                if not (0 <= n[0] < s.libre.shape[0] and 0 <= n[1] < s.libre.shape[1]) or not s.libre[n]: continue
                k = d[c] + math.hypot(i, j)
                if k < d.get(n, 1e9): d[n] = k; vu[n] = c; heapq.heappush(q, (k + math.hypot(n[0]-B[0], n[1]-B[1]), n))
        if B not in vu: raise ValueError(f'aucun passage {a} -> {b}')
        r, c = [], B
        while c: r.append(c); c = vu[c]
        r = r[::-1]; droit = [r[0]]; i = 0
        while i < len(r) - 1:
            j = len(r) - 1
            while j > i + 1:
                n = int(max(abs(r[j][0]-r[i][0]), abs(r[j][1]-r[i][1]))) * 2
                if all(s.libre[int(round(r[i][0] + (r[j][0]-r[i][0])*k/n)), int(round(r[i][1] + (r[j][1]-r[i][1])*k/n))] for k in range(n+1)): break
                j -= 1
            droit.append(r[j]); i = j
        return [tuple(a)] + [((x + .5) * P, (z + .5) * P) for x, z in droit[1:-1]] + [tuple(b)]

def longueur(l): return sum(math.dist(a, b) for a, b in zip(l, l[1:]))
def suivre(l, v, dt):
    """Points le long d'une ligne, un tous les dt."""
    n = max(2, int(longueur(l) / v / dt) + 1); c = np.cumsum([0] + [math.dist(a, b) for a, b in zip(l, l[1:])])
    t = np.linspace(0, c[-1], n); return np.c_[np.interp(t, c, [p[0] for p in l]), np.interp(t, c, [p[1] for p in l])]
def cap(a, b): return math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))   # 0 = haut, 90 = droite

DT = .25
def ronde(e, g):
    """Un tour complet : x, z, direction de la tête."""
    pts, r = g['pts'], []
    ordre = pts + ([pts[0]] if g.get('boucle') else pts[-2::-1])
    for k, (a, b) in enumerate(zip(ordre, ordre[1:])):
        l = e.chemin(a, b); s = suivre(l, 1.5, DT)
        for i, p in enumerate(s):
            q = s[min(i + 1, len(s) - 1)]; o = s[max(i - 1, 0)]
            r.append((*p, cap(o, q)))
        if b in g['arrets']:
            c = r[-1][2]
            for t in np.arange(0, 7, DT): r.append((*b, c + 150 * math.sin(2 * math.pi * t / 7)))
    return np.array(r)
def dedans(o, dirs, p, ouv, por):
    d = np.degrees(np.arctan2(p[..., 0] - o[0], p[..., 1] - o[1])); r = np.hypot(p[..., 0] - o[0], p[..., 1] - o[1])
    return (np.abs((d - dirs + 180) % 360 - 180) <= ouv / 2) & (r <= por)
def cam_dir(c, t):
    t = t % 12; a, b = c['dirs']
    return a if t < 4 else a + (b-a)*(t-4)/2 if t < 6 else b if t < 10 else b + (a-b)*(t-10)/2

def verifier(nom, etages, trajets, coupure):
    print('=====', nom); ok = True
    rondes = {}
    for n, e in etages.items():
        e.grille(); rondes[n] = [ronde(e, g) for g in e.gardes]
        for r, g in zip(rondes[n], e.gardes): print(f'  garde {n}: tour de {len(r)*DT:.0f} s')
        for c in e.caches:                      # cachette : jamais vue, dans aucune direction de tête
            if not e.libre[int(c[0]/P), int(c[1]/P)]: print('  !! cachette bloquée', n, c); ok = False
            for r in rondes[n]:
                v = [i for i in range(0, len(r), 2) if math.dist(r[i, :2], c[:2]) <= 7 and e.voit(r[i, 0], r[i, 1], OEIL, c[0], c[1], ACCROUPI)]
                if v: print('  !! cachette vue par garde', n, c, [tuple(r[i, :2].round(1)) for i in v][:1], len(v)); ok = False
            for k in e.cams:
                pc = np.array(c[:2], float)
                if any(dedans(k['pos'], cam_dir(k, t), pc, 40, 9) for t in np.arange(0, 12, .25)) and e.voit(*k['pos'], OEIL_CAM, c[0], c[1], ACCROUPI):
                    print('  !! cachette vue par', k['nom'], n, c); ok = False
    T = 240
    for tr in trajets:
        tr['lignes'] = []; tot = 0
        for (n, *a, _), (m, *b, info) in zip(tr['pts'], tr['pts'][1:]):
            if n != m: tot += ESCALIER; continue
            e = etages[n]
            try: l = e.chemin(a, b)
            except ValueError as x: print('  !!', tr['nom'], x); ok = False; continue
            tr['lignes'].append((n, l)); L = longueur(l); tot += L
            res = []
            for mode, v, h in (('accroupi', 1.5, ACCROUPI), ('debout', 3, DEBOUT)):
                s = suivre(l, v, DT); bon = []
                vis = [np.stack([e.voit(q[0], q[1], OEIL, s[:, 0], s[:, 1], h) for q in r]) for r in rondes[n]]
                viscam = [e.voit(*k['pos'], OEIL_CAM, s[:, 0], s[:, 1], h) for k in e.cams]
                for t0 in range(T):
                    vu = 0; pire = 0
                    for r, w in zip(rondes[n], vis):
                        i = (int(t0/DT) + np.arange(len(s))) % len(r)
                        vu = max(vu, sum(w[i[j], j] and dedans(r[i[j]], r[i[j], 2], s[j], 70, 7) for j in range(len(s))) * DT)
                    for k, w in zip(e.cams, viscam):
                        if k['nom'] in info.get('sans', ()): continue
                        pire = max(pire, sum(w[j] and dedans(k['pos'], cam_dir(k, t0 + j*DT), s[j], 40, 9) for j in range(len(s))) * DT)
                    bon.append(vu < .5 and pire < 1)
                att = mx = 0
                for q in bon * 2: att = 0 if q else att + 1; mx = max(mx, att)
                res.append((mode, 100 * sum(bon) // T, mx))
            drap = '' if any(r[1] >= 12 for r in res) else '  !!'
            if drap: ok = False
            print(f"  {tr['nom'][:9]} {n} {a}->{b} {L:.1f} m " + ' | '.join(f'{m} {p}% attente max {w}s' for m, p, w in res) + drap)
        print(f"  {tr['nom']} : {tot:.0f} m")
    # Coupure : le garde de l'étage part vérifier l'armoire, Elias file à la porte.
    n, x, z = coupure['armoire']; e = etages[n]; r = rondes[n][coupure.get('garde', 0)]
    route = coupure['route']; segs = []
    for (n1, *a), (n2, *b) in zip(route, route[1:]):
        if n1 == n2: segs.append((n1, suivre(etages[n1].chemin(a, b), 3, DT)))
        else: segs.append((None, np.zeros((int(ESCALIER/3/DT), 2))))
    dur = sum(len(s) for _, s in segs) * DT; bons = []
    for ph in range(0, len(r), 6):
        l = e.chemin(tuple(r[ph, :2]), (x, z)); g = suivre(l, 2, DT); caps = [cap(g[max(i-1,0)], g[min(i+1,len(g)-1)]) for i in range(len(g))]
        seq = [(*p, c) for p, c in zip(g, caps)] + [(x, z, caps[-1] + 45*math.sin(2*math.pi*t/3)) for t in np.arange(0, 3, DT)]
        ret = suivre(l[::-1], 1.5, DT); seq += [(*p, cap(ret[max(i-1,0)], ret[min(i+1,len(ret)-1)])) for i, p in enumerate(ret)]
        def vu(att):
            t = int(att/DT); s0 = 0
            cp = coupure['cache']
            for m, s in segs:
                for p in s:
                    if m == n and t < len(seq):
                        q = seq[t]
                        if dedans(q, q[2], p, 70, 7) and e.voit(q[0], q[1], OEIL, *p, DEBOUT): s0 += DT
                    elif m and m != n:
                        for rr in rondes[m]: pass
                    t += 1
            return s0
        bons.append(next((a for a in range(0, 26) if vu(a) < .5 and a + dur < 29), None))
    print(f'  coupure : route {dur:.0f} s sur 30 ; départ possible pour {sum(b is not None for b in bons)}/{len(bons)} positions du garde ; attente {[b for b in bons if b is not None and b > 0]}')
    if None in bons: ok = False
    print('  =>', 'OK' if ok else 'À CORRIGER'); return ok

# ---------- Dessin ----------
E = 62
F = lambda t, g=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if g else 'arial.ttf'), t)
FOND, NUIT, TXT = (21, 29, 48), (44, 46, 58), (238, 243, 255)
VERT, ROUGE, ORANGE, CACHE, JAUNE = (62, 195, 118), (224, 74, 60), (255, 154, 69), (160, 172, 124), (255, 214, 74)
T1, T2 = (110, 245, 170), (225, 190, 255)
def tirets(d, l, c, pt=False):
    s = suivre(l, 1, .02 * 1)  # un point tous les 2 cm
    s = [(x, y) for x, y in s]
    return s
class Vue:
    def __init__(v, im, e, ox, oy):
        v.im, v.e, v.ox, v.oy = im, e, ox, oy; v.d = ImageDraw.Draw(im); v.rects = []; v.x0, v.z0, v.x1, v.z1 = e.zone
    def p(v, x, z): return v.ox + (x - v.x0) * E, v.oy + (v.z1 - z) * E
    def r(v, x1, z1, x2, z2): a, b = v.p(x1, z2); c, d = v.p(x2, z1); return [a, b, c, d]
    def txt(v, x, z, t, fond=NUIT, col=TXT, taille=19):
        f = F(taille, True); px, py = v.p(x, z); w = v.d.textlength(t, f); b = (px - w/2 - 8, py - taille*.72, px + w/2 + 8, py + taille*.72)
        for o, n in v.rects:
            if b[0] < o[2] and o[0] < b[2] and b[1] < o[3] and o[1] < b[3]: print('  chevauchement :', t, '/', n)
        a, bb = v.p(v.x0, v.z1), v.p(v.x1, v.z0)
        if b[0] < a[0] or b[2] > bb[0]: print('  dépasse :', t)
        v.rects.append((b, t)); v.d.rounded_rectangle(b, 6, fond); v.d.text((px, py), t, col, f, 'mm')
    def dessiner(v, trajets, nom):
        e, d = v.e, v.d
        a, b, c, g = v.r(*e.zone); d.rectangle([a - 10, b - 10, c + 10, g + 10], (203, 208, 216))
        for n, x1, z1, x2, z2, col, *_ in e.pieces:
            for i in range(math.floor(x1), math.ceil(x2)):
                for j in range(math.floor(z1), math.ceil(z2)):
                    k = 1 if (i + j) % 2 else .94
                    d.rectangle(v.r(max(i, x1), max(j, z1), min(i+1, x2), min(j+1, z2)), tuple(int(q*k) for q in col))
        for q in e.vides:
            R = v.r(*q); d.rectangle(R, (30, 40, 66))
            m = Image.new('L', v.im.size, 0); dm = ImageDraw.Draw(m)
            for k in range(int(R[0]) - int(R[3]-R[1]), int(R[2]), 26): dm.line([(k, R[3]), (k + R[3]-R[1], R[1])], 255, 2)
            mm = Image.new('L', v.im.size, 0); ImageDraw.Draw(mm).rectangle(R, 255)
            v.im.paste((52, 66, 100), (0, 0), Image.fromarray(np.minimum(np.array(m), np.array(mm))))
        # champs de vision
        nx, nz = int((v.x1-v.x0)*E/4), int((v.z1-v.z0)*E/4)
        X, Z = np.meshgrid(v.x0 + (np.arange(nx)+.5)*4/E, v.z1 - (np.arange(nz)+.5)*4/E); Q = np.stack([X, Z], -1)
        def cone(o, di, ouv, por, h, col, al):
            m = dedans(o, di, Q, ouv, por); w = np.zeros_like(m); w[m] = e.voit(o[0], o[1], h, X[m], Z[m], ACCROUPI if h == OEIL else .6)
            i = np.clip((X/P).astype(int), 0, e.h.shape[0]-1); j = np.clip((Z/P).astype(int), 0, e.h.shape[1]-1); w &= e.h[i, j] < .01
            M = Image.fromarray((w*al).astype('uint8')).resize((nx*4, nz*4)); v.im.paste(col, tuple(map(int, v.p(v.x0, v.z1))), M)
        for k in e.cams:
            cone(k['pos'], k['dirs'][0], 40, 9, OEIL_CAM, (255, 140, 50), 135); cone(k['pos'], k['dirs'][1], 40, 9, OEIL_CAM, (110, 165, 240), 135)
        for g in e.gardes: cone(g['ici'], g['cap'], 70, 7, OEIL, (255, 232, 150), 165)
        for x1, z1, x2, z2 in e.escaliers:
            d.rectangle(v.r(x1, z1, x2, z2), (120, 128, 146), (230, 235, 245), 2)
            n = 9
            for i in range(1, n): y = z1 + (z2-z1)*i/n; d.line([v.p(x1, y), v.p(x2, y)], (205, 212, 226), 2)
            d.line([v.p((x1+x2)/2, z1), v.p((x1+x2)/2, z2)], (230, 235, 245), 3)
        for cx, cz, sx, sz, h, sorte in e.meubles:
            col = {'cache': CACHE, 'haut': (139, 98, 66), 'pirate': VERT, 'elec': (255, 200, 40), 'table': (204, 152, 100)}[sorte]
            R = v.r(cx-sx/2, cz-sz/2, cx+sx/2, cz+sz/2); d.rounded_rectangle([R[0]+5, R[1]+6, R[2]+5, R[3]+6], 4, (40, 40, 48)); d.rounded_rectangle(R, 4, col, (40, 36, 30), 3)
        for q in e.murs: d.rectangle(v.r(q[0]-.1, q[1]-.1, q[2]+.1, q[3]+.1), (203, 208, 216))
        for q in e.rambardes(): d.line([v.p(q[0], q[1]), v.p(q[2], q[3])], (150, 200, 235), 7)
        for x1, z1, x2, z2, sorte in e.portes: d.rounded_rectangle(v.r(x1-.13*(x1==x2), z1-.13*(z1==z2), x2+.13*(x1==x2), z2+.13*(z1==z2)), 4, {'code': ROUGE, 'entree': ORANGE, 'reseau': VERT}[sorte], (30, 20, 20), 2)
        for g in e.gardes:
            pts = g['pts'] + ([g['pts'][0]] if g.get('boucle') else [])
            for a, b in zip(pts, pts[1:]):
                l = e.chemin(a, b)
                for s in range(len(l)-1):
                    q = suivre(l[s:s+2], 1, .25)
                    for i in range(0, len(q)-1, 2): d.line([v.p(*q[i]), v.p(*q[i+1])], (255, 255, 255), 6)
            for q in g['arrets']: x, y = v.p(*q); d.ellipse([x-17, y-17, x+17, y+17], outline=(255, 255, 255), width=4)
        for k, tr in enumerate(trajets):
            for n, l in tr['lignes']:
                if n != nom: continue
                dx = .07 if k else -.07; s = suivre([(x+dx, z+dx) for x, z in l], 1, .02 if not k else .22)
                if k:
                    for q in s: x, y = v.p(*q); d.ellipse([x-6, y-6, x+6, y+6], T2, (60, 30, 90), 2)
                else:
                    for i in range(0, len(s)-9, 18): d.line([v.p(*q) for q in s[i:i+10]], (20, 80, 50), 10); d.line([v.p(*q) for q in s[i:i+10]], T1, 6)
        for c in e.caches: x, y = v.p(*c[:2]); d.ellipse([x-15, y-15, x+15, y+15], (18, 100, 62), (200, 255, 225), 3); d.text((x, y), 'C', TXT, F(17, True), 'mm')
        for g in e.gardes:
            x, y = v.p(*g['ici']); d.ellipse([x-15, y-15, x+15, y+15], (42, 74, 160), (10, 15, 40), 3); an = math.radians(g['cap']); d.polygon([(x+27*math.sin(an+q), y-27*math.cos(an+q)) if not q else (x+16*math.sin(an+q), y-16*math.cos(an+q)) for q in (0, .6, -.6)], (42, 74, 160)); d.ellipse([x-7, y-7, x+7, y+7], (240, 200, 160))
        for k in e.cams: x, y = v.p(*k['pos']); d.ellipse([x-14, y-14, x+14, y+14], (20, 22, 32), (255, 255, 255), 3); d.ellipse([x-6, y-6, x+6, y+6], (255, 80, 65))
        for x, z, s in e.signes:
            X0, Y0 = v.p(x, z)
            if s == 'code': d.rectangle([X0-13, Y0-13, X0+13, Y0+13], JAUNE, (120, 90, 0), 2)
            else: d.polygon([(X0, Y0-17), (X0+15, Y0), (X0, Y0+17), (X0-15, Y0)], (255, 255, 255), (30, 30, 60)); 
        for n, *_, lab in e.pieces:
            if lab: v.txt(*lab, n, taille=21)
        for x, z, t, s in e.etiquettes:
            fo, co = {'v': ((150, 240, 185), (10, 30, 20)), 'o': ((255, 180, 115), (40, 20, 0)), 'j': ((255, 224, 120), (40, 30, 0)), 'b': ((160, 182, 255), (10, 15, 50)), 'w': ((255, 255, 255), (20, 20, 40)), 'r': ((255, 150, 140), (50, 5, 5)), 'n': (NUIT, TXT)}[s]
            v.txt(x, z, t, fo, co, 17)

def planche(fichier, titre, sous, etages, trajets, notes, cote=False):
    M = 70; haut = 235; vues = [('mezz', 'MEZZANINE'), ('sol', 'REZ-DE-CHAUSSÉE')]
    dims = {n: ((etages[n].zone[2]-etages[n].zone[0])*E, (etages[n].zone[3]-etages[n].zone[1])*E) for n, _ in vues}
    if cote: vues = vues[::-1]; L = int(sum(q[0] for q in dims.values()) + 3*M); H = int(max(q[1] for q in dims.values()))
    else: L = int(max(q[0] for q in dims.values()) + 2*M); H = int(sum(q[1] for q in dims.values()) + 70)
    im = Image.new('RGB', (L, haut + 50 + H + 190), FOND); d = ImageDraw.Draw(im)
    d.text((M, 32), titre, TXT, F(46, True)); d.text((M, 92), sous, (175, 190, 235), F(27))
    d.text((L-M, 45), f"{etages['sol'].W} × {etages['sol'].H} m, un carreau = 1 m", (150, 165, 205), F(23), 'ra')
    x, y = M, 142
    for t, s in (('Piratable', VERT), ('Porte à code', ROUGE), ('Entrée', ORANGE), ('Cachette basse', CACHE), ('Code', JAUNE), ('Badge', 'los'), ('Armoire électrique', (255, 200, 40)), (trajets[0]['nom'], 't1'), (trajets[1]['nom'], 't2')):
        w = d.textlength(t, F(21))
        if x + w + 40 > L - M: x = M; y += 40
        if s == 'los': d.polygon([(x+13, y), (x+26, y+14), (x+13, y+28), (x, y+14)], (255, 255, 255))
        elif s == 't1': d.line([(x, y+14), (x+11, y+14)], T1, 7); d.line([(x+17, y+14), (x+28, y+14)], T1, 7)
        elif s == 't2': [d.ellipse([x+i, y+9, x+i+10, y+19], T2) for i in (0, 14)]
        else: d.rounded_rectangle([x, y+1, x+26, y+27], 5, s, (20, 20, 20))
        d.text((x+34, y+14), t, TXT, F(21), 'lm'); x += w + 62
    ox, oy = M, haut + 40
    for n, t in vues:
        d.text((ox, oy - 20), t, (175, 190, 235), F(22, True), 'ls'); Vue(im, etages[n], ox, oy).dessiner(trajets, n)
        if cote: ox += int(dims[n][0]) + M
        else: oy += int(dims[n][1]) + 70
    y = im.height - 160
    for t in notes: d.text((M, y), '•  ' + t, TXT, F(23)); y += 38
    y = im.height - 160
    for t in ('C = coin caché, Elias accroupi', 'Rond blanc = le garde s’arrête 7 s', 'Jaune pâle = vue du garde. Orange et bleu = 2 vues de la caméra'): d.text((L-M, y), t, (150, 165, 205), F(21), 'ra'); y += 38
    im.save(fichier); print('  image', im.size)
