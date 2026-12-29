using System.Collections.Generic;
using System.Linq;
using UnityEngine;

namespace Belhorizon
{
    /// <summary>Appareils piratables des deux étages, en plus de ceux du réveil. Jamais ceux d'un endroit secret.</summary>
    public static partial class ConstructeurSalleDeTest
    {
        // Renvoie le plan du rez-de-chaussée.
        static PlanNiveau AppareilsDesEtages(Transform racine, GameObject elias)
        {
            Transform rez = GameObject.Find("Rez-de-chaussée").transform, objets = rez.Find("Rez-de-chaussée, objets"), meubles = rez.Find("Meubles");
            Appareil Poser(Transform parent, string id, Reseau reseau, Icone icone, Vector3 place, float x, float z)
            {
                var point = new GameObject("Appareil " + id).transform;
                point.SetParent(parent, false);
                point.localPosition = place;
                return Appareil(point, id, reseau, icone, x, z);
            }
            AudioSource Son(Appareil appareil)
            {
                var source = appareil.gameObject.AddComponent<AudioSource>();
                source.playOnAwake = false;
                source.loop = true;
                source.spatialBlend = 1;
                source.volume = 0.4f;
                source.minDistance = 1.5f;
                source.maxDistance = 14;
                return source;
            }
            void Sonne(Appareil appareil, float duree, string son = "Interphone")
            {
                Son(appareil);
                Regler(appareil.gameObject.AddComponent<Sonnerie>(), ("duree", duree), ("son", Clip(son)));
            }
            var four = racine.Find("Four et hotte");
            void Ventile(Appareil appareil, string pales, Vector3 axe, float vitesse, float volume, Lampes lumiere)
            {
                Son(appareil);
                Regler(appareil.gameObject.AddComponent<Ventilateur>(), ("axe", axe), ("vitesse", vitesse), ("volume", volume), ("souffle", Clip("Ventilateur")));
                if (pales != null) Regler(appareil.GetComponent<Ventilateur>(), ("pales", four.Find(pales)));
                if (lumiere != null) Regler(appareil.GetComponent<Ventilateur>(), ("lumiere", lumiere));
            }
            void Eclaire(Appareil appareil, string zone, Lampes lampes) => Regler(appareil.gameObject.AddComponent<Eclairage>(), ("zone", zone), ("lampes", lampes));
            Lampes Allumees(string nom, Transform parent, Light[] lumieres, Renderer[] lueurs, bool auDepart = true)
            {
                if (lumieres.Length == 0 || lueurs.Length == 0) throw new System.ArgumentException(nom + " : lumière introuvable");
                var groupe = new GameObject(nom).AddComponent<Lampes>();
                groupe.transform.SetParent(parent, false);
                Regler(groupe, ("lumieres", lumieres.Cast<Object>().ToArray()), ("lueurs", lueurs.Cast<Object>().ToArray()), ("allumeAuDepart", auDepart ? 1 : 0), ("duree", 0.4f));
                return groupe;
            }
            Renderer[] Brillants(Transform parent) => parent.GetComponentsInChildren<MeshRenderer>().Where(r => r.sharedMaterials.Any(m => m.IsKeywordEnabled("_EMISSION"))).ToArray();

            // ---------- Appartement, public ----------
            Lampes Moka(string piece, string nom) => racine.Find(piece + ", objets/" + nom).GetComponent<Lampes>();
            Eclaire(Poser(racine, "LAM-02", Reseau.Public, Icone.Lumiere, new(4.75f, 1.9f, 5.2f), 6.4f, 4.55f), "entree", Moka("Entrée", "Lampes de l'entrée"));
            Eclaire(Poser(racine, "LAM-03", Reseau.Public, Icone.Lumiere, new(2.2f, 1.7f, 9.1f), 2.2f, 8.7f), "cuisine", Moka("Cuisine", "Lampes de la cuisine"));
            Eclaire(Poser(racine, "LAM-04", Reseau.Public, Icone.Lumiere, new(2.7f, 1, 3.46f), 1.5f, 6), "elias", Moka("Chambre d'Elias", "Lampes de la chambre d'Elias"));
            Eclaire(Poser(racine, "LAM-05", Reseau.Public, Icone.Lumiere, new(12.6f, 0.95f, 9.5f), 12.1f, 9), "helene", Moka("Chambre d'Hélène", "Lampes de la chambre d'Hélène"));
            Eclaire(Poser(racine, "LAM-06", Reseau.Public, Icone.Lumiere, new(12.4f, 2, 5.65f), 12.1f, 5.6f), "bain", Moka("Salle de bain", "Lampes de la salle de bain"));
            var palier = racine.Find("Palier, objets");
            Eclaire(Poser(racine, "LAM-07", Reseau.Public, Icone.Lumiere, new(5, 2.4f, 1.55f), 5.1f, 1.95f), "palier",
                Allumees("Lampes du palier", palier, palier.GetComponentsInChildren<Light>(), Brillants(palier)));
            Ventile(Poser(racine, "FOU-01", Reseau.Public, Icone.Four, new(2.54f, 0.45f, 11.28f), 1.4f, 11.1f), "FourVentilateur", Vector3.forward, 5, 0,
                Allumees("Lumière du four allumée", four, four.GetComponentsInChildren<Light>(), Brillants(four), false));
            Ventile(Poser(racine, "HOT-01", Reseau.Public, Icone.Hotte, new(2.52f, 1.7f, 11.7f), 3.05f, 11.1f), null, Vector3.up, 0, 0.12f, null);
            Regler(Trouver("HOT-01").GetComponent<Ventilateur>(), ("ecoute", Entendre(Trouver("HOT-01"), racine, elias, ToutAppartement)));

            // ---------- Rez-de-chaussée, public ----------
            Appareil Trouver(string id) => racine.GetComponentsInChildren<Appareil>().Single(a => a.Id == id);
            Lampes Groupe(string nom, string modele, params string[] lampes) => Allumees(nom, rez,
                rez.Find("Lumières").GetComponentsInChildren<Light>().Where(l => lampes.Any(n => l.name.StartsWith(n))).ToArray(), Brillants(objets.Find(modele)));
            Sonne(Poser(rez, "INT-02", Reseau.Public, Icone.Interphone, new(0.35f, 0.8f, 4.5f), 2.75f, 3.85f), 4);
            Sonne(Poser(rez, "ASC-01", Reseau.Public, Icone.Ascenseur, new(8.56f, 1.3f, 6.05f), 8.2f, 6.35f), 3, "Ascenseur");
            Eclaire(Poser(rez, "LAM-11", Reseau.Public, Icone.Lumiere, new(7.6f, 2.6f, 3.6f), 7, 3.6f), "couloir",
                Groupe("Lampes du couloir", "RezLampeCouloir", "Hublot de la sortie", "Hublot du couloir", "Hublot du local", "Hublot de l'ascenseur"));
            Eclaire(Poser(rez, "LAM-12", Reseau.Public, Icone.Lumiere, new(11.5f, 2.6f, 6.3f), 12.3f, 6), "velos", Groupe("Lampes des vélos", "RezLampeVelos", "Hublot des vélos"));
            Eclaire(Poser(rez, "LAM-13", Reseau.Public, Icone.Lumiere, new(7.5f, 2.6f, 1.2f), 9.1f, 1.45f), "poubelles", Groupe("Lampes des poubelles", "RezLampePoubelles", "Hublot des poubelles"));

            // ---------- Rez-de-chaussée, privé : il faut le câble, sur l'armoire du local ----------
            Regler(meubles.Find("Armoire réseau du local").gameObject.AddComponent<Prise>(), ("reseau", (int)Reseau.RDC));
            var neon = Poser(rez, "LAM-14", Reseau.RDC, Icone.Lumiere, new(15.7f, 2.6f, 3.6f), 14.4f, 2.5f);
            Eclaire(neon, "local", Groupe("Néon du local", "RezLampeLocal", "Néon du local technique"));
            var compteurs = Poser(rez, "CPT-01", Reseau.RDC, Icone.Compteur, new(15.5f, 1, 5.3f), 15.5f, 4.9f);

            Transform battant = objets.Find("PorteSortie"), ferme = objets.Find("SortieCadenas"), ouvert = objets.Find("SortieCadenasOuvert"), collision = meubles.Find("Porte de sortie");
            ferme.SetParent(battant, true);
            ouvert.SetParent(battant, true);
            foreach (var morceau in battant.GetComponentsInChildren<Transform>()) morceau.gameObject.isStatic = false;
            collision.gameObject.isStatic = false;
            var sortie = Appareil(battant, "P-03", Reseau.RDC, Icone.Porte, 0.95f, 3.6f);
            var serrure = battant.gameObject.AddComponent<PorteBattante>();
            // Trois secondes : trop court pour revenir du local en courant. Elle s'ouvre vers dehors.
            Regler(serrure, ("code", ""), ("dureeOuverture", 3f), ("dureeMouvement", 0.8f), ("charniere", new Vector3(0, 0, -0.572f)), ("angle", -90f), ("elias", elias.GetComponent<CharacterController>()),
                ("collision", collision), ("cadenasFerme", ferme.GetComponentInChildren<Renderer>()), ("cadenasOuvert", ouvert.GetComponentInChildren<Renderer>()));
            Regler(compteurs, ("lies", new Object[] { sortie, neon }));
            Regler(sortie, ("lies", new Object[] { compteurs }));
            Regler(neon, ("lies", new Object[] { compteurs }));

            // ---------- Plan ----------
            var plan = new GameObject("Plan du rez-de-chaussée").AddComponent<PlanNiveau>();
            plan.etage = "plan.rez";
            plan.taille = new Vector2(18, 8);
            var murs = MursRez.Select(m => new PlanNiveau.Mur { de = new(m.x1, m.z1), a = new(m.x2, m.z2), interieur = m.nom.StartsWith("Vélos, bas") || m.nom.StartsWith("Ascenseur et") }).ToList();
            murs.Add(new PlanNiveau.Mur { de = new(2.4f, 4.8f), a = new(2.4f, 7.9f) });
            murs.Add(new PlanNiveau.Mur { de = new(2.4f, 7.9f), a = new(5.7f, 7.9f) });
            plan.murs = murs.ToArray();
            // Comme à l'étage : ce qui est piratable n'est pas dessiné avec les meubles.
            var absents = new HashSet<string> { "Porte de sortie", "Interphone de la sortie", "Compteurs", "Armoire réseau du local" };
            plan.meubles = MeublesRez.Where(m => !absents.Contains(m.nom)).Select(m => new PlanNiveau.Meuble { rect = Rect.MinMaxRect(m.x1, m.z1, m.x2, m.z2) }).ToArray();
            plan.noms = new[]
            {
                new PlanNiveau.Nom { cle = "plan.couloir", place = new(4.9f, 3.6f) }, new PlanNiveau.Nom { cle = "plan.escalier", place = new(4, 6.3f) },
                new PlanNiveau.Nom { cle = "plan.velos", place = new(10.6f, 6) }, new PlanNiveau.Nom { cle = "plan.poubelles", place = new(6.8f, 1.7f) },
                new PlanNiveau.Nom { cle = "plan.local", place = new(16.7f, 2.5f) },
            };
            plan.porteCode = serrure;
            plan.porte = new PlanNiveau.Mur { de = new(0, 3), a = new(0, 4.2f) };
            plan.echelle = new Vector2(2.4f, 1);
            plan.nord = new Vector2(16, 8.2f);
            return plan;
        }

