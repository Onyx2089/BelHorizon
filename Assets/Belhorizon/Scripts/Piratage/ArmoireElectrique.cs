using UnityEngine;

namespace Belhorizon
{
    /// <summary>
    /// Coupe les lumières et les caméras un moment. Sur place seulement, avec un badge de technicien.
    /// Un garde vient toujours vérifier. Les portes à code gardent leur verrou.
    /// </summary>
    public class ArmoireElectrique : MonoBehaviour
    {
        [Tooltip("Durée de la coupure, en secondes.")]
        [SerializeField, Min(0.1f)] float duree = 30f;
        [Tooltip("Distance maximale pour passer le badge, en mètres.")]
        [SerializeField, Min(0)] float distanceBadge = 1.6f;
        [Tooltip("Où le garde vient vérifier (X, Z).")]
        [SerializeField] Vector2 endroit;
        [Tooltip("Zone sombre qui couvre toute la salle, active seulement pendant la coupure.")]
        [SerializeField] GameObject noir;
        [SerializeField] Eclairage[] eclairages;
        [SerializeField] CameraSurveillance[] cameras;
        [Tooltip("Portes à code qui passent sur batterie : verrouillées, commandées par leur clavier.")]
        [SerializeField] PorteCode[] portes;
        [SerializeField] Alerte alerte;

        float fin;

        public float Duree => duree;
        public float DistanceBadge => distanceBadge;
        /// <summary>Secondes avant que le courant revienne. 0 : tout marche.</summary>
        public float Restante => Mathf.Max(0f, fin - Time.time);

        public void Couper()
        {
            fin = Time.time + duree;
            Update();
            alerte.Appeler(new Vector3(endroit.x, 0f, endroit.y), "coupure", true);
        }

        public void Retablir() { fin = 0f; Update(); }

        void Update()
        {
            bool coupe = Restante > 0f;
            noir.SetActive(coupe);
            foreach (var eclairage in eclairages) eclairage.SansCourant = coupe;
            foreach (var camera in cameras) camera.SansCourant = coupe;
            foreach (var porte in portes) porte.SansCourant = coupe;
        }
    }
}
