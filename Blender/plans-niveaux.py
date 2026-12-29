"""Ajoute titres et noms aux photos des niveaux, puis les range dans docs/niveaux.

1. Dans Unity : menu Belhorizon > Photographier les niveaux (écrit dans Temp/niveaux).
2. python Blender/plans-niveaux.py [dossier des photos]
"""
import json, pathlib, sys
from PIL import Image, ImageChops, ImageDraw, ImageFont

ICI = pathlib.Path(__file__).resolve().parent.parent
PHOTOS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ICI / "Temp/niveaux"
SORTIE = ICI / "docs/niveaux"
FOND, TEXTE, DOUX = "#151d33", "#eef3ff", "#a9b6d8"
PIECE, VERT, ROUGE, ORANGE, JAUNE, BLEU, BLANC = "#2b3048", "#8ff0b5", "#ff8d80", "#ffb074", "#ffdf75", "#a9c0ff", "#e7ecf5"
LEGENDES = {VERT: "Piratable", ROUGE: "Verrouillé ou à code", ORANGE: "Entrée, sortie, départ", JAUNE: "Code ou badge", BLEU: "Garde", BLANC: "Caméra, armoire, repère"}


def police(t, gras=True):
    return ImageFont.truetype("arialbd.ttf" if gras else "arial.ttf", t)


# Nom, point du niveau (X, Y, Z dans la scène), couleur, décalage du nom en 2D, décalage en 3D (pixels). None : absent de cette vue.
def app(x, z, y=0):
    return (x + 2.3, y + 3, z + 4.9)


