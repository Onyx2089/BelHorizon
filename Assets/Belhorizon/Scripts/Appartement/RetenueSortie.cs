using UnityEngine;

namespace Belhorizon
{
    /// <summary>Tant que l'enquête n'est pas finie, Elias refuse de passer la porte de l'immeuble, même ouverte, et dit pourquoi.</summary>
    [RequireComponent(typeof(Collider))]
    public class RetenueSortie : MonoBehaviour
    {
        [SerializeField] Transform elias;
        [SerializeField] TableauEnquete tableau;
        [SerializeField] PorteCode porte;
        [SerializeField] Pensee pensee;
        [Tooltip("Distance à la porte ouverte où il y pense, en mètres.")]
        [SerializeField, Min(0)] float proche = 2.5f;

        /// <summary>Le retient encore, même avec le tableau complet.</summary>
        public bool Retient { get; set; }

        Collider mur;
        bool avant;

        void Awake() => mur = GetComponent<Collider>();

        void Update()
        {
            mur.enabled = Retient || !tableau.Complet;
            bool retenu = mur.enabled && porte.Ouverte && Vector3.Distance(elias.position, transform.position) < proche;
            if (retenu && !avant) pensee.Repenser();
            avant = retenu;
        }
    }
}
