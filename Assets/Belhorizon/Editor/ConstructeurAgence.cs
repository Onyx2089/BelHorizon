using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>
    /// Construit l'agence Altéa (mission 1) avec le repère du plan : X à droite, Z vers le haut, origine au coin en bas à gauche.
    /// Elle donne sur une rue, faite dans ConstructeurRue.cs.
    /// </summary>
    public static partial class ConstructeurSalleDeTest
    {
        const string CheminAgence = Dossier + "/Scenes/Agence.unity";
        // L'agence, le trottoir et la cour. Son coin en bas à gauche est aussi celui du plan du téléphone.
        static readonly Rect Dalle = Rect.MinMaxRect(-3, -5.5f, 20, 12);

        static readonly (string nom, float x1, float z1, float x2, float z2, bool debut, bool fin)[] MursAgence =
        {
            ("Façade, gauche de la vitrine", 0, 0, 1.2f, 0, true, false),
            ("Façade, entre la vitrine et la porte de service", 4.5f, 0, 9.8f, 0, false, false),
            ("Façade, droite de la porte de service", 11, 0, 17, 0, false, true),
            ("Mur de droite", 17, 0, 17, 10, true, true),
            ("Mur du haut", 0, 10, 17, 10, true, true),
            ("Mur de gauche", 0, 0, 0, 10, true, true),
            ("Accueil et pause", 5, 0, 5, 3.7f, false, false),
            ("Accueil, archives et bureaux", 5, 5, 5, 7.2f, false, false),
            ("Archives et bureaux", 5, 8.6f, 5, 10, false, false),
            ("Accueil et archives", 0, 5.5f, 5, 5.5f, false, false),
            ("Pause et bureaux, gauche", 5, 3.5f, 8.7f, 3.5f, false, false),
            ("Pause et bureaux, droite", 10, 3.5f, 12, 3.5f, false, false),
            ("Pause et serveur", 12, 0, 12, 3.8f, false, false),
            ("Bureaux, serveur et chef", 12, 5, 12, 8.1f, false, false),
            ("Bureaux et chef", 12, 9.3f, 12, 10, false, false),
            ("Serveur et chef", 12, 5.5f, 17, 5.5f, false, false),
        };

        // Le mur reprend entre « bas » et « haut ».
        static readonly (string nom, float x1, float z1, float x2, float z2, float bas, float haut)[] DessusAgence =
        {
            ("Vitrine, dessous", 2.8f, 0, DroiteVitrine, 0, 0, 0.5f),
            ("Vitrine, dessus", 1.2f, 0, DroiteVitrine, 0, 2.4f, HauteurMur),
            ("Dessus de la porte de service", 9.8f, 0, 11, 0, HauteurPorte, HauteurMur),
            ("Dessus, accueil vers bureaux", 5, 3.7f, 5, 5, HauteurPorte, HauteurMur),
            ("Dessus, archives vers bureaux", 5, 7.2f, 5, 8.6f, HauteurPorte, HauteurMur),
            ("Dessus, bureaux vers pause", 8.7f, 3.5f, 10, 3.5f, HauteurPorte, HauteurMur),
            ("Dessus de la porte à code", 12, 3.8f, 12, 5, HauteurPorte, HauteurMur),
            ("Dessus, bureaux vers chef", 12, 8.1f, 12, 9.3f, HauteurPorte, HauteurMur),
        };
        // Porte automatique de l'accueil, dans la vitrine : du bord gauche de la vitrine jusqu'à ce X.
        // Provisoire, comme les textes du chef.
        const string CodeServeur = "2864";
        const float GauchePorte = 1.2f, DroitePorte = 2.8f, DroiteVitrine = 4.5f, HautVitrine = 2.4f;

        enum Sorte { Meuble, Bureau, Cachette, Piratable }

        // Centre X, centre Z, taille X, taille Z, hauteur. Le tableau du plan, puis le mobilier lu sur l'image.
        static readonly (string nom, float x, float z, float tx, float tz, float h, Sorte sorte)[] MeublesAgence =
        {
            ("Armoire réseau", 11.25f, 9.65f, 0.9f, 0.5f, 1.6f, Sorte.Piratable),
            ("Serveur", 16.45f, 2.6f, 0.7f, 1.6f, 1.6f, Sorte.Piratable),
            ("Machine à café", 5.8f, 0.55f, 0.95f, 0.65f, 1.5f, Sorte.Piratable),
            ("Panneau de l'accueil", 3, 3.15f, 1.6f, 0.3f, 2, Sorte.Meuble),
            ("Banquette", 0.7f, 3.4f, 0.8f, 2, 0.8f, Sorte.Meuble),
            ("Plante", 0.65f, 0.7f, 0.6f, 0.6f, 1.2f, Sorte.Meuble),
            ("Étagère des archives", 2.4f, 9.6f, 3.6f, 0.5f, 2, Sorte.Meuble),
            ("Boîte 12", 4.54f, 9.61f, 0.54f, 0.48f, 0.76f, Sorte.Meuble),
            ("Cachette, bureaux, gauche", 6.6f, 5.7f, 1.8f, 0.8f, 1.1f, Sorte.Cachette),
            ("Cachette, bureaux, milieu", 9.6f, 5.7f, 1.8f, 0.8f, 1.1f, Sorte.Cachette),
            ("Cachette, bureaux, droite", 10.6f, 8.2f, 0.8f, 1.8f, 1.1f, Sorte.Cachette),
            ("Bureau des employés", 6.9f, 9.35f, 1.8f, 0.8f, 0.75f, Sorte.Bureau),
            ("Cachette, pause", 8.1f, 1.9f, 1.8f, 0.8f, 1.1f, Sorte.Cachette),
            ("Bureau du chef", 15.1f, 8.65f, 1.8f, 0.9f, 0.75f, Sorte.Bureau),
            ("Placard du chef", 12.85f, 9.6f, 1.1f, 0.5f, 1.6f, Sorte.Meuble),
            ("Chaise du visiteur", 15.1f, 7.63f, 0.46f, 0.48f, 0.84f, Sorte.Meuble),
            // Le café privé du chef
            ("Buffet du chef", 14.35f, 5.85f, 1.66f, 0.48f, 0.86f, Sorte.Meuble),
            ("Fauteuil du chef, mur", 15.8f, 6.06f, 0.72f, 0.72f, 0.82f, Sorte.Meuble),
            ("Fauteuil du chef, bureau", 16.45f, 7.12f, 0.72f, 0.72f, 0.82f, Sorte.Meuble),
            ("Table du chef", 16.56f, 6.22f, 0.46f, 0.46f, 0.46f, Sorte.Meuble),
            // Les baies de la salle serveur : on fait le tour du bloc du milieu, et le devant du serveur reste libre.
            ("Baies, fond", 14.8f, 5.14f, 3.2f, 0.52f, 1.55f, Sorte.Meuble),
            ("Baies, côté porte", 12.37f, 1.75f, 0.54f, 3.2f, 1.55f, Sorte.Meuble),
            ("Baies, milieu", 14.2f, 2.6f, 1.6f, 1, 1.55f, Sorte.Meuble),
            ("Baie, après le serveur", 16.64f, 4.1f, 0.52f, 0.8f, 1.55f, Sorte.Meuble),
            ("Baie, avant le serveur", 16.64f, 1.25f, 0.52f, 0.8f, 1.55f, Sorte.Meuble),
            ("Batteries", 15.12f, 0.35f, 2.3f, 0.5f, 0.95f, Sorte.Meuble),
        };

        // Objets de Blender/agence.py : modèle, place, et les cubes dont ils ne gardent que la collision.
        static readonly (string modele, float x, float y, float z, string[] cubes)[] ObjetsAgence =
        {
            ("AgencePanneau", 3, 0, 3.15f, new[] { "Panneau de l'accueil" }),
            ("AgenceBanquette", 0.7f, 0, 3.4f, new[] { "Banquette" }),
            ("AgencePlante", 0.65f, 0, 0.7f, new[] { "Plante" }),
            ("AgenceMurAccueil", 4.888f, 0, 1.85f, new string[0]),
            ("AgenceCloison", 6.6f, 0, 5.7f, new[] { "Cachette, bureaux, gauche" }),
            ("AgenceCloison", 9.6f, 0, 5.7f, new[] { "Cachette, bureaux, milieu" }),
            ("AgenceCloisonDroite", 10.6f, 0, 8.2f, new[] { "Cachette, bureaux, droite" }),
            ("AgenceBureau", 6.9f, 0, 9.35f, new[] { "Bureau des employés" }),
            ("AgenceArmoire", 11.25f, 0, 9.65f, new[] { "Armoire réseau" }),
            ("AgenceMurBureaux", 9.25f, 0, 9.888f, new string[0]),
            ("AgenceEtagere", 2.4f, 0, 9.6f, new[] { "Étagère des archives" }),
            ("AgenceMurArchives", 0.112f, 0, 7.4f, new string[0]),
            ("AgenceComptoir", 8.1f, 0, 1.9f, new[] { "Cachette, pause" }),
            ("AgenceCafe", 5.8f, 0, 0.55f, new[] { "Machine à café" }),
            ("AgenceMurPause", 6.9f, 0, 3.388f, new string[0]),
            ("AgenceBureauChef", 15.1f, 0, 8.65f, new[] { "Bureau du chef" }),
            ("AgencePlacard", 12.85f, 0, 9.6f, new[] { "Placard du chef" }),
            ("AgenceServeur", 16.45f, 0, 2.6f, new[] { "Serveur" }),
            ("AgenceMurChef", 15.1f, 0, 9.888f, new string[0]),
            ("AgenceMurServeur", 14.4f, 0, 0.112f, new string[0]),
            // Objets de Blender/agence_suite.py
            ("AgencePorteEtage", 5.545f, 0, 9.886f, new string[0]),
            ("AgenceChaiseVisiteur", 0, 0, 0, new[] { "Chaise du visiteur" }),
            ("AgenceCafeChef", 0, 0, 0, new[] { "Buffet du chef", "Fauteuil du chef, mur", "Fauteuil du chef, bureau", "Table du chef" }),
            ("AgenceSalleServeur", 0, 0, 0, new[] { "Baies, fond", "Baies, côté porte", "Baies, milieu", "Baie, après le serveur", "Baie, avant le serveur", "Batteries" }),
            ("AgenceBoite12", 0, 0, 0, new[] { "Boîte 12" }),
            ("AgencePrises", 0, 0, 0, new string[0]),
            ("AgencePlafond", 0, 0, 0, new string[0]),
            ("AgenceSol", 0, 0, 0, new string[0]),
            ("AgenceMurs", 0, 0, 0, new string[0]),
            ("AgenceLampes", 0, 0, 0, new string[0]),
        };

        // Nom (clé de fr.txt), sol de la pièce, et place du nom sur le plan du joueur. Dans la pièce, il est peint au-dessus des portes.
        static readonly (string cle, string sol, float x1, float z1, float x2, float z2, float x, float z)[] PiecesAgence =
        {
            ("plan.accueil", "Accueil", 0, 0, 5, 5.5f, 2.4f, 1.9f),
            ("plan.archives", "Archives", 0, 5.5f, 5, 10, 2.5f, 6.5f),
            ("plan.bureaux", "Bureaux", 5, 3.5f, 12, 10, 8, 7.3f),
            ("plan.pause", "Pause", 5, 0, 12, 3.5f, 6.4f, 2.8f),
            ("plan.chef", "Chef", 12, 5.5f, 17, 10, 14.7f, 6.6f),
            ("plan.serveur", "Serveur", 12, 0, 17, 5.5f, 14.3f, 3.6f),
        };

        [MenuItem("Belhorizon/Reconstruire l'agence")]
        static void AgenceDepuisLeMenu()
        {
            if (File.Exists(CheminAgence) && !EditorUtility.DisplayDialog("Reconstruire l'agence",
                    "La scène Agence sera refaite à zéro. Les changements faits à la main dans cette scène seront perdus.",
                    "Reconstruire", "Annuler")) return;
            if (EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo()) ConstruireAgence();
        }

        [MenuItem("Belhorizon/Jouer l'agence")]
        public static void JouerAgence() => Jouer(CheminAgence);

        /// <summary>Les deux niveaux où il y a un garde.</summary>
        public static void ConstruireSalleEtAgence()
        {
            Construire();
            ConstruireAgence();
        }

        /// <summary>L'agence, puis l'appartement qui y mène.</summary>
        public static void ConstruireAgenceEtAppartement()
        {
            ConstruireAgence();
            ConstruireAppartement();
        }

        /// <summary>
        /// La nuit, l'agence est en veille : un tube froid par pièce et deux lampes de bureau restées allumées.
        /// Seulement pour l'image : le garde et la caméra voient pareil dans l'ombre et dans la lumière.
        /// </summary>
        static void LumiereAgence(Camera camera)
        {
            // La lune entre par la vitrine.
            Nuit(camera, 22);
            RenderSettings.ambientLight = new Color(0.2f, 0.26f, 0.43f);
            var lampes = new GameObject("Lampes de l'agence").transform;
            Color froid = new Color32(0xb4, 0xd0, 0xff, 255), chaud = new Color32(0xff, 0xb0, 0x68, 255);
            foreach (var (nom, x, z, force) in new[] { ("accueil", 2.5f, 1.5f, 3f), ("archives", 2.5f, 7.4f, 3f), ("bureaux", 8.4f, 6.6f, 4f), ("pause", 8.1f, 1.8f, 3f), ("chef", 14.5f, 7.7f, 2.6f), ("serveur", 14.4f, 2.7f, 2.8f) })
            {
                // Le tube éclaire vers le bas ; le plafond ne reçoit qu'une lueur.
                Ampoule("Tube, " + nom, lampes, new Vector3(x, 2.5f, z), froid, force * 1.2f, 8, LightShadows.Soft);
                var tube = lampes.Find("Tube, " + nom).GetComponent<Light>();
                tube.type = LightType.Spot;
                tube.spotAngle = 170;
                tube.innerSpotAngle = 110;
                tube.transform.rotation = Quaternion.Euler(90, 0, 0);
                Ampoule("Rebond, " + nom, lampes, new Vector3(x, 1.5f, z), froid, force * 0.25f, 5, LightShadows.None);
            }
            Ampoule("Lampe du bureau des employés", lampes, new Vector3(7.09f, 1.02f, 9.42f), chaud, 0.3f, 3, LightShadows.None);
            Ampoule("Lampe du bureau du chef", lampes, new Vector3(15.27f, 1.02f, 8.87f), chaud, 0.7f, 3, LightShadows.None);
        }

        /// <summary>Remplace les cubes de la caméra : le support reste au plafond, la tête tourne.</summary>
        static void HabillerCamera(Transform camera, Dictionary<string, Material> couleurs)
        {
            var tete = camera.Find("Tête");
            foreach (var cube in new[] { tete.Find("Boîtier"), tete.Find("Objectif"), camera.Find("Support") }) Object.DestroyImmediate(cube.gameObject);
            foreach (var (nom, parent) in new[] { ("AgenceCameraSupport", camera), ("AgenceCameraTete", tete) })
            {
                var modele = Modele(nom, parent, Vector3.zero, couleurs);
                foreach (var morceau in modele.GetComponentsInChildren<Transform>()) morceau.gameObject.isStatic = false;
                if (parent == camera) modele.transform.localPosition = tete.localPosition;
            }
        }

        public static void ConstruireAgence()
        {
            Directory.CreateDirectory(Dossier + "/Scenes");
            AssetDatabase.Refresh();
            Police();
            var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
            Transform Groupe(string nom) => new GameObject(nom).transform;
            Material clair = Gris("GrisClair", 0.72f), moyen = Gris("GrisMoyen", 0.48f), fonce = Gris("GrisFonce", 0.25f);
            void Bloc(string nom, Transform parent, float x1, float z1, float x2, float z2, float bas, float haut, Material mat) =>
                Cube(nom, parent, new Vector3((x1 + x2) / 2, (bas + haut) / 2, (z1 + z2) / 2), new Vector3(x2 - x1, haut - bas, z2 - z1), mat);
            void Pan(string nom, Transform parent, float x1, float z1, float x2, float z2, float bas, float haut, Material mat, float e = Epaisseur) =>
                Bloc(nom, parent, x1 - (x1 == x2 ? e / 2 : 0), z1 - (z1 == z2 ? e / 2 : 0), x2 + (x1 == x2 ? e / 2 : 0), z2 + (z1 == z2 ? e / 2 : 0), bas, haut, mat);

            // ---------- Les pièces ----------
            Transform sols = Groupe("Sols"), murs = Groupe("Murs"), meubles = Groupe("Meubles"), dehors = Groupe("Dehors");
            foreach (var p in PiecesAgence)
            {
                Bloc("Sol, " + p.sol, sols, p.x1, p.z1, p.x2, p.z2, -0.1f, 0, Damier("SolAgence" + p.sol, p.x2 - p.x1, p.z2 - p.z1, new Vector2(p.x1, p.z1) / 2));
            }
            foreach (var m in MursAgence) Mur(murs, m, clair);
            foreach (var d in DessusAgence) Pan(d.nom, murs, d.x1, d.z1, d.x2, d.z2, d.bas, d.haut, clair);
            var vitre = Transparent("VitreAgence", new Color(0.6f, 0.78f, 1f, 0.16f));
            Pan("Vitrine", murs, DroitePorte, 0, DroiteVitrine, 0, 0.5f, HautVitrine, vitre, 0.03f);
            murs.Find("Vitrine").GetComponent<Renderer>().shadowCastingMode = ShadowCastingMode.Off;
            // Une seule collision pour le muret et la vitre : les regards s'arrêtent là, et leur dessin au sol aussi.
            Object.DestroyImmediate(murs.Find("Vitrine").GetComponent<Collider>());
            var muret = murs.Find("Vitrine, dessous").GetComponent<BoxCollider>();
            muret.size = new Vector3(1, HautVitrine / 0.5f, 1);
            muret.center = Vector3.up * (HautVitrine / 0.5f - 1) / 2;
            Bloc("Plafond", murs, -0.1f, -0.1f, 17.1f, 10.1f, HauteurMur, HauteurMur + 0.1f, clair);
            foreach (var m in MeublesAgence)
                Cube(m.nom, meubles, new Vector3(m.x, m.h / 2, m.z), new Vector3(m.tx, m.h, m.tz), m.sorte == Sorte.Piratable ? fonce : moyen);
            Cube("Porte à code", meubles, new Vector3(12, HauteurPorte / 2, 4.4f), new Vector3(0.2f, HauteurPorte, 1.2f), fonce);
            Cube("Porte de service", meubles, new Vector3(10.4f, HauteurPorte / 2, 0), new Vector3(1.2f, HauteurPorte, 0.2f), fonce);
            Cube("Boîtier de service", meubles, new Vector3(11.6f, 1.25f, -0.2f), new Vector3(0.35f, 0.5f, 0.2f), fonce);
            var couleurs = Couleurs();
            Piece("Agence, objets", null, meubles, ObjetsAgence, couleurs);
            Invisible(murs.Find("Plafond"));
            // La porte de service glisse avec son cube, et disparaît dans le mur. Le boîtier est sur la façade.
            var battantService = Modele("RuePorteService", null, new Vector3(10.4f, 0, 0), couleurs);
            battantService.isStatic = false;
            battantService.transform.SetParent(meubles.Find("Porte de service"), true);
            Invisible(meubles.Find("Porte de service"));
            // La porte du serveur aussi.
            var battantServeur = Modele("AgencePorteServeur", null, new Vector3(12, 0, 4.4f), couleurs);
            battantServeur.isStatic = false;
            battantServeur.transform.SetParent(meubles.Find("Porte à code"), true);
            Invisible(meubles.Find("Porte à code"));
            Invisible(meubles.Find("Boîtier de service"));

            // ---------- La rue ----------
            Rect d0 = Dalle;
            Rue(dehors, couleurs);

            // Il sort de sa voiture, juste derrière lui, et voit les deux entrées.
            var elias = Elias(new Vector3(4.9f, 0.05f, -4.6f));
            LumiereAgence(elias.GetComponentInChildren<Camera>());
            var (piratage, interfaces, pause) = Outils(elias, PlanAgence());

            // ---------- Le garde et la caméra ----------
            var visible = elias.AddComponent<VisibiliteElias>();
            new GameObject("Navigation").AddComponent<Navigation>();
            // Aller-retour entre les archives et les bureaux. À chaque bout, il s'arrête et regarde tout autour de lui.
            var garde = Garde(visible, new Vector2(1.8f, 7.9f), new Vector2(9.2f, 7.9f));
            Regler(garde, ("arrets", new[] { 0, 1 }), ("pause", 7f), ("tete", garde.transform.Find("Cou")));
            // Une seule caméra, à l'accueil : la porte de service permet de l'éviter.
            var accueil = Surveillance(visible, "CAM-02", new Vector2(4.75f, 5.2f), 195, 240, 5.5f);
            HabillerCamera(accueil.transform, couleurs);
            var camera = Appareil(accueil.transform, "CAM-02", Reseau.ARM, Icone.Camera, 4.2f - d0.xMin, 4.7f - d0.yMin);
            var sauvegarde = elias.AddComponent<Sauvegarde>();
            Regler(sauvegarde, ("elias", elias.GetComponent<DeplacementElias>()), ("piratage", piratage));
            var alerte = new GameObject("Alerte").AddComponent<Alerte>();
            Regler(alerte,
                ("interfaces", interfaces), ("sauvegarde", sauvegarde), ("piratage", piratage), ("affichage", pause));

            // ---------- La porte de service : le câble sur le boîtier, puis door. Pas de code. ----------
            var service = meubles.Find("Porte de service");
            var porte = Appareil(service, "P-04", Reseau.SER, Icone.Porte, 10.4f - d0.xMin, 1 - d0.yMin);
            var serrure = service.gameObject.AddComponent<PorteCode>();
            Regler(serrure, ("code", ""), ("elias", elias.GetComponent<CharacterController>()), ("glissement", new Vector3(1.21f, 0, 0)));
            var boitier = meubles.Find("Boîtier de service");
            Regler(boitier.gameObject.AddComponent<Prise>(), ("reseau", (int)Reseau.SER));
            Object.FindAnyObjectByType<PlanNiveau>().porteCode = serrure;

            // ---------- La machine à café : ring attire le garde en salle de pause ----------
            var cafe = Appareil(meubles.Find("Machine à café"), "CAF-01", Reseau.Public, Icone.Distributeur, 6 - d0.xMin, 1 - d0.yMin);
            var signe = Piece("Signe, elle sonne", null, new Vector3(5.8f, 1.65f, 0.55f), new Vector3(0.5f, 0.18f, 0.18f), CouleurUnie("Signal", new Color32(0xff, 0x9a, 0x45, 255)));
            signe.SetActive(false);
            var son = cafe.gameObject.AddComponent<AudioSource>();
            son.playOnAwake = false;
            son.loop = true;
            son.spatialBlend = 1;
            son.volume = 0.5f;
            son.minDistance = 2;
            son.maxDistance = 25;
            Regler(cafe.gameObject.AddComponent<Sonnerie>(), ("son", Clip("Interphone")), ("endroit", new Vector2(5.8f, 1.5f)), ("signe", signe), ("alerte", alerte));

            // ---------- L'armoire réseau, la porte à code et la clé ----------
            Regler(meubles.Find("Armoire réseau").gameObject.AddComponent<Prise>(), ("reseau", (int)Reseau.ARM));
            Regler(Object.FindObjectsByType<EcranPiratage>(FindObjectsInactive.Include).Single(e => e.name == "Interface, Ordinateur"), ("video", Video(accueil)), ("appareilVideo", camera));
            var salle = new GameObject("Zone, salle serveur").AddComponent<ZoneSalle>();
            salle.transform.position = new Vector3(14.55f, 0, 2.75f);
            salle.transform.localScale = new Vector3(4.9f, 1, 5.5f);
            var acces = Appareil(meubles.Find("Porte à code"), "P-05", Reseau.ARM, Icone.Porte, 11.2f - d0.xMin, 4.5f - d0.yMin);
            var porteServeur = acces.gameObject.AddComponent<PorteCode>();
            Regler(porteServeur, ("code", CodeServeur), ("elias", elias.GetComponent<CharacterController>()), ("salle", salle), ("glissement", new Vector3(0, 0, 1.21f)));
            var plan = Object.FindAnyObjectByType<PlanNiveau>();
            plan.note = Note(porteServeur, piratage, new Vector3(15.1f, 0.75f, 8.45f), "P-05", CodeServeur);
            plan.autresPortes = new[] { new PlanNiveau.Passage { porte = porteServeur, place = new PlanNiveau.Mur { de = new Vector2(12, 3.8f) - d0.min, a = new Vector2(12, 5) - d0.min } } };
            var serveur = Appareil(meubles.Find("Serveur"), "SRV-02", Reseau.SRV, Icone.Serveur, 16.1f - d0.xMin, 2.4f - d0.yMin);
            Regler(serveur.gameObject.AddComponent<Prise>(), ("reseau", (int)Reseau.SRV));
            var cle = serveur.gameObject.AddComponent<Fichier>();
            Regler(cle, ("nom", "cle-01.key"));
            // copy s'apprend ici, en se branchant sur le serveur.
            Regler(piratage, ("lecons", new[] { "cable SRV:copy" }));

            // ---------- La porte automatique de l'accueil : deux battants vitrés, cadre clair. ----------
            float milieu = (GauchePorte + DroitePorte) / 2, large = (DroitePorte - GauchePorte) / 2;
            var auto = new GameObject("Porte automatique").AddComponent<PorteAutomatique>();
            auto.transform.position = new Vector3(milieu, 0, 0);
            Transform Battant(string nom, float x)
            {
                var battant = new GameObject(nom).transform;
                battant.SetParent(auto.transform, false);
                // Un peu en retrait de la vitrine, devant laquelle il glisse.
                battant.localPosition = new Vector3(x, 0, 0.05f);
                var boite = battant.gameObject.AddComponent<BoxCollider>();
                boite.center = Vector3.up * HautVitrine / 2;
                boite.size = new Vector3(large, HautVitrine, 0.05f);
                const float cadre = 0.06f;
                Piece("Vitre", battant, Vector3.up * HautVitrine / 2, new Vector3(large - 2 * cadre, HautVitrine - 2 * cadre, 0.02f), vitre).GetComponent<Renderer>().shadowCastingMode = ShadowCastingMode.Off;
                Modele("RueBattant", battant, Vector3.zero, couleurs).isStatic = false;
                return battant;
            }
            Regler(auto, ("elias", elias.transform), ("gauche", Battant("Battant gauche", -large / 2)), ("droite", Battant("Battant droit", large / 2)));

            BoiteDouze(piratage, interfaces, pause, elias.GetComponentInChildren<Camera>());

            // ---------- L'arrivée ----------
            var arrivee = new GameObject("Arrivée").AddComponent<ArriveeNiveau>();
            Regler(arrivee, ("interfaces", interfaces), ("piratage", piratage), ("affichage", pause), ("titre", "agence.titre"), ("sousTitre", "agence.mission"));

            // ---------- L'objectif, puis la fin : remonter dans la voiture avec la clé ----------
            var objectif = new GameObject("Objectif, intérieur de l'agence").AddComponent<ObjectifAgence>();
            objectif.transform.position = new Vector3(8.5f, 0, 5);
            objectif.transform.localScale = new Vector3(17, 1, 10);
            Regler(objectif, ("elias", elias.transform), ("piratage", piratage), ("arrivee", arrivee),
                ("porteServeur", porteServeur), ("salleServeur", salle), ("cle", cle), ("affichage", pause));
            var portiere = new GameObject("Fin de la mission, portière de la voiture").AddComponent<FinMission>();
            portiere.transform.position = new Vector3(4.7f, 1.2f, -5.25f);
            Regler(portiere, ("interfaces", interfaces), ("piratage", piratage), ("alerte", alerte), ("cle", cle), ("affichage", pause), ("distance", 2.2f), ("angle", 45f));

            EditorSceneManager.SaveScene(scene, CheminAgence);
            ScenesDuJeu();
            AssetDatabase.SaveAssets();
            Debug.Log("Agence construite : " + CheminAgence);
        }

        /// <summary>La boîte 12, dans les archives : quatre lettres d'habitants et le mot du chef, lus l'un après l'autre. Facultatif.</summary>
        static void BoiteDouze(Piratage piratage, Interfaces interfaces, UIDocument affichage, Camera vue)
        {
            var lecture = LecteurDePres(vue, affichage);
            var place = new Vector3(4.54f, 0.82f, 9.68f);
            var papiers = new GameObject("Boîte 12, papiers").transform;
            var pensee = new GameObject("Pensée, boîte 12").AddComponent<Pensee>();
            pensee.transform.position = place;
            Regler(pensee, ("texte", "pensee.boite12"), ("quand", (int)Pensee.Quand.SurOrdre), ("piratage", piratage), ("interfaces", interfaces), ("affichage", affichage));

            // Les papiers sont penchés à 76° dans la boîte. Le mot du chef est aussi un peu de travers. Places : Blender/agence_suite.py.
            var penche = Quaternion.Euler(-76, 0, 0);
            MotAffiche Feuille(string nom, float x, float y, float z, float tourne = 0)
            {
                var feuille = new GameObject("Feuille, " + nom).AddComponent<MotAffiche>();
                feuille.transform.SetParent(papiers, false);
                feuille.enabled = false;
                var modele = Modele(nom, papiers, new Vector3(x, y, z), Couleurs()).transform;
                LuDePres(feuille, lecture, modele, penche * Vector3.up, penche * Quaternion.Euler(0, tourne, 0) * Vector3.forward);
                return feuille;
            }
            var paquet = new GameObject("Boîte 12, lettres").AddComponent<PaquetDeLettres>();
            paquet.transform.position = place;
            Regler(paquet, ("piratage", piratage), ("interfaces", interfaces), ("lecture", lecture), ("distance", 1.9f), ("angle", 25f), ("pensee", pensee),
                ("feuilles", new Object[]
                {
                    Feuille("LettreHelene", 4.495f, 0.6309f, 9.7064f), Feuille("LettreLaverie", 4.6f, 0.6456f, 9.7406f), Feuille("LettreKiosque", 4.49f, 0.6661f, 9.7685f),
                    Feuille("LettreEnfants", 4.595f, 0.6929f, 9.8144f), Feuille("LettreChef", 4.648f, 0.6594f, 9.7218f, 5),
                }));
        }

        // Téléphone, ordinateur, pause et corps d'Elias. Il garde tout ce qu'il a appris chez lui.
        static (Piratage, Interfaces, UIDocument) Outils(GameObject elias, PlanNiveau plan)
        {
            var vue = elias.GetComponentInChildren<Camera>();
            var piratage = elias.AddComponent<Piratage>();
            Regler(piratage, ("fichierTextes", AssetDatabase.LoadAssetAtPath<TextAsset>(Dossier + "/Textes/fr.txt")), ("plan", plan), ("signalNormal", 1f),
                ("commandes", new[] { "scan", "light", "ring", "info", "read", "login", "door", "link" }));
            var tel = Objet("Téléphone", "TelephoneElias", vue.transform, Vector2.zero, new Vector2(358, 760));
            var ordi = OrdinateurEnMain(vue.transform);
            var ecranTel = Ecran(tel, Outil.Telephone, "Telephone", piratage);
            var ecranOrdi = Ecran(ordi, Outil.Ordinateur, "Ordinateur", piratage);
            var pause = new GameObject("Affichage de la pause").AddComponent<UIDocument>();
            pause.panelSettings = Panneau("Pause", null);
            pause.visualTreeAsset = AssetDatabase.LoadAssetAtPath<VisualTreeAsset>(Dossier + "/Interface/Pause.uxml");
            var interfaces = new GameObject("Interfaces").AddComponent<Interfaces>();
            Regler(interfaces,
                ("marcher", Commande("Marcher")), ("accroupir", Commande("Accroupir")),
                ("telephone", Commande("Telephone")), ("ordinateur", Commande("Ordinateur")), ("ecrire", Commande("Ecrire")),
                ("fermer", Commande("Fermer")), ("pause", Commande("Pause")), ("pivoter", Commande("Pivoter")), ("prendre", Commande("Prendre")),
                ("elias", elias.GetComponent<DeplacementElias>()), ("ecranTelephone", ecranTel), ("ecranOrdinateur", ecranOrdi),
                ("vue", vue), ("objetTelephone", tel.parent), ("objetOrdinateur", ordi.parent), ("affichagePause", pause), ("piratage", piratage));
            Corps(elias.transform, vue, interfaces, tel.parent, ordi.parent);
            return (piratage, interfaces, pause);
        }

        // Le plan couvre aussi le trottoir et la cour : dehors, le joueur voit encore où il est.
        static PlanNiveau PlanAgence()
        {
            Vector2 P(float x, float z) => new Vector2(x, z) - Dalle.min;
            var plan = new GameObject("Plan de l'agence").AddComponent<PlanNiveau>();
            plan.origine = Dalle.min;
            plan.taille = Dalle.size;
            var murs = MursAgence.Select((m, i) => new PlanNiveau.Mur { de = P(m.x1, m.z1), a = P(m.x2, m.z2), interieur = i >= 6 }).ToList();
            murs.Add(new PlanNiveau.Mur { de = P(DroitePorte, 0), a = P(DroiteVitrine, 0), interieur = true });
            // Les murs de la rue, par leur contour ; la camionnette et les poubelles sont des meubles.
            foreach (var m in MursRue.Where(m => m.haut >= 2.2f && m.x2 < 20))
                murs.Add(m.x2 - m.x1 > m.z2 - m.z1 ? new PlanNiveau.Mur { de = P(m.x1, (m.z1 + m.z2) / 2), a = P(m.x2, (m.z1 + m.z2) / 2) } : new PlanNiveau.Mur { de = P((m.x1 + m.x2) / 2, m.z1), a = P((m.x1 + m.x2) / 2, m.z2) });
            murs.Add(new PlanNiveau.Mur { de = P(17, -5), a = P(17, 0) });
            plan.murs = murs.ToArray();
            // Ce qui est piratable n'est pas dessiné comme un meuble : le joueur le découvre avec ses outils.
            plan.meubles = MeublesAgence.Where(m => m.sorte != Sorte.Piratable).Select(m => new PlanNiveau.Meuble
            {
                rect = new Rect(P(m.x - m.tx / 2, m.z - m.tz / 2), new Vector2(m.tx, m.tz)),
                bureau = m.sorte == Sorte.Bureau,
                cachette = m.sorte == Sorte.Cachette,
            }).Concat(MursRue.Where(m => m.nom is "Camionnette" or "Poubelles").Select(m => new PlanNiveau.Meuble { rect = new Rect(P(m.x1, m.z1), new Vector2(m.x2 - m.x1, m.z2 - m.z1)) })).ToArray();
            // La salle serveur a son propre nom, une fois découverte.
            plan.noms = PiecesAgence.Where(p => p.cle != "plan.serveur").Select(p => new PlanNiveau.Nom { cle = p.cle, place = P(p.x, p.z) }).ToArray();
            plan.zoneInconnue = new Rect(P(12, 0), new Vector2(5, 5.5f));
            plan.porte = new PlanNiveau.Mur { de = P(9.8f, 0), a = P(11, 0) };
            plan.echelle = P(3, 11.3f);
            plan.nord = P(18.6f, 10);
            return plan;
        }
    }
}
