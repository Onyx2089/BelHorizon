using System.IO;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering.Universal;

namespace Belhorizon
{
    /// <summary>
    /// Galerie marchande, mission 2. Pour l'instant une simple visite de tout le rez-de-chaussée, ni garde, ni mission.
    /// L'étage n'est qu'une esquisse : on y monte par les deux colimaçons. Ce qui arrête Elias est calculé par Blender/galerie.py.
    /// </summary>
    public static partial class ConstructeurSalleDeTest
    {
        const string CheminGalerie = Dossier + "/Scenes/Galerie.unity";

        // Collisions des meubles : x1, z1, x2, z2, haut. Le bas est sous le point le plus bas du sol.
        static readonly (string nom, float x1, float z1, float x2, float z2, float haut)[] MeublesGalerie =
        {
            ("Comptoir", 0.45f, 2.78f, 1.56f, 4.42f, 0.85f),
            ("Caisses de fleurs", 2.45f, 2.5f, 4.75f, 3.48f, 0.8f),
            ("Banc", 4.15f, 4.48f, 6.25f, 5, 0.45f),
            ("Étagère", 5.45f, 0, 7.8f, 0.45f, 1.7f),
            ("Grande plante", 8.3f, 0.35f, 8.8f, 0.85f, 0.2f),
            ("Pots tombés", 8.2f, 4.05f, 9, 5, -0.4f),
            ("Kiosque", 10.4f, 7.3f, 13.6f, 9.7f, 1.7f),
            ("Ballons", 9.95f, 8.6f, 10.4f, 9.25f, 0),
            ("Bac, boutique", 6.1f, 5.25f, 6.67f, 5.75f, 0),
            ("Bac, café", 17.3f, 5.25f, 17.9f, 5.75f, 0),
            ("Bac, livraisons", 17.3f, 11.35f, 17.9f, 11.9f, 0),
            ("Bac, librairie", 13.35f, 11.35f, 13.85f, 11.9f, 0),
        };

        static readonly (string nom, float x1, float z1, float x2, float z2, float bas)[] MursGalerie =
        {
            ("Mur du bas", -0.2f, -0.2f, 9.2f, 0, -2),
            ("Mur de l'enseigne", -0.2f, 0, 0, 5.2f, -2),
            ("Boutique et hall, bas", 9, 0, 9.15f, 1.4f, -2),
            ("Boutique et hall, haut", 9, 2.6f, 9.15f, 5.1f, -2),
            ("Place, bas, gauche", 0, 5, 6.7f, 5.2f, -2),
            ("Place, bas, milieu", 8.1f, 5, 9.8f, 5.2f, -2),
            ("Place, bas, droite", 13.2f, 5, 15.4f, 5.2f, -2),
            ("Place, bas, bout", 16.8f, 5, 18, 5.2f, -2),
            ("Place, côté des jouets, bas", 5.85f, 5.1f, 6.05f, 7.9f, -2),
            ("Place, côté des jouets, haut", 5.85f, 9.3f, 6.05f, 12, -2),
            ("Place, côté technique, bas", 17.95f, 5, 18.15f, 9.2f, -2),
            ("Place, côté technique, haut", 17.95f, 10.4f, 18.15f, 12, -2),
            ("Place, fond, gauche", 5.85f, 11.95f, 8, 12.15f, -2),
            ("Place, fond, milieu", 9.4f, 11.95f, 14.6f, 12.15f, -2),
            ("Place, fond, droite", 16, 11.95f, 18.15f, 12.15f, -2),
        };

