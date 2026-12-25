using System.Collections;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;

namespace Belhorizon
{
    public class GardeTests
    {
        const float Tour = 29.5f; // 2 x 14,6 m à 1,5 m/s, plus 2 x 5 s
        Garde garde;
        VisibiliteElias elias;
        CharacterController corps;

        [UnitySetUp]
        public IEnumerator Preparer()
        {
            Time.captureFramerate = 60;
            yield return SceneManager.LoadSceneAsync("SalleDeTest");
            garde = Object.FindAnyObjectByType<Garde>();
            elias = Object.FindAnyObjectByType<VisibiliteElias>();
            corps = elias.GetComponent<CharacterController>();
            elias.GetComponent<DeplacementElias>().enabled = false;
            yield return null;
        }

        [TearDown] public void Ranger() => Time.captureFramerate = 0;

        void PlacerElias(float x, float z, bool accroupi)
        {
            corps.enabled = false;
            corps.height = accroupi ? 0.9f : 1.8f;
            corps.center = Vector3.up * corps.height / 2;
            elias.transform.position = new Vector3(x, 0, z);
            corps.enabled = true;
            Physics.SyncTransforms();
        }

        [UnityTest]
        public IEnumerator Pendant_L_Arret_Regarde_A_Gauche_Puis_A_Droite()
        {
            PlacerElias(14.8f, 1, false);
            var bout = new Vector3(4.2f, 0, 10);
            float limite = Time.time + 20;
            while (garde.transform.position != bout && Time.time < limite) yield return null;
            Assert.AreEqual(bout, garde.transform.position);
            float gauche = 0, droite = 0, instantGauche = 0, instantDroite = 0, debut = Time.time;
            while (Time.time - debut < 3.9f) // la dernière seconde sert au demi-tour
            {
                yield return null;
                float angle = Mathf.DeltaAngle(0, garde.transform.eulerAngles.y); // 0 = droit devant, vers le haut du plan
                if (angle < gauche) { gauche = angle; instantGauche = Time.time; }
                if (angle > droite) { droite = angle; instantDroite = Time.time; }
            }
            Assert.AreEqual(-45f, gauche, 1f);
            Assert.AreEqual(45f, droite, 1f);
            Assert.Less(instantGauche, instantDroite);
            while (garde.transform.position == bout && Time.time < limite + 10) yield return null;
            Assert.AreEqual(180f, garde.transform.eulerAngles.y, 1f, "repart dans l'autre sens");
        }

        // Vision du garde avec les réglages de CLAUDE.md, depuis un point choisi.
        bool Vu(float x, float z, Vector3 direction) =>
            elias.EstVuDepuis(new Vector3(x, 1.65f, z), direction, 7, 70, 2);

        [UnityTest]
        public IEnumerator Ronde_Aller_Retour_En_30s_Environ()
        {
            PlacerElias(14.8f, 1, false);
            float debut = Time.time, arret1 = 0, arret2 = 0, retour = 0;
            bool auBout = false;
            Vector3 avant = garde.transform.position;
            while (Time.time - debut < 40 && retour == 0)
            {
                yield return null;
                Vector3 p = garde.transform.position;
                float ecart = Mathf.Min(p.x >= 4.19f && p.x <= 12.61f ? Mathf.Abs(p.z - 3.8f) : 9, p.z >= 3.79f && p.z <= 10.01f ? Mathf.Abs(p.x - 4.2f) : 9);
                Assert.Less(ecart, 0.01f, $"hors de la ronde en {p}");
                Assert.LessOrEqual(Vector3.Distance(p, avant) / Time.deltaTime, 1.51f);
                bool immobile = p == avant;
                if (immobile && Vector3.Distance(p, new Vector3(4.2f, 0, 10)) < 0.01f) { arret1 += Time.deltaTime; auBout = true; }
                if (immobile && auBout && Vector3.Distance(p, new Vector3(12.6f, 0, 3.8f)) < 0.01f) arret2 += Time.deltaTime;
                if (arret2 > 0 && !immobile) retour = Time.time - debut;
                avant = p;
            }
            Assert.AreEqual(5f, arret1, 0.1f);
            Assert.AreEqual(5f, arret2, 0.1f);
            Assert.AreEqual(Tour, retour, 0.3f);
        }

