using System.Collections;
using System.IO;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.LowLevel;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;
using UnityEngine.UIElements;
using MouseButton = UnityEngine.InputSystem.LowLevel.MouseButton;

namespace Belhorizon
{
    public class PiratageTests
    {
        Keyboard clavier;
        Mouse souris;
        Piratage piratage;
        Interfaces interfaces;
        CharacterController corps;
        InputSettings.EditorInputBehaviorInPlayMode ancienComportement;
        InputSettings.BackgroundBehavior ancienArrierePlan;

        // Sans fenêtre active, l'interface ignore la souris. Ce réglage interne d'Unity (prévu pour
        // Unity Remote) lève ce blocage, seulement pendant les tests.
        static System.Reflection.FieldInfo SansFocus => typeof(VisualElement).Assembly
            .GetType("UnityEngine.UIElements.DefaultEventSystem")
            .GetField("IsEditorRemoteConnected", System.Reflection.BindingFlags.Static | System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.NonPublic);
        object ancienFocus;

        [UnitySetUp]
        public IEnumerator Preparer()
        {
            ancienComportement = InputSystem.settings.editorInputBehaviorInPlayMode;
            ancienArrierePlan = InputSystem.settings.backgroundBehavior;
            InputSystem.settings.editorInputBehaviorInPlayMode = InputSettings.EditorInputBehaviorInPlayMode.AllDeviceInputAlwaysGoesToGameView;
            InputSystem.settings.backgroundBehavior = InputSettings.BackgroundBehavior.IgnoreFocus;
            Application.runInBackground = true;
            ancienFocus = SansFocus.GetValue(null);
            SansFocus.SetValue(null, (System.Func<bool>)(() => true));
            Time.captureFramerate = 60;
            clavier = InputSystem.AddDevice<Keyboard>();
            souris = InputSystem.AddDevice<Mouse>();
            yield return SceneManager.LoadSceneAsync("SalleDeTest");
            piratage = Object.FindAnyObjectByType<Piratage>();
            interfaces = Object.FindAnyObjectByType<Interfaces>();
            corps = piratage.GetComponent<CharacterController>();
            Object.FindAnyObjectByType<Garde>().gameObject.SetActive(false);
            yield return Images(5);
        }

        [TearDown]
        public void Ranger()
        {
            SansFocus.SetValue(null, ancienFocus);
            Time.captureFramerate = 0;
            Time.timeScale = 1;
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
            yield return Images(3);
            float limite = Time.realtimeSinceStartup + 5;
            while (interfaces.EnMouvement && Time.realtimeSinceStartup < limite) yield return null;
            Assert.IsFalse(interfaces.EnMouvement, "l'animation se termine, même au ralenti ou en pause");
            yield return null;
        }

