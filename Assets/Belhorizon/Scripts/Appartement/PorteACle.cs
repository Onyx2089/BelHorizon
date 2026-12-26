using UnityEngine;

namespace Belhorizon
{
    /// <summary>Porte d'entrée de l'appartement : fermée tant qu'Elias n'a pas la clé, puis ouverte pour de bon.</summary>
    [RequireComponent(typeof(AudioSource))]
    public class PorteACle : Interactif
    {
        [Tooltip("Tourne autour de la charnière. Sa rotation de départ est celle de la porte fermée.")]
        [SerializeField] Transform charniere;
        [SerializeField] GameObject collision;
        [Tooltip("Rotation pour s'ouvrir, en degrés.")]
        [SerializeField, Range(-180, 180)] float rotation = 180f;
        [Tooltip("Durée pour s'ouvrir, en secondes, après le tour de clé.")]
        [SerializeField, Min(0.1f)] float duree = 1.4f;
        [Tooltip("Temps du tour de clé, en secondes. La porte attend la fin du bruit des clés.")]
        [SerializeField, Min(0)] float dureeCle = 1.7f;
        [Tooltip("Joué quand la porte est encore fermée à clé.")]
        [SerializeField] AudioClip serrure;
        [SerializeField, Range(0, 1)] float volume = 0.5f;
        [Tooltip("Joué quand Elias tourne la clé.")]
        [SerializeField] AudioClip cles;
        [SerializeField, Range(0, 1)] float volumeCles = 1f;
        [Tooltip("Joué quand la porte commence à s'ouvrir, après le tour de clé.")]
        [SerializeField] AudioClip ouverture;
        [SerializeField, Range(0, 1)] float volumeOuverture = 0.8f;

        AudioSource source;
        Quaternion fermee;
        float temps;

        public bool Deverrouillee { get; private set; }
        public bool Ouverte => Deverrouillee && temps >= dureeCle + duree;
        /// <summary>Elias a essayé de l'ouvrir sans la clé.</summary>
        public bool Essayee { get; private set; }

        protected override bool EnService => !Deverrouillee;
        public override string Invite => piratage.ACle ? "aide.ouvrirCle" : Essayee ? "aide.fermeeCle" : "aide.ouvrir";

        void Awake()
        {
            source = GetComponent<AudioSource>();
            fermee = charniere.localRotation;
        }

        public override void Utiliser()
        {
            if (piratage.ACle)
            {
                Deverrouillee = true;
                if (cles) source.PlayOneShot(cles, volumeCles);
                return;
            }
            Essayee = true;
            if (serrure) source.PlayOneShot(serrure, volume);
        }

        void Update()
        {
            if (!Deverrouillee || Ouverte) return;
            bool attendait = temps <= 0f || temps < dureeCle;
            temps += Time.deltaTime;
            if (attendait && temps >= dureeCle && ouverture) source.PlayOneShot(ouverture, volumeOuverture);
            float avancement = Mathf.Clamp01((temps - dureeCle) / duree);
            charniere.localRotation = fermee * Quaternion.Euler(0f, rotation * Mathf.SmoothStep(0f, 1f, avancement), 0f);
            if (avancement > 0.45f) collision.SetActive(false);
        }
    }
}
