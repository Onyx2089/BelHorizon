using System;
using System.Collections.Generic;
using System.Linq;
using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Plan 2D de l'écran : murs, meubles, appareils, Elias. Le garde n'y apparaît jamais.</summary>
    public class VuePlan : VisualElement
    {
        static Color Hex(uint c, float a = 1f) => new(((c >> 16) & 255) / 255f, ((c >> 8) & 255) / 255f, (c & 255) / 255f, a);
        static Color Trait => Hex(0xa9c3f2);
        static Color Doux => Hex(0x8fa6d6);
        static Color Vert => Hex(0x5fe39a);
        static Color Orange => Hex(0xff9a45);
        static Color Rouge => Hex(0xff6f61);
        static Color Gris => Hex(0x7484a8);

        const float Marge = 0.9f, RayonAppareil = 0.78f, RayonClic = 1.35f;
        // Avec plusieurs étages, au-delà de ce nombre, seul l'appareil choisi montre son nom : le plan reste lisible.
        const int NomsMax = 4;

        readonly Piratage piratage;
        readonly Outil outil;
        readonly Dictionary<Appareil, Label> noms = new();
        readonly Label inconnue, salle, echelle, nord, note;
        readonly List<(PlanNiveau etage, Label label, Vector2 place)> pieces = new();

        public Appareil Selection { get; private set; }
        public bool HaloVisible { get; private set; }
        public event Action SelectionChangee;
        /// <summary>L'étage affiché. Il suit Elias quand il change d'étage, et le bouton le change.</summary>
        public PlanNiveau Etage { get; private set; }
        PlanNiveau etageElias;

        public VuePlan(Piratage piratage, Outil outil)
        {
            this.piratage = piratage;
            this.outil = outil;
            Etage = etageElias = piratage.EtageElias;
            style.flexGrow = 1;
            var textes = piratage.Textes;
            inconnue = Texte(textes["plan.inconnue"]);
            salle = Texte(textes["plan.salle"]);
            echelle = Texte(textes["plan.echelle"]);
            nord = Texte(textes["plan.nord"]);
            note = Texte(textes["plan.note"]);
            note.style.color = Hex(0xffe28a);
            foreach (var etage in piratage.Plans)
                foreach (var piece in etage.noms) pieces.Add((etage, Texte(textes[piece.cle]), piece.place));
            foreach (var appareil in piratage.Appareils)
            {
                noms[appareil] = Texte(appareil.Id);
                noms[appareil].AddToClassList("appareil");
            }
            generateVisualContent += Dessiner;
            RegisterCallback<PointerDownEvent>(e => { if (e.button == 0) Toucher(e.localPosition); });
        }

        bool SansZone => Etage.zoneInconnue.width <= 0f;
        bool NoteALire => Etage.note != null && !Etage.note.Lue;

        Label Texte(string texte)
        {
            var label = new Label(texte) { pickingMode = PickingMode.Ignore };
            Add(label);
            return label;
        }

        public void Voir(PlanNiveau etage) => Etage = etage;

        public void Choisir(Appareil appareil, bool halo)
        {
            if (appareil != null) Etage = piratage.EtageDe(appareil);
            Selection = appareil;
            HaloVisible = halo;
            SelectionChangee?.Invoke();
        }

        void Toucher(Vector2 position)
        {
            Appareil proche = null;
            float min = RayonClic * Echelle;
            foreach (var appareil in piratage.Appareils)
            {
                float distance = Vector2.Distance(position, Ecran(appareil.SurLePlan));
                if (distance > min || !Affiche(appareil, out _)) continue;
                min = distance;
                proche = appareil;
            }
            // Un clic à côté, ou sur le même, enlève le choix.
            if (proche != Selection || proche != null) Choisir(proche == Selection ? null : proche, false);
        }

        bool Affiche(Appareil appareil, out Acces acces)
        {
            acces = piratage.AccesA(appareil, outil);
            var plan = Etage;
            return acces.Visible && piratage.EtageDe(appareil) == plan && (appareil.Reseau != Reseau.SRV || plan.ZoneDecouverte);
        }

        // ---------- Mètres vers écran ----------

        float Echelle
        {
            get
            {
                Vector2 t = Etage.taille + Vector2.one * 2 * Marge;
                return Mathf.Min(contentRect.width / t.x, contentRect.height / t.y);
            }
        }

        public Vector2 Ecran(Vector2 metres)
        {
            Vector2 ecart = (metres - Etage.taille / 2f) * Echelle;
            return contentRect.center + new Vector2(ecart.x, -ecart.y);
        }

        static void Placer(VisualElement element, Vector2 position)
        {
            element.style.left = position.x;
            element.style.top = position.y;
        }

        public void Rafraichir()
        {
            if (etageElias != piratage.EtageElias) Voir(etageElias = piratage.EtageElias);
            if (Selection != null && !Affiche(Selection, out _)) Choisir(null, false);
            if (float.IsNaN(contentRect.width) || contentRect.width < 1) return;
            var plan = Etage;
            var textes = piratage.Textes;
            inconnue.text = textes[plan.ZoneDecouverte ? "plan.serveur" : "plan.inconnue"];
            // Une fois la salle découverte, son nom monte pour laisser la place au serveur.
            Placer(inconnue, Ecran(plan.zoneInconnue.center + (plan.ZoneDecouverte ? Vector2.up * 1.2f : Vector2.zero)));
            Placer(salle, Ecran(plan.nomSalle));
            foreach (var (etage, label, place) in pieces)
            {
                label.style.display = etage == plan ? DisplayStyle.Flex : DisplayStyle.None;
                Placer(label, Ecran(place));
            }
            salle.style.display = plan.noms.Length == 0 ? DisplayStyle.Flex : DisplayStyle.None;
            inconnue.style.display = SansZone ? DisplayStyle.None : DisplayStyle.Flex;
            Placer(echelle, Ecran(plan.echelle + Vector2.down * 0.5f));
            Placer(nord, Ecran(plan.nord + Vector2.up * 0.5f));
            note.style.display = NoteALire ? DisplayStyle.Flex : DisplayStyle.None;
            if (NoteALire) Placer(note, Ecran(PositionNote + new Vector2(0f, -0.7f)));
            bool tousLesNoms = piratage.Plans.Length < 2 || piratage.Appareils.Count(a => Affiche(a, out _)) <= NomsMax;
            foreach (var (appareil, label) in noms)
            {
                bool affiche = Affiche(appareil, out Acces acces) && (tousLesNoms || appareil == Selection || HaloVisible && Relie(appareil));
                label.style.display = affiche ? DisplayStyle.Flex : DisplayStyle.None;
                if (!affiche) continue;
                bool enBas = appareil.SurLePlan.y < 1.5f;
                Placer(label, Ecran(appareil.SurLePlan + new Vector2(0, enBas ? 1.6f : -1.6f)));
                label.style.color = appareil == Selection ? Orange : acces.Utilisable ? Hex(0xeafff3) : Hex(0x93a3c7);
            }
            MarkDirtyRepaint();
        }

        bool Relie(Appareil appareil) => Selection != null && Array.IndexOf(Selection.Lies, appareil) >= 0;

        Vector2 PositionNote => Etage.VersPlan(Etage.note.transform.position);

        // ---------- Dessin ----------

        void Dessiner(MeshGenerationContext contexte)
        {
            var p = contexte.painter2D;
            var plan = Etage;
            float e = Echelle;
            if (e <= 0 || float.IsNaN(e)) return;

            void Ligne(Vector2 a, Vector2 b, Color couleur, float metres)
            {
                p.strokeColor = couleur;
                p.lineWidth = Mathf.Max(0.5f, metres * e);
                p.BeginPath(); p.MoveTo(Ecran(a)); p.LineTo(Ecran(b)); p.Stroke();
            }
            void Pointilles(Vector2 a, Vector2 b, Color couleur, float metres)
            {
                float longueur = Vector2.Distance(a, b);
                for (float d = 0; d < longueur; d += 0.45f)
                    Ligne(Vector2.MoveTowards(a, b, d), Vector2.MoveTowards(a, b, d + 0.25f), couleur, metres);
            }
            void Cadre(Rect r, Color couleur, float metres)
            {
                p.strokeColor = couleur; p.lineWidth = Mathf.Max(0.5f, metres * e);
                Chemin(r); p.Stroke();
            }
            void Chemin(Rect r)
            {
                p.BeginPath();
                p.MoveTo(Ecran(r.min)); p.LineTo(Ecran(new(r.xMax, r.yMin))); p.LineTo(Ecran(r.max)); p.LineTo(Ecran(new(r.xMin, r.yMax)));
                p.ClosePath();
            }
            void Cercle(Vector2 centre, float metres, Color? fond, Color? trait, float epaisseur, bool pointilles = false)
            {
                Vector2 c = Ecran(centre);
                if (fond is { } f) { p.fillColor = f; p.BeginPath(); p.Arc(c, metres * e, 0, 360); p.Fill(); }
                if (trait is not { } t) return;
                p.strokeColor = t; p.lineWidth = Mathf.Max(0.7f, epaisseur * e);
                if (!pointilles) { p.BeginPath(); p.Arc(c, metres * e, 0, 360); p.ClosePath(); p.Stroke(); return; }
                int n = Mathf.Max(8, Mathf.RoundToInt(metres * 10));
                for (int i = 0; i < n; i++) { p.BeginPath(); p.Arc(c, metres * e, i * 360f / n, (i + 0.55f) * 360f / n); p.Stroke(); }
            }

            var grille = Hex(0x1a3270);
            for (int x = 0; x <= plan.taille.x; x++) Ligne(new(x, -0.5f), new(x, plan.taille.y + 0.5f), grille, 0.025f);
            for (int y = 0; y <= plan.taille.y; y++) Ligne(new(-0.5f, y), new(plan.taille.x + 0.5f, y), grille, 0.025f);

            Vector2 elias = plan.VersPlan(piratage.transform.position);
            if (outil == Outil.Telephone && !piratage.SansSignal && plan == etageElias)
                Cercle(elias, piratage.PorteeTelephone, Hex(0x5fa0ff, 0.07f), Hex(0x7fb0ff, 0.6f), 0.05f, true);

            var meuble = Hex(0x6f8fd0);
            foreach (var m in plan.meubles)
            {
                Cadre(m.rect, meuble, 0.05f);
                if (m.cachette)
                {
                    Ligne(m.rect.min, m.rect.max, meuble, 0.05f);
                    Ligne(new(m.rect.xMin, m.rect.yMax), new(m.rect.xMax, m.rect.yMin), meuble, 0.05f);
                }
                if (m.bureau) Cadre(new Rect(m.rect.center - new Vector2(0.35f, 0.2f), new Vector2(0.7f, 0.4f)), meuble, 0.05f);
            }

            if (!plan.ZoneDecouverte && !SansZone)
            {
                Rect z = plan.zoneInconnue;
                z.min += Vector2.one * 0.15f; z.max -= Vector2.one * 0.15f;
                p.fillColor = Hex(0x13265a); Chemin(z); p.Fill();
                Pointilles(z.min, new(z.xMax, z.yMin), Doux, 0.05f); Pointilles(new(z.xMax, z.yMin), z.max, Doux, 0.05f);
                Pointilles(z.max, new(z.xMin, z.yMax), Doux, 0.05f); Pointilles(new(z.xMin, z.yMax), z.min, Doux, 0.05f);
            }
            p.lineCap = LineCap.Butt;
            foreach (var m in plan.murs) Ligne(m.de, m.a, Trait, m.interieur ? 0.14f : 0.2f);
            void Porte(PorteCode porte, PlanNiveau.Mur place)
            {
                if (porte == null) return;
                if (!porte.Ouverte) { Ligne(place.de, place.a, Rouge, 0.26f); return; }
                // Ouverte : vert, et un passage libre entre les deux montants.
                Ligne(place.de, Vector2.MoveTowards(place.de, place.a, 0.15f), Vert, 0.26f);
                Ligne(place.a, Vector2.MoveTowards(place.a, place.de, 0.15f), Vert, 0.26f);
            }
            Porte(plan.porteCode, plan.porte);
            foreach (var autre in plan.autresPortes) Porte(autre.porte, autre.place);
            if (NoteALire)
            {
                p.fillColor = Hex(0xffd84d);
                Chemin(new Rect(PositionNote - Vector2.one * 0.25f, Vector2.one * 0.5f));
                p.Fill();
            }

            // Armoire électrique : jaune et éclair, pour ne pas la confondre avec l'armoire réseau.
            if (plan.armoireElectrique.width > 0f)
            {
                Cadre(plan.armoireElectrique, Hex(0xffd84d), 0.1f);
                p.fillColor = Hex(0xffd84d);
                Vector2 eclair = plan.armoireElectrique.center + Vector2.left * 0.75f;
                p.BeginPath();
                p.MoveTo(Ecran(eclair + new Vector2(0.12f, 0.55f)));
                foreach (var (x, y) in new[] { (-0.26f, -0.08f), (-0.02f, -0.08f), (-0.12f, -0.55f), (0.26f, 0.1f), (0.02f, 0.1f) }) p.LineTo(Ecran(eclair + new Vector2(x, y)));
                p.ClosePath();
                p.Fill();
            }

            // Échelle et nord
            Vector2 g = plan.echelle + Vector2.left * 2.5f, d = plan.echelle + Vector2.right * 2.5f, bout = Vector2.up * 0.2f, nordHaut = plan.nord;
            Ligne(g, d, Doux, 0.06f);
            Ligne(g - bout, g + bout, Doux, 0.06f); Ligne(d - bout, d + bout, Doux, 0.06f);
            Ligne(nordHaut + Vector2.down * 1.7f, nordHaut, Doux, 0.06f);
            Ligne(nordHaut, nordHaut + new Vector2(-0.35f, -0.6f), Doux, 0.06f); Ligne(nordHaut, nordHaut + new Vector2(0.35f, -0.6f), Doux, 0.06f);

            if (outil == Outil.Ordinateur) DessinerPrises(Cadre, elias, p, e);

            foreach (var appareil in piratage.Appareils)
            {
                if (!Affiche(appareil, out Acces acces)) continue;
                Vector2 c = appareil.SurLePlan;
                bool choisi = appareil == Selection;
                Color couleur = choisi ? Orange : acces.Utilisable ? Vert : Gris;
                if (HaloVisible && Relie(appareil))
                    Cercle(c, 1.25f, new Color(1, 1, 1, 0.13f), new Color(1, 1, 1, 0.85f), 0.1f);
                // Le trait change aussi de forme : pointillé si inutilisable, double si sélectionné.
                Cercle(c, RayonAppareil, Hex(0x0a1838), couleur, choisi ? 0.13f : 0.08f, !acces.Utilisable);
                if (choisi) Cercle(c, 1f, null, couleur, 0.05f);
                DessinerIcone(p, appareil.Icone, Ecran(c), e / 24f, couleur);
                if (EstEteint(appareil)) Ligne(c + new Vector2(-0.5f, -0.5f), c + new Vector2(0.5f, 0.5f), Rouge, 0.12f);
                if (FaitDuBruit(appareil))
                    for (int i = 0; i < 2; i++)
                    {
                        float onde = Mathf.Repeat(Time.time * 1.2f + i * 0.5f, 1f);
                        Cercle(c, 1f + onde, null, new Color(couleur.r, couleur.g, couleur.b, 1f - onde), 0.1f);
                    }
                if (acces.ParLink) DessinerMaillon(p, Ecran(c + new Vector2(0.6f, 0.65f)), e, couleur);
            }

            if (plan != etageElias || plan.zoneAbsente.Contains(elias)) return;
            Cercle(elias, 0.75f, null, Hex(0x9cc4ff, 0.6f), 0.05f);
            Cercle(elias, 0.48f, null, Hex(0x9cc4ff), 0.06f);
            Cercle(elias, 0.24f, Color.white, null, 0);
        }

        static bool FaitDuBruit(Appareil appareil) =>
            appareil.TryGetComponent(out Sonnerie sonnerie) && sonnerie.Restante > 0f || appareil.TryGetComponent(out Radio radio) && radio.Allumee
            || appareil.TryGetComponent(out Ventilateur ventilateur) && ventilateur.Allume;

        static bool EstEteint(Appareil appareil) =>
            appareil.TryGetComponent(out CameraSurveillance camera) && !camera.EnService
            || appareil.TryGetComponent(out Eclairage eclairage) && (eclairage.SansCourant || !eclairage.Allume);

        void DessinerPrises(Action<Rect, Color, float> cadre, Vector2 elias, Painter2D p, float e)
        {
            foreach (var prise in piratage.Prises)
            {
                if (!prise.isActiveAndEnabled || piratage.EtageDe(prise) != Etage || prise.Reseau == Reseau.SRV && !Etage.ZoneDecouverte) continue;
                bool branchee = prise == piratage.PriseBranchee;
                Vector3 t = prise.transform.lossyScale;
                Vector2 c = Etage.VersPlan(prise.transform.position);
                cadre(new Rect(c.x - t.x / 2, c.y - t.z / 2, t.x, t.z), branchee ? Vert : Hex(0xffd9b0), 0.08f);
                if (!branchee) continue;
                p.strokeColor = Orange; p.lineWidth = 0.12f * e;
                p.BeginPath(); p.MoveTo(Ecran(c));
                p.QuadraticCurveTo(Ecran((c + elias) / 2 + Vector2.down * 0.7f), Ecran(elias));
                p.Stroke();
            }
        }

        static void DessinerMaillon(Painter2D p, Vector2 c, float e, Color couleur)
        {
            p.fillColor = couleur; p.BeginPath(); p.Arc(c, 0.36f * e, 0, 360); p.Fill();
            p.strokeColor = Hex(0x0a1838); p.lineWidth = 0.07f * e;
            p.BeginPath(); p.Arc(c + Vector2.left * 0.11f * e, 0.12f * e, 0, 360); p.ClosePath(); p.Stroke();
            p.BeginPath(); p.Arc(c + Vector2.right * 0.11f * e, 0.12f * e, 0, 360); p.ClosePath(); p.Stroke();
        }

        // Icônes dessinées dans un carré de 24 x 24, comme dans la maquette.
        static void DessinerIcone(Painter2D p, Icone icone, Vector2 centre, float u, Color couleur)
        {
            p.strokeColor = couleur; p.lineWidth = Mathf.Max(0.8f, 1.7f * u);
            Vector2 P(float x, float y) => centre + new Vector2(x - 12, y - 12) * u;
            void Trace(bool ferme, params float[] v)
            {
                p.BeginPath(); p.MoveTo(P(v[0], v[1]));
                for (int i = 2; i < v.Length; i += 2) p.LineTo(P(v[i], v[i + 1]));
                if (ferme) p.ClosePath();
                p.Stroke();
            }
            void Boite(float x, float y, float l, float h) => Trace(true, x, y, x + l, y, x + l, y + h, x, y + h);
            switch (icone)
            {
                case Icone.Distributeur: Boite(6, 3, 12, 18); Boite(9, 6, 6, 5); Trace(false, 9, 15, 15, 15); break;
                case Icone.Porte: Boite(6, 3, 12, 18); Trace(false, 14, 12, 15.5f, 12); break;
                case Icone.Camera: Boite(3, 8, 12, 9); Trace(false, 15, 11, 21, 8, 21, 17, 15, 14); break;
                case Icone.Serveur:
                    for (int i = 0; i < 3; i++) { Boite(5, 4 + 6 * i, 14, 5); Trace(false, 8, 6.5f + 6 * i, 9.5f, 6.5f + 6 * i); }
                    break;
                case Icone.Radio:
                    Boite(3, 9, 18, 11); Trace(false, 7, 9, 16, 4); Trace(false, 14, 13, 18, 13); Trace(false, 14, 16, 18, 16);
                    p.BeginPath(); p.Arc(P(8.5f, 14.5f), 2.6f * u, 0, 360); p.ClosePath(); p.Stroke();
                    break;
                case Icone.Interphone:
                    Boite(6, 3, 12, 18); Boite(9, 6, 6, 5); Trace(false, 9, 14, 15, 14); Trace(false, 9, 17, 15, 17);
                    break;
                case Icone.Ordinateur: Boite(3, 4, 18, 12); Trace(false, 12, 16, 12, 20); Trace(false, 7, 20, 17, 20); break;
                case Icone.Four: Boite(4, 3, 16, 18); Boite(7, 10, 10, 8); Trace(false, 7, 6.5f, 9, 6.5f); Trace(false, 11, 6.5f, 13, 6.5f); Trace(false, 15, 6.5f, 17, 6.5f); break;
                case Icone.Hotte: Boite(9, 3, 6, 7); Trace(true, 9, 10, 15, 10, 21, 16, 3, 16); Trace(false, 8, 19, 8, 21); Trace(false, 12, 19, 12, 21); Trace(false, 16, 19, 16, 21); break;
                case Icone.Ascenseur: Boite(4, 3, 16, 18); Trace(true, 9, 7, 12, 11, 6, 11); Trace(true, 15, 17, 18, 13, 12, 13); break;
                case Icone.Compteur:
                    Boite(4, 3, 16, 18); Trace(false, 8, 17.5f, 16, 17.5f); Trace(false, 12, 10, 14.5f, 7.5f);
                    p.BeginPath(); p.Arc(P(12, 10), 4.2f * u, 0, 360); p.ClosePath(); p.Stroke();
                    break;
                case Icone.Lumiere:
                    p.BeginPath(); p.Arc(P(12, 10), 5.5f * u, 135, 405); p.LineTo(P(15, 17)); p.LineTo(P(9, 17)); p.ClosePath(); p.Stroke();
                    Trace(false, 10, 20.5f, 14, 20.5f);
                    break;
            }
        }
    }
}
