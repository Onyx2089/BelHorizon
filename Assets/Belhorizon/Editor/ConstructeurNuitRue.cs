using System.Collections.Generic;
using System.Linq;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;

namespace Belhorizon
{
    /// <summary>
    /// L'ambiance de nuit de la rue : brume basse, halo des lampes, papillons, étoiles, feuilles au vent, fenêtres au loin.
    /// Seulement pour l'image : rien ne bloque Elias, le garde ni la caméra.
    /// </summary>
    public static partial class ConstructeurSalleDeTest
    {
        static void EffetsDeNuit(Transform loin)
        {
            var effets = new GameObject("Effets").transform;
            // Un voile au loin. Dans l'agence, à moins de 17 m, on n'en voit rien.
            RenderSettings.fog = true;
            RenderSettings.fogMode = FogMode.Linear;
            RenderSettings.fogColor = new Color32(0x1a, 0x27, 0x4a, 255);
            RenderSettings.fogStartDistance = 15;
            RenderSettings.fogEndDistance = 80;

            // ---------- La brume, en nappes couchées juste au-dessus du sol ----------
            var brume = Particules("Brume", effets, new Vector3(5, 0.25f, -6.2f), new Vector3(34, 0.5f, 5.6f), Voile("Brume", false), 64, 22);
            var m = brume.main;
            m.startSize = new ParticleSystem.MinMaxCurve(2.4f, 4.2f);
            m.startRotation = new ParticleSystem.MinMaxCurve(0, 2 * Mathf.PI);
            m.startColor = new Color(0.62f, 0.74f, 1f, 0.24f);
            Vent(brume, -0.18f, -0.06f);
            Fondu(brume);
            brume.GetComponent<ParticleSystemRenderer>().renderMode = ParticleSystemRenderMode.HorizontalBillboard;

            // ---------- Les lampes : un cône dans l'air, un halo autour du verre ----------
            var lueur = Lueur();
            Color chaud = new Color32(0xff, 0xb8, 0x70, 255), froid = new Color32(0xa8, 0xc8, 0xff, 255);
            Forme("Cône du réverbère", effets, new Vector3(3.6f, 4.1f, -4.36f), Cone(0.12f, 1.7f, 3.9f, chaud, 0.13f), lueur);
            Forme("Cône de la porte de service", effets, new Vector3(10.4f, 2.28f, -0.2f), Cone(0.16f, 0.6f, 1.7f, froid, 0.1f), lueur);
            Halo("Halo du réverbère", effets, new Vector3(3.6f, 4.08f, -4.36f), chaud, 1.9f, 0.3f);
            Halo("Halo de la porte de service", effets, new Vector3(10.4f, 2.27f, -0.24f), froid, 0.9f, 0.22f);

            // ---------- Les papillons sous le réverbère ----------
            var vol = new GameObject("Papillons").AddComponent<Papillons>();
            vol.transform.SetParent(effets, false);
            vol.transform.localPosition = new Vector3(3.6f, 3.75f, -4.36f);
            var aile = new Mesh { name = "Aile", vertices = new[] { new Vector3(0, 0, -0.011f), new Vector3(0, 0, 0.013f), new Vector3(0.026f, 0, 0.02f), new Vector3(0.021f, 0, -0.014f) }, triangles = new[] { 0, 1, 2, 0, 2, 3, 2, 1, 0, 3, 2, 0 } };
            aile.RecalculateNormals();
            var poudre = CouleurUnie("Papillon", new Color32(0xe8, 0xd2, 0xa8, 255));
            var papillons = new List<Transform>();
            for (int i = 0; i < 5; i++)
            {
                var p = new GameObject("Papillon " + (i + 1)).transform;
                p.SetParent(vol.transform, false);
                // Sans le jeu, ils sont déjà répartis autour de la lampe.
                p.localPosition = Quaternion.Euler(0, 72 * i, 0) * new Vector3(0.4f, 0.1f * (i % 3) - 0.1f, 0);
                Forme("Aile gauche", p, Vector3.zero, aile, poudre);
                Forme("Aile droite", p, Vector3.zero, aile, poudre);
                p.GetChild(0).localScale = new Vector3(-1, 1, 1);
                papillons.Add(p);
            }
            Regler(vol, ("papillons", papillons.ToArray()));

            // ---------- Les étoiles : toujours les mêmes, elles scintillent un peu ----------
            Forme("Étoiles", effets, new Vector3(8.5f, 0, 0), Etoiles(900, 140), lueur);

            // ---------- Quelques feuilles poussées par le vent, dans la rue et sur le trottoir ----------
            var feuille = new Mesh { name = "Feuille", vertices = new[] { new Vector3(-0.5f, 0, 0), new Vector3(0, 0.12f, 0.24f), new Vector3(0.5f, 0, 0), new Vector3(0, 0.12f, -0.24f) }, triangles = new[] { 0, 1, 2, 2, 3, 0 } };
            feuille.RecalculateNormals();
            var seche = Materiau("FeuilleAuVent");
            seche.SetFloat("_Cull", (float)CullMode.Off);
            seche.doubleSidedGI = true;
            seche.SetColor("_BaseColor", new Color32(0xc2, 0x74, 0x34, 255));
            EditorUtility.SetDirty(seche);
            var feuilles = Particules("Feuilles", effets, new Vector3(11, 1.7f, -5.8f), new Vector3(24, 2.6f, 7.4f), seche, 32, 8);
            m = feuilles.main;
            m.startSize = new ParticleSystem.MinMaxCurve(0.07f, 0.13f);
            m.startRotation3D = true;
            m.startRotationX = m.startRotationY = m.startRotationZ = new ParticleSystem.MinMaxCurve(0, 2 * Mathf.PI);
            m.gravityModifier = 0.006f;
            Vent(feuilles, -1.7f, -0.6f);
            var tourne = feuilles.rotationOverLifetime;
            tourne.enabled = tourne.separateAxes = true;
            tourne.x = tourne.y = tourne.z = new ParticleSystem.MinMaxCurve(-2.5f, 2.5f);
            var remous = feuilles.noise;
            remous.enabled = true;
            remous.strength = 0.35f;
            remous.frequency = 0.4f;
            var rendu = feuilles.GetComponent<ParticleSystemRenderer>();
            rendu.renderMode = ParticleSystemRenderMode.Mesh;
            rendu.mesh = feuille;
            rendu.alignment = ParticleSystemRenderSpace.World;

            // ---------- Au loin, des fenêtres s'éteignent et se rallument ----------
            var nuit = new GameObject("Fenêtres de nuit").AddComponent<FenetresDeNuit>();
            nuit.transform.SetParent(effets, false);
            Regler(nuit, ("fenetres", loin.GetComponentsInChildren<Renderer>().Where(r => r.name == "Fenêtre").ToArray()));
        }

