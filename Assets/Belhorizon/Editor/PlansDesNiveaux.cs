using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Text;
using Unity.Collections;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using Object = UnityEngine.Object;

namespace Belhorizon
{
    /// <summary>
    /// Photographie chaque niveau tel qu'il est dans sa scène : vu de dessus, puis en 3D, murs coupés.
    /// Blender/plans-niveaux.py ajoute ensuite les noms et range les images dans docs/niveaux. Les scènes ne sont jamais enregistrées.
    /// </summary>
    public static class PlansDesNiveaux
    {
        const float Coupe = 1.4f, Marge = 1.2f;
        const int Largeur = 2600;

        [MenuItem("Belhorizon/Photographier les niveaux")]
        static void DepuisLeMenu()
        {
            if (!EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo()) return;
            string avant = EditorSceneManager.GetActiveScene().path;
            Photographier();
            if (avant != "") EditorSceneManager.OpenScene(avant);
        }

        public static void Photographier()
        {
            string dossier = Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES") ?? "Temp";
            dossier += "/niveaux";
            Directory.CreateDirectory(dossier);
            // Sans cela, la première photo sort avec des couleurs provisoires.
            ShaderUtil.allowAsyncCompilation = false;
            Niveau(dossier, "salle-de-test", "SalleDeTest", 0, n => !n.StartsWith("Elias/"));
            Niveau(dossier, "rez-de-chaussee", "Appartement", 0, n => n.StartsWith("Rez-de-chaussée/") || n.Contains("Palier, objets/EscalierBeton")
                || n.Contains("Palier, objets/Palier") && !n.Contains("PalierObjets") || n.Contains("Murs/Palier, bas, escalier") || n.Contains("Murs/Palier, gauche"));
            Niveau(dossier, "appartement", "Appartement", 3, n => n.StartsWith("Appartement/"));
            Niveau(dossier, "agence", "Agence", 0, n => !n.StartsWith("Elias/") && !n.StartsWith("Effets/") && !n.StartsWith("Loin/"),
                // La rue continue loin des deux côtés : on ne cadre que l'agence et ses abords.
                Rect.MinMaxRect(-3.5f, -8.5f, 20.5f, 10.2f));
        }

        static void Niveau(string dossier, string nom, string scene, float sol, Func<string, bool> garder, Rect? cadre = null)
        {
            EditorSceneManager.OpenScene("Assets/Belhorizon/Scenes/" + scene + ".unity");
            Bounds? tout = null;
            // Sous l'appartement, on ne garde que la cage d'escalier, jusqu'au palier du milieu.
            float bas = sol > 0 ? sol - 1.6f : -0.2f;
            foreach (var r in Object.FindObjectsByType<Renderer>(FindObjectsInactive.Exclude))
            {
                if (!r.enabled) continue;
                string chemin = Chemin(r.transform);
                Bounds b = r.bounds;
                if (!garder(chemin) || chemin.Contains("Plafond") || chemin.Contains("Ville") || b.min.y > sol + Coupe + 0.3f)
                {
                    r.enabled = false;
                    continue;
                }
                bool escalier = r.name == "EscalierBeton";
                float haut = sol + (escalier ? 2.9f : Coupe);
                if (r is MeshRenderer && b.max.y > haut && (chemin.Contains("Murs/") || b.max.y > sol + 2.3f)) Couper(r, haut);
                if (r is MeshRenderer && r.bounds.min.y < bas - 0.2f) Couper(r, bas, true);
                b = r.bounds;
                if (tout is { } t) { t.Encapsulate(b); tout = t; } else tout = b;
            }

            // Une lumière de plan : le jour partout, pour tout voir.
            foreach (var l in Object.FindObjectsByType<Light>(FindObjectsInactive.Exclude)) l.enabled = false;
            foreach (var v in Object.FindObjectsByType<Volume>(FindObjectsInactive.Exclude)) v.enabled = false;
            RenderSettings.fog = false;
            RenderSettings.ambientMode = AmbientMode.Flat;
            RenderSettings.ambientLight = new Color(0.62f, 0.65f, 0.72f);
            var soleil = new GameObject("Soleil du plan").AddComponent<Light>();
            soleil.type = LightType.Directional;
            soleil.transform.rotation = Quaternion.Euler(58, 20, 0);
            soleil.intensity = 1.1f;
            soleil.shadows = LightShadows.Soft;
            soleil.shadowStrength = 0.55f;

            Bounds boite = tout.Value;
            boite.SetMinMax(new Vector3(boite.min.x, bas, boite.min.z), boite.max);
            if (cadre is { } c) boite.SetMinMax(new Vector3(c.xMin, bas, c.yMin), new Vector3(c.xMax, boite.max.y, c.yMax));
            var json = new StringBuilder("{");
            json.Append("\"vues\":{").Append(Photo(dossier, nom + "-2D", boite, Quaternion.Euler(90, 0, 0))).Append(',');
            json.Append(Photo(dossier, nom + "-3D", boite, Quaternion.Euler(42, 45, 0))).Append("},\"appareils\":[");
            json.Append(string.Join(",", Object.FindObjectsByType<Appareil>(FindObjectsInactive.Exclude).OrderBy(a => a.Id).Select(a =>
            {
                var rs = a.GetComponentsInChildren<Renderer>().Where(r => !(r is ParticleSystemRenderer)).ToArray();
                Vector3 p = rs.Length > 0 ? rs[0].bounds.center : a.transform.position;
                return $"{{\"id\":\"{a.Id}\",\"p\":{Point(p)}}}";
            })));
            json.Append("],\"gardes\":[").Append(string.Join(",", Object.FindObjectsByType<Garde>(FindObjectsInactive.Exclude).Select(g =>
            {
                var ronde = new SerializedObject(g).FindProperty("ronde");
                return "[" + string.Join(",", Enumerable.Range(0, ronde.arraySize).Select(i => ronde.GetArrayElementAtIndex(i).vector2Value).Select(p => Point(new Vector3(p.x, 0, p.y)))) + "]";
            }))).Append("],\"elias\":").Append(Point(Object.FindAnyObjectByType<DeplacementElias>().transform.position)).Append('}');
            File.WriteAllText($"{dossier}/{nom}.json", json.ToString());
        }

