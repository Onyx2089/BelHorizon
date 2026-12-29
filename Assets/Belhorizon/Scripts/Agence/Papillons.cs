using UnityEngine;

namespace Belhorizon
{
    /// <summary>Petits papillons de nuit qui tournent sous une lampe. Seulement pour l'image.</summary>
    public class Papillons : MonoBehaviour
    {
        [Tooltip("Chaque papillon : deux enfants, l'aile gauche et l'aile droite.")]
        [SerializeField] Transform[] papillons;
        [Tooltip("Distance à la lampe, en mètres.")]
        [SerializeField, Min(0)] float rayon = 0.45f;
        [Tooltip("Vitesse du vol.")]
        [SerializeField, Min(0)] float vitesse = 1.4f;
        [Tooltip("Battements d'ailes par seconde.")]
        [SerializeField, Min(0)] float battements = 7;

        void Update()
        {
            for (int i = 0; i < papillons.Length; i++)
            {
                float t = Time.time * vitesse * (0.8f + 0.13f * i) + i * 2.1f;
                Vector3 place = Place(t, i), suite = Place(t + 0.05f, i);
                papillons[i].localPosition = place;
                papillons[i].localRotation = Quaternion.LookRotation(suite - place);
                float aile = 50 * Mathf.Sin(Time.time * battements * 2 * Mathf.PI + i);
                papillons[i].GetChild(0).localRotation = Quaternion.Euler(0, 0, -aile);
                papillons[i].GetChild(1).localRotation = Quaternion.Euler(0, 0, aile);
            }
        }

        // Un vol irrégulier, jamais tout à fait le même tour.
        Vector3 Place(float t, int i) => rayon * new Vector3(
            Mathf.Cos(t) + 0.4f * Mathf.Sin(2.7f * t + i),
            0.55f * Mathf.Sin(1.3f * t + 2 * i) + 0.25f * Mathf.Sin(4.1f * t),
            Mathf.Sin(t) + 0.4f * Mathf.Cos(2.3f * t));
    }
}