        // Unity n'offre que huit calques de lumière, le premier est pour Elias. Deux pièces éloignées peuvent partager le leur.
        const uint CalquePlace = 1 << 6, CalqueSol = 1 << 7;
        static readonly (string nom, uint calque)[] CalquesGalerie =
        {
            ("GalerieBoutique", 1 << 1), ("GalerieFleurs", 1 << 1), ("GalerieSolBoutique", 1 << 1), ("GalerieTechnique", 1 << 1),
            ("GalerieHall", 1 << 2), ("GalerieLivraisons", 1 << 2), ("GalerieCafe", 1 << 3), ("GalerieLibrairie", 1 << 3),
            ("GalerieJouets", 1 << 4), ("GalerieEscalier2", 1 << 4), ("GalerieEscalier1", 1 << 5), ("GaleriePlace", CalquePlace), ("GalerieSol", CalqueSol),
        };
        static readonly (string nom, Rect zone, uint calques)[] ZonesGalerie =
        {
            ("Boutique", Rect.MinMaxRect(0, 0, 9.08f, 5.1f), 1 << 1), ("Hall", Rect.MinMaxRect(9.08f, 0, 14.08f, 5.1f), 1 << 2),
            ("Café", Rect.MinMaxRect(14.08f, 0, 19.08f, 5.1f), 1 << 3), ("Escalier 2", Rect.MinMaxRect(19.08f, 0, 24, 5), 1 << 4),
            ("Jouets", Rect.MinMaxRect(0, 5.1f, 5.95f, 12), 1 << 4), ("Place", Rect.MinMaxRect(5.95f, 5.1f, 18.05f, 12.05f), CalquePlace | CalqueSol),
            ("Local technique", Rect.MinMaxRect(18.05f, 5, 24, 12), 1 << 1), ("Escalier 1", Rect.MinMaxRect(0, 12, 5, 17), 1 << 5),
            ("Librairie", Rect.MinMaxRect(5, 12.05f, 13, 17), 1 << 3), ("Livraisons", Rect.MinMaxRect(13, 12.05f, 24, 17), 1 << 2),
        };

        [MenuItem("Belhorizon/Visiter la galerie")]
        public static void VisiterGalerie() => Jouer(CheminGalerie);

