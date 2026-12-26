using System.IO;
using System.Linq;
using Unity.Scripting.LifecycleManagement;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.Rendering;

namespace Belhorizon
{
    /// <summary>Construit la salle de test à partir des mesures de CLAUDE.md. X à droite, Z vers le haut du plan.</summary>
    [NoAutoStaticsCleanup] // les listes ci-dessous ne changent jamais
    public static partial class ConstructeurSalleDeTest
    {
        const string Dossier = "Assets/Belhorizon";
        const string CheminScene = Dossier + "/Scenes/SalleDeTest.unity";
        const string CheminCommandes = Dossier + "/Commandes/Commandes.inputactions";
        const float HauteurMur = 3f, Epaisseur = 0.2f, HauteurPorte = 2.2f;

        // nom, centre X, centre Z, taille X, taille Z, hauteur, gris
        static readonly (string nom, float x, float z, float tx, float tz, float h, string gris)[] Elements =
        {
            ("Bureau, en bas à droite", 10.7f, 2f, 2.2f, 1.4f, 0.85f, "Moyen"),
            ("Bureau, en bas au milieu", 7.1f, 2f, 2.2f, 1.4f, 0.85f, "Moyen"),
            ("Bureau du code", 6.9f, 5.6f, 2.2f, 1.4f, 0.85f, "Moyen"),
            ("Bureau du badge", 1.95f, 7.4f, 1.7f, 2f, 0.85f, "Moyen"),
            ("Bureau devant l'attente", 6.6f, 8.6f, 2f, 1.2f, 0.85f, "Moyen"),
            ("Cachette, armoire électrique", 13.95f, 5.45f, 0.7f, 1.7f, 1.1f, "Moyen"),
            ("Cachette, armoire réseau", 2.05f, 2.6f, 0.7f, 1.6f, 1.1f, "Moyen"),
            ("Armoire réseau ARM-01", 0.3f, 2.5f, 0.6f, 1f, 1.6f, "Fonce"),
            ("Armoire électrique", 15.7f, 5.5f, 0.6f, 1f, 1.6f, "Fonce"),
            ("Distributeur DIS-01", 3.9f, 0.3f, 1f, 0.6f, 1.6f, "Fonce"),
            ("Serveur SRV-01", 8.7f, 12.2f, 0.6f, 1.2f, 1.6f, "Fonce"),
            ("Éclairage LUM-01", 8.85f, 7.7f, 0.3f, 0.6f, 0.95f, "Fonce"),
            ("Placard", 0.35f, 9.7f, 0.7f, 1f, 1.6f, "Moyen"),
            ("Porte P-01", 5f, 12.2f, 0.2f, 1.2f, HauteurPorte, "Fonce"),
            // Provisoire : bouche l'entrée pour qu'on ne sorte pas dans le vide.
            ("Entrée, fermée", 14.8f, 0f, 1f, 0.2f, HauteurPorte, "Fonce"),
        };

        // de (x1 ; z1) à (x2 ; z2), puis : prolonger le début, prolonger la fin (pour fermer les coins)
        static readonly (string nom, float x1, float z1, float x2, float z2, bool debut, bool fin)[] Murs =
        {
            ("Mur du bas, gauche", 0, 0, 14.3f, 0, true, false),
            ("Mur du bas, droite", 15.3f, 0, 16, 0, false, true),
            ("Mur de droite", 16, 0, 16, 7, true, true),
            ("Mur de l'angle, horizontal", 9, 7, 16, 7, true, true),
            ("Mur de l'angle, vertical", 9, 7, 9, 14, true, true),
            ("Mur du haut", 0, 14, 9, 14, true, true),
            ("Mur de gauche", 0, 0, 0, 14, true, true),
            ("Salle serveur, bas", 5, 10.5f, 9, 10.5f, true, true),
            ("Salle serveur, sous la porte", 5, 10.5f, 5, 11.6f, true, false),
            ("Salle serveur, au-dessus de la porte", 5, 12.8f, 5, 14, false, true),
            ("Cloison du départ", 13.6f, 0, 13.6f, 2.6f, true, false),
        };

        [MenuItem("Belhorizon/Reconstruire la salle de test")]
        static void DepuisLeMenu()
        {
            if (File.Exists(CheminScene) && !EditorUtility.DisplayDialog("Reconstruire la salle de test",
                    "La scène SalleDeTest sera refaite à zéro. Les changements faits à la main dans cette scène seront perdus.",
                    "Reconstruire", "Annuler")) return;
            if (EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo()) Construire();
        }

