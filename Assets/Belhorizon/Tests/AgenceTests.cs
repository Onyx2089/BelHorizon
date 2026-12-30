using System.Collections;
using System.Collections.Generic;
using System.IO;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.LowLevel;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;
using UnityEngine.UIElements;

namespace Belhorizon
{
    public class AgenceTests
    {
        Keyboard clavier;
        Mouse souris;
        DeplacementElias elias;
        CharacterController corps;
        VisibiliteElias visible;
        Garde garde;
        InputSettings.EditorInputBehaviorInPlayMode ancienComportement;
        InputSettings.BackgroundBehavior ancienArrierePlan;

        [UnitySetUp]
        public IEnumerator Preparer()
        {
            ancienComportement = InputSystem.settings.editorInputBehaviorInPlayMode;
            ancienArrierePlan = InputSystem.settings.backgroundBehavior;
            InputSystem.settings.editorInputBehaviorInPlayMode = InputSettings.EditorInputBehaviorInPlayMode.AllDeviceInputAlwaysGoesToGameView;
            InputSystem.settings.backgroundBehavior = InputSettings.BackgroundBehavior.IgnoreFocus;
            clavier = InputSystem.AddDevice<Keyboard>();
            souris = InputSystem.AddDevice<Mouse>();
            Time.captureFramerate = 60;
            yield return SceneManager.LoadSceneAsync("Agence");
            elias = Object.FindAnyObjectByType<DeplacementElias>();
            corps = elias.GetComponent<CharacterController>();
            visible = elias.GetComponent<VisibiliteElias>();
            garde = Object.FindAnyObjectByType<Garde>();
            garde.Reagit = false; // sauf dans les tests qui parlent de lui
            var arrivee = Object.FindAnyObjectByType<ArriveeNiveau>();
            for (float fin = Time.realtimeSinceStartup + 15; !arrivee.Finie && Time.realtimeSinceStartup < fin;) yield return null;
            Assert.IsTrue(arrivee.Finie);
            yield return Images(5);
        }

        [TearDown]
        public void Ranger()
        {
            Time.captureFramerate = 0;
            InputSystem.RemoveDevice(clavier);
            InputSystem.RemoveDevice(souris);
            InputSystem.settings.editorInputBehaviorInPlayMode = ancienComportement;
            InputSystem.settings.backgroundBehavior = ancienArrierePlan;
        }

        static IEnumerator Images(int n) { for (int i = 0; i < n; i++) yield return null; }

        IEnumerator Appuyer(Key touche)
        {
            InputSystem.QueueStateEvent(clavier, new KeyboardState(touche));
            yield return Images(2);
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            yield return Images(2);
        }

        static VisualElement Affichage => GameObject.Find("Affichage de la pause").GetComponent<UIDocument>().rootVisualElement;

        // Tous les endroits accessibles à pied depuis un point, sur une grille de 10 cm.
        static HashSet<Vector2Int> Explorer(float x, float z)
        {
            bool Libre(Vector2Int c)
            {
                var p = new Vector3(c.x * 0.1f, 0, c.y * 0.1f);
                return !Physics.CheckCapsule(p + Vector3.up * 0.35f, p + Vector3.up * 1.5f, 0.3f);
            }
            var vus = new HashSet<Vector2Int>();
            var file = new Queue<Vector2Int>();
            var depart = Case(x, z);
            Assert.IsTrue(Libre(depart), $"départ {x} ; {z}");
            vus.Add(depart); file.Enqueue(depart);
            while (file.Count > 0)
            {
                var c = file.Dequeue();
                Assert.Less(vus.Count, 60000, "le lieu n'est pas fermé");
                foreach (var d in new[] { Vector2Int.up, Vector2Int.down, Vector2Int.left, Vector2Int.right })
                    if (!vus.Contains(c + d) && Libre(c + d)) { vus.Add(c + d); file.Enqueue(c + d); }
            }
            return vus;
        }

        static Vector2Int Case(float x, float z) => new(Mathf.RoundToInt(x * 10), Mathf.RoundToInt(z * 10));

        [UnityTest]
        public IEnumerator Les_Pieces_Communiquent_Et_La_Rue_Est_Fermee()
        {
            corps.enabled = false;
            garde.gameObject.SetActive(false);
            Physics.SyncTransforms();
            var dedans = Explorer(2, 1);
            foreach (var (nom, x, z) in new[] { ("derrière le panneau", 3, 2.5f), ("archives", 1.8f, 7.9f), ("couloir caché", 7, 4.6f), ("armoire réseau", 11.4f, 8.9f),
                ("arrêt des bureaux", 9.2f, 7.9f), ("café", 5.8f, 1.5f), ("bureau du chef", 14.5f, 7.75f), ("porte de service", 10.4f, 0.7f), ("porte à code", 11.4f, 4.4f) })
                Assert.IsTrue(dedans.Contains(Case(x, z)), nom + " inaccessible");
            Assert.IsFalse(dedans.Contains(Case(14, 3)), "la salle serveur est fermée");
            foreach (var c in dedans) Assert.IsTrue(c.x > 0 && c.x < 170 && c.y > 0 && c.y < 100, $"sorti de l'agence en {c}");
            // La salle serveur : on fait le tour des baies du milieu.
            var serveur = Explorer(13, 4.2f);
            foreach (var (nom, x, z) in new[] { ("devant le serveur", 15.55f, 2.6f), ("allée de gauche", 13f, 2f), ("allée du fond", 14.3f, 1.3f) })
                Assert.IsTrue(serveur.Contains(Case(x, z)), "salle serveur, " + nom + " inaccessible");
            var dehors = Explorer(3.5f, -2.9f);
            foreach (var (nom, x, z) in new[] { ("départ", 4.9f, -4.6f), ("passage de la cour", 8.3f, -3.9f), ("fond de la cour", 14.2f, -3.1f), ("porte automatique", 2, -0.6f), ("porte de service", 10.4f, -0.7f), ("boîtier", 11.6f, -0.8f) })
                Assert.IsTrue(dehors.Contains(Case(x, z)), "dehors, " + nom + " inaccessible");
            foreach (var c in dehors) Assert.IsTrue(c.x > -5 && c.x < 170 && c.y > -50 && c.y < 0, $"hors du trottoir et de la cour en {c}");
            corps.enabled = true;
            yield return null;
        }