        [UnityTest]
        public IEnumerator Animation_Monte_Puis_Range()
        {
            var tel = Camera.main.transform.Find("Téléphone");
            Assert.IsFalse(tel.gameObject.activeSelf);
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.T));
            yield return Images(2);
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            float debut = Time.realtimeSinceStartup, avant = tel.localPosition.y;
            Assert.IsTrue(tel.gameObject.activeSelf && avant < 0, "part du bas");
            while (interfaces.EnMouvement && Time.realtimeSinceStartup < debut + 5)
            {
                yield return null;
                Assert.GreaterOrEqual(tel.localPosition.y, avant);
                avant = tel.localPosition.y;
            }
            Assert.AreEqual(0f, tel.localPosition.y, 0.0001f);
            Assert.Less(Time.realtimeSinceStartup - debut, 0.6f);
            yield return Appuyer(Key.T);
            Assert.IsFalse(tel.gameObject.activeSelf, "rangé");
        }

        // Les commandes durent un temps réel, même en pause.
        IEnumerator FinCommande()
        {
            float limite = Time.realtimeSinceStartup + 5;
            while (interfaces.Ouvert.Occupe && Time.realtimeSinceStartup < limite) yield return null;
            yield return Images(3);
        }

        IEnumerator Aller(float x, float z)
        {
            corps.enabled = false;
            piratage.transform.position = new Vector3(x, 0, z);
            corps.enabled = true;
            yield return Images(2);
        }

        Acces Acces(string id, Outil outil) => piratage.AccesA(piratage.Appareils.First(a => a.Id == id), outil);

        void Verifier(string commande, Outil outil, bool reussie, string texte)
        {
            var r = piratage.Executer(commande, outil);
            Assert.AreEqual(texte, r.Texte);
            Assert.AreEqual(reussie, r.Reussie);
        }

        [UnityTest]
        public IEnumerator Telephone_Scan_Portee_Et_Beton()
        {
            Assert.IsTrue(Acces("DIS-01", Outil.Telephone).Visible);
            Assert.IsFalse(Acces("DIS-01", Outil.Telephone).Utilisable, "gris avant le scan");
            Assert.IsFalse(Acces("CAM-01", Outil.Telephone).Visible, "privé : invisible au téléphone");
            // scan trouve tout l'étage, même à plus de 12 m.
            yield return Aller(0.6f, 13);
            Verifier("  SCAN ", Outil.Telephone, true, "2 appareils trouvés");
            Assert.AreEqual("trop loin, 14 m", Acces("DIS-01", Outil.Telephone).Etat);
            yield return Aller(14.8f, 1);
            Assert.IsTrue(Acces("DIS-01", Outil.Telephone).Utilisable);
            Assert.IsTrue(Acces("LUM-01", Outil.Telephone).Utilisable);
            yield return Aller(0.6f, 13);
            Assert.IsFalse(Acces("DIS-01", Outil.Telephone).Utilisable);
            Assert.AreEqual("trop loin, 14 m", Acces("DIS-01", Outil.Telephone).Etat);
            Assert.IsTrue(Acces("LUM-01", Outil.Telephone).Utilisable, "à 9,8 m");
            yield return Aller(7, 12);
            Assert.IsTrue(piratage.SansSignal);
            Assert.AreEqual("signal bloqué par le béton", Acces("LUM-01", Outil.Telephone).Etat);
            Verifier("scan", Outil.Telephone, false, "aucun appareil détecté");
            Verifier("link", Outil.Telephone, false, "link se tape sur l’ordinateur");
            Verifier("read note.txt", Outil.Telephone, false, "read : pas encore disponible");
            Verifier("danse", Outil.Telephone, false, "commande inconnue : danse");
        }

        [UnityTest]
        public IEnumerator Ordinateur_Cable_Et_Link()
        {
            Verifier("scan", Outil.Ordinateur, false, "rien : branche le câble");
            Verifier("link", Outil.Ordinateur, false, "branche d’abord le câble");
            piratage.Brancher();
            Assert.IsNull(piratage.PriseBranchee, "trop loin de l'armoire");

            yield return Aller(1.1f, 2.5f);
            piratage.Brancher();
            Assert.AreEqual(Reseau.ARM, piratage.PriseBranchee.Reseau);
            Verifier("scan", Outil.Ordinateur, true, "2 appareils trouvés");
            Assert.IsFalse(Acces("SRV-01", Outil.Ordinateur).Visible, "l'armoire ne montre que sa partie");
            Assert.IsFalse(Acces("P-01", Outil.Telephone).Visible, "rien au téléphone avant link");
            Verifier("info p-01", Outil.Ordinateur, true, "relié à : CAM-01, qui la surveille");

            piratage.Debrancher();
            Assert.IsFalse(Acces("P-01", Outil.Ordinateur).Visible, "sans link, l'accès est perdu");

            piratage.Brancher();
            Verifier("link", Outil.Ordinateur, true, "liaison gardée, tu peux débrancher");
            Verifier("link", Outil.Ordinateur, false, "déjà relié");
            Assert.AreEqual(1, piratage.Liaisons);
            yield return Aller(3.2f, 4);
            Assert.IsNull(piratage.PriseBranchee, "le câble se débranche quand on s'éloigne");
            Assert.AreEqual("débranché, la liaison reste active", piratage.Journal.Last().Texte);
            yield return Aller(14.8f, 1);
            Assert.IsTrue(Acces("P-01", Outil.Telephone).Utilisable && Acces("CAM-01", Outil.Telephone).ParLink, "au téléphone, sans limite de distance");
        }

        [UnityTest]
        public IEnumerator Temps_Ralenti_Pause_Et_Marche()
        {
            var elias = piratage.GetComponent<DeplacementElias>();
            yield return Appuyer(Key.T);
            Assert.AreEqual(Outil.Telephone, interfaces.Ouvert == null ? Outil.Ordinateur : Outil.Telephone);
            Assert.AreEqual(0.3f, Time.timeScale, 0.001f);
            Assert.IsTrue(elias.PeutMarcher && !elias.PeutRegarder);
            float z = elias.transform.position.z;
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
            yield return Images(30);
            Assert.Greater(elias.transform.position.z, z + 0.2f, "on marche téléphone ouvert");
            InputSystem.QueueStateEvent(clavier, new KeyboardState());

            yield return Appuyer(Key.Backquote);
            Assert.AreEqual(0f, Time.timeScale);
            interfaces.Ouvert.Proposer("scan");
            yield return FinCommande();
            Assert.AreEqual("2 appareils trouvés", interfaces.Ouvert.DerniereReponse.Texte, "on peut préparer ses commandes en pause");
            yield return Appuyer(Key.Backquote);

            yield return Appuyer(Key.O);
            Assert.IsFalse(elias.PeutMarcher, "l'ordinateur est posé : on ne marche pas");
            yield return Appuyer(Key.Escape);
            Assert.IsNull(interfaces.Ouvert);
            Assert.AreEqual(1f, Time.timeScale);
            Assert.IsTrue(elias.PeutMarcher && elias.PeutRegarder);

            interfaces.PauseAutomatique = true;
            yield return Appuyer(Key.T);
            Assert.AreEqual(0f, Time.timeScale, "option de pause automatique");
            yield return Appuyer(Key.T);
            Assert.AreEqual(1f, Time.timeScale);
        }

        [UnityTest]
        public IEnumerator Touches_Affichees_Selon_La_Situation()
        {
            var aide = GameObject.Find("Affichage de la pause").GetComponent<UIDocument>().rootVisualElement.Q<Label>("aide");
            string Texte() => aide.text;
            StringAssert.Contains("T téléphone", Texte());
            StringAssert.Contains("C s’accroupir", Texte());
            Debug.Log("DIAG " + Texte());
            yield return CapturerAide("aide-marche");
            yield return Appuyer(Key.C);
            StringAssert.Contains("C se relever", Texte());
            yield return Appuyer(Key.T);
            StringAssert.StartsWith("Entrée écrire", Texte());
            StringAssert.Contains("Clic droit tourner la tête", Texte());
            yield return Appuyer(Key.Enter);
            Assert.AreEqual("Entrée valider  ·  Tab compléter  ·  Échap arrêter d’écrire", Texte());
            yield return Appuyer(Key.Escape);
            yield return Appuyer(Key.O);
            StringAssert.DoesNotContain("tourner la tête", Texte());
            yield return Appuyer(Key.Backquote);
            StringAssert.EndsWith("reprendre", Texte());
            yield return CapturerAide("aide-pause");
            interfaces.AfficherTouches = false;
            yield return Images(2);
            Assert.AreEqual(DisplayStyle.None, aide.resolvedStyle.display, "option pour masquer");
        }

        // Dessine dans une image ce qui s'affiche par-dessus la vue.
        static IEnumerator CapturerAide(string nom)
        {
            string dossier = System.Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES");
            if (string.IsNullOrEmpty(dossier)) yield break;
            var panneau = GameObject.Find("Affichage de la pause").GetComponent<UIDocument>().panelSettings;
            var image = new RenderTexture(1600, 900, 24);
            panneau.targetTexture = image;
            panneau.clearColor = true;
            yield return Images(4);
            RenderTexture.active = image;
            var texture = new Texture2D(1600, 900);
            texture.ReadPixels(new Rect(0, 0, 1600, 900), 0, 0);
            File.WriteAllBytes(Path.Combine(dossier, nom + ".png"), texture.EncodeToPNG());
            RenderTexture.active = null;
            panneau.targetTexture = null;
            panneau.clearColor = false;
            yield return Images(2);
        }

        // Branche l'ordinateur sur l'armoire réseau et garde la liaison.
        IEnumerator Relier()
        {
            yield return Aller(1.1f, 2.5f);
            piratage.Brancher();
            Verifier("link", Outil.Ordinateur, true, "liaison gardée, tu peux débrancher");
        }

        static IEnumerator Attendre(float secondes)
        {
            float fin = Time.time + secondes;
            while (Time.time < fin) yield return null;
        }

        [UnityTest]
        public IEnumerator Login_Erreurs_Blocage_Et_Door()
        {
            var porte = Object.FindAnyObjectByType<PorteCode>();
            Verifier("login P-01 4719", Outil.Telephone, false, "P-01 est sur le réseau privé : utilise link");
            Verifier("login P-01 4719", Outil.Ordinateur, false, "P-01 : inaccessible, branche le câble");
            yield return Relier();
            Verifier("door 01 open", Outil.Telephone, false, "identifie-toi avec login P-01");
            Verifier("login CAM-01 4719", Outil.Telephone, false, "login marche avec une porte à code");
            Verifier("login P-01", Outil.Telephone, false, "ajoute le code à 4 chiffres");
            Verifier("login P-01 0000", Outil.Telephone, false, "code refusé, encore 2 essais");
            Verifier("login P-01 1111", Outil.Telephone, false, "code refusé, encore 1 essai");
            Verifier("login P-01 2222", Outil.Telephone, false, "3 erreurs : P-01 se bloque 15 s");
            Verifier("login P-01 4719", Outil.Telephone, false, "P-01 bloquée, attends 15 s");
            yield return Attendre(14.5f);
            Assert.Greater(porte.BlocageRestant, 0f);
            yield return Attendre(0.7f);
            Verifier("login P-01 4719", Outil.Telephone, true, "code accepté, tu peux ouvrir");
            Verifier("door 02 open", Outil.Telephone, false, "appareil inconnu : P-02");
            Verifier("door open", Outil.Telephone, false, "écris : door 01 open, ou close");
            Assert.IsFalse(porte.Ouverte);
            Verifier("door 01 close", Outil.Telephone, false, "P-01 est déjà fermée");
            Verifier("door 01 open", Outil.Telephone, true, "P-01 ouverte, 10 s");
            yield return Attendre(1);
            Verifier("door 01 close", Outil.Telephone, true, "P-01 refermée");
            yield return Attendre(0.6f);
            Assert.IsFalse(porte.Ouverte, "refermée sans attendre 10 s");
            Verifier("door 1 open", Outil.Telephone, true, "P-01 ouverte, 10 s");
            yield return Attendre(9.8f);
            Assert.IsTrue(porte.Ouverte);
            yield return Attendre(0.8f);
            Assert.IsFalse(porte.Ouverte, "refermée après 10 s");
        }

        [UnityTest]
        public IEnumerator Porte_Laisse_Passer_Et_N_Ecrase_Personne()
        {
            var porte = Object.FindAnyObjectByType<PorteCode>();
            yield return Aller(4.2f, 12.2f);
            piratage.transform.rotation = Quaternion.Euler(0, 90, 0);
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
            yield return Images(60);
            Assert.Less(piratage.transform.position.x, 4.7f, "fermée, elle bloque");
            porte.Ouvrir();
            float fin = Time.time + 3;
            while (piratage.transform.position.x < 5f && Time.time < fin) yield return null;
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            Assert.AreEqual(5f, piratage.transform.position.x, 0.2f, "Elias est dans le passage");
            yield return Attendre(11);
            Assert.IsTrue(porte.Ouverte, "elle attend qu'Elias sorte du passage");
            Assert.IsFalse(porte.Fermer(), "pas sur Elias");
            Assert.AreEqual(5f, piratage.transform.position.x, 0.2f, "Elias n'est pas poussé");
            yield return Aller(7, 12.2f);
            yield return Attendre(0.6f);
            Assert.IsFalse(porte.Ouverte);
            Assert.AreEqual(12.2f, porte.transform.position.z, 0.001f);
        }

        [UnityTest]
        public IEnumerator Parcours_Complet_Du_Code_A_La_Cle()
        {
            var porte = Object.FindAnyObjectByType<PorteCode>();
            var retour = Object.FindAnyObjectByType<RetourAuDepart>();
            var annonce = GameObject.Find("Affichage de la pause").GetComponent<UIDocument>().rootVisualElement.Q<Label>("annonce");
            var elias = piratage.GetComponent<DeplacementElias>();

            // Le code : de dos, rien. En regardant la note, il est retenu.
            yield return Aller(6.8f, 4.5f);
            Assert.IsFalse(piratage.ConnaitCode(porte), "il faut regarder la note");
            elias.PeutRegarder = false;
            elias.enabled = false;
            Camera.main.transform.localRotation = Quaternion.Euler(50, 0, 0);
            piratage.transform.rotation = Quaternion.identity;
            yield return Images(3);
            Assert.IsTrue(piratage.ConnaitCode(porte));
            Assert.AreEqual("Code noté : 4719", annonce.text);
            Assert.AreEqual(DisplayStyle.Flex, annonce.resolvedStyle.display);
            Capturer("note");
            yield return CapturerAide("annonce");
            Camera.main.transform.localRotation = Quaternion.identity;
            elias.enabled = true;

            yield return Relier();
            yield return Aller(4.2f, 12.2f);
            piratage.transform.rotation = Quaternion.Euler(0, 90, 0);
            yield return Appuyer(Key.T);
            var tel = interfaces.Ouvert;
            tel.Plan.Choisir(piratage.Appareils.First(a => a.Id == "P-01"), false);
            yield return Images(3);
            Assert.AreEqual("login P-01 4719", tel.Racine.Q<Label>("agirCommande").text, "le code retenu est proposé");
            yield return Cliquer(tel, tel.Racine.Q("agir").worldBound.center);
            yield return FinCommande();
            Assert.AreEqual("code accepté, tu peux ouvrir", tel.DerniereReponse.Texte);
            yield return Cliquer(tel, tel.Racine.Q("agir").worldBound.center);
            yield return FinCommande();
            Assert.AreEqual("P-01 ouverte, 10 s", tel.DerniereReponse.Texte);
            yield return Attendre(0.6f);
            Capturer("porte-ouverte");

            yield return Aller(7.8f, 12.2f);
            yield return Appuyer(Key.O);
            var ordi = interfaces.Ouvert;
            Verifier("copy cle-01.key", Outil.Ordinateur, false, "fichier introuvable : cle-01.key");
            piratage.Brancher();
            Assert.AreEqual(Reseau.SRV, piratage.PriseBranchee.Reseau);
            ordi.Plan.Choisir(piratage.Appareils.First(a => a.Id == "SRV-01"), false);
            Verifier("copy cle-01.key", Outil.Telephone, false, "copy se tape sur l’ordinateur");
            // Avec link seulement, on voit le serveur mais on ne copie pas.
            Verifier("link", Outil.Ordinateur, true, "liaison gardée, tu peux débrancher");
            piratage.Debrancher();
            yield return Images(3);
            Verifier("copy cle-01.key", Outil.Ordinateur, false, "copy ne passe pas par link : branche le câble sur SRV-01");
            Assert.AreEqual("info SRV-01", ordi.Racine.Q<Label>("agirCommande").text, "link seul : le bouton ne propose pas de copier");
            Assert.IsFalse(Object.FindAnyObjectByType<Fichier>().Copie);
            piratage.Brancher();
            Verifier("copy autre.txt", Outil.Ordinateur, false, "fichier introuvable : autre.txt");
            yield return Images(3);
            yield return Cliquer(ordi, ordi.Racine.Q("agir").worldBound.center);
            yield return FinCommande();
            Assert.AreEqual("cle-01.key copiée", ordi.DerniereReponse.Texte);
            Capturer("cle-copiee");
            Assert.IsFalse(retour.Reussi);
            yield return Appuyer(Key.Escape);
            yield return Aller(14.8f, 1);
            Assert.IsTrue(retour.Reussi);
            Assert.AreEqual("Clé rapportée. Salle de test réussie.", annonce.text);
        }

        [UnityTest]
        public IEnumerator Sans_Le_Code_Le_Bouton_Commence_La_Frappe()
        {
            yield return Relier();
            yield return Appuyer(Key.T);
            var tel = interfaces.Ouvert;
            tel.Plan.Choisir(piratage.Appareils.First(a => a.Id == "P-01"), false);
            yield return Images(3);
            yield return Cliquer(tel, tel.Racine.Q("agir").worldBound.center);
            yield return Images(5);
            Assert.IsTrue(tel.Saisie);
            Assert.AreEqual("login P-01 ", tel.Racine.Q<TextField>("saisie").value);
            Capturer("tel-code");
            tel.Racine.Q<TextField>("saisie").value += "4719";
            yield return Appuyer(Key.Enter);
            yield return FinCommande();
            Assert.AreEqual("code accepté, tu peux ouvrir", tel.DerniereReponse.Texte);
        }

        // Clique avec la souris au centre d'un élément de l'écran 3D.
        IEnumerator Cliquer(EcranPiratage ecran, Vector2 point)
        {
            yield return Images(2); // une capture a pu déplacer l'objet
            var surface = GameObject.Find(ecran.Racine.Q("cable") != null ? "Ordinateur" : "Téléphone").transform.Find("Écran");
            Vector2 taille = ecran.Racine.layout.size;
            Vector3 monde = surface.TransformPoint(point.x / taille.x - 0.5f, 0.5f - point.y / taille.y, 0);
            Vector2 pixel = Camera.main.WorldToScreenPoint(monde);
            InputSystem.QueueStateEvent(souris, new MouseState { position = pixel });
            yield return Images(3);
            InputSystem.QueueStateEvent(souris, new MouseState { position = pixel }.WithButton(MouseButton.Left));
            yield return Images(3);
            InputSystem.QueueStateEvent(souris, new MouseState { position = pixel });
            yield return Images(3);
        }

        [UnityTest]
        public IEnumerator Souris_Et_Clavier_Sur_Les_Ecrans()
        {
            yield return Appuyer(Key.T);
            yield return Images(5);
            var tel = interfaces.Ouvert;
            var police = tel.Racine.Q("nom").resolvedStyle.unityFontDefinition.fontAsset;
            Assert.AreEqual("Police", police.name);
            Assert.IsTrue(police.HasCharacters("ŸŒÏ€{}"), "lettres enregistrées dans la police");
            yield return Cliquer(tel, tel.Racine.Q("agir").worldBound.center);
            yield return FinCommande();
            Capturer("tel-scan");
            Assert.AreEqual("2 appareils trouvés", tel.DerniereReponse.Texte, "clic sur Scanner");

            var dis = piratage.Appareils.First(a => a.Id == "DIS-01");
            yield return Cliquer(tel, tel.Plan.LocalToWorld(tel.Plan.Ecran(dis.SurLePlan)));
            Assert.AreEqual(dis, tel.Plan.Selection, "clic sur l'appareil");

            yield return Cliquer(tel, tel.Racine.Q("ligneSaisie").worldBound.center);
            Assert.IsTrue(tel.Saisie);
            yield return Appuyer(Key.O);
            Assert.IsTrue(tel.Ouvert, "O écrit une lettre, il n'ouvre pas l'ordinateur");
            yield return Appuyer(Key.Escape);
            Assert.IsTrue(!tel.Saisie && tel.Ouvert, "Échap quitte d'abord la frappe");
            yield return Appuyer(Key.Enter);
            Assert.IsTrue(tel.Saisie, "Entrée commence la frappe");
            tel.Racine.Q<TextField>("saisie").value = "info lum-01";
            yield return Appuyer(Key.Enter);
            Assert.IsFalse(tel.Saisie, "Entrée valide");
            yield return FinCommande();
            Assert.AreEqual("relié à : toute la moitié est", tel.DerniereReponse.Texte);
            Capturer("tel-info");

            yield return Aller(1.1f, 2.5f);
            piratage.transform.rotation = Quaternion.Euler(0, -90, 0);
            yield return Appuyer(Key.O);
            yield return Images(5);
            var ordi = interfaces.Ouvert;
            Capturer("ordi-vide");
            yield return Cliquer(ordi, ordi.Racine.Q("cable").worldBound.center);
            Assert.IsNotNull(piratage.PriseBranchee, "clic sur Brancher le câble");
            yield return Cliquer(ordi, ordi.Racine.Q("agir").worldBound.center);
            yield return FinCommande();
            Assert.AreEqual(1, piratage.Liaisons, "clic sur Garder la liaison");
            ordi.Proposer("info CAM-01");
            yield return FinCommande();
            Capturer("ordi-link");
            yield return Aller(14.8f, 1);
            piratage.transform.rotation = Quaternion.identity;
            yield return Appuyer(Key.T);
            yield return Appuyer(Key.Backquote);
            Capturer("tel-link");
        }

        // Images de contrôle, seulement si le dossier est donné.
        static void Capturer(string nom)
        {
            string dossier = System.Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES");
            if (string.IsNullOrEmpty(dossier)) return;
            var image = new RenderTexture(1600, 900, 24);
            var vue = Camera.main;
            vue.targetTexture = image;
            foreach (var i in Object.FindObjectsByType<Interfaces>(FindObjectsInactive.Exclude)) i.SendMessage("LateUpdate");
            foreach (var c in Object.FindObjectsByType<CorpsElias>(FindObjectsInactive.Exclude)) c.SendMessage("LateUpdate"); // les mains suivent la taille de l'image
            vue.Render();
            RenderTexture.active = image;
            var texture = new Texture2D(1600, 900);
            texture.ReadPixels(new Rect(0, 0, 1600, 900), 0, 0);
            File.WriteAllBytes(Path.Combine(dossier, nom + ".png"), texture.EncodeToPNG());
            RenderTexture.active = null;
            vue.targetTexture = null;
        }
    }
}