        [MenuItem("Belhorizon/Jouer la salle de test")]
        public static void Jouer() => Jouer(CheminScene);

        static void Jouer(string chemin)
        {
            if (EditorApplication.isPlaying || !EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo()) return;
            EditorSceneManager.OpenScene(chemin);
            EditorApplication.delayCall += EditorApplication.EnterPlaymode;
        }

        /// <summary>Son du dossier Sons/Objets.</summary>
        static AudioClip Clip(string nom)
        {
            var clip = AssetDatabase.LoadAssetAtPath<AudioClip>(Dossier + "/Sons/Objets/" + nom + ".wav");
            return clip ? clip : throw new System.ArgumentException("son introuvable : " + nom);
        }

        public static void Construire()
        {
            Directory.CreateDirectory(Dossier + "/Scenes");
            Directory.CreateDirectory(Dossier + "/Materiaux");
            AssetDatabase.Refresh();

            var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);

            var sol = new GameObject("Sol").transform;
            Cube("Sol, bas", sol, new Vector3(8, -0.05f, 3.5f), new Vector3(16, 0.1f, 7), Damier("SolBas", 16, 7, Vector2.zero));
            Cube("Sol, haut", sol, new Vector3(4.5f, -0.05f, 10.5f), new Vector3(9, 0.1f, 7), Damier("SolHaut", 9, 7, Vector2.up / 2));

            var murs = new GameObject("Murs").transform;
            var clair = Gris("GrisClair", 0.72f);
            foreach (var m in Murs) Mur(murs, m, clair);
            float hautLinteau = HauteurMur - HauteurPorte, yLinteau = HauteurPorte + hautLinteau / 2;
            Cube("Dessus de P-01", murs, new Vector3(5, yLinteau, 12.2f), new Vector3(Epaisseur, hautLinteau, 1.2f), clair);
            Cube("Dessus de l'entrée", murs, new Vector3(14.8f, yLinteau, 0), new Vector3(1, hautLinteau, Epaisseur), clair);

            var obstacles = new GameObject("Obstacles").transform;
            var moyen = Gris("GrisMoyen", 0.48f);
            var fonce = Gris("GrisFonce", 0.25f);
            foreach (var e in Elements)
                Cube(e.nom, obstacles, new Vector3(e.x, e.h / 2, e.z), new Vector3(e.tx, e.h, e.tz), e.gris == "Fonce" ? fonce : moyen);

            Lumiere();
            Ombres(("Ombre, attente", 5, 6.6f, 9, 10.5f), ("Ombre, en bas à droite", 9.4f, 0, 13.6f, 1.2f));
            var elias = Elias(new Vector3(14.8f, 0.05f, 1f)).AddComponent<VisibiliteElias>();
            new GameObject("Navigation").AddComponent<Navigation>();
            Garde(elias, new Vector2(12.6f, 3.8f), new Vector2(4.2f, 3.8f), new Vector2(4.2f, 10));
            var camera = Surveillance(elias, "CAM-01", new Vector2(0.3f, 13.7f), 110, 158, 9);
            Piratage(elias, camera, obstacles, Noir("Noir, moitié est", 8, 0, 16, 10.5f), Noir("Noir, coupure de courant", 0, 0, 16, 14));

            EditorSceneManager.SaveScene(scene, CheminScene);
            ScenesDuJeu();
            AssetDatabase.SaveAssets();
            Debug.Log("Salle de test construite : " + CheminScene);
        }

        static void ScenesDuJeu() => EditorBuildSettings.scenes = new[] { CheminScene, CheminAppartement, CheminAgence }
            .Where(File.Exists).Select(c => new EditorBuildSettingsScene(c, true)).ToArray();

        static void Mur(Transform parent, (string nom, float x1, float z1, float x2, float z2, bool debut, bool fin) m, Material mat)
        {
            Vector3 a = new(m.x1, 0, m.z1), b = new(m.x2, 0, m.z2), sens = (b - a).normalized;
            if (m.debut) a -= sens * Epaisseur / 2;
            if (m.fin) b += sens * Epaisseur / 2;
            float longueur = Vector3.Distance(a, b);
            bool horizontal = Mathf.Abs(sens.x) > 0.5f;
            Cube(m.nom, parent, (a + b) / 2 + Vector3.up * HauteurMur / 2,
                new Vector3(horizontal ? longueur : Epaisseur, HauteurMur, horizontal ? Epaisseur : longueur), mat);
        }