NIVEAUX = {
    "salle-de-test": ("Salle de test", "16 × 14 m, en cubes gris", [
        ("Départ", (14.8, 0, 1), ORANGE, (0, 0), (60, 130)),
        ("Distributeur DIS-01", (3.9, 1.6, .3), VERT, (0, -90), (150, 90)),
        ("Armoire réseau ARM-01", (.3, 1.6, 2.5), VERT, (190, 0), (-210, 60)),
        ("Armoire électrique", (15.7, 1.6, 5.5), BLANC, (-150, -110), (190, -60)),
        ("Éclairage LUM-01", (8.85, .95, 7.7), VERT, (170, -80), (170, -70)),
        ("Porte à code P-01", (5, 2.2, 12.2), ROUGE, (-190, 0), (-190, -50)),
        ("Serveur SRV-01 : la clé", (8.7, 1.6, 12.2), VERT, (230, 0), (60, -90)),
        ("Caméra CAM-01", (.3, 1.4, 13.7), BLANC, (150, 0), (-40, -110)),
        ("Code 4719", (6.8, .85, 5.2), JAUNE, (0, 75), (150, 60)),
        ("Badge", (1.6, .85, 7), JAUNE, (0, 75), (-30, 80)),
        ("Garde", (12.6, 1.4, 3.8), BLEU, (90, -50), (90, -60)),
        ("Attente à l'ombre", (7.6, 0, 9.85), PIECE, (0, 0), (0, 0)),
    ]),
    "appartement": ("Appartement", "Étage, palier et atelier secret", [
        ("Salon", app(5.3, 9.6), PIECE, (0, 0), (0, 0)),
        ("Entrée", app(6.2, 4.4), PIECE, (0, 0), (0, 0)),
        ("Cuisine", app(2.6, 10.6), PIECE, (0, 0), (0, 0)),
        ("Chambre d'Elias", app(2.4, 6.6), PIECE, (0, 0), (0, 0)),
        ("Chambre d'Hélène", app(11, 10.7), PIECE, (-30, 90), (0, 0)),
        ("Salle de bain", app(10.6, 5.6), PIECE, (0, 0), (0, 0)),
        ("Palier", app(5.5, .9), PIECE, (0, 0), (0, 0)),
        ("Escalier", app(1.6, 1.2), PIECE, (0, 0), (-60, -140)),
        ("Atelier secret", app(8.8, .75), PIECE, (0, 0), (0, -80)),
        ("Moka", app(6.25, 11.4, 1.4), VERT, (0, -110), (-60, -130)),
        ("Radio", app(6.35, 8.05, .6), VERT, (0, 90), (0, -90)),
        ("Tableau d'enquête", app(8.8, 7.1, 2), BLANC, (-170, 40), (-200, -20)),
        ("Interphone", app(4.4, 3.15, 1.5), VERT, (-60, -90), None),
        ("Four et hotte", app(2.5, 11.3, .9), VERT, (0, -110), (-150, -110)),
        ("Prise réseau", app(8.6, 11.5, .5), BLANC, (50, -100), (40, -130)),
        ("Porte d'Elias", app(4, 6.5, 2.1), ROUGE, (150, 0), (150, 20)),
        ("Passage secret", app(8.1, 3), ORANGE, (0, 90), None),
        ("Porte d'entrée", app(5.5, 3), ORANGE, (0, 80), None),
        ("Ordinateur", app(10.05, 1.9, .9), BLANC, (190, 60), (130, 60)),
    ]),
    "rez-de-chaussee": ("Rez-de-chaussée", "Sous l'appartement, même scène", [
        ("Couloir", (9.2, 0, 3.6), PIECE, (0, 0), (0, 0)),
        ("Hall", (7.3, 0, 6.6), PIECE, (0, 0), (0, 0)),
        ("Vélos", (11.5, 0, 5.7), PIECE, (0, 0), (0, 0)),
        ("Local technique", (15.7, 0, 3.1), PIECE, (0, 70), (0, 0)),
        ("Poubelles", (7.5, 0, 1.7), PIECE, (0, 0), (0, 0)),
        ("Escalier vers l'appartement", (3.6, 1.5, 6.6), PIECE, (0, 0), (-130, -190)),
        ("Sortie", (0, 2.2, 3.6), ROUGE, (-100, 0), (-190, 60)),
        ("Départ", (1.4, 0, 3.6), ORANGE, (0, 0), (0, 0)),
        ("Interphone", (.35, 1, 4.5), VERT, (-60, -110), (-170, -140)),
        ("Boîtes aux lettres", (2.6, 1.2, 2.7), BLANC, (0, 110), (60, 210)),
        ("Ascenseur", (8.9, 1.4, 6.05), VERT, (0, 90), (-40, -230)),
        ("Compteurs", (15.5, 1.4, 5.5), VERT, (0, -110), (-60, -120)),
        ("Armoire réseau", (17.5, 1.6, 3.6), VERT, (0, -150), (60, -130)),
    ]),
    "agence": ("Agence Altéa", "17 × 10 m, avec sa rue et sa cour de service", [
        ("Trottoir", (1.4, 0, -2.6), PIECE, (0, 0), (0, 0)),
        ("Cour de service", (10.6, 0, -3.2), PIECE, (0, 0), (0, 0)),
        ("Rue, fermée au joueur", (9, 0, -8.8), PIECE, (0, 0), (0, 0)),
        ("Bâtiment voisin, fermé", (20, 1.4, 3), PIECE, (0, 0), (150, -80)),
        ("Voiture d'Elias", (4.9, 1.2, -6), ORANGE, (0, 100), (-60, 130)),
        ("Départ", (6.2, 0, -4.6), ORANGE, (90, -50), (110, -40)),
        ("Accueil", (2.4, 0, 1.9), PIECE, (0, 0), (0, 0)),
        ("Archives", (3, 0, 6.6), PIECE, (0, 0), (0, 0)),
        ("Bureaux", (7.6, 0, 7), PIECE, (0, 0), (0, 0)),
        ("Pause", (6.2, 0, 2.5), PIECE, (0, 0), (0, 0)),
        ("Bureau du chef", (14.5, 0, 6.8), PIECE, (0, 0), (0, 0)),
        ("Salle serveur", (14.2, 0, 3.4), PIECE, (0, 0), (0, 0)),
        ("Entrée", (2, 1.4, 0), ORANGE, (0, 60), (-150, 60)),
        ("Porte de service P-04", (10.4, 2.2, 0), VERT, (0, 62), (-190, 60)),
        ("Boîtier", (11.6, 1.5, -.2), BLANC, (150, 0), (150, 60)),
        ("Machine à café CAF-01", (5.8, 1.5, .55), VERT, (150, -60), (90, 90)),
        ("Armoire réseau", (11.25, 1.6, 9.65), VERT, (-40, -90), (-190, -140)),
        ("Porte à code P-05", (12, 2.2, 4.4), ROUGE, (0, 0), (240, 10)),
        ("Serveur : la clé", (16.45, 1.6, 2.6), VERT, (0, 120), (170, -100)),
        ("Code", (15.1, .75, 8.45), JAUNE, (0, -70), (60, -130)),
        ("Caméra CAM-02", (4.75, 1.4, 5.2), BLANC, (-140, 0), (10, 185)),
        ("Garde", (1.8, 1.4, 7.9), BLEU, (0, -65), (-150, -120)),
    ]),
}


