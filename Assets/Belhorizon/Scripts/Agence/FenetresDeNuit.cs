using UnityEngine;

namespace Belhorizon
{
    /// <summary>Au loin, des fenêtres s'éteignent et se rallument : les habitants vont se coucher ou se lèvent.</summary>
    public class FenetresDeNuit : MonoBehaviour
    {
        [SerializeField] Renderer[] fenetres;
        [Tooltip("Temps entre deux changements, au plus court et au plus long, en secondes.")]
        [SerializeField] Vector2 attente = new Vector2(3, 9);
        [Tooltip("Part des fenêtres allumées, en moyenne.")]
        [SerializeField, Range(0, 1)] float allumees = 0.6f;

        float prochain;

        void Start() => prochain = Time.time + attente.x;

        void Update()
        {
            if (fenetres.Length == 0 || Time.time < prochain) return;
            prochain = Time.time + Random.Range(attente.x, attente.y);
            fenetres[Random.Range(0, fenetres.Length)].gameObject.SetActive(Random.value < allumees);
        }
    }
}
