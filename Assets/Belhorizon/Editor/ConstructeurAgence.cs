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
    /// Construit l'agence Altéa (mission 1) en cubes gris, avec le repère du plan : X à droite, Z vers le haut, origine au coin en bas à gauche.
    /// Une bande de dalle permet d'en faire le tour.
    /// </summary>
    public static partial class ConstructeurSalleDeTest
    {
        const string CheminAgence = Dossier + "/Scenes/Agence.unity";
        // La dalle autour de l'agence. Son coin en bas à gauche est aussi celui du plan du téléphone.
        static readonly Rect Dalle = Rect.MinMaxRect(-3, -4, 20, 13.5f);

        static readonly (string nom, float x1, float z1, float x2, float z2, bool debut, bool fin)[] MursAgence =
        {
            ("Façade, gauche de la vitrine", 0, 0, 1.5f, 0, true, false),
            ("Façade, droite de la vitrine", 5.5f, 0, 17, 0, false, true),
            ("Mur de droite, sous la porte de service", 17, 0, 17, 1.2f, true, false),
            ("Mur de droite, au-dessus de la porte de service", 17, 2.4f, 17, 11, false, true),
            ("Mur du haut", 0, 11, 17, 11, true, true),
            ("Mur de gauche", 0, 0, 0, 11, true, true),
            ("Accueil et pause", 7, 0, 7, 4.4f, false, false),
            ("Accueil et bureaux", 7, 5.6f, 7, 8, false, false),
            ("Archives et bureaux", 7, 9.2f, 7, 11, false, false),
            ("Accueil et archives, gauche", 0, 6.5f, 2.5f, 6.5f, false, false),
            ("Accueil et archives, droite", 3.7f, 6.5f, 7, 6.5f, false, false),
            ("Pause et bureaux, gauche", 7, 3.4f, 9.2f, 3.4f, false, false),
            ("Pause et bureaux, droite", 10.6f, 3.4f, 17, 3.4f, false, false),
            ("Pause et entretien, bas", 13, 0, 13, 1.2f, false, false),
            ("Pause et entretien, haut", 13, 2.2f, 13, 4.6f, false, false),
            ("Bureaux et serveur", 13, 5.7f, 13, 8.6f, false, false),
            ("Bureaux et chef", 13, 9.7f, 13, 11, false, false),
            ("Serveur et chef", 13, 7, 17, 7, false, false),
        };

        // Le mur reprend entre « bas » et « haut ».
        static readonly (string nom, float x1, float z1, float x2, float z2, float bas, float haut)[] DessusAgence =
        {
            ("Vitrine, dessous", 3.1f, 0, 5.5f, 0, 0, 0.5f),
            ("Vitrine, dessus", 1.5f, 0, 5.5f, 0, 2.4f, HauteurMur),
            ("Dessus de la porte de service", 17, 1.2f, 17, 2.4f, HauteurPorte, HauteurMur),
            ("Dessus, accueil vers bureaux", 7, 4.4f, 7, 5.6f, HauteurPorte, HauteurMur),
            ("Dessus, archives vers bureaux", 7, 8, 7, 9.2f, HauteurPorte, HauteurMur),
            ("Dessus, accueil vers archives", 2.5f, 6.5f, 3.7f, 6.5f, HauteurPorte, HauteurMur),
            ("Dessus, bureaux vers pause", 9.2f, 3.4f, 10.6f, 3.4f, HauteurPorte, HauteurMur),
            ("Dessus, pause vers entretien", 13, 1.2f, 13, 2.2f, HauteurPorte, HauteurMur),
            ("Dessus de la porte à code", 13, 4.6f, 13, 5.7f, HauteurPorte, HauteurMur),
            ("Dessus, bureaux vers chef", 13, 8.6f, 13, 9.7f, HauteurPorte, HauteurMur),
        };
        // Porte automatique de l'accueil, dans la vitrine : du bord gauche de la vitrine jusqu'à ce X.
        // Provisoire, comme les textes du chef.
        const string CodeServeur = "2864";
        const float GauchePorte = 1.5f, DroitePorte = 3.1f, HautVitrine = 2.4f;

        enum Sorte { Meuble, Bureau, Cachette, Piratable }

        // Centre X, centre Z, taille X, taille Z, hauteur. Le tableau du plan, puis le mobilier lu sur l'image.
        static readonly (string nom, float x, float z, float tx, float tz, float h, Sorte sorte)[] MeublesAgence =
        {
            ("Armoire réseau", 7.35f, 10.35f, 0.5f, 0.9f, 1.6f, Sorte.Piratable),
            ("Serveur", 16.55f, 5.2f, 0.7f, 1.6f, 1.6f, Sorte.Piratable),
            ("Machine à café", 10.9f, 0.5f, 1, 0.65f, 1.5f, Sorte.Piratable),
            ("Écran d'information", 6.65f, 0.65f, 0.5f, 0.7f, 1.2f, Sorte.Piratable),
            ("Guichet", 4.7f, 1.8f, 0.6f, 2, 1, Sorte.Meuble),
            ("Panneau de l'accueil", 4.9f, 4.05f, 1.4f, 0.3f, 2, Sorte.Meuble),
            ("Bureau du chef", 15.5f, 9.5f, 1.8f, 1, 0.75f, Sorte.Bureau),
            ("Cachette, archives", 5.3f, 7.25f, 1.8f, 0.7f, 1, Sorte.Cachette),
            ("Cachette, bureaux", 10.25f, 6.9f, 0.7f, 1.4f, 1.1f, Sorte.Cachette),
            ("Cachette, entretien", 15.1f, 2.75f, 1.4f, 0.7f, 1, Sorte.Cachette),
            ("Étagère des archives", 3.6f, 10.575f, 4.8f, 0.55f, 2, Sorte.Meuble),
            ("Placard des archives", 1.55f, 7.125f, 0.9f, 0.95f, 1.6f, Sorte.Meuble),
            ("Banquette, haut", 0.7f, 4.9f, 0.8f, 1.8f, 0.8f, Sorte.Meuble),
            ("Banquette, bas", 0.7f, 2.4f, 0.8f, 2, 0.8f, Sorte.Meuble),
            ("Plante", 0.6f, 0.6f, 0.6f, 0.6f, 1.2f, Sorte.Meuble),
            ("Bureau, haut, gauche", 9.5f, 10.1f, 1.8f, 1, 0.75f, Sorte.Bureau),
            ("Bureau, haut, droite", 11.8f, 10.1f, 1.8f, 1, 0.75f, Sorte.Bureau),
            ("Bureau, milieu", 8.8f, 6.7f, 1.8f, 1, 0.75f, Sorte.Bureau),
            ("Table de la pause", 8.6f, 2.15f, 1.2f, 0.9f, 0.75f, Sorte.Meuble),
            ("Comptoir de la pause", 8.65f, 0.45f, 2.7f, 0.6f, 0.9f, Sorte.Meuble),
            ("Placard du chef", 13.85f, 10.525f, 1.1f, 0.65f, 1.6f, Sorte.Meuble),
            ("Placard de l'entretien", 14, 0.475f, 1.2f, 0.65f, 1.6f, Sorte.Meuble),
        };

        // Nom (clé de fr.txt), sol de la pièce, et place du nom sur ce sol.
        static readonly (string cle, string sol, float x1, float z1, float x2, float z2, float x, float z)[] PiecesAgence =
        {
            ("plan.accueil", "Accueil", 0, 0, 7, 6.5f, 2.6f, 2.4f),
            ("plan.archives", "Archives", 0, 6.5f, 7, 11, 3.3f, 9.3f),
            ("plan.bureaux", "Bureaux", 7, 3.4f, 13, 11, 10, 8.6f),
            ("plan.pause", "Pause", 7, 0, 13, 3.4f, 11.2f, 2),
            ("plan.entretien", "Entretien", 13, 0, 17, 3.4f, 15.2f, 1.5f),
            ("plan.chef", "Chef", 13, 7, 17, 11, 15, 8),
            ("plan.serveur", "Serveur", 13, 3.4f, 17, 7, 14.6f, 5.2f),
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

        /// <summary>L'agence, puis l'appartement qui y mène.</summary>
        public static void ConstruireAgenceEtAppartement()
        {
            ConstruireAgence();
            ConstruireAppartement();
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
            Transform sols = Groupe("Sols"), murs = Groupe("Murs"), meubles = Groupe("Meubles"), dehors = Groupe("Dehors"), noms = Groupe("Noms");
            var textes = new Textes(AssetDatabase.LoadAssetAtPath<TextAsset>(Dossier + "/Textes/fr.txt"));
            foreach (var p in PiecesAgence)
            {
                Bloc("Sol, " + p.sol, sols, p.x1, p.z1, p.x2, p.z2, -0.1f, 0, Damier("SolAgence" + p.sol, p.x2 - p.x1, p.z2 - p.z1, new Vector2(p.x1, p.z1) / 2));
                Ecriteau(noms, textes[p.cle], new Vector3(p.x, 0.01f, p.z), Quaternion.Euler(90, 0, 0), 0.45f);
            }
            foreach (var m in MursAgence) Mur(murs, m, clair);
            foreach (var d in DessusAgence) Pan(d.nom, murs, d.x1, d.z1, d.x2, d.z2, d.bas, d.haut, clair);
            var vitre = Transparent("VitreAgence", new Color(0.6f, 0.78f, 1f, 0.16f));
            Pan("Vitrine", murs, DroitePorte, 0, 5.5f, 0, 0.5f, HautVitrine, vitre, 0.03f);
            // Une seule collision pour le muret et la vitre : les regards s'arrêtent là, et leur dessin au sol aussi.
            Object.DestroyImmediate(murs.Find("Vitrine").GetComponent<Collider>());
            var muret = murs.Find("Vitrine, dessous").GetComponent<BoxCollider>();
            muret.size = new Vector3(1, HautVitrine / 0.5f, 1);
            muret.center = Vector3.up * (HautVitrine / 0.5f - 1) / 2;
            Bloc("Plafond", murs, -0.1f, -0.1f, 17.1f, 11.1f, HauteurMur, HauteurMur + 0.1f, clair);
            foreach (var m in MeublesAgence)
                Cube(m.nom, meubles, new Vector3(m.x, m.h / 2, m.z), new Vector3(m.tx, m.h, m.tz), m.sorte == Sorte.Piratable ? fonce : moyen);
            Cube("Porte à code", meubles, new Vector3(13, HauteurPorte / 2, 5.15f), new Vector3(0.2f, HauteurPorte, 1.1f), fonce);
            Cube("Porte de service", meubles, new Vector3(17, HauteurPorte / 2, 1.8f), new Vector3(0.2f, HauteurPorte, 1.2f), fonce);
            Cube("Boîtier de service", meubles, new Vector3(17.2f, 1.25f, 0.65f), new Vector3(0.2f, 0.5f, 0.35f), fonce);

            // ---------- La dalle autour ----------
            Rect d0 = Dalle;
            Bloc("Sol, dehors", dehors, d0.xMin, d0.yMin, d0.xMax, d0.yMax, -0.2f, -0.02f, Damier("SolAgenceDehors", d0.width, d0.height, d0.min / 2));
            Pan("Rambarde, bas", dehors, d0.xMin - 0.1f, d0.yMin, d0.xMax + 0.1f, d0.yMin, 0, 1.1f, moyen);
            Pan("Rambarde, haut", dehors, d0.xMin - 0.1f, d0.yMax, d0.xMax + 0.1f, d0.yMax, 0, 1.1f, moyen);
            Pan("Rambarde, gauche", dehors, d0.xMin, d0.yMin + 0.1f, d0.xMin, d0.yMax - 0.1f, 0, 1.1f, moyen);
            Pan("Rambarde, droite", dehors, d0.xMax, d0.yMin + 0.1f, d0.xMax, d0.yMax - 0.1f, 0, 1.1f, moyen);
            Ecriteau(noms, textes["agence.enseigne"], new Vector3(3.5f, 2.7f, -0.12f), Quaternion.identity, 0.4f);
            Ecriteau(noms, textes["agence.porteAuto"], new Vector3(2.3f, 0, -1.4f), Quaternion.Euler(90, 0, 0), 0.3f);
            Ecriteau(noms, textes["agence.service"], new Vector3(18.5f, 0, 1.8f), Quaternion.Euler(90, -90, 0), 0.3f);

            Lumiere();
            var elias = Elias(new Vector3(3.5f, 0.05f, -2.9f));
            var (piratage, interfaces, pause) = Outils(elias, PlanAgence());

            // ---------- Le garde, les deux caméras et l'ombre ----------
            Ombres(("Ombre, archives", 0, 6.5f, 7, 8), ("Ombre, bureaux", 7, 8, 9.4f, 11), ("Ombre, pause", 7, 0, 9, 3.4f), ("Ombre, entretien", 13, 0, 17, 3.4f));
            var visible = elias.AddComponent<VisibiliteElias>();
            new GameObject("Navigation").AddComponent<Navigation>();
            // En boucle. Il s'arrête en bas à droite, puis en haut à gauche, pour regarder tout autour de lui.
            var garde = Garde(visible, new Vector2(3.1f, 5), new Vector2(11.6f, 5), new Vector2(11.6f, 8.6f), new Vector2(3.1f, 8.6f));
            Regler(garde, ("enBoucle", 1), ("arrets", new[] { 1, 3 }), ("pause", 7f), ("tete", garde.transform.Find("Cou")));
            // Même cycle pour les deux : elles tournent ensemble, pour que le bon moment existe toujours.
            var accueil = Surveillance(visible, "CAM-02", new Vector2(6.7f, 6.2f), 235, 200, 8);
            var bureaux = Surveillance(visible, "CAM-03", new Vector2(12.7f, 3.7f), -10, -60, 8);
            Appareil(accueil.transform, "CAM-02", Reseau.ARM, Icone.Camera, 6.4f - d0.xMin, 5.9f - d0.yMin);
            var camBureaux = Appareil(bureaux.transform, "CAM-03", Reseau.ARM, Icone.Camera, 10.6f - d0.xMin, 4.3f - d0.yMin);
            var sauvegarde = elias.AddComponent<Sauvegarde>();
            Regler(sauvegarde, ("elias", elias.GetComponent<DeplacementElias>()), ("piratage", piratage));
            var alerte = new GameObject("Alerte").AddComponent<Alerte>();
            Regler(alerte,
                ("interfaces", interfaces), ("sauvegarde", sauvegarde), ("piratage", piratage), ("affichage", pause));

            // ---------- La porte de service : le câble sur le boîtier, puis door. Pas de code. ----------
            var service = meubles.Find("Porte de service");
            var porte = Appareil(service, "P-04", Reseau.SER, Icone.Porte, 16.1f - d0.xMin, 1.8f - d0.yMin);
            var serrure = service.gameObject.AddComponent<PorteCode>();
            Regler(serrure, ("code", ""), ("elias", elias.GetComponent<CharacterController>()));
            var boitier = meubles.Find("Boîtier de service");
            Regler(boitier.gameObject.AddComponent<Prise>(), ("reseau", (int)Reseau.SER));
            Object.FindAnyObjectByType<PlanNiveau>().porteCode = serrure;

            // ---------- La machine à café : ring attire le garde en salle de pause ----------
            var cafe = Appareil(meubles.Find("Machine à café"), "CAF-01", Reseau.Public, Icone.Distributeur, 10.9f - d0.xMin, 0.75f - d0.yMin);
            var signe = Piece("Signe, elle sonne", null, new Vector3(10.9f, 1.65f, 0.5f), new Vector3(0.5f, 0.18f, 0.18f), CouleurUnie("Signal", new Color32(0xff, 0x9a, 0x45, 255)));
            signe.SetActive(false);
            var son = cafe.gameObject.AddComponent<AudioSource>();
            son.playOnAwake = false;
            son.loop = true;
            son.spatialBlend = 1;
            son.volume = 0.5f;
            son.minDistance = 2;
            son.maxDistance = 25;
            Regler(cafe.gameObject.AddComponent<Sonnerie>(), ("endroit", new Vector2(10.9f, 1.4f)), ("signe", signe), ("alerte", alerte));

            // ---------- L'armoire réseau, la porte à code et la clé ----------
            Regler(meubles.Find("Armoire réseau").gameObject.AddComponent<Prise>(), ("reseau", (int)Reseau.ARM));
            Regler(Object.FindObjectsByType<EcranPiratage>(FindObjectsInactive.Include).Single(e => e.name == "Interface, Ordinateur"), ("video", Video(bureaux)), ("appareilVideo", camBureaux));
            var salle = new GameObject("Zone, salle serveur").AddComponent<ZoneSalle>();
            salle.transform.position = new Vector3(15.05f, 0, 5.2f);
            salle.transform.localScale = new Vector3(3.9f, 1, 3.6f);
            var acces = Appareil(meubles.Find("Porte à code"), "P-05", Reseau.ARM, Icone.Porte, 12.2f - d0.xMin, 6.3f - d0.yMin);
            var porteServeur = acces.gameObject.AddComponent<PorteCode>();
            Regler(porteServeur, ("code", CodeServeur), ("elias", elias.GetComponent<CharacterController>()), ("salle", salle), ("glissement", new Vector3(0, 0, 1.11f)));
            Regler(acces, ("lies", new Object[] { camBureaux }));
            Regler(camBureaux, ("lies", new Object[] { acces }));
            var plan = Object.FindAnyObjectByType<PlanNiveau>();
            plan.note = Note(porteServeur, piratage, new Vector3(15.3f, 0.75f, 9.25f), "P-05", CodeServeur);
            plan.autresPortes = new[] { new PlanNiveau.Passage { porte = porteServeur, place = new PlanNiveau.Mur { de = new Vector2(13, 4.6f) - d0.min, a = new Vector2(13, 5.7f) - d0.min } } };
            var serveur = Appareil(meubles.Find("Serveur"), "SRV-02", Reseau.SRV, Icone.Serveur, 16.2f - d0.xMin, 5.2f - d0.yMin);
            Regler(serveur.gameObject.AddComponent<Prise>(), ("reseau", (int)Reseau.SRV));
            var cle = serveur.gameObject.AddComponent<Fichier>();
            Regler(cle, ("nom", "cle-01.key"));
            // copy s'apprend ici, en se branchant sur le serveur.
            Regler(piratage, ("lecons", new[] { "cable SRV:copy" }));

            // ---------- La porte automatique de l'accueil : deux battants vitrés, cadre gris. ----------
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
                Piece("Vitre", battant, Vector3.up * HautVitrine / 2, new Vector3(large - 2 * cadre, HautVitrine - 2 * cadre, 0.02f), vitre);
                foreach (float y in new[] { cadre / 2, HautVitrine - cadre / 2 }) Piece("Cadre", battant, Vector3.up * y, new Vector3(large, cadre, 0.05f), fonce);
                foreach (float c in new[] { -1, 1 }) Piece("Cadre", battant, new Vector3(c * (large - cadre) / 2, HautVitrine / 2, 0), new Vector3(cadre, HautVitrine - 2 * cadre, 0.05f), fonce);
                return battant;
            }
            Regler(auto, ("elias", elias.transform), ("gauche", Battant("Battant gauche", -large / 2)), ("droite", Battant("Battant droit", large / 2)));

            // ---------- L'arrivée ----------
            var arrivee = new GameObject("Arrivée").AddComponent<ArriveeNiveau>();
            Regler(arrivee, ("interfaces", interfaces), ("piratage", piratage), ("affichage", pause), ("titre", "agence.titre"), ("sousTitre", "agence.mission"));

            // ---------- L'objectif, puis la fin : ressortir avec la clé ----------
            T Interieur<T>(string nom, float marge) where T : ZoneAuSol
            {
                var zone = new GameObject(nom).AddComponent<T>();
                zone.transform.position = new Vector3(8.5f, 0, 5.5f);
                zone.transform.localScale = new Vector3(17 + 2 * marge, 1, 11 + 2 * marge);
                return zone;
            }
            Regler(Interieur<ObjectifAgence>("Objectif, intérieur de l'agence", 0), ("elias", elias.transform), ("piratage", piratage), ("arrivee", arrivee),
                ("porteServeur", porteServeur), ("salleServeur", salle), ("cle", cle), ("affichage", pause));
            // La marge : il est vraiment dehors, pas encore dans l'encadrement.
            Regler(Interieur<FinMission>("Fin de la mission, intérieur de l'agence", 0.6f), ("elias", elias.transform), ("interfaces", interfaces), ("piratage", piratage),
                ("alerte", alerte), ("cle", cle), ("affichage", pause));

            EditorSceneManager.SaveScene(scene, CheminAgence);
            ScenesDuJeu();
            AssetDatabase.SaveAssets();
            Debug.Log("Agence construite : " + CheminAgence);
        }

        // Téléphone, ordinateur, pause et corps d'Elias. Il garde tout ce qu'il a appris chez lui.
        static (Piratage, Interfaces, UIDocument) Outils(GameObject elias, PlanNiveau plan)
        {
            var vue = elias.GetComponentInChildren<Camera>();
            var piratage = elias.AddComponent<Piratage>();
            Regler(piratage, ("fichierTextes", AssetDatabase.LoadAssetAtPath<TextAsset>(Dossier + "/Textes/fr.txt")), ("plan", plan), ("signalNormal", 1f),
                ("commandes", new[] { "scan", "light", "ring", "info", "read", "login", "door", "link" }));
            var tel = Objet("Téléphone", vue.transform, new Vector2(380, 782), Vector2.zero, new Vector2(358, 760));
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

        // Le plan couvre aussi la dalle : dehors, le joueur voit encore où il est.
        static PlanNiveau PlanAgence()
        {
            Vector2 P(float x, float z) => new Vector2(x, z) - Dalle.min;
            var plan = new GameObject("Plan de l'agence").AddComponent<PlanNiveau>();
            plan.origine = Dalle.min;
            plan.taille = Dalle.size;
            var murs = MursAgence.Select((m, i) => new PlanNiveau.Mur { de = P(m.x1, m.z1), a = P(m.x2, m.z2), interieur = i >= 6 }).ToList();
            murs.Add(new PlanNiveau.Mur { de = P(DroitePorte, 0), a = P(5.5f, 0), interieur = true });
            plan.murs = murs.ToArray();
            // Ce qui est piratable n'est pas dessiné comme un meuble : le joueur le découvre avec ses outils.
            plan.meubles = MeublesAgence.Where(m => m.sorte != Sorte.Piratable).Select(m => new PlanNiveau.Meuble
            {
                rect = new Rect(P(m.x - m.tx / 2, m.z - m.tz / 2), new Vector2(m.tx, m.tz)),
                bureau = m.sorte == Sorte.Bureau,
                cachette = m.sorte == Sorte.Cachette,
            }).ToArray();
            // La salle serveur a son propre nom, une fois découverte.
            plan.noms = PiecesAgence.Where(p => p.cle != "plan.serveur").Select(p => new PlanNiveau.Nom { cle = p.cle, place = P(p.x, p.z) }).ToArray();
            plan.zoneInconnue = new Rect(P(13, 3.4f), new Vector2(4, 3.6f));
            plan.porte = new PlanNiveau.Mur { de = P(17, 1.2f), a = P(17, 2.4f) };
            plan.echelle = P(3, 12.3f);
            plan.nord = P(18.6f, 11);
            return plan;
        }

        // Texte posé dans le décor, le temps des cubes gris.
        static void Ecriteau(Transform parent, string texte, Vector3 place, Quaternion sens, float hauteur)
        {
            var police = Resources.GetBuiltinResource<Font>("LegacyRuntime.ttf");
            string chemin = Dossier + "/Materiaux/Ecriteau.mat";
            var mat = AssetDatabase.LoadAssetAtPath<Material>(chemin);
            if (mat == null) AssetDatabase.CreateAsset(mat = new Material(Shader.Find("Belhorizon/Ecriteau")), chemin);
            mat.mainTexture = police.material.mainTexture;
            EditorUtility.SetDirty(mat);
            var objet = new GameObject("Nom, " + texte.Replace("\n", " "));
            objet.transform.SetParent(parent);
            objet.transform.SetPositionAndRotation(place, sens);
            var mots = objet.AddComponent<TextMesh>();
            mots.font = police;
            mots.text = texte;
            mots.fontSize = 80;
            mots.characterSize = hauteur / 8;
            mots.anchor = TextAnchor.MiddleCenter;
            mots.alignment = TextAlignment.Center;
            mots.color = new Color(0.93f, 0.95f, 1f);
            var rendu = objet.GetComponent<MeshRenderer>();
            rendu.sharedMaterial = mat;
            rendu.shadowCastingMode = ShadowCastingMode.Off;
        }
    }
}