        [UnityTest]
        public IEnumerator La_Porte_Automatique_S_Ouvre_Et_Se_Referme()
        {
            var porte = Object.FindAnyObjectByType<PorteAutomatique>();
            var objectif = Affichage.Q("objectif");
            Assert.AreEqual(DisplayStyle.Flex, objectif.resolvedStyle.display, "l'objectif est affiché dehors");
            Assert.AreEqual(0, porte.Ouverture, "fermée au départ");
            yield return Prendre("agence-1-depart");
            // Il entre, puis ressort, sans rien toucher d'autre que la marche.
            foreach (var (z, sens, arrivee) in new[] { (-2.9f, 0f, 1f), (3f, 180f, -1f) })
            {
                elias.Placer(new Vector3(2, 0.05f, z), sens, false);
                yield return Images(40);
                Assert.AreEqual(0, porte.Ouverture, "fermée quand il est loin");
                InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
                bool photo = false;
                for (int i = 0; i < 130 && (elias.transform.position.z - arrivee) * arrivee < 0; i++)
                {
                    if (!photo && porte.Ouverture == 1) { photo = true; yield return Prendre(arrivee > 0 ? "agence-2-entrer" : "agence-2-sortir"); }
                    yield return null;
                }
                InputSystem.QueueStateEvent(clavier, new KeyboardState());
                yield return Images(3);
                Assert.Greater(elias.transform.position.z * arrivee, 0.9f, "il est passé");
                Assert.AreEqual(1, porte.Ouverture, "elle ne se referme pas sur lui");
                Assert.AreEqual(0, elias.transform.position.y, 0.06f);
                Assert.AreEqual(DisplayStyle.Flex, objectif.resolvedStyle.display);
                Assert.AreEqual("objectif.armoire", Object.FindAnyObjectByType<ObjectifAgence>().Actuel, "une fois entré, l'étape suivante reste affichée");
            }
        }

        [UnityTest]
        public IEnumerator La_Porte_De_Service_S_Ouvre_Avec_Le_Cable()
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            Assert.IsFalse(piratage.Executer("door 4 open", Outil.Telephone).Reussie, "réseau privé");
            elias.Placer(new Vector3(11, 0.05f, -1.1f), 0, false);
            yield return Images(5);
            yield return Prendre("agence-3-service");
            yield return Appuyer(Key.O);
            piratage.Brancher();
            Assert.AreEqual(Reseau.SER, piratage.PriseBranchee.Reseau);
            yield return Images(5);
            Assert.IsTrue(piratage.Executer("door 4 open", Outil.Ordinateur).Reussie);
            piratage.Debrancher();
            yield return Images(40);
            elias.Placer(new Vector3(10.4f, 0.05f, -1.1f), 0, false);
            Object.FindAnyObjectByType<Interfaces>().Bloquees = true;
            Object.FindAnyObjectByType<Interfaces>().Bloquees = false;
            yield return Images(5);
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
            yield return Images(70);
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            yield return Images(2);
            Assert.Greater(elias.transform.position.z, 0.5f, "entré en salle de pause");
        }

