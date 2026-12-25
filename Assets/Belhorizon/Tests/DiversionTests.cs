using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.AI;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.LowLevel;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Distributeur, éclairage, badge, armoire électrique, et les trois façons de réussir.</summary>
    public class DiversionTests
    {
        Garde garde;
        CameraSurveillance camera;
        Piratage piratage;
        Alerte alerte;
        PorteCode porte;
        DeplacementElias elias;
        VisualElement racine;

        [UnitySetUp]
        public IEnumerator Preparer()
        {
            Time.captureFramerate = 60;
            yield return SceneManager.LoadSceneAsync("SalleDeTest");
            garde = Object.FindAnyObjectByType<Garde>();
            camera = Object.FindAnyObjectByType<CameraSurveillance>();
            piratage = Object.FindAnyObjectByType<Piratage>();
            alerte = Object.FindAnyObjectByType<Alerte>();
            porte = Object.FindAnyObjectByType<PorteCode>();
            elias = Object.FindAnyObjectByType<DeplacementElias>();
            racine = GameObject.Find("Affichage de la pause").GetComponent<UIDocument>().rootVisualElement;
            yield return Images(5);
        }

        [TearDown] public void Ranger() { Time.captureFramerate = 0; Time.timeScale = 1; }

        static IEnumerator Images(int n) { for (int i = 0; i < n; i++) yield return null; }

        static IEnumerator Attendre(float secondes)
        {
            float fin = Time.time + secondes;
            while (Time.time < fin) yield return null;
        }

        IEnumerator Jusqua(System.Func<bool> condition, float max, string quoi)
        {
            float fin = Time.time + max;
            while (!condition() && Time.time < fin) yield return null;
            Assert.IsTrue(condition(), $"{quoi} : pas arrivé en {max} s, garde {garde.Etat} en {garde.transform.position}, Elias en {elias.transform.position}");
        }

        string Bandeau => racine.Q("alerte").resolvedStyle.display == DisplayStyle.None ? null : racine.Q<Label>("alerteTexte").text;

        void Dire(string commande, Outil outil, bool reussie, string texte)
        {
            var r = piratage.Executer(commande, outil);
            Assert.AreEqual(texte, r.Texte);
            Assert.AreEqual(reussie, r.Reussie, commande);
        }

        // Le code est connu, accepté, et le réseau privé est gardé par link.
        IEnumerator PreparerLiaison()
        {
            garde.Reagit = false;
            elias.Placer(new Vector3(1.1f, 0, 2.5f), 270, true);
            yield return Images(2);
            piratage.RetenirCode(porte);
            piratage.Brancher();
            Assert.IsTrue(piratage.Executer("link", Outil.Ordinateur).Reussie);
            Assert.IsTrue(piratage.Executer("login p-01 4719", Outil.Telephone).Reussie);
            piratage.Debrancher();
        }

        static IEnumerator Capturer(string nom)
        {
            string dossier = System.Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES");
            if (string.IsNullOrEmpty(dossier)) yield break;
            var panneau = GameObject.Find("Affichage de la pause").GetComponent<UIDocument>().panelSettings;
            var image = new RenderTexture(1600, 900, 24);
            var vue = Camera.main;
            vue.targetTexture = image;
            panneau.targetTexture = image;
            yield return Images(3);
            RenderTexture.active = image;
            var texture = new Texture2D(1600, 900);
            texture.ReadPixels(new Rect(0, 0, 1600, 900), 0, 0);
            File.WriteAllBytes(Path.Combine(dossier, nom + ".png"), texture.EncodeToPNG());
            RenderTexture.active = null;
            panneau.targetTexture = null;
            vue.targetTexture = null;
            yield return null;
        }

        [UnityTest, Timeout(60000)]
        public IEnumerator Ring_Attire_Le_Garde_Puis_Il_Reprend_Sa_Ronde()
        {
            var sonnerie = Object.FindAnyObjectByType<Sonnerie>();
            Dire("ring DIS-01", Outil.Telephone, false, "DIS-01 : pas encore détecté");
            Dire("ring CAM-01", Outil.Telephone, false, "ring marche avec un appareil qui fait du bruit");
            piratage.Executer("scan", Outil.Telephone);
            elias.Placer(new Vector3(7.6f, 0, 9.85f), 180, true);
            yield return Images(2);
            Dire("ring DIS-01", Outil.Telephone, true, "DIS-01 sonne, le garde va voir");
            yield return Images(3);
            Assert.IsTrue(sonnerie.GetComponent<AudioSource>().isPlaying);
            Assert.AreEqual(EtatGarde.Verification, garde.Etat);
            Assert.AreEqual("Le garde va voir d’où vient le bruit", Bandeau);
            Assert.AreEqual("Il sonne en ce moment.", piratage.Description(piratage.Appareils.First(a => a.Id == "DIS-01")));
            yield return Jusqua(() => Vector3.Distance(garde.transform.position, new Vector3(3.9f, 0, 1.4f)) < 0.3f, 12, "au distributeur");
            yield return Jusqua(() => garde.Etat == EtatGarde.Ronde, 10, "reprend sa ronde");
            Assert.AreEqual(0f, sonnerie.Restante);
            Assert.IsFalse(sonnerie.GetComponent<AudioSource>().isPlaying);
            elias.Placer(new Vector3(15f, 0, 6.5f), 0, false);
            yield return Images(2);
            Dire("ring DIS-01", Outil.Telephone, false, "DIS-01 : trop loin, 13 m");
        }

        [UnityTest, Timeout(60000)]
        public IEnumerator Ring_Ne_Detourne_Pas_Une_Poursuite_Mais_La_Coupure_Est_Verifiee_Apres()
        {
            elias.Placer(new Vector3(8f, 0, 3.8f), 90, false);
            yield return Jusqua(() => garde.Etat == EtatGarde.Poursuite, 3, "poursuite");
            Object.FindAnyObjectByType<Sonnerie>().Sonner();
            Assert.AreEqual(EtatGarde.Poursuite, garde.Etat);
            elias.Placer(new Vector3(7.6f, 0, 9.85f), 180, true);
            Object.FindAnyObjectByType<ArmoireElectrique>().Couper();
            Assert.AreEqual(EtatGarde.Poursuite, garde.Etat);
            yield return Attendre(0.6f);
            elias.Placer(new Vector3(14.8f, 0, 1f), 0, false);
            yield return Jusqua(() => garde.Etat == EtatGarde.Verification && garde.Motif == "coupure", 15, "va quand même vérifier l'armoire");
            yield return Jusqua(() => Vector3.Distance(garde.transform.position, new Vector3(14.9f, 0, 5.5f)) < 0.3f, 15, "à l'armoire");
            yield return Jusqua(() => garde.Etat == EtatGarde.Ronde, 20, "reprend sa ronde");
        }

        [UnityTest, Timeout(60000)]
        public IEnumerator Light_Plonge_La_Moitie_Est_Dans_Le_Noir()
        {
            var visible = elias.GetComponent<VisibiliteElias>();
            garde.enabled = false; // immobile, tourné vers la gauche
            elias.Placer(new Vector3(9.4f, 0, 3.8f), 90, false);
            yield return Images(2);
            piratage.Executer("scan", Outil.Telephone);
            bool Vu() => visible.EstVuDepuis(garde.Yeux, garde.transform.forward, garde.Portee, garde.Ouverture, garde.PorteeDansOmbre);
            Assert.IsTrue(Vu());
            yield return Capturer("lumiere-allumee");
            Dire("light", Outil.Telephone, false, "écris : light est off, ou on");
            Dire("light nord off", Outil.Telephone, false, "écris : light est off, ou on");
            Dire("light est off", Outil.Telephone, true, "zone est éteinte, 15 s");
            float debut = Time.time;
            yield return Images(2);
            Assert.IsTrue(visible.EstDansOmbre);
            Assert.IsFalse(Vu(), "dans le noir, à 3 m");
            yield return Capturer("lumiere-eteinte");
            elias.Placer(new Vector3(7.5f, 0, 5.2f), 90, false);
            Assert.IsFalse(visible.EstDansOmbre, "l'autre moitié reste éclairée");
            elias.Placer(new Vector3(11f, 0, 3.8f), 90, false);
            Assert.IsTrue(Vu(), "de près, il voit quand même");
            Dire("light est on", Outil.Telephone, true, "zone est allumée");
            Assert.IsFalse(visible.EstDansOmbre);
            Dire("light est off", Outil.Telephone, true, "zone est éteinte, 15 s");
            debut = Time.time;
            yield return Jusqua(() => !visible.EstDansOmbre, 17, "se rallume");
            Assert.AreEqual(15f, Time.time - debut, 0.1f);
        }

        [UnityTest, Timeout(60000)]
        public IEnumerator Cam_Off_Dix_Secondes()
        {
            Dire("cam 01 off", Outil.Telephone, false, "CAM-01 est sur le réseau privé : utilise link");
            yield return PreparerLiaison();
            Dire("cam", Outil.Telephone, false, "écris : cam 01 off, ou on");
            Dire("cam 01 loop", Outil.Telephone, false, "cam loop : pas encore disponible");
            garde.gameObject.SetActive(false);
            elias.Placer(new Vector3(2.5f, 0, 12.8f), 0, false);
            yield return Jusqua(() => camera.VoitElias, 13, "vu");
            Dire("cam 01 off", Outil.Telephone, true, "CAM-01 coupée, 10 s");
            float debut = Time.time;
            yield return Images(2);
            Assert.IsFalse(camera.VoitElias);
            Assert.AreEqual(0, GameObject.Find("Vision de CAM-01").GetComponent<MeshFilter>().sharedMesh.vertexCount, "plus de cône");
            yield return Jusqua(() => camera.EnService, 11, "se rallume");
            Assert.AreEqual(10f, Time.time - debut, 0.1f);
            Dire("cam 01 off", Outil.Telephone, true, "CAM-01 coupée, 10 s");
            Dire("cam 01 on", Outil.Telephone, true, "CAM-01 rallumée");
            Assert.IsTrue(camera.EnService);
        }

        // Le badge se prend avec la touche E, en le regardant de près.
        IEnumerator PrendreLeBadge()
        {
            var badge = Object.FindAnyObjectByType<BadgeTechnicien>();
            var ancien = InputSystem.settings.editorInputBehaviorInPlayMode;
            var ancienFond = InputSystem.settings.backgroundBehavior;
            InputSystem.settings.editorInputBehaviorInPlayMode = InputSettings.EditorInputBehaviorInPlayMode.AllDeviceInputAlwaysGoesToGameView;
            InputSystem.settings.backgroundBehavior = InputSettings.BackgroundBehavior.IgnoreFocus;
            var clavier = InputSystem.AddDevice<Keyboard>();
            var invite = racine.Q<Label>("invite");

            elias.Placer(new Vector3(1.6f, 0, 5.9f), 180, false);
            yield return Images(3);
            Assert.AreEqual(DisplayStyle.None, invite.resolvedStyle.display, "de dos, rien");
            elias.enabled = false;
            elias.transform.rotation = Quaternion.identity;
            Camera.main.transform.localRotation = Quaternion.Euler(35, 0, 0);
            yield return Images(3);
            Assert.AreEqual(DisplayStyle.Flex, invite.resolvedStyle.display);
            Assert.AreEqual("E prendre le badge", invite.text);
            yield return Capturer("badge");
            Assert.IsFalse(piratage.ABadge, "il faut appuyer");
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.E));
            yield return Images(2);
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            yield return Images(2);
            Assert.IsTrue(piratage.ABadge);
            Assert.IsFalse(badge.gameObject.activeSelf);
            Assert.AreEqual(DisplayStyle.None, invite.resolvedStyle.display);
            Assert.AreEqual("Badge de technicien pris", racine.Q<Label>("annonce").text);
            Camera.main.transform.localRotation = Quaternion.identity;
            elias.enabled = true;
            InputSystem.RemoveDevice(clavier);
            InputSystem.settings.editorInputBehaviorInPlayMode = ancien;
            InputSystem.settings.backgroundBehavior = ancienFond;
        }

        [UnityTest, Timeout(90000)]
        public IEnumerator Power_Off_Sur_Place_Avec_Badge()
        {
            yield return PreparerLiaison();
            garde.Reagit = false;
            Dire("power off", Outil.Telephone, false, "place-toi devant une armoire électrique");
            elias.Placer(new Vector3(14.9f, 0, 5.5f), 90, false);
            yield return Images(2);
            Dire("power", Outil.Telephone, false, "écris : power off");
            Dire("power off", Outil.Telephone, false, "il faut un badge de technicien");
            yield return PrendreLeBadge();
            Dire("power off", Outil.Telephone, false, "place-toi devant une armoire électrique");
            elias.Placer(new Vector3(14.6f, 0, 5.5f), 90, false);
            yield return Images(2);
            yield return Capturer("armoire-electrique");
            piratage.Executer("scan", Outil.Telephone);
            garde.Reagit = true;
            Dire("power off", Outil.Telephone, true, "courant coupé, 30 s");
            float debut = Time.time;
            Dire("power off", Outil.Telephone, false, "le courant est déjà coupé");
            elias.Placer(new Vector3(8f, 0, 1f), 340, true);
            yield return Images(3);
            Assert.IsFalse(camera.EnService);
            Assert.IsTrue(elias.GetComponent<VisibiliteElias>().EstDansOmbre);
            Assert.AreEqual("Le garde va vérifier l’armoire électrique", Bandeau);
            Assert.IsFalse(porte.Ouverte, "la porte reste verrouillée");
            Dire("cam 01 on", Outil.Telephone, false, "CAM-01 n’a plus de courant");
            Dire("light est on", Outil.Telephone, false, "LUM-01 n’a plus de courant");
            foreach (string commande in new[] { "door 01 open", "door 01 close", "login p-01 4719" })
                Dire(commande, Outil.Telephone, false, "P-01 : réseau coupé, sers-toi de son clavier");
            yield return Capturer("coupure");
            yield return Jusqua(() => Vector3.Distance(garde.transform.position, new Vector3(14.9f, 0, 5.5f)) < 0.3f, 15, "vient vérifier");
            yield return Jusqua(() => camera.EnService, 31, "le courant revient");
            Assert.AreEqual(30f, Time.time - debut, 0.1f);
            Dire("door 01 open", Outil.Telephone, true, "P-01 ouverte, 10 s");
            Assert.IsFalse(elias.GetComponent<VisibiliteElias>().EstDansOmbre);
        }

        [UnityTest, Timeout(60000)]
        public IEnumerator Attrape_Tout_Se_Rallume_Et_Le_Badge_Est_Garde()
        {
            piratage.PrendreBadge();
            piratage.Executer("scan", Outil.Telephone);
            Object.FindAnyObjectByType<ArmoireElectrique>().Couper();
            Object.FindAnyObjectByType<Eclairage>().Eteindre();
            Object.FindAnyObjectByType<Sonnerie>().Sonner();
            yield return Images(2);
            elias.Placer(garde.transform.position + garde.transform.forward * 1.6f, 90, false);
            yield return Jusqua(() => alerte.EnEchec, 6, "attrapé");
            yield return Jusqua(() => !alerte.EnEchec, 5, "retour");
            yield return Images(2);
            Assert.IsTrue(camera.EnService);
            Assert.IsFalse(elias.GetComponent<VisibiliteElias>().EstDansOmbre);
            Assert.AreEqual(0f, Object.FindAnyObjectByType<Sonnerie>().Restante);
            Assert.IsTrue(piratage.ABadge);
            Assert.AreEqual(EtatGarde.Ronde, garde.Etat, "plus rien à vérifier");
        }

        ClavierPorte Clavier(bool dedans) => Object.FindObjectsByType<ClavierPorte>().First(c => c.transform.position.x > 5f == dedans);

        // Place Elias face au clavier, regard droit devant.
        IEnumerator FaceAuClavier(bool dedans)
        {
            var place = new Vector3(dedans ? 6f : 4f, 0, 11.35f);
            elias.Placer(place, dedans ? 270 : 90, false);
            yield return Images(3);
        }

        [UnityTest, Timeout(60000)]
        public IEnumerator Clavier_De_La_Porte_Pendant_La_Coupure()
        {
            garde.gameObject.SetActive(false);
            var invite = racine.Q<Label>("invite");
            yield return FaceAuClavier(false);
            Assert.IsFalse(Clavier(false).APortee, "avec le courant, il ne sert pas");
            Object.FindAnyObjectByType<ArmoireElectrique>().Couper();
            yield return Images(3);
            Assert.IsTrue(Clavier(false).APortee);
            Assert.AreEqual("Clavier sur batterie : il te faut le code", invite.text);
            Clavier(false).Utiliser();
            Assert.IsFalse(porte.Ouverte, "sans le code, rien");
            piratage.RetenirCode(porte);
            yield return Images(3);
            Assert.AreEqual("E taper le code", invite.text);
            yield return Capturer("clavier");
            porte.Verrouillee = true;
            Clavier(false).Utiliser();
            Assert.IsFalse(porte.Ouverte, "refuse pendant l'alerte");
            yield return Images(2);
            Clavier(false).Utiliser(); // aucune liaison link n'est nécessaire
            Assert.AreEqual(0, piratage.Liaisons);
            yield return Attendre(0.6f);
            Assert.IsTrue(porte.Praticable);
            yield return Capturer("clavier-ouvert");
            yield return FaceAuClavier(true);
            Assert.IsTrue(Clavier(true).APortee);
            Assert.AreEqual("E refermer la porte", invite.text);
            Clavier(true).Utiliser();
            yield return Attendre(0.6f);
            Assert.IsFalse(porte.Ouverte);
            Clavier(true).Utiliser();
            Assert.IsTrue(porte.Ouverte, "on peut ressortir");
            Object.FindAnyObjectByType<ArmoireElectrique>().Retablir();
            yield return Images(2);
            Assert.IsFalse(Clavier(true).APortee);
        }

        // L'écran du téléphone devant l'armoire, puis pendant la sonnerie et la coupure.
        [UnityTest, Timeout(60000)]
        public IEnumerator Telephone_Propose_Les_Nouvelles_Commandes()
        {
            garde.gameObject.SetActive(false);
            yield return PreparerLiaison();
            var ecran = GameObject.Find("Interface, Téléphone").GetComponent<EcranPiratage>();
            typeof(Interfaces).GetMethod("Basculer", System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance)
                .Invoke(Object.FindAnyObjectByType<Interfaces>(), new object[] { ecran });
            string Commande() => ecran.Racine.Q<Label>("agirCommande").text;
            string Fiche() => ecran.Racine.Q<Label>("etat").text;
            piratage.Executer("scan", Outil.Telephone);
            foreach (var (id, attendu) in new[] { ("DIS-01", "ring DIS-01"), ("LUM-01", "light est off"), ("CAM-01", "cam 01 off") })
            {
                ecran.Plan.Choisir(piratage.Appareils.First(a => a.Id == id), false);
                yield return Images(3);
                Assert.AreEqual(attendu, Commande());
            }
            piratage.Executer("ring DIS-01", Outil.Telephone);
            piratage.Executer("light est off", Outil.Telephone);
            yield return Attendre(0.4f);
            yield return Capturer("telephone-ring");
            ecran.Plan.Choisir(null, false);
            elias.Placer(new Vector3(14.6f, 0, 5.5f), 90, false);
            yield return Images(3);
            Assert.AreEqual("power off", Commande());
            Assert.AreEqual("badge de technicien demandé", Fiche());
            piratage.PrendreBadge();
            yield return Images(3);
            Assert.AreEqual("badge de technicien accepté", Fiche());
            yield return Capturer("telephone-armoire");
            piratage.Executer("power off", Outil.Telephone);
            yield return Images(3);
            Assert.AreEqual("courant coupé", Fiche());
            Assert.AreEqual("scan", Commande());
            yield return Capturer("telephone-coupure");
        }

        // ---------- Les trois façons de réussir ----------

        // Elias marche sur le sol en contournant les meubles, à sa vraie vitesse. Le garde ne doit jamais le poursuivre.
        IEnumerator Marcher(Vector3 but, bool accroupi)
        {
            var navigation = Object.FindAnyObjectByType<Navigation>();
            var etapes = new List<Vector3>();
            navigation.Chemin(elias.transform.position, but, NavMesh.AllAreas, new NavMeshPath(), etapes);
            Assert.IsNotEmpty(etapes, $"pas de chemin vers {but}");
            foreach (var etape in etapes)
                while (Vector3.Distance(elias.transform.position, etape) > 0.01f)
                {
                    var p = Vector3.MoveTowards(elias.transform.position, etape, (accroupi ? 1.5f : 3f) * Time.deltaTime);
                    elias.Placer(p, Quaternion.LookRotation(etape - elias.transform.position).eulerAngles.y, accroupi);
                    yield return null;
                    Assert.IsFalse(garde.EnAlerte, $"poursuivi en {p}, garde en {garde.transform.position}");
                    Assert.Less(camera.Certitude, 1f, $"la caméra appelle, Elias en {p}");
                }
        }

        static readonly Vector3 Attente = new(7.6f, 0, 9.85f), Seuil = new(4.45f, 0, 12.2f), Serveur = new(7.8f, 0, 12.2f), Depart = new(14.8f, 0, 1f);

        // Ouvre la porte, entre, referme derrière lui et copie la clé.
        IEnumerator EntrerEtCopier(bool accroupi)
        {
            Assert.IsTrue(piratage.Executer("door 01 open", Outil.Telephone).Reussie);
            yield return Attendre(0.45f);
            yield return Marcher(Serveur, accroupi);
            Assert.IsTrue(piratage.Executer("door 01 close", Outil.Telephone).Reussie, "referme derrière lui");
            piratage.Brancher();
            Assert.IsTrue(piratage.Executer("copy cle-01.key", Outil.Ordinateur).Reussie);
            Assert.IsFalse(garde.EnAlerte || alerte.EnEchec);
        }

        // Attend que la caméra passe cet angle en allant vers le bas de la salle, au bon moment de la ronde.
        IEnumerator CameraSeTourne(float angle, System.Func<bool> ronde)
        {
            float fin = Time.time + 150, avant = 360;
            while (Time.time < fin)
            {
                float a = camera.transform.eulerAngles.y;
                if (avant < angle && a >= angle && garde.Etat == EtatGarde.Ronde && ronde()) yield break;
                avant = a;
                yield return null;
            }
            Assert.Fail("jamais de bon moment en 150 s");
        }

        bool CameraVersLeBas => Mathf.Abs(Mathf.DeltaAngle(camera.transform.eulerAngles.y, 158f)) < 5f;

        IEnumerator AttendreAuPoste()
        {
            yield return PreparerLiaison();
            piratage.Executer("scan", Outil.Telephone);
            elias.Placer(Attente, 180, true);
            garde.Reinitialiser();
            garde.Reagit = true;
            yield return Images(3);
        }

        [UnityTest, Timeout(170000)]
        public IEnumerator Reussite_1_Le_Bon_Moment()
        {
            yield return AttendreAuPoste();
            float debut = Time.time;
            // On part quand le garde s'éloigne et que la caméra vient de se tourner vers le bas.
            yield return CameraSeTourne(153f, () => garde.transform.forward.z < -0.9f && garde.transform.position.z < 9.5f || garde.transform.forward.x > 0.9f);
            Debug.Log($"DIAG bon moment après {Time.time - debut:0} s d'attente, garde en {garde.transform.position}");
            debut = Time.time;
            yield return Marcher(Seuil, true);
            yield return EntrerEtCopier(true);
            Debug.Log($"DIAG bon moment : clé copiée en {Time.time - debut:0.0} s");
        }

        [UnityTest, Timeout(170000)]
        public IEnumerator Reussite_2_La_Diversion()
        {
            yield return AttendreAuPoste();
            // Le garde est en haut, près de la porte : le distributeur l'attire en bas pendant que la caméra se détourne.
            yield return CameraSeTourne(115f, () => garde.transform.position.z > 8.5f);
            float debut = Time.time;
            Assert.IsTrue(piratage.Executer("ring DIS-01", Outil.Telephone).Reussie);
            yield return Jusqua(() => garde.transform.position.z < 8f && CameraVersLeBas, 5, "voie libre");
            yield return Marcher(Seuil, true);
            yield return EntrerEtCopier(true);
            Debug.Log($"DIAG diversion : clé copiée {Time.time - debut:0.0} s après ring");
        }

        [UnityTest, Timeout(170000)]
        public IEnumerator Reussite_3_La_Coupure()
        {
            // Le badge et le code suffisent : pas de liaison link.
            piratage.RetenirCode(porte);
            piratage.PrendreBadge();
            elias.Placer(new Vector3(14.9f, 0, 5.5f), 270, true);
            // On coupe quand le garde est loin, puis on longe le haut de la salle dans le noir.
            yield return Jusqua(() => garde.transform.position.z > 6f, 40, "garde loin de l'armoire");
            float debut = Time.time;
            Assert.IsTrue(piratage.Executer("power off", Outil.Telephone).Reussie);
            yield return Marcher(new Vector3(9f, 0, 6.3f), false);
            Debug.Log($"DIAG coupure : à mi-chemin après {Time.time - debut:0.0} s, garde en {garde.transform.position}");
            yield return Marcher(new Vector3(4f, 0, 11.35f), false);
            yield return FaceAuClavier(false);
            Assert.IsFalse(camera.EnService, "encore dans le noir devant la porte");
            Assert.IsTrue(Clavier(false).APortee);
            Clavier(false).Utiliser();
            yield return Attendre(0.45f);
            yield return Marcher(new Vector3(6f, 0, 11.35f), false);
            yield return FaceAuClavier(true);
            Clavier(true).Utiliser();
            yield return Marcher(Serveur, false);
            Assert.IsFalse(porte.Ouverte, "refermée derrière lui");
            piratage.Brancher();
            Assert.IsTrue(piratage.Executer("copy cle-01.key", Outil.Ordinateur).Reussie);
            Assert.IsFalse(garde.EnAlerte || alerte.EnEchec);
            Debug.Log($"DIAG coupure : clé copiée en {Time.time - debut:0.0} s");
        }
    }
}
