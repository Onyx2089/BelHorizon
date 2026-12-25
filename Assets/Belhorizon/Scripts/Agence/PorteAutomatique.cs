using UnityEngine;

namespace Belhorizon
{
    /// <summary>Porte vitrée à deux battants : elle s'ouvre seule quand Elias approche, et se referme derrière lui.</summary>
    public class PorteAutomatique : MonoBehaviour
    {
        [SerializeField] Transform elias;
        [Tooltip("Battant qui glisse vers la gauche, puis celui qui glisse vers la droite.")]
        [SerializeField] Transform gauche;
        [SerializeField] Transform droite;
        [Tooltip("Distance à laquelle elle s'ouvre, en mètres.")]
        [SerializeField, Min(0.8f)] float distance = 2f;
        [Tooltip("De combien chaque battant glisse, en mètres.")]
        [SerializeField, Min(0)] float glissement = 0.78f;
        [Tooltip("Durée du mouvement, en secondes.")]
        [SerializeField, Min(0.01f)] float duree = 0.5f;

        /// <summary>De 0, fermée, à 1, grande ouverte.</summary>
        public float Ouverture { get; private set; }
        Vector3 placeGauche, placeDroite;

        void Awake() => (placeGauche, placeDroite) = (gauche.localPosition, droite.localPosition);

        void Update()
        {
            Vector3 vers = elias.position - transform.position;
            vers.y = 0f;
            float suivant = Mathf.MoveTowards(Ouverture, vers.magnitude <= distance ? 1f : 0f, Time.deltaTime / duree);
            if (suivant == Ouverture) return;
            Ouverture = suivant;
            Vector3 ecart = Vector3.right * (glissement * Mathf.SmoothStep(0f, 1f, Ouverture));
            gauche.localPosition = placeGauche - ecart;
            droite.localPosition = placeDroite + ecart;
        }
    }
}
