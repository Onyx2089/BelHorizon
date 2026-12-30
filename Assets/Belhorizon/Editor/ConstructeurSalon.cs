using System.Collections.Generic;
using System.Globalization;
using System.IO;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.Universal;

namespace Belhorizon
{
    /// <summary>
    /// Apparence de l'appartement, pièce par pièce : objets créés dans Blender (dossier Blender), couleurs et lumière de nuit.
    /// Les cubes gris validés restent en place, invisibles, pour les collisions.
    /// </summary>
    public static partial class ConstructeurSalleDeTest
    {
        const string DossierModeles = Dossier + "/Modeles";

        // Modèle, place dans l'appartement, cubes gris remplacés.
        static readonly (string modele, float x, float y, float z, string[] cubes)[] ObjetsSalon =
        {
            ("Salon", 0, 0, 0, new string[0]),
            ("Ville", 0, 0, 0, new string[0]),
            ("VilleGalerie", 0, 0, 0, new string[0]),
            ("VilleGalerieEteinte", 0, 0, 0, new string[0]),
            ("Cable", 0, 0, 0, new string[0]),
            ("PrisesSalon", 0, 0, 0, new string[0]),
            ("Tapis", 6.3f, 0, 8.2f, new string[0]),
            ("TableObjets", 6.6f, 0.45f, 8.2f, new string[0]),
            ("BureauObjets", 6.5f, 0.75f, 11.35f, new string[0]),
            ("Canape", 5.05f, 0, 8.35f, new[] { "Canapé", "Dossier du canapé" }),
            ("TableBasse", 6.6f, 0, 8.2f, new[] { "Table basse" }),
            ("BureauMoka", 6.5f, 0, 11.35f, new[] { "Bureau de Moka" }),
            ("Moka", 6.25f, 0.75f, 11.4f, new[] { "Moka" }),
            ("MokaVoyant", 6.54f, 1.125f, 11.4f, new string[0]),
            ("Chaise", 6.18f, 0, 10.44f, new[] { "Chaise de Moka" }),
            ("Telephone", 7.125f, 0.75f, 11.375f, new[] { "Téléphone" }),
            ("PriseReseau", 8.615f, 0, 11.55f, new[] { "Prise réseau" }),
            ("Radio", 6.35f, 0.45f, 8.05f, new[] { "Radio" }),
            ("Lampe", 4.425f, 0, 5.825f, new[] { "Lampe" }),
            ("Plante", 4.5f, 0, 11.5f, new[] { "Plante" }),
            ("PorteElias", 4, 0, 6.5f, new[] { "Porte d'Elias" }),
            ("PorteHelene", 9, 0, 9.9f, new[] { "Porte d'Hélène" }),
            ("CadenasFerme", 4, 0, 6.5f, new string[0]),
            ("CadenasOuvert", 4, 0, 6.5f, new string[0]),
            ("MurEnquete", 8.775f, 0, 7.1f, new[] { "Mur d'enquête" }),
        };

        static readonly (string modele, float x, float y, float z, string[] cubes)[] ObjetsEntree =
        {
            ("Entree", 0, 0, 0, new string[0]),
            ("EntreeObjets", 0, 0, 0, new string[0]),
            ("PorteEntree", 6.55f, 0, 3.165f, new[] { "Porte d'entrée" }),
            ("Applique", 4.75f, 1.85f, 5.292f, new string[0]),
            ("DressingObjets", 8.1f, 0, 3.425f, new string[0]),
            ("Penderie", 8.1f, 0, 3.425f, new[] { "Penderie, côté gauche", "Penderie, côté droit", "Penderie, dessus" }),
            ("FondPenderie", 8.1f, 0, 3.07f, new[] { "Penderie, fond" }),
            ("MeubleEntree", 4.425f, 0, 3.325f, new[] { "Meuble de l'entrée" }),
            ("Interphone", 4.425f, 1.4f, 3.108f, new[] { "Interphone" }),
        };

