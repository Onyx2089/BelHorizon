using System.Collections;
using System.IO;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.LowLevel;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;

namespace Belhorizon
{
    /// <summary>Le corps d'Elias : marche, accroupi, téléphone, ordinateur, et ce que filment les caméras.</summary>
    public class CorpsTests
    {
        Keyboard clavier;
        DeplacementElias elias;
        CorpsElias corps;
        CharacterController capsule;
        Interfaces interfaces;
        Camera vue, temoin;
        InputSettings.EditorInputBehaviorInPlayMode ancienComportement;
        InputSettings.BackgroundBehavior ancienArrierePlan;

        [UnitySetUp]
        public IEnumerator Preparer()
        {
            ancienComportement = InputSystem.settings.editorInputBehaviorInPlayMode;
            ancienArrierePlan = InputSystem.settings.backgroundBehavior;
            InputSystem.settings.editorInputBehaviorInPlayMode = InputSettings.EditorInputBehaviorInPlayMode.AllDeviceInputAlwaysGoesToGameView;
            InputSystem.settings.backgroundBehavior = InputSettings.BackgroundBehavior.IgnoreFocus;
            Time.captureFramerate = 60;
            clavier = InputSystem.AddDevice<Keyboard>();
            yield return SceneManager.LoadSceneAsync("SalleDeTest");
            elias = Object.FindAnyObjectByType<DeplacementElias>();
            corps = Object.FindAnyObjectByType<CorpsElias>();
            capsule = elias.GetComponent<CharacterController>();
            interfaces = Object.FindAnyObjectByType<Interfaces>();
            vue = Camera.main;
            Object.FindAnyObjectByType<Garde>().gameObject.SetActive(false);
            temoin = new GameObject("Témoin").AddComponent<Camera>();
            temoin.enabled = false;
            temoin.fieldOfView = 40;
            temoin.clearFlags = CameraClearFlags.SolidColor;
            temoin.backgroundColor = new Color(0.1f, 0.15f, 0.3f);
            yield return Images(5);
        }

        [TearDown]
        public void Ranger()
        {
            Time.captureFramerate = 0;
            Time.timeScale = 1;
            InputSystem.RemoveDevice(clavier);
            InputSystem.settings.editorInputBehaviorInPlayMode = ancienComportement;
            InputSystem.settings.backgroundBehavior = ancienArrierePlan;
        }

        static IEnumerator Images(int n) { for (int i = 0; i < n; i++) yield return null; }
        void Touches(params Key[] touches) => InputSystem.QueueStateEvent(clavier, new KeyboardState(touches));
        IEnumerator Appuyer(Key touche)
        {
            Touches(touche);
            yield return Images(2);
            Touches();
            yield return Images(90);
        }

        static void Capturer(string nom, Camera camera)
        {
            string dossier = System.Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES");
            if (string.IsNullOrEmpty(dossier)) return;
            var ancienne = camera.targetTexture;
            var image = new RenderTexture(1280, 720, 24);
            camera.targetTexture = image;
            if (camera == Camera.main) // téléphone et ordinateur suivent la taille de l'image, puis les mains
            {
                Object.FindAnyObjectByType<Interfaces>().SendMessage("LateUpdate");
                Object.FindAnyObjectByType<CorpsElias>().SendMessage("LateUpdate");
            }
            camera.Render();
            RenderTexture.active = image;
            var texture = new Texture2D(1280, 720);
            texture.ReadPixels(new Rect(0, 0, 1280, 720), 0, 0);
            File.WriteAllBytes(Path.Combine(dossier, "corps-" + nom + ".png"), texture.EncodeToPNG());
            RenderTexture.active = null;
            camera.targetTexture = ancienne;
        }

        void Dehors(string nom, float angle, float distance = 3f)
        {
            Vector3 milieu = elias.transform.position + Vector3.up * (capsule.height * 0.5f);
            temoin.transform.position = milieu + elias.transform.rotation * Quaternion.Euler(0, angle, 0) * new Vector3(0, 0.25f, distance);
            temoin.transform.LookAt(milieu);
            Capturer(nom, temoin);
        }

        [UnityTest]
        public IEnumerator Les_Pieds_Touchent_Le_Sol_Et_Ne_Glissent_Pas()
        {
            elias.Placer(new Vector3(11.5f, 0.05f, 3.8f), 270, false);
            yield return Images(20);
            float sol = elias.transform.position.y;
            Assert.AreEqual(0.09f, corps.ChevilleGauche.y - sol, 0.05f);
            Assert.AreEqual(0.09f, corps.ChevilleDroite.y - sol, 0.05f);
            Dehors("debout", 35);
            Touches(Key.W);
            yield return Images(30);
            float glisse = 0, monte = 0;
            Vector3 g = corps.ChevilleGauche, d = corps.ChevilleDroite;
            for (int i = 0; i < 60; i++)
            {
                yield return null;
                // Le pied le plus bas porte Elias : il reste sur place.
                float pas = corps.ChevilleGauche.y < corps.ChevilleDroite.y ? Plat(corps.ChevilleGauche - g) : Plat(corps.ChevilleDroite - d);
                glisse += pas;
                monte = Mathf.Max(monte, Mathf.Abs(corps.ChevilleGauche.y - corps.ChevilleDroite.y));
                g = corps.ChevilleGauche; d = corps.ChevilleDroite;
                if (i == 8 || i == 16) Dehors("marche-" + i, 90);
            }
            Touches();
            Assert.Less(glisse, 0.9f, "3 m parcourus : le pied d'appui ne suit pas le corps");
            Assert.Greater(monte, 0.05f, "les pieds se lèvent");
            static float Plat(Vector3 v) => new Vector2(v.x, v.z).magnitude;
        }