        static GameObject Forme(string nom, Transform parent, Vector3 place, Mesh forme, Material mat)
        {
            var objet = new GameObject(nom);
            objet.transform.SetParent(parent, false);
            objet.transform.localPosition = place;
            objet.AddComponent<MeshFilter>().sharedMesh = forme;
            var rendu = objet.AddComponent<MeshRenderer>();
            rendu.sharedMaterial = mat;
            rendu.shadowCastingMode = ShadowCastingMode.Off;
            rendu.receiveShadows = false;
            return objet;
        }

        static Material Lueur()
        {
            string chemin = Dossier + "/Materiaux/Lueur.mat";
            var mat = AssetDatabase.LoadAssetAtPath<Material>(chemin);
            if (mat == null) AssetDatabase.CreateAsset(mat = new Material(Shader.Find("Belhorizon/Lueur")), chemin);
            return mat;
        }

        // Tache ronde et douce, pour la brume et les halos.
        static Material Voile(string nom, bool lumiere)
        {
            string chemin = Dossier + "/Materiaux/Voile.asset";
            var texture = AssetDatabase.LoadAssetAtPath<Texture2D>(chemin);
            if (texture == null)
            {
                const int n = 64;
                texture = new Texture2D(n, n, TextureFormat.RGBA32, true) { wrapMode = TextureWrapMode.Clamp };
                for (int x = 0; x < n; x++)
                    for (int y = 0; y < n; y++)
                    {
                        float r = Mathf.Clamp01(1 - new Vector2(x + 0.5f - n / 2, y + 0.5f - n / 2).magnitude / (n / 2 - 1));
                        texture.SetPixel(x, y, new Color(1, 1, 1, r * r * (3 - 2 * r)));
                    }
                texture.Apply();
                AssetDatabase.CreateAsset(texture, chemin);
            }
            chemin = Dossier + "/Materiaux/" + nom + ".mat";
            var mat = AssetDatabase.LoadAssetAtPath<Material>(chemin);
            if (mat == null) AssetDatabase.CreateAsset(mat = new Material(Shader.Find("Universal Render Pipeline/Particles/Unlit")), chemin);
            mat.SetTexture("_BaseMap", texture);
            mat.SetFloat("_Surface", 1);
            // 0 : se mélange. 2 : s'ajoute.
            mat.SetFloat("_Blend", lumiere ? 2 : 0);
            BaseShaderGUI.SetupMaterialBlendMode(mat);
            EditorUtility.SetDirty(mat);
            return mat;
        }

        // Des particules réparties dans une boîte, déjà là au premier instant.
        static ParticleSystem Particules(string nom, Transform parent, Vector3 centre, Vector3 taille, Material mat, int nombre, float duree)
        {
            var objet = new GameObject(nom);
            objet.transform.SetParent(parent, false);
            objet.transform.localPosition = centre;
            var p = objet.AddComponent<ParticleSystem>();
            p.Stop(true, ParticleSystemStopBehavior.StopEmittingAndClear);
            p.useAutoRandomSeed = false;
            p.randomSeed = 7;
            var m = p.main;
            m.duration = duree;
            m.loop = m.prewarm = true;
            m.startLifetime = duree;
            m.startSpeed = 0;
            m.maxParticles = nombre + 5;
            m.simulationSpace = ParticleSystemSimulationSpace.World;
            var e = p.emission;
            e.rateOverTime = nombre / duree;
            var s = p.shape;
            s.shapeType = ParticleSystemShapeType.Box;
            s.scale = taille;
            var rendu = objet.GetComponent<ParticleSystemRenderer>();
            rendu.sharedMaterial = mat;
            rendu.shadowCastingMode = ShadowCastingMode.Off;
            return p;
        }

