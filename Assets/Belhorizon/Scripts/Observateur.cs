using System;
using UnityEngine;

namespace Belhorizon
{
    /// <summary>Ce que le garde et la caméra ont en commun : un champ de vision qui peut repérer Elias.</summary>
    public abstract class Observateur : MonoBehaviour
    {
        [Header("Vision")]
        [Tooltip("En mètres.")]
        [SerializeField, Min(0)] float portee = 7f;
        [Tooltip("Angle total, en degrés.")]
        [SerializeField, Range(1, 180)] float ouverture = 70f;
        [Tooltip("Distance à laquelle Elias est vu dans l'ombre, en mètres.")]
        [SerializeField, Min(0)] float porteeDansOmbre = 2f;
        [SerializeField, Min(0)] float hauteurYeux = 1.65f;

        [SerializeField] VisibiliteElias elias;

        public bool VoitElias { get; private set; }
        /// <summary>Prévient quand l'observateur commence (vrai) ou cesse (faux) de voir Elias.</summary>
        public event Action<bool> VisionChangee;

        public VisibiliteElias Elias => elias;
        public float Portee => portee;
        public float PorteeDansOmbre => porteeDansOmbre;
        /// <summary>Faux quand il ne regarde plus, par exemple une caméra coupée.</summary>
        public virtual bool EnService => true;
        public float Ouverture => ouverture;
        public Vector3 Yeux => transform.position + Vector3.up * hauteurYeux;

        /// <summary>Où il regarde. Pour un garde, sa tête peut tourner sans son corps.</summary>
        public virtual Vector3 Regard => transform.forward;

        /// <summary>Déplacement ou rotation de l'image en cours, avant de regarder.</summary>
        protected abstract void Bouger();

        void Update()
        {
            if (!EnService) { Oublier(); return; }
            Bouger();
            Signaler(elias.EstVuDepuis(Yeux, Regard, portee, ouverture, porteeDansOmbre));
        }

        /// <summary>Cesse de voir Elias, jusqu'à la prochaine image.</summary>
        protected void Oublier() => Signaler(false);

        void Signaler(bool vu)
        {
            if (vu == VoitElias) return;
            VoitElias = vu;
            VisionChangee?.Invoke(vu);
        }
    }
}