        static void HabillerSalon(Transform racine, Transform meubles, Dictionary<string, Material> couleurs)
        {
            var parent = Piece("Salon, objets", racine, meubles, ObjetsSalon, couleurs);
            Ampoule("Lumière de la lampe", parent, new Vector3(4.425f, 0.45f, 5.825f), new Color32(0xff, 0xb0, 0x68, 255), 3.6f, 8, LightShadows.Soft);
            // Rebond de la lampe sur les murs, pour lire toute la pièce.
            Ampoule("Rebond de la lampe", parent, new Vector3(5.9f, 1.9f, 7.4f), new Color32(0xff, 0xb8, 0x80, 255), 1.1f, 7, LightShadows.None);
            Ampoule("Lueur de Moka", parent, new Vector3(6.18f, 1.2f, 10.65f), new Color32(0xff, 0x86, 0x3a, 255), 0.4f, 3.5f, LightShadows.None);
            Ampoule("Lueur de la radio", parent, new Vector3(6.49f, 0.6f, 7.78f), new Color32(0xff, 0xb8, 0x60, 255), 0.12f, 1.2f, LightShadows.None);
        }

        const int Vetements = 8;

        static void HabillerEntree(Transform racine, Transform meubles, Dictionary<string, Material> couleurs)
        {
            var parent = Piece("Entrée, objets", racine, meubles, ObjetsEntree, couleurs);
            // Vêtements en biais au milieu de la tringle : ils cachent le fond.
            for (int i = 0; i < Vetements; i++)
            {
                var vetement = Modele("Vetement" + (i + 1), parent, new Vector3(8.5375f - 0.125f * i, 2.02f, 3.425f), couleurs).transform;
                vetement.localRotation = Quaternion.Euler(0, 36 - 4 * Mathf.Sin(i * 2.3f), 0) * vetement.localRotation;
            }
            Ampoule("Lumière de l'applique", parent, new Vector3(4.75f, 1.95f, 5.12f), new Color32(0xff, 0xb4, 0x70, 255), 1.6f, 6, LightShadows.Soft);
            Ampoule("Rebond de l'applique", parent, new Vector3(6.6f, 1.9f, 4.3f), new Color32(0xff, 0xba, 0x84, 255), 0.7f, 3.2f, LightShadows.None);
        }

        static Transform Piece(string nom, Transform racine, Transform meubles, (string modele, float x, float y, float z, string[] cubes)[] objets, Dictionary<string, Material> couleurs)
        {
            var parent = new GameObject(nom).transform;
            parent.SetParent(racine, false);
            foreach (var o in objets)
            {
                var objet = Modele(o.modele, parent, new Vector3(o.x, o.y, o.z), couleurs);
                // L'abat-jour et la ville ne doivent pas bloquer la lumière.
                if (o.modele is "Lampe" or "Applique" or "Ville" or "VilleGalerie" or "VilleGalerieEteinte" or "SuspensionCuisine" or "SuspensionAtelier" or "HeleneObjets" or "RezLampeCouloir" or "RezLampeVelos" or "RezLampePoubelles" or "RezLampeLocal" or "AgenceLampes" or "AgenceSol" or "AgenceMurs" or "RueFacade" or "RueToit" or "RueSol" or "RueImmeubles") objet.GetComponentInChildren<MeshRenderer>().shadowCastingMode = ShadowCastingMode.Off;
                foreach (string cube in o.cubes)
                {
                    Invisible(meubles.Find(cube));
                }
            }
            return parent;
        }

        // Le cube ne garde que sa collision.
        static void Invisible(Transform cube)
        {
            Object.DestroyImmediate(cube.GetComponent<MeshRenderer>());
            Object.DestroyImmediate(cube.GetComponent<MeshFilter>());
        }

        static void Ampoule(string nom, Transform parent, Vector3 place, Color couleur, float force, float portee, LightShadows ombres)
        {
            var lumiere = new GameObject(nom).AddComponent<Light>();
            lumiere.transform.SetParent(parent, false);
            lumiere.transform.localPosition = place;
            lumiere.type = LightType.Point;
            lumiere.color = couleur;
            lumiere.intensity = force;
            lumiere.range = portee;
            lumiere.shadows = ombres;
            // Ombres de taille moyenne : celles de toutes les pièces tiennent ensemble dans la même image.
            var reglages = new SerializedObject(lumiere.GetUniversalAdditionalLightData());
            reglages.FindProperty("m_AdditionalLightsShadowResolutionTier").intValue = UniversalAdditionalLightData.AdditionalLightsShadowResolutionTierMedium;
            reglages.ApplyModifiedPropertiesWithoutUndo();
        }

