using UnityEngine;

namespace Belhorizon
{
    /// <summary>Petite porte de meuble qu'Elias ouvre une fois pour toutes.</summary>
    public class PorteArmoire : Interactif
    {
        [Tooltip("Tourne autour de la charnière.")]
        [SerializeField] Transform battant;
        [Tooltip("Rotation pour s'ouvrir, en degrés.")]
        [SerializeField, Range(-180, 180)] float rotation = 105f;
        [SerializeField, Min(0.1f)] float duree = 0.7f;

        Quaternion fermee;
        float avancement;
        bool ouvre;

        public bool Ouverte => avancement >= 1f;

        protected override bool EnService => !ouvre;
        public override string Invite => "aide.ouvrir";
        public override void Utiliser() => ouvre = true;

        void Awake() => fermee = battant.localRotation;

        void Update()
        {
            if (!ouvre || Ouverte) return;
            avancement = Mathf.Min(1f, avancement + Time.deltaTime / duree);
            battant.localRotation = Quaternion.Euler(0f, rotation * Mathf.SmoothStep(0f, 1f, avancement), 0f) * fermee;
        }
    }
}