        // Un son qu'on n'entend que depuis ces pièces de l'appartement.
        static Ecoute Entendre(Component objet, Transform racine, GameObject elias, params Rect[] pieces)
        {
            var ecoute = objet.gameObject.AddComponent<Ecoute>();
            var zones = pieces.Select(p =>
            {
                var zone = new GameObject("Écoute, " + objet.name).AddComponent<ZoneEcoute>();
                zone.transform.SetParent(racine, false);
                zone.transform.localPosition = new Vector3(p.center.x, 0, p.center.y);
                zone.transform.localScale = new Vector3(p.width, 1, p.height);
                Regler(zone, ("hauteur", 2.6f));
                return (Object)zone;
            }).ToArray();
            Regler(ecoute, ("elias", elias.transform), ("pieces", zones));
            return ecoute;
        }

        static readonly Rect ToutAppartement = Rect.MinMaxRect(0, 3, 13, 12);

        // Le mot collé sur l'ascenseur, et la porte de sortie.
        static void MotEtSortie(GameObject elias, Piratage piratage, Interfaces interfaces, UnityEngine.UIElements.UIDocument affichage, Lecture lecture)
        {
            var rez = GameObject.Find("Rez-de-chaussée").transform;
            var mot = new GameObject("Mot de l'ascenseur").AddComponent<MotAffiche>();
            mot.transform.SetParent(rez, false);
            mot.transform.localPosition = new Vector3(8.56f, 1.51f, 6.29f);
            Regler(mot, ("piratage", piratage), ("texte", "mot.ascenseur"), ("interfaces", interfaces), ("distance", 1.7f), ("angle", 25f));
            LuDePres(mot, lecture, Feuille("LuAscenseur", rez.Find("Rez-de-chaussée, objets"), 9, 0, 6.05f), Vector3.left, Vector3.up);

            // Devant le battant, côté couloir : sans touche ni code, elle doit dire pourquoi elle reste fermée.
            var refus = new GameObject("Refus de la sortie").transform;
            refus.SetParent(rez, false);
            refus.localPosition = new Vector3(0.15f, 1.3f, 3.6f);
            Regler(refus.gameObject.AddComponent<PorteVerrouillee>(), ("piratage", piratage), ("message", "aide.verrouilleeReseau"), ("porte", rez.GetComponentInChildren<PorteBattante>()), ("distance", 1.8f), ("angle", 40f));

            var sortie = new GameObject("Sortie, dehors").AddComponent<SortieDuNiveau>();
            sortie.transform.SetParent(rez, false);
            sortie.transform.localPosition = new Vector3(-1.65f, 0, 3.6f);
            sortie.transform.localScale = new Vector3(2.7f, 1, 4.4f);
            Regler(sortie, ("elias", elias.transform), ("interfaces", interfaces), ("piratage", piratage), ("affichage", affichage),
                ("scene", "Agence"), ("titre", "agence.titre"), ("sousTitre", "agence.mission"));
        }
    }
}
