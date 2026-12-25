using UnityEngine;

namespace Belhorizon
{
    /// <summary>Dit si Elias peut être vu depuis un point. Servira au garde et à la caméra.</summary>
    [RequireComponent(typeof(CharacterController))]
    public class VisibiliteElias : MonoBehaviour
    {
        [Tooltip("Partie du haut de la tête que l'on ignore, en mètres. Plus c'est grand, plus il est facile de se cacher.")]
        [SerializeField, Min(0)] float margeTete = 0.3f;

        /// <summary>Hauteur visée par les regards, pour une taille donnée.</summary>
        public float HauteurVisee(float taille) => taille - margeTete;

        CharacterController corps;
        ZoneOmbre[] zones;

        public ZoneOmbre[] ZonesOmbre => zones;

        public bool EstDansOmbre
        {
            get
            {
                foreach (var zone in zones)
                    if (zone.isActiveAndEnabled && zone.Contient(transform.position)) return true;
                return false;
            }
        }

        void Awake()
        {
            corps = GetComponent<CharacterController>();
            zones = FindObjectsByType<ZoneOmbre>(FindObjectsInactive.Include);
        }

        /// <param name="porteeOmbre">Distance maximale à laquelle on voit Elias quand il est dans l'ombre.</param>
        public bool EstVuDepuis(Vector3 oeil, Vector3 direction, float portee, float ouverture, float porteeOmbre)
        {
            Vector3 vers = transform.position - oeil;
            vers.y = 0f;
            direction.y = 0f;
            float distanceMax = EstDansOmbre ? Mathf.Min(portee, porteeOmbre) : portee;
            if (vers.magnitude > distanceMax || Vector3.Angle(direction, vers) > ouverture / 2f) return false;

            // La tête ou le buste suffit : un bureau cache Elias accroupi, pas Elias debout.
            return LigneDegagee(oeil);
        }

        /// <summary>Vrai si aucun mur ni meuble ne sépare ce point d'Elias.</summary>
        public bool LigneDegagee(Vector3 oeil) => LigneLibre(oeil, HauteurVisee(corps.height)) || LigneLibre(oeil, corps.height / 2f);

        bool LigneLibre(Vector3 oeil, float hauteur)
        {
            Vector3 point = transform.position + Vector3.up * hauteur;
            return !Physics.Linecast(oeil, point, out RaycastHit touche, Physics.DefaultRaycastLayers, QueryTriggerInteraction.Ignore)
                   || touche.collider == corps;
        }
    }
}