        [UnityTest]
        public IEnumerator Le_Cable_Ne_Traverse_Pas_Les_Murs()
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            // Dedans, tout près du boîtier, mais le mur ou la porte fermée est entre les deux.
            foreach (var (x, z) in new[] { (11.6f, 0.5f), (11.2f, 0.5f), (10.4f, 0.7f) })
            {
                elias.Placer(new Vector3(x, 0.05f, z), 180, false);
                yield return Images(3);
                Assert.IsNull(piratage.PriseProche(), $"dedans, {x} ; {z}");
                piratage.Brancher();
                Assert.IsNull(piratage.PriseBranchee);
            }
            elias.Placer(new Vector3(11, 0.05f, -1.1f), 0, false);
            yield return Images(3);
            piratage.Brancher();
            Assert.IsNotNull(piratage.PriseBranchee, "dehors, rien ne gêne");
            // Il entre avec le câble : le mur le débranche.
            elias.Placer(new Vector3(11.5f, 0.05f, 0.5f), 0, false);
            yield return Images(3);
            Assert.IsNull(piratage.PriseBranchee);
        }

        static float Cap(Vector3 d) => Mathf.Atan2(d.x, d.z) * Mathf.Rad2Deg;

        [UnityTest]
        public IEnumerator Le_Garde_Va_Et_Vient_Et_Regarde_Partout_A_Ses_Deux_Arrets()
        {
            var bas = new Vector3(9.2f, 0, 7.9f); var haut = new Vector3(1.8f, 0, 7.9f);
            var tete = garde.transform.Find("Cou");
            float limite = Time.time + 60;
            // Il quitte l'arrêt des bureaux : le tour mesuré commence là.
            while (garde.transform.position != bas && Time.time < limite) yield return null;
            while (garde.transform.position == bas && Time.time < limite) yield return null;
            float depart = Time.time;
            var arrets = new Dictionary<Vector3, float>();
            var vus = new Dictionary<Vector3, bool[]> { [bas] = new bool[360], [haut] = new bool[360] };
            float vitesseMax = 0, teteMax = 0, gauche = 0, droite = 0, quandGauche = 0, quandDroite = 0;
            Vector3 regard = garde.Regard, avant = garde.transform.position;
            bool parti = false;
            while (Time.time < limite)
            {
                yield return null;
                Vector3 p = garde.transform.position;
                if (p != bas) parti = true;
                Assert.IsTrue(Mathf.Abs(p.z - 7.9f) < 0.01f && p.x > 1.79f && p.x < 9.21f, $"hors de la ronde en {p}");
                float cote = Mathf.DeltaAngle(garde.transform.eulerAngles.y, Cap(garde.Regard));
                teteMax = Mathf.Max(teteMax, Mathf.Abs(cote));
                Assert.AreEqual(cote, Mathf.DeltaAngle(0, tete.localEulerAngles.y), 0.1f, "la vision suit la tête");
                vitesseMax = Mathf.Max(vitesseMax, Vector3.Angle(regard, garde.Regard) / Time.deltaTime);
                regard = garde.Regard;
                if (p == avant)
                {
                    Assert.IsTrue(vus.ContainsKey(p), $"arrêt imprévu en {p}");
                    arrets[p] = arrets.GetValueOrDefault(p) + Time.deltaTime;
                    for (int a = -35; a <= 35; a++) vus[p][(Mathf.RoundToInt(Cap(garde.Regard)) + a + 720) % 360] = true;
                    if (p == haut && arrets[p] < 6)
                    {
                        // Arrivé vers la gauche du plan : cap 270. On suit l'angle sans saut.
                        float angle = Mathf.DeltaAngle(270, garde.transform.eulerAngles.y) + cote;
                        if (angle < gauche) { gauche = angle; quandGauche = Time.time; }
                        if (angle > droite) { droite = angle; quandDroite = Time.time; }
                    }
                }
                avant = p;
                if (parti && p == bas && arrets.GetValueOrDefault(bas) > 6.9f) break;
            }
            Debug.Log($"DIAG tour {Time.time - depart:0.0} s, arrêts {arrets.GetValueOrDefault(bas):0.0} et {arrets.GetValueOrDefault(haut):0.0} s, regard {gauche:0} à {droite:0}°, tête {teteMax:0}°, {vitesseMax:0}°/s");
            foreach (var arret in new[] { bas, haut })
            {
                Assert.AreEqual(7f, arrets.GetValueOrDefault(arret), 0.15f, $"arrêt en {arret}");
                int oublies = 0;
                foreach (bool vu in vus[arret]) if (!vu) oublies++;
                Assert.AreEqual(0, oublies, $"degrés jamais regardés en {arret}");
            }
            Assert.Less(quandGauche, quandDroite, "à gauche d'abord");
            Assert.LessOrEqual(teteMax, 76f, "un cou humain");
            Assert.Less(vitesseMax, 300f, "aucun à-coup");
        }

        [UnityTest]
        public IEnumerator La_Camera_De_L_Accueil_Tourne_Et_S_Arrete_A_La_Vitrine()
        {
            Assert.AreEqual(1, Object.FindObjectsByType<CameraSurveillance>(FindObjectsInactive.Include).Length);
            var accueil = GameObject.Find("Caméra CAM-02").GetComponent<CameraSurveillance>();
            int passage = 0, banquette = 0;
            var cone = GameObject.Find("Vision de CAM-02").GetComponent<MeshFilter>();
            for (float fin = Time.time + 12; Time.time < fin;)
            {
                yield return null;
                float a = Mathf.InverseLerp(195, 240, accueil.transform.eulerAngles.y);
                foreach (var v in cone.sharedMesh.vertices) Assert.Greater(v.z, -0.12f, "le cône s'arrête à la vitrine");
                if (a < 0.001f) passage++;
                if (a > 0.999f) banquette++;
            }
            Assert.AreEqual(240, passage, 4);
            Assert.AreEqual(240, banquette, 4);
        }

        // Cherche s'il existe un chemin où Elias, accroupi, n'est jamais vu, ni par le garde ni par les caméras.
        // On rejoue plusieurs tours, et on garde à chaque instant toutes les places où il peut être.
        [UnityTest]
        public IEnumerator On_Peut_Aller_Partout_Accroupi_Sans_Etre_Vu()
        {
            const float pas = 0.25f, instant = pas / 1.5f; // accroupi : 1,5 m/s
            const int large = 68, haut = 40;
            var observateurs = Object.FindObjectsByType<Observateur>(FindObjectsInactive.Exclude);
            Assert.AreEqual(2, observateurs.Length);
            Object.FindAnyObjectByType<Interfaces>().Bloquees = true;
            elias.enabled = false;
            corps.enabled = false;
            corps.height = 0.9f;
            corps.center = Vector3.up * 0.45f;
            Physics.SyncTransforms();
            var gardeCorps = garde.GetComponent<Collider>();
            gardeCorps.enabled = false;
            var libre = new bool[large, haut]; var atteint = new bool[large, haut]; var secondesVues = new float[large, haut];
            var premier = new float[large, haut];
            Vector3 Place(int i, int j) => new((i + 0.5f) * pas, 0, (j + 0.5f) * pas);
            for (int i = 0; i < large; i++) for (int j = 0; j < haut; j++)
            {
                var p = Place(i, j);
                libre[i, j] = !Physics.CheckCapsule(p + Vector3.up * 0.35f, p + Vector3.up * 0.6f, 0.28f);
                premier[i, j] = -1;
            }
            // Il entre par la porte automatique ou par la porte de service, quand il veut.
            foreach (var (entree, ex, ez) in new[] { ("accueil", 2f, 0.6f), ("service", 10.4f, 0.7f), ("la porte du serveur", 11.4f, 4.4f) })
            {
                int ei = (int)(ex / pas), ej = (int)(ez / pas);
                Assert.IsTrue(libre[ei, ej]);
                System.Array.Clear(atteint, 0, atteint.Length);
                System.Array.Clear(secondesVues, 0, secondesVues.Length);
                for (int i = 0; i < large; i++) for (int j = 0; j < haut; j++) premier[i, j] = -1;
                float debut = Time.time, prochain = debut;
                while (Time.time - debut < 65)
                {
                    yield return null;
                    if (Time.time < prochain) continue;
                    prochain += instant;
                    var suivant = new bool[large, haut];
                    for (int i = 0; i < large; i++) for (int j = 0; j < haut; j++)
                    {
                        if (!libre[i, j]) continue;
                        bool possible = i == ei && j == ej || atteint[i, j] || i > 0 && atteint[i - 1, j] || i < large - 1 && atteint[i + 1, j] || j > 0 && atteint[i, j - 1] || j < haut - 1 && atteint[i, j + 1];
                        var p = Place(i, j);
                        elias.transform.position = p;
                        bool vu = Vector3.Distance(p, garde.transform.position) < 0.7f;
                        foreach (var o in observateurs) vu = vu || visible.EstVuDepuis(o.Yeux, o.Regard, o.Portee, o.Ouverture, o.PorteeDansOmbre);
                        if (vu) secondesVues[i, j] += instant;
                        if (!possible || vu) continue;
                        suivant[i, j] = true;
                        if (premier[i, j] < 0) premier[i, j] = Time.time - debut;
                    }
                    atteint = suivant;
                }
                float Quand(float x, float z)
                {
                    float mieux = -1;
                    for (int i = 0; i < large; i++) for (int j = 0; j < haut; j++)
                        if (premier[i, j] >= 0 && Vector3.Distance(Place(i, j), new Vector3(x, 0, z)) < 0.45f && (mieux < 0 || premier[i, j] < mieux)) mieux = premier[i, j];
                    return mieux;
                }
                var manque = new List<string>();
                foreach (var (nom, x, z) in new[] { ("derrière le panneau", 2.8f, 2.4f), ("couloir caché", 6.6f, 4.6f), ("armoire réseau", 11.4f, 8.9f), ("café", 5.8f, 1.4f), ("bureau du chef", 14.5f, 7.75f), ("porte à code", 11.4f, 4.4f), ("porte automatique", 2f, 0.6f), ("porte de service", 10.4f, 0.7f) })
                {
                    float t = Quand(x, z);
                    Debug.Log($"DIAG depuis {entree} : {nom} en {t:0.0} s, vu {secondesVues[(int)(x / pas), (int)(z / pas)] / 65 * 100:0} % du temps");
                    if (t < 0) manque.Add($"{entree} vers {nom}");
                }
                var carte = new System.Text.StringBuilder("DIAGCARTE " + entree + "\n");
                for (int j = haut - 1; j >= 0; j--)
                {
                    for (int i = 0; i < large; i++) carte.Append(!libre[i, j] ? '#' : secondesVues[i, j] == 0 ? '.' : (char)('0' + Mathf.Min(9, (int)(secondesVues[i, j] / 6.5f))));
                    carte.Append('\n');
                }
                Debug.Log(carte);
                Assert.IsEmpty(manque, string.Join(", ", manque));
            }
        }

        // Avec les vraies commandes, de l'entrée à l'écran de fin. Entre deux étapes, Elias est posé à sa place.
        [UnityTest]
        public IEnumerator La_Boite_12_Se_Lit_Lettre_Par_Lettre_Puis_Elias_Y_Pense()
        {
            var paquet = Object.FindAnyObjectByType<PaquetDeLettres>();
            var pensee = GameObject.Find("Pensée, boîte 12").GetComponent<Pensee>();
            var ligne = Affichage.Q<Label>("pensee");
            elias.Placer(new Vector3(4.5f, 0.05f, 8.7f), 0, false);
            yield return Images(5);
            for (int i = 0; i < 200 && !paquet.APortee; i++)
            {
                InputSystem.QueueStateEvent(souris, new MouseState { delta = new Vector2(0, -8) });
                yield return null;
            }
            InputSystem.QueueStateEvent(souris, new MouseState());
            yield return Images(2);
            Assert.IsTrue(paquet.APortee, "la boîte est à portée, debout");
            yield return Prendre("boite-0");
            yield return Appuyer(Key.E);
            Assert.IsTrue(paquet.Ouvert);
            Assert.AreEqual(5, paquet.Nombre, "quatre lettres et le mot du chef");
            for (int i = 0; i < paquet.Nombre; i++)
            {
                Assert.AreEqual(i, paquet.Page);
                yield return Images(40);
                yield return Prendre("boite-" + (i + 1));
                Assert.IsTrue(paquet.Ouvert, "la lecture reste ouverte");
                if (i < paquet.Nombre - 1) yield return Appuyer(Key.Enter);
            }
            Assert.IsFalse(pensee.Dite, "pas pendant la lecture");
            yield return Appuyer(Key.E);
            Assert.IsFalse(paquet.Ouvert);
            for (float fin = Time.time + 6; !pensee.Dite && Time.time < fin;) yield return null;
            Assert.IsTrue(pensee.Dite, "Elias y pense en reposant le paquet");
            Assert.AreEqual(Object.FindAnyObjectByType<Piratage>().Textes["pensee.boite12"], ligne.text);
        }

        [UnityTest]
        public IEnumerator La_Mission_Se_Finit_Du_Debut_A_La_Fin()
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            var objectif = Object.FindAnyObjectByType<ObjectifAgence>();
            var fin = Object.FindAnyObjectByType<FinMission>();
            var cadre = Affichage.Q<Label>("objectifTexte");
            void Etape(string cle) { Assert.AreEqual(cle, objectif.Actuel); Assert.AreEqual(piratage.Textes[cle], cadre.text); }
            IEnumerator Aller(float x, float z, float sens, bool accroupi = false) { elias.Placer(new Vector3(x, 0.05f, z), sens, accroupi); yield return Images(5); }
            Reponse Dire(string commande, Outil outil)
            {
                var reponse = piratage.Executer(commande, outil);
                Debug.Log($"DIAG {outil} : {commande} -> {reponse.Texte}");
                return reponse;
            }
            Etape("objectif.entrerAgence");
            yield return Aller(2, 1, 0);
            Etape("objectif.armoire");

            // L'armoire, puis link.
            Assert.IsFalse(Dire("door 5 open", Outil.Telephone).Reussie, "réseau privé");
            yield return Aller(11.4f, 8.8f, 0);
            yield return Appuyer(Key.O);
            piratage.Brancher();
            Assert.AreEqual(Reseau.ARM, piratage.PriseBranchee.Reseau);
            Assert.IsFalse(piratage.Connait("copy"), "copy s'apprend au serveur");
            Assert.IsFalse(piratage.Connait("cam"), "cam off est la récompense");
            Assert.IsTrue(Dire("link", Outil.Ordinateur).Reussie);
            yield return Images(20);
            yield return Prendre("mission-1-armoire");
            piratage.Debrancher();
            yield return Appuyer(Key.O);
            Etape("objectif.codeServeur");

            // Le café attire le garde.
            garde.Reagit = true;
            yield return Aller(14.5f, 7.75f, 41);
            Dire("scan", Outil.Telephone);
            Assert.IsTrue(Dire("ring CAF-01", Outil.Telephone).Reussie);
            bool venu = false;
            for (float t = Time.time + 25; Time.time < t && !venu;)
            {
                yield return null;
                venu = Vector3.Distance(garde.transform.position, new Vector3(5.8f, 0, 1.5f)) < 0.5f;
            }
            Assert.IsTrue(venu, "le garde vient au café");
            garde.Reagit = false;

            // Le code, sur le bureau du chef : il baisse les yeux.
            for (int i = 0; i < 200 && !piratage.ConnaitCode(PorteServeur); i++)
            {
                InputSystem.QueueStateEvent(souris, new MouseState { delta = new Vector2(0, -8) });
                yield return null;
            }
            InputSystem.QueueStateEvent(souris, new MouseState());
            Assert.IsTrue(piratage.ConnaitCode(PorteServeur), "code lu");
            yield return Prendre("mission-2-code");
            Etape("objectif.ouvrirServeur");

            // La porte, au téléphone, puis il entre à pied.
            yield return Aller(11, 4.4f, 90);
            Assert.IsFalse(Dire("door 5 open", Outil.Telephone).Reussie, "il faut s'identifier");
            Assert.IsTrue(Dire("login P-05 2864", Outil.Telephone).Reussie);
            Assert.IsTrue(Dire("door 5 open", Outil.Telephone).Reussie);
            yield return Images(40);
            yield return Prendre("mission-3-porte");
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
            for (int i = 0; i < 100 && elias.transform.position.x < 14; i++) yield return null;
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            Assert.Greater(elias.transform.position.x, 13.9f, "entré dans la salle serveur");
            yield return Images(3);
            Etape("objectif.copierCle");

            // La clé.
            yield return Aller(15.5f, 2.6f, 90);
            yield return Appuyer(Key.O);
            piratage.Brancher();
            Assert.AreEqual(Reseau.SRV, piratage.PriseBranchee.Reseau);
            Assert.IsTrue(piratage.Connait("copy"), "copy apprise");
            yield return Images(20);
            Assert.AreEqual("copy cle-01.key", Object.FindAnyObjectByType<Interfaces>().Ouvert.Racine.Q<Label>("agirCommande").text, "le gros bouton copie la clé, sans rien choisir");
            yield return Prendre("mission-4-serveur");
            Assert.IsTrue(Dire("copy cle-01.key", Outil.Ordinateur).Reussie);
            piratage.Debrancher();
            yield return Appuyer(Key.O);
            Etape("objectif.sortirAgence");
            Assert.IsFalse(fin.Reussie, "encore dedans");

            // La porte s'est refermée : il la rouvre de l'intérieur, et sort à pied.
            for (float t = Time.time + 15; Time.time < t && PorteServeur.Ouverte;) yield return null;
            Assert.IsFalse(PorteServeur.Ouverte);
            yield return Aller(13, 4.4f, 270);
            Assert.IsTrue(Dire("door 5 open", Outil.Telephone).Reussie);
            yield return Images(40);
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
            for (int i = 0; i < 100 && elias.transform.position.x > 11; i++) yield return null;
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            Assert.Less(elias.transform.position.x, 11.1f, "ressorti de la salle serveur");

            // Dehors par la porte automatique.
            yield return Aller(2, 1, 180);
            yield return Images(50);
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
            for (int i = 0; i < 150 && elias.transform.position.z > -1.5f; i++) yield return null;
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            Assert.Less(elias.transform.position.z, -1.4f, "dehors");
            Assert.IsFalse(fin.Reussie, "il doit encore rejoindre sa voiture");
            yield return Aller(4.9f, -4.4f, 180);
            yield return Prendre("mission-5-voiture");
            Assert.IsTrue(fin.APortee, "la portière est à portée");
            yield return Appuyer(Key.E);
            Assert.IsTrue(fin.Reussie, "mission réussie");
            for (float t = Time.realtimeSinceStartup + 4; Time.realtimeSinceStartup < t && Affichage.Q("voile").resolvedStyle.opacity < 1;) yield return null;
            yield return Prendre("mission-5-fin");
            StringAssert.Contains("rejouer", Affichage.Q<Label>("echecInfo").text);
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.Enter));
            for (float t = Time.realtimeSinceStartup + 20; fin != null && Time.realtimeSinceStartup < t;) yield return null;
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            Assert.IsTrue(fin == null, "la mission recommence");
            Assert.AreEqual("Agence", SceneManager.GetActiveScene().name);
        }

        // Comme un joueur prudent : tout à pied, accroupi, avec le garde et la caméra réveillés. Il part quand la voie est libre.
        [UnityTest, Timeout(400000)]
        public IEnumerator Un_Joueur_Prudent_Finit_La_Mission([Values(false, true)] bool parLeService)
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            var alerte = Object.FindAnyObjectByType<Alerte>();
            var fin = Object.FindAnyObjectByType<FinMission>();
            var camera = GameObject.Find("Caméra CAM-02").GetComponent<CameraSurveillance>();
            garde.Reagit = true;
            float debut = Time.time, vu = 0;
            IEnumerator Marcher(params (float x, float z)[] points)
            {
                foreach (var (x, z) in points)
                {
                    var but = new Vector3(x, 0, z);
                    Vector3 Vers() { var v = but - elias.transform.position; v.y = 0; return v; }
                    elias.Placer(elias.transform.position, Cap(Vers()), true);
                    InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
                    float limite = Time.time + 12;
                    Vector3 sens = Vers().normalized;
                    while (Vector3.Dot(Vers(), sens) > 0.03f && Time.time < limite)
                    {
                        yield return null;
                        if (garde.VoitElias || camera.VoitElias) vu += Time.deltaTime;
                        Assert.IsFalse(alerte.EnEchec, $"attrapé vers {x} ; {z}");
                    }
                    Assert.Less(Vers().magnitude, 0.4f, $"bloqué vers {x} ; {z}, en {elias.transform.position}");
                }
                InputSystem.QueueStateEvent(clavier, new KeyboardState());
                yield return Images(2);
            }
            IEnumerator Attendre(System.Func<bool> pret)
            {
                float limite = Time.time + 60;
                while (!pret() && Time.time < limite) { yield return null; if (garde.VoitElias || camera.VoitElias) vu += Time.deltaTime; Assert.IsFalse(alerte.EnEchec, "attrapé en attendant"); }
                Assert.Less(Time.time, limite, "la voie ne se libère jamais");
            }
            // Le garde marche vers les archives, dos tourné.
            bool GardeParti() => garde.transform.position.x < 8.5f && garde.transform.position.x > 5 && garde.Regard.x < -0.9f;
            IEnumerator Ordinateur(string commande)
            {
                yield return Appuyer(Key.O);
                piratage.Brancher();
                Assert.IsNotNull(piratage.PriseBranchee);
                yield return new WaitForSeconds(1); // au ralenti : plus de trois secondes pour le joueur
                Assert.IsTrue(piratage.Executer(commande, Outil.Ordinateur).Reussie, commande);
                piratage.Debrancher();
                yield return Appuyer(Key.O);
            }
            if (parLeService)
            {
                elias.Placer(new Vector3(10.8f, 0.05f, -1), 0, true);
                yield return Images(5);
                yield return Ordinateur("door 4 open");
                yield return Marcher((10.4f, -0.9f), (10.4f, 1.2f), (11, 2.6f));
                yield return Attendre(GardeParti);
                yield return Marcher((9.6f, 2.8f), (9.6f, 4.6f));
            }
            else
            {
                elias.Placer(new Vector3(2, 0.05f, -1.2f), 0, true);
                yield return Images(40);
                yield return Marcher((2, 0.8f), (2.8f, 2.4f));
                // Il part quand la caméra se tourne vers la banquette.
                yield return Attendre(() => Mathf.DeltaAngle(195, camera.transform.eulerAngles.y) < 1);
                yield return Attendre(() => Mathf.DeltaAngle(195, camera.transform.eulerAngles.y) > 35);
                yield return Marcher((4.5f, 2.5f), (4.5f, 4.3f), (6.6f, 4.6f), (9.6f, 4.6f));
            }
            yield return Attendre(GardeParti);
            yield return Marcher((11, 4.7f), (11.45f, 7), (11.45f, 8.7f));
            yield return Ordinateur("link");
            yield return Marcher((12.7f, 8.7f), (13.6f, 7.7f), (14.5f, 7.75f));
            for (int i = 0; i < 200 && !piratage.ConnaitCode(PorteServeur); i++)
            {
                if (i == 0) elias.Placer(elias.transform.position, 41, true);
                InputSystem.QueueStateEvent(souris, new MouseState { delta = new Vector2(0, -8) });
                yield return null;
            }
            InputSystem.QueueStateEvent(souris, new MouseState());
            Assert.IsTrue(piratage.ConnaitCode(PorteServeur), "code lu accroupi");
            yield return Marcher((13.6f, 7.7f), (12.7f, 8.7f), (11.45f, 8.5f));
            yield return Attendre(GardeParti);
            yield return Marcher((11.45f, 7), (11, 5), (11, 4.4f));
            Assert.IsTrue(piratage.Executer("login P-05 2864", Outil.Telephone).Reussie);
            Assert.IsTrue(piratage.Executer("door 5 open", Outil.Telephone).Reussie);
            yield return Images(50);
            yield return Marcher((13, 4.4f), (15.5f, 4.1f), (15.55f, 2.6f));
            yield return Ordinateur("copy cle-01.key");
            float cle = Time.time - debut;
            yield return Marcher((15.5f, 4.1f), (13, 4.4f));
            yield return Attendre(() => !PorteServeur.Ouverte);
            yield return Attendre(GardeParti);
            Assert.IsTrue(piratage.Executer("door 5 open", Outil.Telephone).Reussie);
            yield return Images(50);
            yield return Marcher((11, 4.4f), (9.6f, 4.6f), (6.6f, 4.6f));
            // La sortie passe toujours par la porte automatique : celle de service s'est refermée.
            yield return Attendre(() => Mathf.DeltaAngle(195, camera.transform.eulerAngles.y) < 1);
            yield return Attendre(() => Mathf.DeltaAngle(195, camera.transform.eulerAngles.y) > 35);
            yield return Marcher((4.5f, 4.3f), (4.5f, 2.5f), (2.8f, 2.4f), (2, 0.9f));
            yield return Images(40);
            yield return Marcher((2, -1), (4.7f, -4.4f));
            elias.Placer(elias.transform.position, 180, true);
            yield return Images(3);
            yield return Appuyer(Key.E);
            Assert.IsTrue(fin.Reussie, "mission réussie");
            Debug.Log($"DIAG joueur prudent, {(parLeService ? "service" : "accueil")} : clé en {cle:0} s, fin en {Time.time - debut:0} s, aperçu {vu:0.0} s");
        }

        static PorteCode PorteServeur => GameObject.Find("Porte à code").GetComponent<PorteCode>();

        [UnityTest]
        public IEnumerator La_Camera_Appelle_Le_Garde_Qui_Attrape_Et_Tout_Revient()
        {
            var alerte = Object.FindAnyObjectByType<Alerte>();
            var accueil = GameObject.Find("Caméra CAM-02").GetComponent<CameraSurveillance>();
            Vector3 entree = elias.transform.position;
            garde.Reagit = true;
            elias.Placer(new Vector3(4.4f, 0.05f, 2.2f), 0, false);
            float limite = Time.time + 40;
            while (accueil.Certitude < 1 && Time.time < limite) yield return null;
            Assert.AreEqual(1, accueil.Certitude, "la caméra est sûre d'elle");
            yield return Prendre("agence-camera-appel");
            while (!alerte.EnEchec && Time.time < limite) yield return null;
            Assert.IsTrue(alerte.EnEchec, "le garde l'attrape");
            limite = Time.time + 10;
            while (alerte.EnEchec && Time.time < limite) yield return null;
            Assert.Less(Vector3.Distance(entree, elias.transform.position), 0.2f, "retour devant l'agence");
            Assert.AreEqual(EtatGarde.Ronde, garde.Etat);
            Assert.Less(Vector3.Distance(garde.transform.position, new Vector3(1.8f, 0, 7.9f)), 0.5f);
        }

        [UnityTest]
        public IEnumerator Le_Corps_Du_Garde_Marche_Sans_Glisser_Et_Suit_Son_Regard()
        {
            var forme = garde.GetComponent<CorpsGarde>();
            Vector3 gauche = forme.ChevilleGauche, droite = forme.ChevilleDroite, avant = garde.transform.position, regard = garde.transform.InverseTransformDirection(garde.Regard);
            float glisse = 0, poses = 0, tete = 0, haut = 0, marche = 0;
            for (float fin = Time.time + 16; Time.time < fin;)
            {
                yield return null;
                Vector3 g = forme.ChevilleGauche, d = forme.ChevilleDroite, p = garde.transform.position;
                float pas = Vector3.Distance(p, avant);
                marche = pas > 0.001f ? marche + Time.deltaTime : 0;
                foreach (var (maintenant, hier) in new[] { (g, gauche), (d, droite) })
                {
                    haut = Mathf.Max(haut, maintenant.y);
                    // Bien lancé, le pied au sol ne bouge plus.
                    if (marche < 1f || maintenant.y > 0.0901f || hier.y > 0.0901f) continue;
                    glisse += Vector3.Distance(maintenant, hier);
                    poses += pas;
                }
                Assert.Greater(Mathf.Min(g.y, d.y), 0.08f, "un pied passe sous le sol");
                Vector3 visage = garde.transform.InverseTransformDirection(forme.Visage);
                visage.y = 0;
                // À ce moment de l'image, le garde a déjà tourné, et sa tête garde sa pose d'avant par rapport à lui.
                tete = Mathf.Max(tete, Vector3.Angle(visage, regard));
                regard = garde.transform.InverseTransformDirection(garde.Regard);
                (gauche, droite, avant) = (g, d, p);
            }
            Debug.Log($"DIAG glisse {glisse:0.000} m pour {poses:0.00} m, pied levé {haut:0.000}, écart de tête {tete:0.0}");
            Assert.Greater(poses, 2f);
            Assert.Less(glisse / poses, 0.05f, "les pieds glissent");
            Assert.Greater(haut, 0.14f, "il lève les pieds");
            Assert.Less(tete, 0.5f, "le visage montre où il regarde");
        }

        [UnityTest]
        public IEnumerator Images_Du_Corps_Du_Garde()
        {
            if (string.IsNullOrEmpty(System.Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES"))) Assert.Ignore();
            var vue = new GameObject("Vue du garde").AddComponent<Camera>();
            vue.fieldOfView = 42;
            vue.nearClipPlane = 0.05f;
            var g = garde.transform;
            IEnumerator Photo(string nom, Vector3 decalage)
            {
                vue.transform.position = g.position + decalage + Vector3.up * 1.25f;
                vue.transform.LookAt(g.position + Vector3.up * 0.95f);
                yield return Prendre("corps-" + nom, vue);
            }
            elias.Placer(new Vector3(3.5f, 0.05f, -2.9f), 0, false);
            while (g.position.x < 5.6f || g.position.x > 8f || Mathf.Abs(Mathf.DeltaAngle(g.eulerAngles.y, 90)) > 1) yield return null;
            // Un pas entier, de côté.
            for (int i = 0; i < 4; i++) { yield return Photo("marche" + i, new Vector3(0.3f, 0, -2.6f)); yield return Images(6); }
            yield return Photo("face", new Vector3(1.6f, 0, -1.3f));
            while (g.position.x < 9.19f) yield return null;
            for (int i = 0; i < 3; i++) { yield return Images(75); yield return Photo("arret" + i, new Vector3(-1.4f, 0, -1.6f)); }
            // Elias devant lui, debout, pendant sa ronde.
            while (g.position.x > 6f) yield return null;
            garde.Reagit = true;
            elias.Placer(new Vector3(2.2f, 0.05f, 7.9f), 90, false);
            for (float fin = Time.time + 10; garde.Etat != EtatGarde.Doute && Time.time < fin;) yield return null;
            yield return Images(20);
            yield return Prendre("corps-doute");
            for (float fin = Time.time + 10; garde.Etat != EtatGarde.Poursuite && Time.time < fin;) yield return null;
            Assert.AreEqual(EtatGarde.Poursuite, garde.Etat);
            yield return Images(18);
            for (int i = 0; i < 2; i++) yield return Photo("course" + i, new Vector3(0.2f, 0, -1.9f));
            for (float fin = Time.time + 10; garde.Etat != EtatGarde.Attrape && Time.time < fin;) yield return null;
            yield return Images(12);
            yield return Prendre("corps-attrape");
        }

        [UnityTest]
        public IEnumerator Images_Du_Garde()
        {
            if (string.IsNullOrEmpty(System.Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES"))) Assert.Ignore();
            foreach (var (nom, x, z, but) in new[] { ("bureaux", 7.4f, 6.8f, new Vector3(9.2f, 0, 7.9f)), ("archives", 4f, 6.6f, new Vector3(1.8f, 0, 7.9f)) })
            {
                Vector3 vers = but - new Vector3(x, 0, z);
                elias.Placer(new Vector3(x, 0.05f, z), Cap(vers), false);
                float limite = Time.time + 40;
                while (garde.transform.position == but && Time.time < limite) yield return null;
                while (garde.transform.position != but && Time.time < limite) yield return null;
                float debut = Time.time;
                foreach (float t in new[] { 0.8f, 2.0f, 3.3f, 4.3f, 5.6f })
                {
                    while (Time.time - debut < t) yield return null;
                    yield return Prendre($"garde-{nom}-{t * 10:0}");
                }
            }
            elias.Placer(new Vector3(3.5f, 0.05f, -2.9f), 0, false);
            GameObject.Find("Plafond").SetActive(false);
            var vue = new GameObject("Vue de dessus").AddComponent<Camera>();
            vue.orthographic = true;
            vue.orthographicSize = 6.2f;
            vue.transform.SetPositionAndRotation(new Vector3(8.5f, 20, 5), Quaternion.Euler(90, 0, 0));
            vue.clearFlags = CameraClearFlags.SolidColor;
            vue.backgroundColor = new Color32(0x07, 0x11, 0x2a, 0xff);
            var accueil = GameObject.Find("Caméra CAM-02").transform;
            foreach (var (nom, cap) in new[] { ("orange", 195f), ("bleu", 240f) })
            {
                float limite = Time.time + 15;
                while (Mathf.Abs(Mathf.DeltaAngle(accueil.eulerAngles.y, cap)) > 0.01f && Time.time < limite) yield return null;
                yield return Prendre("agence-cameras-" + nom, vue);
            }
        }

        [UnityTest]
        public IEnumerator Images_De_L_Agence()
        {
            if (string.IsNullOrEmpty(System.Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES"))) Assert.Ignore();
            foreach (var (nom, x, z, sens) in new[] { ("accueil", 2f, 0.7f, 20f), ("couloir", 5.6f, 4.4f, 80), ("archives", 4.5f, 6, 300), ("bureaux", 5.5f, 9.5f, 125), ("pause", 11.5f, 3, 240), ("murServeur", 14.4f, 3.8f, 180), ("chef", 12.6f, 6, 45), ("rueDepart", 6.2f, -4.6f, 0), ("rueGauche", 7.4f, -4.4f, 290), ("rueLoin", 1.2f, -0.8f, 150), ("rueVoitures", 5, -0.8f, 215), ("ruePassage", 6.4f, -3.6f, 85), ("rueCour", 9.1f, -4.4f, 45), ("rueCourFond", 14, -3.1f, 250), ("rueDroite", 8.2f, -4, 120), ("murAccueil", 1.6f, 2.2f, 95), ("banquette", 3.2f, 1.6f, 305), ("cafe", 7.2f, 3, 215), ("murPause", 7.4f, 0.6f, 350), ("murBureaux", 9, 7.2f, 5), ("cloisons", 8, 7.6f, 170), ("murArchives", 3.2f, 7.2f, 275), ("bureauChef", 13.9f, 6.9f, 40), ("cafeChef", 13.3f, 7.4f, 120), ("salleServeur", 12.9f, 4.4f, 125), ("salleFond", 15.6f, 1.3f, 300), ("porteEtage", 6.2f, 7.2f, 350), ("porteServeur", 10.2f, 4.4f, 90), ("ciel", 9.5f, -4.4f, 285), ("etages", 3f, -4.6f, 20), ("postit", 15.2f, 9.5f, 185), ("serveur", 13.6f, 1.6f, 70) })
            {
                elias.Placer(new Vector3(x, 0.05f, z), sens, false);
                yield return Images(5);
                yield return Prendre("agence-" + nom);
            }
            // Les deux entrées ouvertes : aucun morceau de porte ne doit dépasser de la façade.
            GameObject.Find("Porte de service").GetComponent<PorteCode>().Ouvrir();
            elias.Placer(new Vector3(11, 0.05f, -2.4f), 350, false);
            yield return new WaitForSeconds(1.5f);
            yield return Prendre("agence-rueServiceOuverte");
            elias.Placer(new Vector3(2.4f, 0.05f, -1.7f), 0, false);
            yield return new WaitForSeconds(1.5f);
            yield return Prendre("agence-rueEntreeOuverte");
            elias.Placer(new Vector3(3.5f, 0.05f, -2.9f), 0, false);
            yield return Appuyer(Key.T);
            Object.FindAnyObjectByType<Piratage>().Executer("scan", Outil.Telephone);
            yield return Images(40);
            yield return Prendre("agence-telephone");
            // Vue de dessus, sans plafond.
            GameObject.Find("Plafond").SetActive(false);
            var vue = new GameObject("Vue de dessus").AddComponent<Camera>();
            vue.orthographic = true;
            vue.orthographicSize = 9.3f;
            vue.transform.SetPositionAndRotation(new Vector3(8.5f, 20, 4.75f), Quaternion.Euler(90, 0, 0));
            vue.clearFlags = CameraClearFlags.SolidColor;
            vue.backgroundColor = new Color32(0x07, 0x11, 0x2a, 0xff);
            yield return Prendre("agence-dessus", vue);
        }

        static IEnumerator Prendre(string nom, Camera vue = null)
        {
            string dossier = System.Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES");
            if (string.IsNullOrEmpty(dossier)) yield break;
            var image = new RenderTexture(1600, 900, 24);
            if (vue == null) vue = Camera.main;
            void Garder(string fin)
            {
                RenderTexture.active = image;
                var texture = new Texture2D(1600, 900, TextureFormat.RGBA32, false);
                texture.ReadPixels(new Rect(0, 0, 1600, 900), 0, 0);
                File.WriteAllBytes(Path.Combine(dossier, nom + fin + ".png"), texture.EncodeToPNG());
                RenderTexture.active = null;
            }
            vue.targetTexture = image;
            yield return Images(2);
            vue.Render();
            Garder("-fond");
            vue.targetTexture = null;
            var panneau = GameObject.Find("Affichage de la pause").GetComponent<UIDocument>().panelSettings;
            panneau.targetTexture = image;
            panneau.clearColor = true;
            yield return Images(4);
            Garder("-texte");
            panneau.targetTexture = null;
            panneau.clearColor = false;
            yield return Images(2);
        }
    }
}