        static void Vent(ParticleSystem p, float vite, float lent)
        {
            var v = p.velocityOverLifetime;
            v.enabled = true;
            v.space = ParticleSystemSimulationSpace.World;
            v.x = new ParticleSystem.MinMaxCurve(vite, lent);
            v.y = v.z = new ParticleSystem.MinMaxCurve(0, 0);
        }

        // Apparaît et disparaît en douceur.
        static void Fondu(ParticleSystem p)
        {
            var c = p.colorOverLifetime;
            c.enabled = true;
            var degrade = new Gradient();
            degrade.SetKeys(new[] { new GradientColorKey(Color.white, 0) }, new[] { new GradientAlphaKey(0, 0), new GradientAlphaKey(1, 0.25f), new GradientAlphaKey(1, 0.75f), new GradientAlphaKey(0, 1) });
            c.color = degrade;
        }

        // Une seule tache de lumière, toujours tournée vers le joueur.
        static void Halo(string nom, Transform parent, Vector3 place, Color couleur, float taille, float force)
        {
            var p = Particules(nom, parent, place, Vector3.zero, Voile("Halo", true), 1, 1);
            var m = p.main;
            m.prewarm = m.loop = false;
            m.startLifetime = 1e6f;
            m.startSize = taille;
            m.startColor = new Color(couleur.r, couleur.g, couleur.b, force);
            var e = p.emission;
            e.rateOverTime = 0;
            e.SetBursts(new[] { new ParticleSystem.Burst(0, 1) });
        }

        // Cône ouvert à facettes, plus fort en haut, qui s'efface en bas.
        static Mesh Cone(float haut, float bas, float longueur, Color couleur, float force)
        {
            const int n = 12;
            var points = new List<Vector3>();
            var teintes = new List<Color>();
            var normales = new List<Vector3>();
            var faces = new List<int>();
            for (int i = 0; i <= n; i++)
            {
                float a = 2 * Mathf.PI * i / n;
                var sens = new Vector3(Mathf.Cos(a), 0, Mathf.Sin(a));
                points.Add(sens * haut);
                points.Add(sens * bas + Vector3.down * longueur);
                normales.Add(sens);
                normales.Add(sens);
                Color c = couleur.linear;
                teintes.Add(new Color(c.r, c.g, c.b, force));
                teintes.Add(new Color(c.r, c.g, c.b, 0));
                if (i < n) faces.AddRange(new[] { 2 * i, 2 * i + 1, 2 * i + 2, 2 * i + 2, 2 * i + 1, 2 * i + 3 });
            }
            var cone = new Mesh { name = "Cône" };
            cone.SetVertices(points);
            cone.SetColors(teintes);
            cone.SetUVs(0, points.Select(_ => Vector2.zero).ToList());
            cone.SetNormals(normales);
            cone.SetTriangles(faces, 0);
            cone.RecalculateBounds();
            return cone;
        }

        static Mesh Etoiles(int nombre, float distance)
        {
            var hasard = new System.Random(12);
            float Entre(float a, float b) => a + (b - a) * (float)hasard.NextDouble();
            var points = new List<Vector3>();
            var teintes = new List<Color>();
            var signes = new List<Vector2>();
            var faces = new List<int>();
            Color[] couleurs = { new Color(0.75f, 0.85f, 1), new Color(1, 1, 1), new Color(1, 0.86f, 0.68f) };
            for (int i = 0; i < nombre; i++)
            {
                var sens = Quaternion.Euler(-Mathf.Asin(Entre(0.1f, 0.98f)) * Mathf.Rad2Deg, Entre(0, 360), 0);
                Vector3 centre = sens * Vector3.forward * distance;
                // Peu de grosses, beaucoup de petites.
                float t = Entre(0, 1), taille = 0.17f + 0.33f * t * t * t * t, force = 0.35f + 0.65f * t * t;
                int k = points.Count;
                foreach (var d in new[] { Vector3.left, Vector3.up, Vector3.right, Vector3.down })
                {
                    points.Add(centre + sens * d * taille);
                    Color c = couleurs[i % 3];
                    teintes.Add(new Color(c.r, c.g, c.b, force));
                    signes.Add(new Vector2(i * 0.137f % 1, 0.6f));
                }
                faces.AddRange(new[] { k, k + 1, k + 2, k, k + 2, k + 3 });
            }
            var ciel = new Mesh { name = "Étoiles" };
            ciel.SetVertices(points);
            ciel.SetColors(teintes);
            ciel.SetUVs(0, signes);
            ciel.SetNormals(points.Select(_ => Vector3.zero).ToList());
            ciel.SetTriangles(faces, 0);
            ciel.RecalculateBounds();
            return ciel;
        }
    }
}
