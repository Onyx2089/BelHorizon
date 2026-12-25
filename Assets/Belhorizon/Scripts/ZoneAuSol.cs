using UnityEngine;

namespace Belhorizon
{
    /// <summary>Rectangle au sol. La taille est celle de l'objet (échelle X et Z).</summary>
    public abstract class ZoneAuSol : MonoBehaviour
    {
        public bool Contient(Vector3 position)
        {
            Vector3 local = transform.InverseTransformPoint(position);
            return Mathf.Abs(local.x) <= 0.5f && Mathf.Abs(local.z) <= 0.5f;
        }

        /// <summary>Où une ligne au sol entre dans la zone et en sort, en mètres. Faux si elle passe à côté.</summary>
        public bool Traverse(Vector3 depart, Vector3 direction, out float entree, out float sortie)
        {
            Vector3 p = transform.InverseTransformPoint(depart), d = transform.InverseTransformVector(direction);
            entree = 0f;
            sortie = float.MaxValue;
            return Bande(p.x, d.x, ref entree, ref sortie) && Bande(p.z, d.z, ref entree, ref sortie);
        }

        static bool Bande(float p, float d, ref float entree, ref float sortie)
        {
            if (Mathf.Abs(d) < 0.00001f) return Mathf.Abs(p) <= 0.5f;
            float a = (-0.5f - p) / d, b = (0.5f - p) / d;
            entree = Mathf.Max(entree, Mathf.Min(a, b));
            sortie = Mathf.Min(sortie, Mathf.Max(a, b));
            return entree < sortie;
        }
    }
}
