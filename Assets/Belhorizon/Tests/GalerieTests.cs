using System.Collections;
using System.IO;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.LowLevel;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;

namespace Belhorizon
{
    public class GalerieTests
    {
        Keyboard clavier;
        DeplacementElias elias;
        CharacterController corps;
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
            Time.captureFramerate = 60;
            // Scène de visite : elle n'est pas dans la liste des scènes du jeu.
            yield return UnityEditor.SceneManagement.EditorSceneManager.LoadSceneAsyncInPlayMode("Assets/Belhorizon/Scenes/Galerie.unity", new LoadSceneParameters(LoadSceneMode.Single));
            elias = Object.FindAnyObjectByType<DeplacementElias>();
            corps = elias.GetComponent<CharacterController>();
            for (int i = 0; i < 20; i++) yield return null;
        }

        [TearDown]
        public void Ranger()
        {
            Time.captureFramerate = 0;
            InputSystem.RemoveDevice(clavier);
            InputSystem.settings.editorInputBehaviorInPlayMode = ancienComportement;
            InputSystem.settings.backgroundBehavior = ancienArrierePlan;
        }

        /// <summary>Marche tout droit jusqu'à ce point. Il doit garder les pieds au sol tout du long.</summary>
        IEnumerator Aller(float x, float z)
        {
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
            int enAir = 0;
            for (int i = 0; i < 600; i++)
            {
                Vector3 reste = new Vector3(x, 0, z) - Vector3.ProjectOnPlane(elias.transform.position, Vector3.up);
                if (reste.magnitude < 0.15f) break;
                elias.transform.rotation = Quaternion.LookRotation(reste);
                yield return null;
                enAir = corps.isGrounded ? 0 : enAir + 1;
                Assert.Less(enAir, 10, "il décolle du sol en " + elias.transform.position);
            }
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            yield return null;
            yield return null;
            Vector3 p = elias.transform.position;
            Assert.Less(Vector2.Distance(new Vector2(p.x, p.z), new Vector2(x, z)), 0.3f, $"bloqué en {p} avant ({x} ; {z})");
            Debug.Log($"DIAG joueur en ({x} ; {z}), hauteur {p.y:0.00}");
        }

        [UnityTest]
        public IEnumerator Le_Sol_Descend_Jusqu_Au_Kiosque_Et_On_Remonte()
        {
            yield return Photo("galerie-depart");
            float haut = elias.transform.position.y;
            yield return Aller(5.6f, 1.6f);
            yield return Photo("galerie-passage", new Vector3(6.9f, 0, 5));
            yield return Aller(7.4f, 4.2f);
            yield return Aller(7.4f, 6.2f);
            yield return Photo("galerie-place", new Vector3(12, 0, 8.5f));
            yield return Aller(9.9f, 7);
            float bas = elias.transform.position.y;
            Assert.Greater(haut - bas, 0.7f, "la pente ne se sent pas");
            yield return Aller(7.4f, 6.2f);
            yield return Photo("galerie-facade", new Vector3(7.4f, 0, 5));
            yield return Aller(7.4f, 4);
            yield return Photo("galerie-retour", new Vector3(1, 0, 2.6f));
            yield return Aller(5.4f, 1.6f);
            yield return Aller(1.9f, 1.3f);
            Assert.AreEqual(haut, elias.transform.position.y, 0.05f);
        }

        /// <summary>Le tour prévu pour le garde : on passe partout, le kiosque cache.</summary>
        [UnityTest]
        public IEnumerator On_Fait_Le_Tour_De_La_Place()
        {
            yield return Aller(5.6f, 1.6f);
            yield return Aller(7.4f, 4.2f);
            yield return Aller(7.4f, 6);
            yield return Aller(8, 6.4f);
            yield return Aller(8, 10.4f);
            yield return Photo("place-fond", new Vector3(12, 0, 8.5f));
            yield return Aller(16, 10.4f);
            yield return Photo("place-droite", new Vector3(9, 0, 6));
            yield return Aller(16, 6.4f);
            yield return Photo("place-cafe", new Vector3(16, 0, 5));
            yield return Aller(11.5f, 6);
            yield return Photo("place-hall", new Vector3(11.5f, 0, 5));
            yield return Photo("place-kiosque", new Vector3(12.2f, 0, 8.5f));
            // Debout d'un côté, un regard de l'autre : le kiosque est entre les deux.
            Assert.IsTrue(Physics.Linecast(new Vector3(12, 1, 6.4f), new Vector3(12, 1, 10.4f)), "le kiosque ne cache pas");
        }

        IEnumerator Suivre(params float[] points)
        {
            for (int i = 0; i < points.Length; i += 2) yield return Aller(points[i], points[i + 1]);
        }