        static string Photo(string dossier, string nom, Bounds boite, Quaternion angle)
        {
            Vector3 droite = angle * Vector3.right, haut = angle * Vector3.up;
            float x1 = float.MaxValue, x2 = float.MinValue, y1 = float.MaxValue, y2 = float.MinValue;
            for (int i = 0; i < 8; i++)
            {
                var c = boite.center + Vector3.Scale(boite.extents, new Vector3((i & 1) * 2 - 1, (i & 2) - 1, (i & 4) / 2 - 1));
                x1 = Mathf.Min(x1, Vector3.Dot(c, droite)); x2 = Mathf.Max(x2, Vector3.Dot(c, droite));
                y1 = Mathf.Min(y1, Vector3.Dot(c, haut)); y2 = Mathf.Max(y2, Vector3.Dot(c, haut));
            }
            float l = x2 - x1 + 2 * Marge, h = y2 - y1 + 2 * Marge;
            var vue = new GameObject("Vue du plan").AddComponent<Camera>();
            Vector3 avant = angle * Vector3.forward;
            vue.transform.SetPositionAndRotation(droite * (x1 + x2) / 2 + haut * (y1 + y2) / 2 + avant * (Vector3.Dot(boite.center, avant) - 60), angle);
            vue.orthographic = true;
            vue.orthographicSize = h / 2;
            vue.nearClipPlane = 1;
            vue.farClipPlane = 120;
            vue.clearFlags = CameraClearFlags.SolidColor;
            vue.backgroundColor = new Color32(0x15, 0x1d, 0x33, 255);
            int hauteur = Mathf.RoundToInt(Largeur * h / l);
            var cible = new RenderTexture(Largeur, hauteur, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB) { antiAliasing = 8 };
            vue.targetTexture = cible;
            // Deux fois : au tout premier rendu, les lumières ne sont pas encore là.
            vue.Render();
            vue.Render();
            RenderTexture.active = cible;
            var image = new Texture2D(Largeur, hauteur, TextureFormat.RGB24, false);
            image.ReadPixels(new Rect(0, 0, Largeur, hauteur), 0, 0);
            image.Apply();
            File.WriteAllBytes($"{dossier}/{nom}.png", image.EncodeToPNG());
            RenderTexture.active = null;
            vue.targetTexture = null;
            Object.DestroyImmediate(vue.gameObject);
            Object.DestroyImmediate(cible);
            Object.DestroyImmediate(image);
            // De quoi placer un nom sur l'image à partir d'un point du niveau.
            return $"\"{nom.Substring(nom.Length - 2)}\":{{\"droite\":{Point(droite)},\"haut\":{Point(haut)},\"x\":{Nombre((x1 + x2) / 2)},\"y\":{Nombre((y1 + y2) / 2)},\"echelle\":{Nombre(Largeur / l)}}}";
        }