        static void Cube(string nom, Transform parent, Vector3 centre, Vector3 taille, Material mat)
        {
            var cube = GameObject.CreatePrimitive(PrimitiveType.Cube);
            cube.name = nom;
            cube.transform.SetParent(parent);
            cube.transform.position = centre;
            cube.transform.localScale = taille;
            cube.GetComponent<Renderer>().sharedMaterial = mat;
            // La porte doit pouvoir bouger plus tard.
            cube.isStatic = !nom.StartsWith("Porte");
        }

        static void Lumiere()
        {
            var lumiere = new GameObject("Lumière").AddComponent<Light>();
            lumiere.type = LightType.Directional;
            lumiere.intensity = 1f;
            lumiere.shadows = LightShadows.None; // seules les zones sombres au sol cachent Elias
            lumiere.transform.rotation = Quaternion.Euler(60, 35, 0);
            RenderSettings.sun = lumiere;
            RenderSettings.skybox = null;
            RenderSettings.ambientMode = AmbientMode.Flat;
            RenderSettings.ambientLight = new Color(0.42f, 0.45f, 0.52f);
        }

        static GameObject Elias(Vector3 depart)
        {
            var elias = new GameObject("Elias") { tag = "Player" };
            elias.transform.position = depart;
            var corps = elias.AddComponent<CharacterController>();
            corps.radius = 0.3f;
            corps.height = 1.8f;
            corps.center = Vector3.up * 0.9f;
            corps.skinWidth = 0.03f;
            corps.stepOffset = 0.25f;

            var yeux = new GameObject("Yeux") { tag = "MainCamera" };
            yeux.transform.SetParent(elias.transform, false);
            yeux.transform.localPosition = Vector3.up * 1.65f;
            var camera = yeux.AddComponent<Camera>();
            camera.fieldOfView = 65;
            camera.nearClipPlane = 0.05f;
            camera.clearFlags = CameraClearFlags.SolidColor;
            camera.backgroundColor = new Color32(0x07, 0x11, 0x2a, 0xff);
            yeux.AddComponent<AudioListener>();

            var script = new SerializedObject(elias.AddComponent<DeplacementElias>());
            script.FindProperty("yeux").objectReferenceValue = yeux.transform;
            script.FindProperty("marcher").objectReferenceValue = Commande("Marcher");
            script.FindProperty("regarder").objectReferenceValue = Commande("Regarder");
            script.FindProperty("accroupir").objectReferenceValue = Commande("Accroupir");
            script.ApplyModifiedPropertiesWithoutUndo();
            return elias;
        }

        // X min, Z min, X max, Z max
        static void Ombres(params (string nom, float x1, float z1, float x2, float z2)[] zones)
        {
            var parent = new GameObject("Zones d'ombre").transform;
            var mat = Transparent("Ombre", new Color(0.01f, 0.02f, 0.06f, 0.6f));
            foreach (var z in zones) Ombre(z.nom, z.x1, z.z1, z.x2, z.z2);

            void Ombre(string nom, float x1, float z1, float x2, float z2)
            {
                Cube(nom, parent, new Vector3((x1 + x2) / 2, 0.005f, (z1 + z2) / 2), new Vector3(x2 - x1, 0.004f, z2 - z1), mat);
                var zone = parent.Find(nom).gameObject;
                Object.DestroyImmediate(zone.GetComponent<Collider>());
                zone.GetComponent<Renderer>().shadowCastingMode = ShadowCastingMode.Off;
                zone.isStatic = false;
                zone.AddComponent<ZoneOmbre>();
            }
        }

        // Zone plongée dans le noir quand la lumière est coupée. Le même cube assombrit l'image et cache Elias.
        static GameObject Noir(string nom, float x1, float z1, float x2, float z2)
        {
            const float marge = 0.1f; // jusqu'à la surface des murs
            string chemin = Dossier + "/Materiaux/Obscurite.mat";
            var mat = AssetDatabase.LoadAssetAtPath<Material>(chemin);
            if (mat == null) AssetDatabase.CreateAsset(mat = new Material(Shader.Find("Belhorizon/Obscurite")), chemin);
            mat.SetColor("_Couleur", new Color(0.01f, 0.02f, 0.07f, 0.88f));
            EditorUtility.SetDirty(mat);
            float gauche = x1 > 0 ? x1 : -marge;
            var noir = Piece(nom, null, new Vector3((gauche + x2 + marge) / 2, HauteurMur / 2, (z1 + z2) / 2),
                new Vector3(x2 + marge - gauche, HauteurMur + 0.4f, z2 - z1 + 2 * marge), mat);
            noir.GetComponent<Renderer>().shadowCastingMode = ShadowCastingMode.Off;
            noir.AddComponent<ZoneOmbre>();
            noir.SetActive(false);
            return noir;
        }

