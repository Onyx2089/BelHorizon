using System.Collections;
using System.Collections.Generic;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.LowLevel;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;

namespace Belhorizon
{
    public class SalleDeTestTests
    {
        Keyboard clavier;
        Mouse souris;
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
            Time.captureFramerate = 60; // même résultat sur toutes les machines, sans attendre en temps réel
            clavier = InputSystem.AddDevice<Keyboard>();
            souris = InputSystem.AddDevice<Mouse>();
            yield return SceneManager.LoadSceneAsync("SalleDeTest");
            elias = Object.FindAnyObjectByType<DeplacementElias>();
            corps = elias.GetComponent<CharacterController>();
            // Ces tests portent sur la salle : le garde ne doit pas gêner.
            Object.FindAnyObjectByType<Garde>().gameObject.SetActive(false);
            yield return Images(10);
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

        void Touches(params Key[] touches) => InputSystem.QueueStateEvent(clavier, new KeyboardState(touches));

        IEnumerator MesurerVitesse(System.Action<float> resultat)
        {
            Touches(Key.W);
            yield return Images(5);
            Vector3 debut = elias.transform.position;
            yield return Images(60);
            resultat(Vector3.Distance(debut, elias.transform.position));
            Touches();
            yield return Images(2);
        }

        [UnityTest]
        public IEnumerator Marche_A_3_Puis_1m5_Accroupi_Puis_Se_Releve()
        {
            float v = 0;
            yield return MesurerVitesse(r => v = r);
            Assert.AreEqual(3f, v, 0.05f);

            Touches(Key.C); yield return Images(2); Touches(); yield return Images(30);
            Assert.IsTrue(elias.EstAccroupi);
            Assert.AreEqual(0.9f, corps.height, 0.001f);
            Assert.AreEqual(0.75f, Camera.main.transform.position.y, 0.06f, "yeux sous le plateau des bureaux (0,85 m)");
            yield return MesurerVitesse(r => v = r);
            Assert.AreEqual(1.5f, v, 0.05f);

            Touches(Key.C); yield return Images(2); Touches(); yield return Images(30);
            Assert.IsFalse(elias.EstAccroupi);
            Assert.AreEqual(1.8f, corps.height, 0.001f);
            Assert.AreEqual(0f, elias.transform.position.y, 0.06f);
        }

        [UnityTest]
        public IEnumerator Regard_Tourne_Et_Reste_Limite()
        {
            InputSystem.QueueStateEvent(souris, new MouseState { delta = new Vector2(900, 0) });
            yield return Images(2);
            Assert.AreEqual(90f, elias.transform.eulerAngles.y, 0.5f, "souris à droite = regard à droite");
            InputSystem.QueueStateEvent(souris, new MouseState { delta = new Vector2(0, 5000) });
            yield return Images(2);
            Assert.AreEqual(275f, Camera.main.transform.localEulerAngles.x, 0.5f, "souris vers le haut = regard en haut, limité à 85°");
        }

        // Tous les endroits accessibles à pied, sur une grille de 10 cm.
        [UnityTest]
        public IEnumerator Tout_Est_Accessible_Et_La_Salle_Est_Fermee()
        {
            corps.enabled = false;
            Physics.SyncTransforms();
            const float pas = 0.1f;
            bool Libre(Vector2Int c)
            {
                var p = new Vector3(c.x * pas, 0, c.y * pas);
                return !Physics.CheckCapsule(p + Vector3.up * 0.35f, p + Vector3.up * 1.5f, 0.3f);
            }
            var vus = new HashSet<Vector2Int>();
            var file = new Queue<Vector2Int>();
            var depart = new Vector2Int(148, 10);
            Assert.IsTrue(Libre(depart));
            vus.Add(depart); file.Enqueue(depart);
            while (file.Count > 0)
            {
                var c = file.Dequeue();
                Assert.IsTrue(DansLeL(new Vector3(c.x * pas, 0, c.y * pas)), $"sortie de la salle en {c}");
                foreach (var d in new[] { Vector2Int.up, Vector2Int.down, Vector2Int.left, Vector2Int.right })
                    if (!vus.Contains(c + d) && Libre(c + d)) { vus.Add(c + d); file.Enqueue(c + d); }
            }
            void Atteint(string nom, float x, float z) =>
                Assert.IsTrue(vus.Contains(new Vector2Int(Mathf.RoundToInt(x * 10), Mathf.RoundToInt(z * 10))), nom + " inaccessible");
            Atteint("attente", 7.6f, 9.8f);
            Atteint("armoire réseau", 1.1f, 2.5f);
            Atteint("armoire électrique", 14.8f, 5.5f);
            Atteint("distributeur", 3.9f, 1.1f);
            Atteint("éclairage", 8.2f, 7.4f);
            Atteint("placard", 1.2f, 9.7f);
            Atteint("devant la porte", 4.4f, 12.2f);
            Atteint("bureau du code", 6.8f, 4.5f);
            Atteint("bureau du badge", 0.6f, 7f);
            Atteint("ronde 1", 12.6f, 3.8f);
            Atteint("ronde 2", 4.2f, 3.8f);
            Atteint("ronde 3", 4.2f, 10f);
            Assert.IsFalse(vus.Contains(new Vector2Int(70, 122)), "la salle serveur doit rester fermée");
            yield break;
        }

        // On pousse Elias contre tout, dans 16 directions, debout puis accroupi.
        [UnityTest]
        public IEnumerator Elias_Ne_Traverse_Rien_Et_Ne_Grimpe_Pas()
        {
            elias.enabled = false;
            foreach (float taille in new[] { 1.8f, 0.9f })
            {
                corps.height = taille; corps.center = Vector3.up * taille / 2;
                foreach (var depart in new[] { new Vector2(14.8f, 1), new Vector2(12.6f, 3.8f), new Vector2(4.2f, 3.8f), new Vector2(4.2f, 10), new Vector2(7.6f, 9.8f), new Vector2(1.1f, 2.5f), new Vector2(14.8f, 5.5f), new Vector2(4.4f, 12.2f), new Vector2(0.6f, 7) })
                    for (int a = 0; a < 16; a++)
                    {
                        corps.enabled = false;
                        elias.transform.position = new Vector3(depart.x, 0.05f, depart.y);
                        corps.enabled = true;
                        Vector3 dir = Quaternion.Euler(0, a * 22.5f, 0) * Vector3.forward;
                        for (int i = 0; i < 250; i++) corps.Move(dir * 0.05f + Vector3.down * 0.02f);
                        Vector3 p = elias.transform.position;
                        Assert.IsTrue(DansLeL(p) && p.y > -0.05f && p.y < 0.1f, $"départ {depart}, direction {a * 22.5f}°, taille {taille} : arrivé en {p}");
                    }
            }
            yield break;
        }

        static bool DansLeL(Vector3 p) => p.x > 0 && p.z > 0 && p.x < 16 && p.z < 14 && (p.x < 9 || p.z < 7);
    }
}
