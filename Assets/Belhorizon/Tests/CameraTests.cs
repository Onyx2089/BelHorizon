using System.Collections;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;

namespace Belhorizon
{
    public class CameraTests
    {
        const float Cycle = 12f;
        CameraSurveillance camera;
        VisibiliteElias elias;
        CharacterController corps;

        [UnitySetUp]
        public IEnumerator Preparer()
        {
            Time.captureFramerate = 60;
            yield return SceneManager.LoadSceneAsync("SalleDeTest");
            camera = Object.FindAnyObjectByType<CameraSurveillance>();
            elias = Object.FindAnyObjectByType<VisibiliteElias>();
            corps = elias.GetComponent<CharacterController>();
            elias.GetComponent<DeplacementElias>().enabled = false;
            Object.FindAnyObjectByType<Garde>().gameObject.SetActive(false);
        }

        [TearDown] public void Ranger() => Time.captureFramerate = 0;

        float Angle => camera.transform.eulerAngles.y;

        void PlacerElias(float x, float z, bool accroupi)
        {
            corps.enabled = false;
            corps.height = accroupi ? 0.9f : 1.8f;
            corps.center = Vector3.up * corps.height / 2;
            elias.transform.position = new Vector3(x, 0, z);
            corps.enabled = true;
            Physics.SyncTransforms();
        }

        IEnumerator AttendreAngle(float angle)
        {
            float limite = Time.time + Cycle + 1;
            while (Mathf.Abs(Angle - angle) > 0.01f && Time.time < limite) yield return null;
            Assert.AreEqual(angle, Angle, 0.01f);
        }

        [UnityTest]
        public IEnumerator Cycle_4s_2s_4s_2s()
        {
            PlacerElias(14.8f, 1, false);
            yield return AttendreAngle(158);
            yield return AttendreAngle(110);
            float porte = 0, bas = 0, tourne = 0, debut = Time.time;
            while (Time.time - debut < Cycle)
            {
                yield return null;
                Assert.That(Angle, Is.InRange(109.99f, 158.01f));
                if (Mathf.Abs(Angle - 110) < 0.01f) porte += Time.deltaTime;
                else if (Mathf.Abs(Angle - 158) < 0.01f) bas += Time.deltaTime;
                else tourne += Time.deltaTime;
            }
            Assert.AreEqual(4f, porte, 0.1f);
            Assert.AreEqual(4f, bas, 0.1f);
            Assert.AreEqual(4f, tourne, 0.1f);
        }

        [UnityTest]
        public IEnumerator Voit_La_Porte_Puis_Le_Bas_Avec_Signe()
        {
            var signe = camera.transform.Find("Signe, vu").gameObject;
            PlacerElias(4.4f, 12.2f, true);
            yield return AttendreAngle(110); yield return null;
            Assert.IsTrue(camera.VoitElias && signe.activeSelf, "devant la porte, caméra vers la porte");
            yield return AttendreAngle(158); yield return null;
            Assert.IsFalse(camera.VoitElias || signe.activeSelf, "devant la porte, caméra vers le bas");
            PlacerElias(3.4f, 6.5f, false);
            yield return null; yield return null;
            Assert.IsTrue(camera.VoitElias, "dans l'allée, caméra vers le bas");
            PlacerElias(3.6f, 4.5f, false);
            yield return null; yield return null;
            Assert.IsFalse(camera.VoitElias, "à plus de 9 m");
        }