        static Garde Garde(VisibiliteElias elias, params Vector2[] points)
        {
            var garde = new GameObject("Garde");
            garde.transform.SetPositionAndRotation(new Vector3(points[0].x, 0, points[0].y), Quaternion.LookRotation(new Vector3(points[1].x - points[0].x, 0, points[1].y - points[0].y)));
            var corps = garde.AddComponent<CapsuleCollider>();
            corps.radius = 0.3f;
            corps.height = 1.8f;
            corps.center = Vector3.up * 0.9f;
            garde.AddComponent<Rigidbody>().isKinematic = true;

            // Silhouette à casquette. La visière montre où il regarde.
            var fonce = Gris("GrisFonce", 0.25f);
            var clair = Gris("GrisClair", 0.72f);
            Piece("Corps", garde.transform, new Vector3(0, 0.72f, 0), new Vector3(0.5f, 1.44f, 0.32f), fonce);
            // Tout ce qui tourne avec la tête, autour du cou.
            const float cou = 1.45f;
            var tete = new GameObject("Cou").transform;
            tete.SetParent(garde.transform, false);
            tete.localPosition = Vector3.up * cou;
            Piece("Tête", tete, new Vector3(0, 1.59f - cou, 0), new Vector3(0.28f, 0.3f, 0.28f), clair);
            Piece("Casquette", tete, new Vector3(0, 1.77f - cou, 0), new Vector3(0.32f, 0.08f, 0.32f), fonce);
            Piece("Visière", tete, new Vector3(0, 1.745f - cou, 0.24f), new Vector3(0.3f, 0.03f, 0.18f), fonce);

            var script = garde.AddComponent<Garde>();
            var so = new SerializedObject(script);
            var ronde = so.FindProperty("ronde");
            ronde.arraySize = points.Length;
            for (int i = 0; i < points.Length; i++) ronde.GetArrayElementAtIndex(i).vector2Value = points[i];
            so.FindProperty("elias").objectReferenceValue = elias;
            so.ApplyModifiedPropertiesWithoutUndo();

            Vision(script, "Vision du garde, aide de test", 2.05f);
            return script;
        }

        // Les deux directions : rotation Y dans Unity.
        static CameraSurveillance Surveillance(VisibiliteElias elias, string id, Vector2 place, float directionA, float directionB, float portee)
        {
            // L'objet est au sol, comme le garde : la hauteur de l'œil est un réglage de la vision.
            const float hauteur = 2.6f;
            var camera = new GameObject("Caméra " + id);
            camera.transform.SetPositionAndRotation(new Vector3(place.x, 0, place.y), Quaternion.Euler(0, directionA, 0));

            var fonce = Gris("GrisFonce", 0.25f);
            var clair = Gris("GrisClair", 0.72f);
            var tete = new GameObject("Tête").transform;
            tete.SetParent(camera.transform, false);
            tete.localPosition = Vector3.up * hauteur;
            tete.localRotation = Quaternion.Euler(20, 0, 0);
            Piece("Boîtier", tete, Vector3.zero, new Vector3(0.18f, 0.16f, 0.34f), clair);
            Piece("Objectif", tete, new Vector3(0, 0, 0.2f), new Vector3(0.1f, 0.1f, 0.08f), fonce);
            Piece("Support", camera.transform, new Vector3(0, hauteur + 0.2f, 0), new Vector3(0.05f, 0.3f, 0.05f), fonce);

            var script = camera.AddComponent<CameraSurveillance>();
            var so = new SerializedObject(script);
            so.FindProperty("directionA").floatValue = directionA;
            so.FindProperty("directionB").floatValue = directionB;
            so.FindProperty("portee").floatValue = portee;
            so.FindProperty("ouverture").floatValue = 40;
            so.FindProperty("hauteurYeux").floatValue = hauteur;
            so.FindProperty("elias").objectReferenceValue = elias;
            so.ApplyModifiedPropertiesWithoutUndo();

            Vision(script, "Vision de " + id, 3.05f);
            return script;
        }