        [UnityTest]
        public IEnumerator Le_Corps_Tient_Dans_Sa_Place_Debout_Et_Accroupi()
        {
            foreach (bool accroupi in new[] { false, true })
            {
                elias.Placer(new Vector3(9, 0.05f, 3.8f), 0, accroupi);
                yield return Images(20);
                Assert.Less(corps.Tete.y, elias.transform.position.y + capsule.height, "la tête reste sous la hauteur réelle");
                Assert.Greater(corps.ChevilleGauche.y, elias.transform.position.y + 0.02f);
                Dehors(accroupi ? "accroupi" : "debout-face", accroupi ? 60 : 0);
                if (accroupi) Dehors("accroupi-face", 0);
                var angle = typeof(DeplacementElias).GetField("angleVertical", System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.NonPublic);
                angle.SetValue(elias, accroupi ? 50f : 70f);
                yield return Images(3);
                Capturer(accroupi ? "yeux-bas-accroupi" : "yeux-bas-debout", vue);
            }
        }

        [UnityTest]
        public IEnumerator L_Ordinateur_S_Utilise_Accroupi_Puis_Elias_Se_Releve()
        {
            elias.Placer(new Vector3(9, 0.05f, 3.8f), 0, false);
            yield return Images(10);
            yield return Appuyer(Key.O);
            Assert.AreEqual(0.9f, capsule.height, 0.001f, "accroupi avec l'ordinateur");
            Assert.AreEqual(0.75f, vue.transform.localPosition.y, 0.01f);
            var plateau = GameObject.Find("Clavier").transform;
            Assert.Less(corps.MainGauche.y, plateau.position.y, "la main gauche porte l'ordinateur par-dessous");
            Assert.Greater(corps.MainDroite.y, plateau.position.y, "la droite est au-dessus du clavier");
            Vector3 main = plateau.InverseTransformPoint(corps.MainDroite);
            for (int i = 0; i < 30; i++)
            {
                yield return null;
                Assert.Less(Vector3.Distance(main, plateau.InverseTransformPoint(corps.MainDroite)), 0.001f, "la main droite bouge");
            }
            Dehors("ordinateur", 50, 2.4f);
            Dehors("ordinateur-cote", 90, 2.4f);
            Capturer("yeux-ordinateur", vue);
            yield return Appuyer(Key.O);
            Assert.AreEqual(1.8f, capsule.height, 0.001f, "il se relève en rangeant");

            // Déjà accroupi avant : il le reste après.
            yield return Appuyer(Key.C);
            yield return Appuyer(Key.O);
            yield return Appuyer(Key.O);
            Assert.AreEqual(0.9f, capsule.height, 0.001f);
            Assert.IsTrue(elias.EstAccroupi);
        }

        [UnityTest]
        public IEnumerator La_Main_Tient_Le_Telephone()
        {
            elias.Placer(new Vector3(9, 0.05f, 3.8f), 0, false);
            yield return Images(10);
            Assert.Greater(Vector3.Distance(corps.MainDroite, vue.transform.position), 0.5f);
            yield return Appuyer(Key.T);
            Assert.AreEqual(1.8f, capsule.height, 0.001f, "le téléphone s'utilise debout");
            Assert.Less(Vector3.Distance(corps.MainDroite, vue.transform.position), 0.35f);
            Capturer("yeux-telephone", vue);
            Dehors("telephone", 30, 2.2f);
            yield return Appuyer(Key.T);
            Assert.Greater(Vector3.Distance(corps.MainDroite, vue.transform.position), 0.5f);
        }

        [UnityTest]
        public IEnumerator Seules_Les_Cameras_Voient_La_Tete()
        {
            var tete = corps.GetComponentsInChildren<SkinnedMeshRenderer>().Single(r => r.name == "EliasTete");
            int couche = 1 << tete.gameObject.layer;
            Assert.AreEqual(0, vue.cullingMask & couche);
            var camera = Object.FindObjectsByType<Camera>(FindObjectsInactive.Include).Single(c => c.name == "Image filmée");
            Assert.AreNotEqual(0, camera.cullingMask & couche);
            Assert.IsEmpty(corps.GetComponentsInChildren<Collider>().Where(c => c != capsule), "le corps ne gêne ni les regards ni la marche");
            elias.Placer(new Vector3(4, 0.05f, 11), 300, false);
            yield return Images(20);
            Capturer("camera", camera);
        }
    }
}