        [UnityTest]
        public IEnumerator Porte_Ouverte_Le_Cone_Et_La_Vision_Entrent()
        {
            var cone = GameObject.Find("Vision de CAM-01").GetComponent<MeshFilter>();
            float PlusLoinDansLaSalle()
            {
                float x = 0;
                foreach (var s in cone.sharedMesh.vertices)
                {
                    var p = cone.transform.TransformPoint(s);
                    if (p.z > 10.6f) x = Mathf.Max(x, p.x);
                }
                return x;
            }
            PlacerElias(7f, 11.3f, false);
            yield return AttendreAngle(158);
            yield return AttendreAngle(110); yield return null;
            Assert.Less(PlusLoinDansLaSalle(), 5.1f, "fermée, le cône s'arrête à la porte");
            Assert.IsFalse(camera.VoitElias, "fermée, Elias est caché");
            Object.FindAnyObjectByType<PorteCode>().Ouvrir();
            float fin = Time.time + 0.8f;
            while (Time.time < fin) yield return null;
            Assert.Greater(PlusLoinDansLaSalle(), 7.5f, "ouverte, le cône entre dans la salle");
            Assert.IsTrue(camera.VoitElias, "ouverte, Elias est vu");
            fin = Time.time + 10.5f;
            while (Time.time < fin) yield return null;
            Assert.Less(PlusLoinDansLaSalle(), 5.1f, "refermée");
        }

        // Le dessin au sol dit la même chose que la vraie détection, partout dans la salle.
        [UnityTest]
        public IEnumerator Cones_Coupes_Par_Les_Obstacles_Comme_La_Detection()
        {
            var garde = Object.FindAnyObjectByType<Garde>(FindObjectsInactive.Include);
            corps.enabled = false;
            Object.FindAnyObjectByType<PorteCode>().Ouvrir();
            yield return AttendreAngle(158);
            yield return AttendreAngle(110); yield return null;
            Comparer(camera, "Vision de CAM-01", "camera-porte");
            yield return AttendreAngle(158); yield return null;
            Comparer(camera, "Vision de CAM-01", "camera-bas");
            garde.gameObject.SetActive(true);
            garde.enabled = false;
            foreach (var (x, z, angle) in new[] { (12.6f, 3.8f, 270f), (4.2f, 3.8f, 20f), (4.2f, 10f, 135f), (8f, 3.8f, 225f) })
            {
                garde.transform.SetPositionAndRotation(new Vector3(x, 0, z), Quaternion.Euler(0, angle, 0));
                Physics.SyncTransforms();
                yield return null; yield return null;
                Comparer(garde, "Vision du garde, aide de test", $"garde-{angle}");
            }
        }

        void Comparer(Observateur o, string nomCone, string nom)
        {
            var filtre = GameObject.Find(nomCone).GetComponent<MeshFilter>();
            var sommets = filtre.sharedMesh.vertices;
            bool Dans(int[] t, float x, float z)
            {
                var p = filtre.transform.InverseTransformPoint(new Vector3(x, 0, z));
                for (int i = 0; i < t.Length; i += 3)
                {
                    float Cote(Vector3 a, Vector3 b) => (b.x - a.x) * (p.z - a.z) - (b.z - a.z) * (p.x - a.x);
                    float c1 = Cote(sommets[t[i]], sommets[t[i + 1]]), c2 = Cote(sommets[t[i + 1]], sommets[t[i + 2]]), c3 = Cote(sommets[t[i + 2]], sommets[t[i]]);
                    if ((c1 >= 0 && c2 >= 0 && c3 >= 0) || (c1 <= 0 && c2 <= 0 && c3 <= 0)) return true;
                }
                return false;
            }
            int[] triangles = filtre.sharedMesh.triangles;
            Assert.AreEqual(1, filtre.GetComponent<MeshRenderer>().sharedMaterials.Length, "une seule zone, rien derrière les obstacles");
            int compares = 0, vus = 0;
            var ecarts = new System.Collections.Generic.List<string>();
            foreach (bool accroupi in new[] { true, false })
            {
                corps.height = accroupi ? 0.9f : 1.8f;
                bool Detecte(float x, float z)
                {
                    elias.transform.position = new Vector3(x, 0, z);
                    return elias.EstVuDepuis(o.Yeux, o.transform.forward, o.Portee, o.Ouverture, o.PorteeDansOmbre);
                }
                for (float x = 0.25f; x < 16; x += 0.25f)
                    for (float z = 0.25f; z < 14; z += 0.25f)
                    {
                        if (x > 9 && z > 7 || Physics.CheckSphere(new Vector3(x, 0.4f, z), 0.2f)) continue;
                        bool vu = Detecte(x, z);
                        // Pas de comparaison juste au bord du cône ou d'une ombre.
                        const float bord = 0.15f;
                        if (Detecte(x + bord, z) != vu || Detecte(x - bord, z) != vu || Detecte(x, z + bord) != vu || Detecte(x, z - bord) != vu) continue;
                        compares++;
                        if (vu) vus++;
                        bool dessine = Dans(triangles, x, z);
                        // Debout, Elias peut dépasser d'un meuble : vu hors du cône, mais jamais l'inverse.
                        if (accroupi ? dessine != vu : dessine && !vu) ecarts.Add($"({x} ; {z}) {(accroupi ? "accroupi" : "debout")} vu={vu}");
                    }
            }
            elias.transform.position = new Vector3(14.8f, 0, 1);
            Debug.Log($"DIAG {nom} : {compares} points, {vus} vus, {ecarts.Count} écarts");
            VueDessus(nom);
            Assert.Greater(vus, 20);
            Assert.IsEmpty(ecarts, $"{nom} : " + string.Join(", ", ecarts.GetRange(0, Mathf.Min(8, ecarts.Count))));
        }