        // Cône au sol, et « ! » à la hauteur donnée quand Elias est vu.
        static void Vision(Observateur observateur, string nom, float hauteurSigne)
        {
            var alerte = Transparent("VisionAlerte", new Color(1f, 0.44f, 0.38f, 0.45f));
            var signe = new GameObject("Signe, vu");
            signe.transform.SetParent(observateur.transform, false);
            Piece("Point", signe.transform, new Vector3(0, hauteurSigne, 0), new Vector3(0.09f, 0.09f, 0.09f), alerte);
            Piece("Barre", signe.transform, new Vector3(0, hauteurSigne + 0.25f, 0), new Vector3(0.09f, 0.3f, 0.09f), alerte);
            signe.SetActive(false);

            var vision = new GameObject(nom);
            vision.transform.position = Vector3.up * 0.02f;
            var affichage = new SerializedObject(vision.AddComponent<AffichageVision>());
            affichage.FindProperty("observateur").objectReferenceValue = observateur;
            affichage.FindProperty("signe").objectReferenceValue = signe;
            affichage.FindProperty("normal").objectReferenceValue = Transparent("VisionNormale", new Color(0.93f, 0.95f, 1f, 0.22f));
            affichage.FindProperty("alerte").objectReferenceValue = alerte;
            affichage.ApplyModifiedPropertiesWithoutUndo();
            vision.GetComponent<Renderer>().shadowCastingMode = ShadowCastingMode.Off;
        }

        // Cube décoratif, sans collision.
        static GameObject Piece(string nom, Transform parent, Vector3 centre, Vector3 taille, Material mat)
        {
            var cube = GameObject.CreatePrimitive(PrimitiveType.Cube);
            Object.DestroyImmediate(cube.GetComponent<Collider>());
            cube.name = nom;
            cube.transform.SetParent(parent, false);
            cube.transform.localPosition = centre;
            cube.transform.localScale = taille;
            cube.GetComponent<Renderer>().sharedMaterial = mat;
            return cube;
        }

        static Material Transparent(string nom, Color couleur)
        {
            string chemin = Dossier + "/Materiaux/" + nom + ".mat";
            var mat = AssetDatabase.LoadAssetAtPath<Material>(chemin);
            if (mat == null)
            {
                mat = new Material(Shader.Find("Universal Render Pipeline/Unlit"));
                AssetDatabase.CreateAsset(mat, chemin);
            }
            mat.SetFloat("_Surface", 1);
            mat.SetFloat("_Blend", 0);
            mat.SetFloat("_Cull", (float)CullMode.Off);
            mat.SetColor("_BaseColor", couleur);
            BaseShaderGUI.SetupMaterialBlendMode(mat);
            EditorUtility.SetDirty(mat);
            return mat;
        }

        static InputActionReference Commande(string nom) =>
            AssetDatabase.LoadAllAssetsAtPath(CheminCommandes).OfType<InputActionReference>()
                .First(r => r.action.name == nom && r.action.actionMap.name == "Elias");

        static Material Gris(string nom, float valeur)
        {
            var mat = Materiau(nom);
            mat.SetColor("_BaseColor", new Color(valeur, valeur, valeur));
            EditorUtility.SetDirty(mat);
            return mat;
        }

        // Un carreau = 1 m, comme sur le plan 2D.
        static Material Damier(string nom, float largeur, float longueur, Vector2 decalage)
        {
            string chemin = Dossier + "/Materiaux/Damier.asset";
            var texture = AssetDatabase.LoadAssetAtPath<Texture2D>(chemin);
            if (texture == null)
            {
                texture = new Texture2D(2, 2, TextureFormat.RGBA32, false) { filterMode = FilterMode.Point, wrapMode = TextureWrapMode.Repeat };
                Color a = new(0.36f, 0.36f, 0.36f), b = new(0.42f, 0.42f, 0.42f);
                texture.SetPixels(new[] { a, b, b, a });
                texture.Apply();
                AssetDatabase.CreateAsset(texture, chemin);
            }
            var mat = Materiau(nom);
            mat.SetTexture("_BaseMap", texture);
            mat.SetTextureScale("_BaseMap", new Vector2(largeur / 2, longueur / 2));
            mat.SetTextureOffset("_BaseMap", decalage);
            EditorUtility.SetDirty(mat);
            return mat;
        }

        static Material Materiau(string nom)
        {
            string chemin = Dossier + "/Materiaux/" + nom + ".mat";
            var mat = AssetDatabase.LoadAssetAtPath<Material>(chemin);
            if (mat == null)
            {
                mat = new Material(Shader.Find("Universal Render Pipeline/Lit"));
                AssetDatabase.CreateAsset(mat, chemin);
            }
            mat.SetFloat("_Smoothness", 0.1f);
            return mat;
        }
    }
}