        public static void ConstruireGalerie()
        {
            Directory.CreateDirectory(Dossier + "/Scenes");
            AssetDatabase.Refresh();
            var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
            var couleurs = Couleurs();
            var decor = new GameObject("Galerie, objets").transform;
            foreach (var (nom, calque) in CalquesGalerie)
                foreach (var rendu in Modele(nom, decor, Vector3.zero, couleurs).GetComponentsInChildren<Renderer>()) rendu.renderingLayerMask = calque;
            // Sol penché, meubles, rampes des colimaçons, étage : une forme invisible, à part du décor.
            foreach (var forme in Modele("GalerieMarche", decor, Vector3.zero, couleurs).GetComponentsInChildren<MeshFilter>())
            {
                forme.gameObject.AddComponent<MeshCollider>().sharedMesh = forme.sharedMesh;
                Object.DestroyImmediate(forme.GetComponent<MeshRenderer>());
            }

            var collisions = new GameObject("Collisions").transform;
            void Bloc(string nom, float x1, float z1, float x2, float z2, float bas, float haut)
            {
                var boite = new GameObject(nom) { isStatic = true }.AddComponent<BoxCollider>();
                boite.transform.SetParent(collisions, false);
                boite.transform.localPosition = new Vector3((x1 + x2) / 2, (bas + haut) / 2, (z1 + z2) / 2);
                boite.size = new Vector3(x2 - x1, haut - bas, z2 - z1);
            }
            foreach (var m in MeublesGalerie) Bloc(m.nom, m.x1, m.z1, m.x2, m.z2, -2, m.haut);
            foreach (var m in MursGalerie) Bloc(m.nom, m.x1, m.z1, m.x2, m.z2, m.bas, 2.7f);

            // Il part du fond, le côté haut, tourné vers le kiosque.
            var elias = Elias(new Vector3(1.9f, 0.05f, 1.3f));
            elias.transform.rotation = Quaternion.LookRotation(new Vector3(5.6f, 0, 3.2f));
            Nuit(elias.GetComponentInChildren<Camera>());
            // La lune passe par la verrière, assez haut pour toucher le sol de la place.
            RenderSettings.sun.transform.rotation = Quaternion.Euler(66, 51, 0);
            RenderSettings.ambientLight = new Color(0.22f, 0.22f, 0.3f);

            var lampes = new GameObject("Lampes").transform;
            Color chaud = new Color32(0xff, 0xc2, 0x80, 255), froid = new Color32(0xb4, 0xd0, 0xff, 255);
            Ampoule("Lampe du comptoir", lampes, new Vector3(1.2f, 1.8f, 2.9f), chaud, 2.2f, 7, LightShadows.Soft);
            Ampoule("Lampe du milieu", lampes, new Vector3(4.4f, 1.8f, 1.9f), chaud, 2.2f, 7, LightShadows.Soft);
            Ampoule("Lampe du passage", lampes, new Vector3(7.4f, 1.65f, 3), chaud, 2.4f, 7, LightShadows.Soft);
            Ampoule("Rebond des lampes", lampes, new Vector3(4.5f, 2.2f, 2), chaud, 0.9f, 8, LightShadows.None);
            Ampoule("Place, lanterne du kiosque", lampes, new Vector3(12, 4.35f, 8.5f), chaud, 8, 11, LightShadows.Soft);
            // Lanternes des murs. Celles du bas ont une ombre : sinon elles éclairent la boutique à travers le mur.
            foreach (float x in new[] { 9.6f, 14.4f })
            {
                Ampoule("Place, lanterne du bas", lampes, new Vector3(x, 1.45f, 5.77f), chaud, 2.6f, 5.5f, LightShadows.Soft);
                Ampoule("Place, lanterne du fond", lampes, new Vector3(x, 1.45f, 11.38f), chaud, 2.6f, 5.5f, LightShadows.None);
            }
            foreach (var (x, z) in new[] { (6.62f, 6), (6.62f, 11.2f), (17.38f, 7.2f), (17.38f, 11.2f) })
                Ampoule("Place, lanterne du côté", lampes, new Vector3(x, 1.9f, z), chaud, 2.2f, 5, LightShadows.None);
            // Les autres pièces : une lampe à ombre par pièce, sinon elle éclaire la voisine à travers le mur.
            foreach (var (nom, x, y, z, force) in new[]
            {
                ("Hall", 11.57f, 1.55f, 2.05f, 3f), ("Café, salle", 16.3f, 1.7f, 3.3f, 2.6f), ("Café, comptoir", 17, 1.9f, 1.2f, 1.6f),
                ("Jouets, entrée", 4.3f, 1.75f, 9.1f, 2.4f), ("Jouets, fond", 2, 1.75f, 8.2f, 2.4f),
                ("Librairie, gauche", 7, 1.75f, 14.6f, 2.6f), ("Librairie, droite", 10.8f, 1.75f, 14.4f, 2.6f),
                ("Livraisons, gauche", 15.3f, 1.75f, 14.6f, 2.8f), ("Livraisons, milieu", 18.7f, 1.75f, 14.5f, 2.8f), ("Livraisons, droite", 22, 1.75f, 14.5f, 2.8f),
                ("Local technique, fond", 19.9f, 1.75f, 9.8f, 2.4f), ("Local technique, entrée", 21.6f, 1.75f, 7, 2.4f),
                ("Escalier 2", 22.5f, 1.7f, 3.6f, 3f), ("Escalier 1", 3.5f, 1.7f, 13.4f, 3f), ("Escalier 2, haut", 20.35f, 3.7f, 0.6f, 2f), ("Escalier 1, haut", 1.35f, 3.7f, 16.4f, 2f),
            }) Ampoule(nom, lampes, new Vector3(x, y, z), chaud, force, 6.5f, LightShadows.Soft);
            Ampoule("Place, ciel", lampes, new Vector3(12, 5.2f, 8.5f), froid, 2, 12, LightShadows.None);

            // Chaque lampe n'éclaire que sa pièce, et Elias. Sans ça, il faudrait une ombre à chacune pour arrêter sa lumière aux murs.
            void Limiter(Light lampe, uint calques)
            {
                var reglages = lampe.GetUniversalAdditionalLightData();
                reglages.renderingLayers = calques;
                lampe.renderingLayerMask = (int)calques;
                EditorUtility.SetDirty(reglages);
            }
            Limiter(RenderSettings.sun, uint.MaxValue);
            var ombres = new System.Collections.Generic.Dictionary<string, System.Collections.Generic.List<Light>>();
            foreach (var lampe in lampes.GetComponentsInChildren<Light>())
            {
                var p = lampe.transform.position;
                var piece = System.Array.Find(ZonesGalerie, z => z.zone.Contains(new Vector2(p.x, p.z)));
                bool etage = p.y > 3 && piece.nom.StartsWith("Escalier");
                Limiter(lampe, 1 | piece.calques | (etage ? CalquePlace : 0));
                if (lampe.shadows == LightShadows.None) continue;
                if (!ombres.TryGetValue(piece.nom, out var liste)) ombres[piece.nom] = liste = new();
                liste.Add(lampe);
            }
            lampes.gameObject.AddComponent<OmbresParPiece>().pieces = System.Array.ConvertAll(System.Array.FindAll(ZonesGalerie, z => ombres.ContainsKey(z.nom)),
                z => new OmbresParPiece.Piece { nom = z.nom, zone = z.zone, lampes = ombres[z.nom].ToArray() });

            EditorSceneManager.SaveScene(scene, CheminGalerie);
            AssetDatabase.SaveAssets();
            Debug.Log("Galerie construite : " + CheminGalerie);
        }
    }
}