        [UnityTest]
        public IEnumerator Vision_Distance_Angle_Bureaux_Murs_Et_Ombre()
        {
            garde.gameObject.SetActive(false);
            PlacerElias(5, 3.8f, false);
            Assert.IsTrue(Vu(11.9f, 3.8f, Vector3.left), "à 6,9 m");
            Assert.IsFalse(Vu(12.1f, 3.8f, Vector3.left), "à 7,1 m");
            Assert.IsFalse(Vu(9, 3.8f, Vector3.right), "dans le dos");
            Assert.IsTrue(Vu(9, 3.8f, Quaternion.Euler(0, 34, 0) * Vector3.left), "à 34° de côté");
            Assert.IsFalse(Vu(9, 3.8f, Quaternion.Euler(0, 36, 0) * Vector3.left), "à 36° de côté");

            PlacerElias(7.1f, 0.9f, false);
            Assert.IsTrue(Vu(7.1f, 3.8f, Vector3.back), "debout derrière un bureau");
            PlacerElias(7.1f, 0.9f, true);
            Assert.IsFalse(Vu(7.1f, 3.8f, Vector3.back), "accroupi derrière un bureau");

            PlacerElias(14.8f, 1.5f, false);
            Assert.IsFalse(Vu(12, 1.5f, Vector3.right), "derrière la cloison du départ");

            PlacerElias(8.2f, 7.2f, false);
            Assert.IsTrue(elias.EstDansOmbre);
            Assert.IsFalse(Vu(5, 7.2f, Vector3.right), "dans l'ombre à 3,2 m");
            Assert.IsTrue(Vu(6.5f, 7.2f, Vector3.right), "dans l'ombre à 1,7 m");
            PlacerElias(8.2f, 6.4f, false);
            Assert.IsFalse(elias.EstDansOmbre);
            PlacerElias(11, 0.6f, false);
            Assert.IsTrue(elias.EstDansOmbre);
            yield break;
        }

        IEnumerator CompterVu(System.Action<int> resultat)
        {
            int vu = 0;
            float fin = Time.time + Tour + 1;
            while (Time.time < fin) { yield return null; if (garde.VoitElias) vu++; }
            resultat(vu);
        }

        [UnityTest]
        public IEnumerator Attente_Accroupi_Jamais_Vu_Pendant_Un_Tour()
        {
            PlacerElias(7.6f, 9.85f, true);
            yield return CompterVu(n => Assert.AreEqual(0, n));
        }

        [UnityTest]
        public IEnumerator Depart_Debout_Jamais_Vu_Pendant_Un_Tour()
        {
            PlacerElias(14.8f, 1, false);
            yield return CompterVu(n => Assert.AreEqual(0, n));
        }

        [UnityTest]
        public IEnumerator Au_Milieu_Vu_Puis_Perdu_Avec_Signe()
        {
            int debuts = 0, fins = 0;
            garde.Reagit = false; // ici, seulement la vision
            garde.VisionChangee += vu => { if (vu) debuts++; else fins++; };
            PlacerElias(8, 4.4f, false);
            yield return CompterVu(n => Assert.Greater(n, 30));
            Assert.Greater(debuts, 0);
            Assert.Greater(fins, 0);
            PlacerElias(8, 3.8f, false);
            garde.enabled = false;
            garde.transform.SetPositionAndRotation(new Vector3(11, 0, 3.8f), Quaternion.Euler(0, -90, 0));
            garde.enabled = true;
            yield return null; yield return null;
            Assert.IsTrue(garde.VoitElias);
            Assert.IsTrue(garde.transform.Find("Signe, vu").gameObject.activeSelf);
        }
    }
}