def pointille(d, a, b, couleur, pas=26):
    long = max(1, ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5)
    for i in range(0, int(long), pas):
        t, u = i / long, min(1, (i + pas * .55) / long)
        d.line([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u], fill=couleur, width=7)


def plan(nom, vue):
    titre, sous, noms = NIVEAUX[nom]
    infos = json.loads((PHOTOS / f"{nom}.json").read_text(encoding="utf-8"))
    v = infos["vues"][vue]
    photo = Image.open(PHOTOS / f"{nom}-{vue}.png").convert("RGB")
    # On enlève le vide autour du niveau, en gardant la place des noms.
    vide = ImageChops.difference(photo, Image.new("RGB", photo.size, photo.getpixel((0, 0)))).getbbox()
    coupe = max(0, vide[1] - 150)
    largeur, hauteur = photo.size
    photo = photo.crop((0, coupe, largeur, min(hauteur, vide[3] + 110)))
    haut = 250
    image = Image.new("RGB", (photo.width, photo.height + haut), FOND)
    image.paste(photo, (0, haut))
    d = ImageDraw.Draw(image)

    def ecran(p):
        x = sum(a * b for a, b in zip(p, v["droite"])) - v["x"]
        y = sum(a * b for a, b in zip(p, v["haut"])) - v["y"]
        return largeur / 2 + x * v["echelle"], haut - coupe + hauteur / 2 - y * v["echelle"]

    d.text((70, 48), f"{titre}, vue {'de dessus' if vue == '2D' else '3D'}", font=police(62), fill=TEXTE)
    d.text((70, 124), sous, font=police(36, False), fill=DOUX)
    x = 70
    vus = {c for _, _, c, a, b in noms if (a if vue == "2D" else b) is not None}
    legende = [(c, t) for c, t in LEGENDES.items() if c in vus]
    lampes = [a for a in infos["appareils"] if a["id"].startswith("LAM") and vue == "2D"
              and (nom == "appartement") == (a["p"][1] > 3) and nom in ("appartement", "rez-de-chaussee")]
    for c, t in legende:
        d.rounded_rectangle([x, 190, x + 34, 224], 7, fill=c)
        d.text((x + 46, 207), t, font=police(30, False), fill=TEXTE, anchor="lm")
        x += 46 + d.textlength(t, font=police(30, False)) + 44
    if lampes:
        d.ellipse([x + 3, 193, x + 31, 221], fill=VERT, outline="#0b3b22", width=4)
        d.text((x + 46, 207), "Lampe piratable", font=police(30, False), fill=TEXTE, anchor="lm")

    for ronde in infos["gardes"]:
        points = [ecran(p) for p in ronde]
        for a, b in zip(points, points[1:]):
            pointille(d, a, b, BLEU)
        for a in points:
            d.ellipse([a[0] - 13, a[1] - 13, a[0] + 13, a[1] + 13], outline=BLEU, width=6)
    for a in lampes:
        cx, cy = ecran(a["p"])
        d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=VERT, outline="#0b3b22", width=4)

    places = []
    for texte, p, couleur, d2, d3 in noms:
        ecart = d2 if vue == "2D" else d3
        if ecart is None:
            continue
        x, y = ecran(p)
        cx, cy = x + ecart[0], y + ecart[1]
        f = police(36 if couleur == PIECE else 31)
        l = d.textlength(texte, font=f) / 2 + 16
        places.append((texte, couleur, f, cx, cy, l, 27))
        if ecart != (0, 0) and couleur != PIECE:
            d.line([x, y, cx, cy], fill=couleur, width=5)
            d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=couleur)
    for i, (t, c, f, cx, cy, l, h) in enumerate(places):
        d.rounded_rectangle([cx - l, cy - h, cx + l, cy + h], 11, fill=c)
        d.text((cx, cy), t, font=f, fill="white" if c == PIECE else "#121a30", anchor="mm")
        if cx - l < 0 or cx + l > image.width or cy + h > image.height or cy - h < haut - 10:
            print("hors image :", nom, vue, t)
        for u in places[:i]:
            if abs(cx - u[3]) < l + u[5] and abs(cy - u[4]) < h + u[6]:
                print("noms collés :", nom, vue, t, "/", u[0])
    SORTIE.mkdir(parents=True, exist_ok=True)
    image.save(SORTIE / f"{nom}-{vue}.png", optimize=True)


for n in NIVEAUX:
    for v in ("2D", "3D"):
        plan(n, v)