        // Image de contrôle vue de dessus, seulement si le dossier est donné.
        static void VueDessus(string nom)
        {
            string dossier = System.Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES");
            if (string.IsNullOrEmpty(dossier)) return;
            var vue = new GameObject("Vue de dessus").AddComponent<Camera>();
            vue.transform.SetPositionAndRotation(new Vector3(8, 20, 7), Quaternion.Euler(90, 0, 0));
            vue.orthographic = true; vue.orthographicSize = 7.3f;
            vue.clearFlags = CameraClearFlags.SolidColor; vue.backgroundColor = Color.black;
            var image = new RenderTexture(1200, 1050, 24);
            vue.targetTexture = image;
            vue.Render();
            RenderTexture.active = image;
            var texture = new Texture2D(1200, 1050);
            texture.ReadPixels(new Rect(0, 0, 1200, 1050), 0, 0);
            System.IO.File.WriteAllBytes(System.IO.Path.Combine(dossier, nom + ".png"), texture.EncodeToPNG());
            RenderTexture.active = null;
            Object.DestroyImmediate(vue.gameObject);
        }

        [UnityTest]
        public IEnumerator Attente_Et_Depart_Jamais_Vus_Pendant_Un_Cycle()
        {
            foreach (var (x, z, accroupi) in new[] { (7.6f, 9.85f, true), (14.8f, 1f, false) })
            {
                PlacerElias(x, z, accroupi);
                float fin = Time.time + Cycle + 0.5f;
                while (Time.time < fin) { yield return null; Assert.IsFalse(camera.VoitElias, $"vu en {x} ; {z}"); }
            }
        }

        // « Le bon moment » : de l'attente à la porte, accroupi, pendant que la caméra regarde en bas.
        [UnityTest]
        public IEnumerator Bon_Moment_De_L_Attente_A_La_Porte_Accroupi()
        {
            PlacerElias(7.6f, 9.85f, true);
            yield return AttendreAngle(110);
            yield return AttendreAngle(158);
            float debut = Time.time;
            foreach (var but in new[] { new Vector3(4.55f, 0, 10), new Vector3(4.5f, 0, 12.2f) })
                while (Vector3.Distance(elias.transform.position, but) > 0.01f)
                {
                    var p = Vector3.MoveTowards(elias.transform.position, but, 1.5f * Time.deltaTime);
                    PlacerElias(p.x, p.z, true);
                    yield return null;
                    Assert.IsFalse(camera.VoitElias, $"vu en {p} après {Time.time - debut:0.0} s, caméra à {Angle}°");
                }
            Debug.Log($"Attente -> porte : {Time.time - debut:0.0} s");
            while (!camera.VoitElias) yield return null;
            Debug.Log($"Vu devant la porte après {Time.time - debut:0.0} s");
        }
    }
}
