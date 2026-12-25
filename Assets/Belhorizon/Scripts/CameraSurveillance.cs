using UnityEngine;

namespace Belhorizon
{
    /// <summary>Caméra qui alterne entre deux directions. Angles : rotation Y dans Unity.</summary>
    public class CameraSurveillance : Observateur
    {
        [Header("Directions (degrés)")]
        [SerializeField] float directionA = 110f;
        [SerializeField] float directionB = 158f;

        [Header("Cycle (secondes)")]
        [SerializeField, Min(0)] float arretA = 4f;
        [SerializeField, Min(0)] float arretB = 4f;
        [Tooltip("Durée d'une rotation d'une direction à l'autre.")]
        [SerializeField, Min(0.1f)] float rotation = 2f;

        [Header("Quand elle voit Elias")]
        [Tooltip("Temps à voir Elias avant de prévenir le garde, en secondes.")]
        [SerializeField, Min(0.01f)] float delaiAppel = 1f;

        [Header("cam off, option de test")]
        [Tooltip("Durée d'arrêt, en secondes.")]
        [SerializeField, Min(0.1f)] float dureeArret = 10f;

        float temps, finArret;

        public float DureeArret => dureeArret;
        /// <summary>Secondes avant que la caméra se rallume. 0 : allumée.</summary>
        public float ArretRestant => Mathf.Max(0f, finArret - Time.time);
        public bool SansCourant { get => sansCourant; set { sansCourant = value; if (value) Certitude = 0f; } }
        bool sansCourant;
        public override bool EnService => ArretRestant <= 0f && !SansCourant;
        public void Eteindre() { finArret = Time.time + dureeArret; Certitude = 0f; }
        public void Allumer() => finArret = 0f;

        /// <summary>De 0 à 1. À 1, elle prévient le garde.</summary>
        public float Certitude { get; private set; }

        /// <summary>Oublie Elias et se rallume. Le cycle de la caméra continue.</summary>
        public void Reinitialiser()
        {
            Oublier();
            Certitude = 0f;
            Allumer();
        }

        void Start() => Orienter(directionA);

        protected override void Bouger()
        {
            Certitude = Mathf.Clamp01(Certitude + (VoitElias ? 1f : -1f) * Time.deltaTime / delaiAppel);
            temps = Mathf.Repeat(temps + Time.deltaTime, arretA + arretB + 2f * rotation);
            float versB = Mathf.Clamp01((temps - arretA) / rotation);
            float versA = Mathf.Clamp01((temps - arretA - rotation - arretB) / rotation);
            Orienter(Mathf.LerpAngle(directionA, directionB, versB - versA));
        }

        void Orienter(float angle) => transform.rotation = Quaternion.Euler(0f, angle, 0f);
    }
}