        static string Nombre(float f) => f.ToString("0.####", CultureInfo.InvariantCulture);
        static string Point(Vector3 p) => $"[{Nombre(p.x)},{Nombre(p.y)},{Nombre(p.z)}]";

        static string Chemin(Transform t) => t.parent ? Chemin(t.parent) + "/" + t.name : t.name;

        static void Raccourcir(Renderer pave, float bas, float haut)
        {
            Transform t = pave.transform;
            t.SetParent(null, true);
            t.localScale = new Vector3(t.localScale.x, haut - bas, t.localScale.z);
            t.position = new Vector3(t.position.x, (haut + bas) / 2, t.position.z);
        }

        /// <summary>Enlève tout ce qui dépasse de la hauteur donnée, ou tout ce qui est dessous. Un pavé est raccourci, un modèle est vraiment coupé.</summary>
        static void Couper(Renderer r, float haut, bool dessous = false)
        {
            var filtre = r.GetComponent<MeshFilter>();
            if (filtre.sharedMesh.name == "Cube")
            {
                Raccourcir(r, dessous ? haut : r.bounds.min.y, dessous ? r.bounds.max.y : haut);
                return;
            }
            Mesh source = filtre.sharedMesh;
            using var lus = MeshUtility.AcquireReadOnlyMeshData(source);
            var m = lus[0];
            int n = m.vertexCount;
            using var points = new NativeArray<Vector3>(n, Allocator.Temp);
            using var normales = new NativeArray<Vector3>(n, Allocator.Temp);
            using var uv = new NativeArray<Vector2>(n, Allocator.Temp);
            m.GetVertices(points);
            m.GetNormals(normales);
            if (m.HasVertexAttribute(VertexAttribute.TexCoord0)) m.GetUVs(0, uv);
            var sp = new List<Vector3>(); var sn = new List<Vector3>(); var su = new List<Vector2>();
            var suites = new List<int[]>();
            float sens = dessous ? -1 : 1;
            Matrix4x4 monde = r.transform.localToWorldMatrix;
            for (int s = 0; s < m.subMeshCount; s++)
            {
                var d = m.GetSubMesh(s);
                using var indices = new NativeArray<int>(d.indexCount, Allocator.Temp);
                m.GetIndices(indices, s);
                var suite = new List<int>();
                for (int i = 0; i + 2 < indices.Length; i += 3)
                {
                    int debut = sp.Count;
                    for (int k = 0; k < 3; k++)
                    {
                        int a = indices[i + k], b = indices[i + (k + 1) % 3];
                        float ya = sens * (monde.MultiplyPoint3x4(points[a]).y - haut), yb = sens * (monde.MultiplyPoint3x4(points[b]).y - haut);
                        if (ya <= 0) { sp.Add(points[a]); sn.Add(normales[a]); su.Add(uv[a]); }
                        if (ya <= 0 == yb <= 0) continue;
                        float f = ya / (ya - yb);
                        sp.Add(Vector3.Lerp(points[a], points[b], f)); sn.Add(Vector3.Lerp(normales[a], normales[b], f)); su.Add(Vector2.Lerp(uv[a], uv[b], f));
                    }
                    for (int k = debut + 2; k < sp.Count; k++) { suite.Add(debut); suite.Add(k - 1); suite.Add(k); }
                }
                suites.Add(suite.ToArray());
            }
            var coupe = new Mesh { name = source.name + ", coupé", indexFormat = IndexFormat.UInt32, subMeshCount = suites.Count };
            coupe.SetVertices(sp);
            coupe.SetNormals(sn);
            coupe.SetUVs(0, su);
            for (int s = 0; s < suites.Count; s++) coupe.SetTriangles(suites[s], s);
            coupe.RecalculateBounds();
            filtre.sharedMesh = coupe;
            // L'intérieur d'un meuble coupé se voit : on dessine les deux côtés.
            r.sharedMaterials = r.sharedMaterials.Select(x =>
            {
                if (!x) return x;
                var double_ = new Material(x);
                double_.SetFloat("_Cull", 0);
                return double_;
            }).ToArray();
        }
    }
}
