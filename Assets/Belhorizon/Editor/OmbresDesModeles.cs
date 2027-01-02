using System.Collections.Generic;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;

namespace Belhorizon
{
    /// <summary>
    /// Une ombre n'a pas de couleur. Chaque pièce de la galerie reçoit une copie sans couleurs, qui ne sert qu'aux ombres.
    /// Sans elle, Unity redessine la pièce couleur par couleur, pour chaque direction de chaque lampe : le niveau rame.
    /// </summary>
    class OmbresDesModeles : AssetPostprocessor
    {
        const string Nom = "Ombre";
        const float Carre = 2;

        /// <summary>Les coins au même endroit n'en font plus qu'un : les facettes ne comptent pas pour une ombre.</summary>
        class Morceau
        {
            readonly Dictionary<Vector3, int> coins = new();
            readonly List<Vector3> points = new(), normales = new();
            readonly List<int> faces = new();

            public void Ajouter(Vector3 point, Vector3 normale)
            {
                if (!coins.TryGetValue(point, out int n)) { coins[point] = n = points.Count; points.Add(point); normales.Add(Vector3.zero); }
                normales[n] += normale;
                faces.Add(n);
            }

            public Mesh Forme(string nom)
            {
                for (int i = 0; i < normales.Count; i++) normales[i] = normales[i].normalized;
                var forme = new Mesh { name = nom, indexFormat = points.Count > 65000 ? IndexFormat.UInt32 : IndexFormat.UInt16 };
                forme.SetVertices(points);
                forme.SetNormals(normales);
                forme.SetIndices(faces, MeshTopology.Triangles, 0);
                return forme;
            }
        }

        public override uint GetVersion() => 2;

        void OnPostprocessModel(GameObject modele)
        {
            if (!assetPath.Contains("/Modeles/Galerie") || assetPath.EndsWith("/GalerieMarche.fbx")) return;
            foreach (var decor in modele.GetComponentsInChildren<MeshRenderer>())
            {
                var forme = decor.GetComponent<MeshFilter>().sharedMesh;
                Vector3[] points = forme.vertices, normales = forme.normals;
                var morceaux = new Dictionary<Vector2Int, Morceau>();
                for (int i = 0; i < forme.subMeshCount; i++)
                {
                    int[] faces = forme.GetIndices(i);
                    for (int k = 0; k < faces.Length; k += 3)
                    {
                        // Découpé en carrés : une lampe ne redessine que ce qu'elle a devant elle.
                        Vector3 centre = decor.transform.TransformPoint((points[faces[k]] + points[faces[k + 1]] + points[faces[k + 2]]) / 3);
                        var carre = new Vector2Int(Mathf.FloorToInt(centre.x / Carre), Mathf.FloorToInt(centre.z / Carre));
                        if (!morceaux.TryGetValue(carre, out var morceau)) morceaux[carre] = morceau = new Morceau();
                        for (int j = 0; j < 3; j++) morceau.Ajouter(points[faces[k + j]], normales[faces[k + j]]);
                    }
                }
                foreach (var (carre, morceau) in morceaux)
                {
                    var seule = morceau.Forme($"{forme.name} {Nom} {carre.x} {carre.y}");
                    context.AddObjectToAsset(seule.name, seule);
                    var ombre = new GameObject($"{Nom} {carre.x} {carre.y}");
                    ombre.transform.SetParent(decor.transform, false);
                    ombre.AddComponent<MeshFilter>().sharedMesh = seule;
                    var rendu = ombre.AddComponent<MeshRenderer>();
                    rendu.sharedMaterial = decor.sharedMaterial;
                    rendu.shadowCastingMode = ShadowCastingMode.ShadowsOnly;
                }
                decor.shadowCastingMode = ShadowCastingMode.Off;
            }
        }
    }
}
