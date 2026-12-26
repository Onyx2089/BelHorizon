using System.Linq;
using UnityEngine;
using UnityEngine.Rendering.Universal;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Le tableau à compléter, ses quatre pièces cachées dans l'appartement, et la cassette d'Hélène à écouter sur Moka.</summary>
    public static partial class ConstructeurSalleDeTest
    {
        static TableauEnquete Enquete(Transform racine, Piratage piratage, Interfaces interfaces, UIDocument affichage, System.Func<string, Pensee> penser)
        {
            var couleurs = Couleurs();
            Transform salon = racine.Find("Salon, objets");
            var elias = Object.FindAnyObjectByType<DeplacementElias>();
            var moka = Object.FindAnyObjectByType<Moka>();
            var vueElias = elias.GetComponentInChildren<Camera>();
            GameObject Mobile(string nom, Transform parent, Vector3 place)
            {
                var objet = Modele(nom, parent, place, couleurs);
                foreach (var morceau in objet.GetComponentsInChildren<Transform>()) morceau.gameObject.isStatic = false;
                return objet;
            }

            // ---------- Le tableau ----------
            var tableau = new GameObject("Tableau d'enquête").AddComponent<TableauEnquete>();
            tableau.transform.SetParent(racine, false);
            tableau.transform.localPosition = new Vector3(8.72f, 1.4f, 7.1f);
            // Devant le tableau, l'avant va vers le mur et la droite vers l'entrée.
            tableau.transform.localRotation = Quaternion.Euler(0, 90, 0);
            var son = tableau.GetComponent<AudioSource>();
            son.playOnAwake = false;
            son.spatialBlend = 1;

            Vector3 mur = new(8.775f, 0, 7.1f);
            string[] noms = { "badge", "lettre", "carnet", "cassette" };
            string Majuscule(string nom) => char.ToUpper(nom[0]) + nom[1..];
            Ampoule("Lumière du tableau", salon, new Vector3(7.75f, 2.2f, 7.1f), new Color32(0xff, 0xdc, 0xb8, 255), 1.4f, 3.6f, LightShadows.None);
            var lampe = new GameObject("Lampe du tableau").AddComponent<Lampes>();
            lampe.transform.SetParent(salon, false);
            Regler(lampe, ("ligne", ""), ("lumieres", new Object[] { salon.Find("Lumière du tableau").GetComponent<Light>() }), ("lueurs", new Object[0]), ("duree", 1.5f));

            var vue = new GameObject("Vue du tableau").AddComponent<Camera>();
            vue.transform.SetParent(racine, false);
            vue.CopyFrom(vueElias);
            vue.targetTexture = null;
            vue.nearClipPlane = 0.02f;
            var image = vue.GetUniversalAdditionalCameraData();
            image.renderPostProcessing = true;
            image.antialiasing = AntialiasingMode.SubpixelMorphologicalAntiAliasing;
            vue.enabled = false;

            Regler(tableau, ("piratage", piratage), ("punaise", Clip("Punaise")), ("distance", 2f), ("angle", 35f), ("noms", noms),
                ("places", noms.Select(n => (Object)Mobile("Vide" + Majuscule(n), salon, mur)).ToArray()),
                ("pieces", noms.Select(n => (Object)Mobile("Pose" + Majuscule(n), salon, mur)).ToArray()),
                ("pensees", noms.Select(n => (Object)penser(n)).ToArray()),
                ("zoneAvant", Mobile("TableauAttente", salon, mur)), ("zoneApres", Mobile("TableauFinal", salon, mur)), ("lampe", lampe),
                ("vue", vue), ("vueElias", vueElias), ("elias", elias), ("interfaces", interfaces), ("affichage", affichage));

            // ---------- Les pièces à trouver ----------
            PieceTableau Piece(string nom, string style, string piece, Vector3 place, Quaternion rotation)
            {
                var objet = Mobile("Trouve" + Majuscule(nom), racine.Find(piece), place);
                objet.transform.localRotation = rotation * objet.transform.localRotation;
                var trouvee = objet.AddComponent<PieceTableau>();
                Regler(trouvee, ("piratage", piratage), ("texte", "piece." + nom), ("style", style), ("affichage", affichage), ("interfaces", interfaces),
                    ("nom", nom), ("tableau", tableau), ("distance", 1.9f), ("angle", 20f));
                return trouvee;
            }
            Piece("lettre", "altea", "Cuisine, objets", new Vector3(2.62f, 0.752f, 8.82f), Quaternion.identity);
            Piece("carnet", "blanc", "Atelier, objets", new Vector3(10.62f, 0.752f, 1.69f), Quaternion.identity);
            Piece("cassette", "blanc", "Chambre d'Elias, objets", new Vector3(3.5f, 0.753f, 3.64f), Quaternion.Euler(0, 180, 0));

            // Le badge est debout dans l'armoire à miroir, face à celui qui l'ouvre.
            var bain = racine.Find("Salle de bain, objets");
            var battant = Mobile("PorteMiroir", bain, new Vector3(12.7675f, 1.7f, 6.02f)).transform;
            var porte = new GameObject("Porte de l'armoire à miroir").AddComponent<PorteArmoire>();
            porte.transform.SetParent(bain, false);
            porte.transform.localPosition = new Vector3(12.76f, 1.7f, 5.84f);
            Regler(porte, ("piratage", piratage), ("battant", battant), ("distance", 1.6f), ("angle", 25f));
            var badge = Piece("badge", "altea", "Salle de bain, objets", new Vector3(12.85f, 1.662f, 5.83f), Quaternion.LookRotation(new Vector3(0.12f, 1, 0), new Vector3(-1, 0.12f, 0)));
            Regler(badge, ("cache", porte), ("distance", 1.6f));

            // ---------- Le lecteur de cassette, à gauche de Moka ----------
            var lecteur = Modele("Lecteur", salon, new Vector3(5.69f, 0.7515f, 11.06f), couleurs).AddComponent<LecteurCassette>();
            Regler(lecteur, ("piratage", piratage), ("moka", moka), ("tableau", tableau), ("elias", elias), ("distance", 1.7f), ("angle", 25f),
                ("cassette", Mobile("LecteurCassette", salon, new Vector3(5.69f, 0.7515f, 11.06f))));
            Regler(Object.FindAnyObjectByType<VoixMoka>(), ("tableau", tableau));
            return tableau;
        }
    }
}
