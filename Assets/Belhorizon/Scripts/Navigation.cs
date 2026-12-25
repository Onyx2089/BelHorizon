using System.Collections.Generic;
using UnityEngine;
using UnityEngine.AI;

namespace Belhorizon
{
    /// <summary>Chemins au sol qui contournent les murs et les meubles. Calculés une fois, au chargement de la scène.</summary>
    public class Navigation : MonoBehaviour
    {
        [Tooltip("Place gardée autour des obstacles, en mètres.")]
        [SerializeField, Min(0.1f)] float rayon = 0.35f;

        // Écart accepté entre un point demandé et le sol libre le plus proche.
        const float Ecart = 1.5f;
        const int NonMarchable = 1;
        // Unity réserve les zones 0 à 2 et en permet 32 : une par porte à code, à partir de la 3.
        const int PremierePorte = 3, ZonesMax = 32;

        readonly List<PorteCode> portes = new();

        NavMeshData donnees;
        NavMeshDataInstance instance;

        void Start()
        {
            var sources = new List<NavMeshBuildSource>();
            Bounds zone = default;
            foreach (var obstacle in FindObjectsByType<BoxCollider>(FindObjectsInactive.Exclude))
            {
                if (obstacle.isTrigger) continue;
                Bounds bords = obstacle.bounds;
                if (sources.Count == 0) zone = bords; else zone.Encapsulate(bords);
                // Une porte à code n'est pas un mur : c'est un passage, permis ou non selon le moment.
                if (obstacle.TryGetComponent(out PorteCode porte) && PremierePorte + portes.Count < ZonesMax)
                {
                    Vector3 taille = Vector3.Scale(obstacle.size, obstacle.transform.lossyScale);
                    // Assez épais pour qu'un garde arrêté devant ne touche pas la porte.
                    if (taille.x < taille.z) taille.x += 2f * rayon; else taille.z += 2f * rayon;
                    taille.y += 1f; // doit dépasser sous le sol pour le marquer
                    sources.Add(new NavMeshBuildSource
                    {
                        shape = NavMeshBuildSourceShape.ModifierBox,
                        size = taille,
                        transform = Matrix4x4.TRS(bords.center, obstacle.transform.rotation, Vector3.one),
                        area = PremierePorte + portes.Count,
                    });
                    portes.Add(porte);
                    continue;
                }
                sources.Add(new NavMeshBuildSource
                {
                    shape = NavMeshBuildSourceShape.Box,
                    size = Vector3.Scale(obstacle.size, obstacle.transform.lossyScale),
                    transform = Matrix4x4.TRS(bords.center, obstacle.transform.rotation, Vector3.one),
                    // Seul le sol est marchable, pas le dessus des meubles.
                    area = bords.max.y < 0.05f ? 0 : NonMarchable,
                });
            }
            zone.Expand(1f);
            var reglages = NavMesh.GetSettingsByIndex(0);
            reglages.agentRadius = rayon;
            reglages.agentHeight = 1.8f;
            reglages.agentClimb = 0.05f;
            reglages.overrideVoxelSize = true;
            reglages.voxelSize = 0.07f;
            donnees = NavMeshBuilder.BuildNavMeshData(reglages, sources, zone, Vector3.zero, Quaternion.identity);
            instance = NavMesh.AddNavMeshData(donnees);
        }

        void OnDestroy()
        {
            instance.Remove();
            Destroy(donnees);
        }

        /// <summary>Zones où un garde placé ici peut marcher : il passe les portes ouvertes, et peut toujours ressortir.</summary>
        public int ZonesPermises(Vector3 garde)
        {
            int zones = NavMesh.AllAreas;
            for (int i = 0; i < portes.Count; i++)
                if (!portes[i].Praticable && !portes[i].EstDansLaSalle(garde)) zones &= ~(1 << (PremierePorte + i));
            return zones;
        }

        /// <summary>Remplit les étapes du chemin. S'il n'y a pas de passage, le chemin s'arrête au plus près.</summary>
        public void Chemin(Vector3 de, Vector3 a, int zones, NavMeshPath chemin, List<Vector3> etapes)
        {
            etapes.Clear();
            if (!NavMesh.SamplePosition(de, out var debut, Ecart, zones) || !NavMesh.SamplePosition(a, out var fin, Ecart, zones)) return;
            if (!NavMesh.CalculatePath(debut.position, fin.position, zones, chemin)) return;
            var coins = chemin.corners;
            for (int i = 1; i < coins.Length; i++) etapes.Add(new Vector3(coins[i].x, 0f, coins[i].z));
        }
    }
}
