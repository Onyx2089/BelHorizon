using UnityEngine;

namespace Belhorizon
{
    /// <summary>Endroit où le téléphone ne capte plus rien. Autour, le signal baisse peu à peu.</summary>
    public class ZoneSansSignal : ZoneAuSol
    {
        [Tooltip("Distance autour de la zone où le signal commence à baisser, en mètres.")]
        [SerializeField, Min(0.1f)] float bord = 2.5f;

        /// <summary>0 dans la zone, 1 quand on en est assez loin.</summary>
        public float Force(Vector3 position)
        {
            if (!MemeEtage(position)) return 1f;
            Vector3 local = transform.InverseTransformPoint(position), taille = transform.lossyScale;
            var ecart = new Vector2(Mathf.Max(0f, Mathf.Abs(local.x) - 0.5f) * taille.x, Mathf.Max(0f, Mathf.Abs(local.z) - 0.5f) * taille.z);
            return Mathf.Clamp01(ecart.magnitude / bord);
        }
    }
}