        /// <summary>Le trajet passe par les dix pièces du rez-de-chaussée, puis les portes de la rue restent fermées.</summary>
        [UnityTest]
        public IEnumerator On_Entre_Dans_Toutes_Les_Pieces()
        {
            yield return Suivre(10.7f, 2.2f, 11.5f, 3);
            yield return Photo("hall-rue", new Vector3(11.5f, 0, 0));
            Assert.IsTrue(Physics.Raycast(new Vector3(11.5f, 1, 2), Vector3.back, 2.2f), "la porte de la rue est ouverte");
            yield return Photo("hall-cafe", new Vector3(14, 0, 2));
            yield return Suivre(12.8f, 5.8f, 15.8f, 5.8f, 16.4f, 4.4f);
            yield return Photo("cafe-comptoir", new Vector3(17, 0, 0));
            yield return Suivre(17.7f, 4.3f);
            yield return Photo("cafe-salle", new Vector3(14.5f, 0, 2));
            yield return Suivre(17.8f, 3.9f, 21.6f, 3.4f, 22, 3);
            yield return Photo("escalier2-bas", new Vector3(20.3f, 0, 1.2f));
            yield return Suivre(21.6f, 5.3f, 21.5f, 6.5f);
            yield return Photo("technique", new Vector3(20, 0, 11));
            yield return Suivre(19.2f, 7.3f, 18.6f, 9.8f, 16.9f, 10, 15.4f, 11.7f, 15.5f, 12.5f);
            yield return Suivre(16, 12.8f, 16.9f, 12.9f, 18.5f, 14.5f);
            yield return Photo("livraisons", new Vector3(24, 0, 14.5f));
            yield return Photo("livraisons-retour", new Vector3(13, 0, 15));
            Assert.IsTrue(Physics.Raycast(new Vector3(22.8f, 1, 14.5f), Vector3.right, 2), "la porte des livraisons est ouverte");
            yield return Suivre(11.5f, 15, 11, 14.8f);
            yield return Photo("librairie", new Vector3(5, 0, 14));
            yield return Suivre(10.3f, 12.9f, 9.1f, 12.7f, 8.8f, 12.4f, 7.8f, 10, 6.3f, 8.7f, 5.3f, 8.8f);
            yield return Photo("jouets", new Vector3(1, 0, 8));
            yield return Suivre(5.2f, 10, 4.9f, 10.3f, 3.4f, 10.2f, 2.8f, 11.2f, 2.6f, 12.9f, 3.2f, 14.9f);
            yield return Photo("escalier1-bas", new Vector3(1.3f, 0, 15.6f));
        }

        /// <summary>Un tour et quart de colimaçon. Axe au centre, sens du dessin de Blender : miroir pour l'escalier 1.</summary>
        IEnumerator Colimacon(float x, float z, float sens, bool monte)
        {
            for (int i = 0; i <= 21; i++)
            {
                float t = Mathf.Deg2Rad * (10 + 20 * (monte ? i : 21 - i));
                yield return Aller(x + 0.72f * Mathf.Cos(t), z + sens * 0.72f * Mathf.Sin(t));
            }
        }

        /// <summary>On monte par l'escalier du café, on suit la coursive, on redescend par celui des jouets.</summary>
        [UnityTest]
        public IEnumerator On_Monte_Par_Un_Escalier_Et_On_Descend_Par_L_Autre()
        {
            corps.enabled = false;
            elias.transform.position = new Vector3(22.5f, 0.05f, 2.2f);
            corps.enabled = true;
            yield return null;
            yield return Aller(22.2f, 1.6f);
            yield return Colimacon(20.35f, 1.4f, 1, true);
            yield return Aller(19.8f, 3.4f);
            Assert.AreEqual(3, elias.transform.position.y, 0.12f, "il n'est pas à l'étage");
            yield return Photo("etage-escalier2", new Vector3(12, 0, 8));
            yield return Suivre(17, 4.2f, 5, 4.2f, 3, 8);
            yield return Photo("etage-place", new Vector3(12, 0, 8.5f));
            yield return Suivre(1.2f, 13.6f, 0.8f, 14.6f);
            yield return Colimacon(1.35f, 15.6f, -1, false);
            Assert.Less(elias.transform.position.y, 0.3f, "il n'est pas redescendu");
            yield return Aller(3.2f, 15.2f);
        }

        IEnumerator Photo(string nom, Vector3? vers = null)
        {
            string dossier = System.Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES");
            if (string.IsNullOrEmpty(dossier)) yield break;
            if (vers is Vector3 cible) elias.transform.rotation = Quaternion.LookRotation(Vector3.ProjectOnPlane(cible - elias.transform.position, Vector3.up));
            var vue = Camera.main;
            var image = new RenderTexture(1600, 900, 24);
            vue.targetTexture = image;
            yield return null;
            yield return null;
            Object.FindAnyObjectByType<OmbresParPiece>().Aussitot();
            vue.Render();
            RenderTexture.active = image;
            var texture = new Texture2D(1600, 900, TextureFormat.RGBA32, false);
            texture.ReadPixels(new Rect(0, 0, 1600, 900), 0, 0);
            File.WriteAllBytes(Path.Combine(dossier, nom + ".png"), texture.EncodeToPNG());
            RenderTexture.active = null;
            vue.targetTexture = null;
        }
    }
}
