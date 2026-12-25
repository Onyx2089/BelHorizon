using System.Collections;
using System.IO;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Vu, poursuivi, attrapé, puis retour à la sauvegarde.</summary>
    public class AlerteTests
    {
        Garde garde;
        Piratage piratage;
        Alerte alerte;
        Interfaces interfaces;
        DeplacementElias elias;
        VisualElement racine;

        [UnitySetUp]
        public IEnumerator Preparer()
        {
            Time.captureFramerate = 60;
            yield return SceneManager.LoadSceneAsync("SalleDeTest");
            garde = Object.FindAnyObjectByType<Garde>();
            piratage = Object.FindAnyObjectByType<Piratage>();
            alerte = Object.FindAnyObjectByType<Alerte>();
            interfaces = Object.FindAnyObjectByType<Interfaces>();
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
            while (!condition() && Time.time < fin) { yield return null; VerifierPlaceDuGarde(); }
            Assert.IsTrue(condition(), $"{quoi} : pas arrivé en {max} s, garde {garde.Etat} en {garde.transform.position}");
        }

        // Le garde ne traverse jamais un mur ni un meuble.
        void VerifierPlaceDuGarde()
        {
            var p = garde.transform.position;
            foreach (var c in Physics.OverlapCapsule(p + Vector3.up * 0.4f, p + Vector3.up * 1.4f, 0.25f))
                Assert.IsTrue(c is CharacterController || c.transform.IsChildOf(garde.transform), $"le garde traverse {c.name} en {p}");
        }

        // Déplace Elias d'un coup là où personne ne le voit, sans que sa nouvelle place soit retenue.
        void Disparaitre()
        {
            elias.Placer(new Vector3(14.8f, 0, 1f), 0, false);
            typeof(Observateur).GetMethod("Oublier", System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance).Invoke(garde, null);
            Object.FindAnyObjectByType<CameraSurveillance>().Reinitialiser();
        }

        string Bandeau => racine.Q("alerte").resolvedStyle.display == DisplayStyle.None ? null : racine.Q<Label>("alerteTexte").text;
        bool VoileVisible => racine.Q("voile").resolvedStyle.display == DisplayStyle.Flex;

        // Vue d'Elias et affichage par-dessus, comme à l'écran.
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
        public IEnumerator Apercu_Puis_Cache_Le_Garde_Reprend_Sa_Ronde()
        {
            Assert.IsNull(Bandeau);
            elias.Placer(new Vector3(7f, 0, 3.8f), 90, false); // à 5,6 m devant lui
            yield return Jusqua(() => garde.Etat == EtatGarde.Doute, 1, "doute");
            var arret = garde.transform.position;
            yield return Attendre(0.6f);
            Assert.AreEqual(EtatGarde.Doute, garde.Etat, "pas encore sûr");
            Assert.AreEqual(arret, garde.transform.position, "il s'arrête pour regarder");
            Assert.AreEqual("Le garde te voit", Bandeau);
            yield return Capturer("alerte-vu");
            Disparaitre();
            yield return Images(4);
            Assert.AreEqual("Le garde hésite, reste caché", Bandeau);
            yield return Jusqua(() => garde.Etat == EtatGarde.Verification, 3, "va vérifier");
            yield return Images(3);
            Assert.AreEqual("Le garde vient vérifier", Bandeau);
            yield return Jusqua(() => Vector3.Distance(garde.transform.position, new Vector3(7f, 0, 3.8f)) < 0.05f, 5, "à l'endroit suspect");
            yield return Jusqua(() => garde.Etat == EtatGarde.Ronde, 10, "reprise de la ronde");
            yield return Images(3);
            Assert.IsNull(Bandeau);
            yield return Jusqua(() => Vector3.Distance(garde.transform.position, new Vector3(4.2f, 0, 10)) < 0.01f, 15, "bout de la ronde");
        }

        [UnityTest, Timeout(60000)]
        public IEnumerator Attrape_Revient_A_La_Sauvegarde_En_Gardant_Tout()
        {
            // Ce qu'Elias a trouvé avant d'être pris.
            var porte = Object.FindAnyObjectByType<PorteCode>();
            piratage.RetenirCode(porte);
            elias.Placer(new Vector3(1.1f, 0, 2.5f), 270, true);
            yield return Images(2);
            piratage.Brancher();
            Assert.AreEqual("branché, partie sauvegardée", piratage.Journal.Last().Texte);
            Assert.IsTrue(piratage.Executer("link", Outil.Ordinateur).Reussie);
            Assert.IsTrue(piratage.Executer("login p-01 4719", Outil.Telephone).Reussie);
            piratage.Executer("scan", Outil.Telephone);
            Object.FindAnyObjectByType<Fichier>().Copie = true;

            elias.Placer(new Vector3(8f, 0, 3.8f), 90, false);
            yield return Jusqua(() => garde.Etat == EtatGarde.Poursuite, 3, "poursuite");
            yield return Images(3);
            Assert.AreEqual("Poursuivi, échappe-lui", Bandeau);
            Assert.IsTrue(racine.Q("alerte").ClassListContains("poursuite"));
            yield return Capturer("alerte-poursuite");
            yield return Jusqua(() => garde.Etat == EtatGarde.Attrape, 5, "attrapé");
            Assert.LessOrEqual(Vector3.Distance(garde.transform.position, elias.transform.position), 1.05f);
            yield return Images(3);
            Assert.IsTrue(alerte.EnEchec && VoileVisible && interfaces.Bloquees);
            Assert.IsFalse(elias.PeutMarcher || elias.PeutRegarder, "Elias ne bouge plus");
            Assert.IsNull(Bandeau);
            Assert.AreEqual("Attrapé", racine.Q<Label>("echecTitre").text);
            yield return Attendre(1.2f);
            yield return Capturer("alerte-attrape");
            yield return Jusqua(() => !alerte.EnEchec, 4, "retour");
            yield return Images(2);
            Assert.Less(Vector3.Distance(elias.transform.position, new Vector3(1.1f, 0, 2.5f)), 0.1f, "au dernier branchement");
            Assert.IsTrue(elias.EstAccroupi);
            Assert.AreEqual(EtatGarde.Ronde, garde.Etat);
            Assert.Less(Vector3.Distance(garde.transform.position, new Vector3(12.6f, 0, 3.8f)), 0.3f, "garde au début de sa ronde");
            Assert.IsTrue(elias.PeutMarcher && elias.PeutRegarder);
            yield return Attendre(0.8f);
            Assert.IsFalse(VoileVisible);

            // Tout est gardé.
            Assert.IsTrue(piratage.ConnaitCode(porte) && porte.CodeAccepte);
            Assert.AreEqual(1, piratage.Liaisons);
            Assert.IsTrue(piratage.EstTrouve(piratage.Appareils.First(a => a.Id == "DIS-01")));
            Assert.IsTrue(Object.FindAnyObjectByType<Fichier>().Copie);
            Assert.IsFalse(porte.Verrouillee);
            Assert.IsTrue(piratage.Executer("door 01 open", Outil.Telephone).Reussie, "la porte marche encore");

            // Et on peut échouer une deuxième fois.
            elias.Placer(new Vector3(8f, 0, 3.8f), 90, false);
            yield return Jusqua(() => alerte.EnEchec, 10, "deuxième échec");
            yield return Jusqua(() => !alerte.EnEchec, 5, "deuxième retour");
        }

        [UnityTest, Timeout(60000)]
        public IEnumerator Sans_Branchement_Retour_A_L_Entree()
        {
            elias.Placer(new Vector3(8f, 0, 3.8f), 90, false);
            yield return Jusqua(() => alerte.EnEchec, 10, "échec");
            yield return Jusqua(() => !alerte.EnEchec, 5, "retour");
            yield return Images(2);
            Assert.Less(Vector3.Distance(elias.transform.position, new Vector3(14.8f, 0, 1f)), 0.1f);
        }

        [UnityTest, Timeout(60000)]
        public IEnumerator Poursuite_Contourne_Perd_Elias_Et_Reprend_La_Ronde()
        {
            var porte = Object.FindAnyObjectByType<PorteCode>();
            porte.Identifier("4719");
            porte.Ouvrir();
            elias.Placer(new Vector3(7f, 0, 3.8f), 90, false);
            yield return Jusqua(() => garde.Etat == EtatGarde.Poursuite, 3, "poursuite");
            yield return Attendre(0.6f);
            Assert.IsTrue(porte.Verrouillee);
            Assert.IsTrue(porte.Ouverte, "déjà ouverte, elle le reste");
            var r = piratage.Executer("door 01 open", Outil.Telephone);
            Assert.IsFalse(r.Reussie);

            // Elias file derrière les bureaux, puis se cache loin de là.
            elias.Placer(new Vector3(7.1f, 0, 0.8f), 0, false);
            yield return Attendre(0.5f);
            elias.Placer(new Vector3(7.6f, 0, 9.85f), 180, true);
            yield return Attendre(0.7f); // le garde devine où va Elias pendant 0,5 s
            Assert.AreEqual(EtatGarde.Poursuite, garde.Etat);
            elias.Placer(new Vector3(14.8f, 0, 1f), 0, false);
            yield return Attendre(1.5f);
            Assert.AreEqual("Il t’a perdu de vue, reste caché", Bandeau);
            yield return Capturer("alerte-perdu");
            yield return Jusqua(() => garde.Etat == EtatGarde.Recherche, 5, "recherche");
            yield return Images(3);
            Assert.AreEqual("Le garde te cherche", Bandeau);
            yield return Jusqua(() => garde.Etat == EtatGarde.Ronde, 15, "retour à la ronde");
            yield return Images(3);
            Assert.IsNull(Bandeau);
            Assert.IsFalse(porte.Verrouillee || alerte.EnEchec);
            var p = garde.transform.position;
            Assert.IsTrue(Mathf.Abs(p.z - 3.8f) < 0.02f || Mathf.Abs(p.x - 4.2f) < 0.02f, $"sur sa ronde, en {p}");
        }

        // De chaque coin de la salle, le garde rejoint Elias sans rien traverser.
        [UnityTest, Timeout(60000)]
        public IEnumerator Poursuite_Atteint_Toute_La_Salle()
        {
            var lieux = new[] { (1f, 12.8f), (8f, 9.6f), (12f, 6.3f), (14.8f, 1f), (1f, 0.8f), (5f, 0.8f), (12f, 0.7f), (15f, 6.4f) };
            Time.captureFramerate = 30;
            foreach (var (x, z) in lieux)
            {
                garde.Reinitialiser();
                elias.Placer(new Vector3(8f, 0, 3.8f), 90, false);
                yield return Jusqua(() => garde.Etat == EtatGarde.Poursuite, 3, "poursuite");
                elias.Placer(new Vector3(x, 0, z), 0, false);
                float fin = Time.time + 15;
                while (!alerte.EnEchec && Time.time < fin)
                {
                    // Il sait où est Elias : on teste seulement le chemin.
                    if (garde.Etat is not (EtatGarde.Poursuite or EtatGarde.Attrape)) break;
                    typeof(Garde).GetField("sansVoir", System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance).SetValue(garde, 0f);
                    yield return null;
                    VerifierPlaceDuGarde();
                }
                Assert.IsTrue(alerte.EnEchec, $"Elias en ({x} ; {z}) jamais rejoint, garde {garde.Etat} en {garde.transform.position}");
                yield return Jusqua(() => !alerte.EnEchec, 5, "retour");
            }
        }

        [UnityTest, Timeout(60000)]
        public IEnumerator Camera_Previent_Sans_Faire_Echouer()
        {
            garde.gameObject.SetActive(false);
            elias.Placer(new Vector3(3.5f, 0, 11.5f), 0, false);
            yield return Jusqua(() => Bandeau != null, 13, "vu par la caméra");
            Assert.AreEqual("La caméra CAM-01 te voit", Bandeau);
            yield return Attendre(2);
            Assert.IsFalse(alerte.EnEchec);
        }

        [UnityTest, Timeout(60000)]
        public IEnumerator Camera_Appelle_Le_Garde()
        {
            var camera = Object.FindAnyObjectByType<CameraSurveillance>();
            elias.Placer(new Vector3(2.5f, 0, 12.8f), 0, false);
            yield return Jusqua(() => camera.VoitElias, 13, "vu par la caméra");
            yield return Attendre(0.7f);
            Assert.AreNotEqual(EtatGarde.Verification, garde.Etat, "pas avant 1 s");
            yield return Jusqua(() => garde.Etat == EtatGarde.Verification, 1, "appel du garde");
            yield return Images(3);
            Assert.AreEqual("La caméra CAM-01 a prévenu le garde", Bandeau);
            yield return Capturer("alerte-appel");
            Disparaitre();
            yield return Images(3);
            Assert.AreEqual("Le garde vient vérifier", Bandeau);
            yield return Jusqua(() => Vector3.Distance(garde.transform.position, new Vector3(2.5f, 0, 12.8f)) < 0.3f, 15, "arrive sur place");
            yield return Jusqua(() => garde.Etat == EtatGarde.Ronde, 15, "reprend sa ronde");
        }

        // Porte ouverte : la salle serveur n'est plus un abri.
        [UnityTest, Timeout(60000)]
        public IEnumerator Le_Garde_Entre_Par_La_Porte_Ouverte_Et_Ressort()
        {
            var porte = Object.FindAnyObjectByType<PorteCode>();
            porte.Identifier("4719");
            porte.Ouvrir();
            garde.Verifier(new Vector3(7f, 0, 12.2f));
            // Le garde met plus de 10 s à arriver : on garde la porte ouverte jusque-là.
            float fin = Time.time + 20;
            while (!porte.EstDansLaSalle(garde.transform.position) && Time.time < fin) { porte.Ouvrir(); yield return null; VerifierPlaceDuGarde(); }
            Assert.IsTrue(porte.EstDansLaSalle(garde.transform.position), "il entre");
            yield return Attendre(1.5f);
            Assert.IsTrue(porte.Fermer(), "on peut refermer derrière lui");
            yield return Attendre(0.6f);
            Assert.IsFalse(porte.Ouverte);
            yield return Jusqua(() => garde.Etat == EtatGarde.Ronde, 20, "il ressort et reprend sa ronde");
            yield return Attendre(1f);
            Assert.IsFalse(porte.Ouverte, "la porte se referme après lui");
        }

        [UnityTest, Timeout(60000)]
        public IEnumerator Refermer_La_Porte_Arrete_Le_Garde()
        {
            var porte = Object.FindAnyObjectByType<PorteCode>();
            porte.Identifier("4719");
            piratage.RetenirCode(porte);
            elias.Placer(new Vector3(1.1f, 0, 2.5f), 0, false);
            piratage.Brancher();
            piratage.Executer("link", Outil.Ordinateur);
            porte.Ouvrir();
            elias.Placer(new Vector3(4.2f, 0, 12.2f), 180, false);
            garde.transform.position = new Vector3(4.2f, 0, 6.5f);
            garde.transform.rotation = Quaternion.identity;
            yield return Jusqua(() => garde.Etat == EtatGarde.Poursuite, 3, "poursuite");
            elias.Placer(new Vector3(7f, 0, 12.2f), 270, false);
            yield return Images(2);
            Assert.IsTrue(piratage.Executer("door 01 close", Outil.Telephone).Reussie, "refermer marche pendant l'alerte");
            Assert.AreEqual("P-01 verrouillée pendant l’alerte", piratage.Executer("door 01 open", Outil.Telephone).Texte);
            yield return Jusqua(() => garde.Etat == EtatGarde.Ronde, 25, "il abandonne");
            Assert.IsFalse(alerte.EnEchec);
            Assert.IsTrue(piratage.Executer("door 01 open", Outil.Telephone).Reussie, "la porte marche de nouveau");
        }

        [UnityTest, Timeout(60000)]
        public IEnumerator Porte_Laissee_Ouverte_Le_Garde_Attrape_Dans_La_Salle()
        {
            var porte = Object.FindAnyObjectByType<PorteCode>();
            porte.Ouvrir();
            elias.Placer(new Vector3(4.2f, 0, 12.2f), 180, false);
            garde.transform.position = new Vector3(4.2f, 0, 6.5f);
            garde.transform.rotation = Quaternion.identity;
            yield return Jusqua(() => garde.Etat == EtatGarde.Poursuite, 3, "poursuite");
            elias.Placer(new Vector3(7.5f, 0, 13f), 270, false);
            yield return Jusqua(() => alerte.EnEchec, 10, "attrapé dans la salle serveur");
            Assert.IsTrue(porte.EstDansLaSalle(garde.transform.position));
        }
    }
}