        // Nuit bleutée. sens : vers où va la lune ; par défaut, elle entre par la fenêtre du salon.
        static void Nuit(Camera camera, float sens = 197)
        {
            var lune = new GameObject("Lune").AddComponent<Light>();
            lune.type = LightType.Directional;
            lune.color = new Color32(0x8f, 0xb4, 0xff, 255);
            lune.intensity = 0.55f;
            lune.shadows = LightShadows.Soft;
            lune.transform.rotation = Quaternion.Euler(34, sens, 0);
            RenderSettings.sun = lune;
            RenderSettings.skybox = null;
            RenderSettings.ambientMode = AmbientMode.Flat;
            RenderSettings.ambientLight = new Color(0.15f, 0.19f, 0.31f);

            string chemin = Dossier + "/Materiaux/AmbianceNuit.asset";
            var profil = AssetDatabase.LoadAssetAtPath<VolumeProfile>(chemin);
            if (profil == null)
            {
                profil = ScriptableObject.CreateInstance<VolumeProfile>();
                AssetDatabase.CreateAsset(profil, chemin);
                AssetDatabase.AddObjectToAsset(profil.Add<Bloom>(), profil);
                AssetDatabase.AddObjectToAsset(profil.Add<Tonemapping>(), profil);
                AssetDatabase.AddObjectToAsset(profil.Add<Vignette>(), profil);
            }
            if (profil.TryGet(out Bloom halo)) { halo.threshold.Override(0.95f); halo.intensity.Override(0.55f); halo.scatter.Override(0.6f); }
            if (profil.TryGet(out Tonemapping tons)) tons.mode.Override(TonemappingMode.Neutral);
            if (profil.TryGet(out Vignette bords)) { bords.intensity.Override(0.2f); bords.smoothness.Override(0.5f); }
            foreach (var reglage in profil.components) EditorUtility.SetDirty(reglage);
            EditorUtility.SetDirty(profil);

            var volume = new GameObject("Ambiance de nuit").AddComponent<Volume>();
            volume.isGlobal = true;
            volume.sharedProfile = profil;
            var image = camera.GetUniversalAdditionalCameraData();
            image.renderPostProcessing = true;
            image.antialiasing = AntialiasingMode.SubpixelMorphologicalAntiAliasing;
        }

        static Dictionary<string, Material> Couleurs()
        {
            string dossier = Dossier + "/Materiaux/Couleurs";
            Directory.CreateDirectory(dossier);
            AssetDatabase.Refresh();
            var liste = new Dictionary<string, Material>();
            foreach (string ligne in File.ReadAllLines(DossierModeles + "/couleurs.txt"))
            {
                if (ligne.StartsWith("#") || !ligne.Contains('=')) continue;
                string[] parts = ligne.Split('=', ';');
                string nom = parts[0].Trim(), chemin = dossier + "/" + nom + ".mat";
                ColorUtility.TryParseHtmlString(parts[1].Trim(), out Color couleur);
                float brillance = float.Parse(parts[2], CultureInfo.InvariantCulture), force = float.Parse(parts[3], CultureInfo.InvariantCulture);
                var mat = AssetDatabase.LoadAssetAtPath<Material>(chemin);
                if (mat == null)
                {
                    mat = new Material(Shader.Find("Universal Render Pipeline/Lit"));
                    AssetDatabase.CreateAsset(mat, chemin);
                }
                mat.SetColor("_BaseColor", couleur);
                mat.SetFloat("_Smoothness", brillance);
                mat.SetColor("_EmissionColor", couleur.linear * force);
                mat.globalIlluminationFlags = force > 0 ? MaterialGlobalIlluminationFlags.RealtimeDirectEmission : MaterialGlobalIlluminationFlags.EmissiveIsBlack;
                CoreUtils.SetKeyword(mat, "_EMISSION", force > 0);
                EditorUtility.SetDirty(mat);
                liste[nom] = mat;
            }
            return liste;
        }

        static GameObject Modele(string nom, Transform parent, Vector3 place, Dictionary<string, Material> couleurs, bool squelette = false)
        {
            string chemin = DossierModeles + "/" + nom + ".fbx", version = (squelette ? "squelette " : "") + "couleurs " + string.Join(",", couleurs.Keys);
            var import = (ModelImporter)AssetImporter.GetAtPath(chemin);
            if (import.userData != version)
            {
                import.animationType = squelette ? ModelImporterAnimationType.Generic : ModelImporterAnimationType.None;
                import.importAnimation = import.importCameras = import.importLights = import.importBlendShapes = false;
                import.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
                foreach (var c in couleurs) import.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material), c.Key), c.Value);
                import.userData = version;
                import.SaveAndReimport();
            }
            var objet = (GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>(chemin), parent);
            objet.name = nom;
            objet.transform.localPosition = place;
            objet.isStatic = true;
            return objet;
        }
    }
}
