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
        [Tooltip("Temps du tour de clé, en secondes.")]
        [SerializeField, Min(0)] float dureeCle = 0.45f;
        [SerializeField, Range(0, 1)] float volume = 0.5f;

        AudioSource source;
        AudioClip serrure;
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
            serrure = Serrure();
            fermee = charniere.localRotation;
        }

        void OnDestroy() => Destroy(serrure);

        public override void Utiliser()
        {
            source.PlayOneShot(serrure, piratage.ACle ? volume : volume * 0.5f);
            if (piratage.ACle) Deverrouillee = true;
            else Essayee = true;
        }

        void Update()
        {
            if (!Deverrouillee || Ouverte) return;
            temps += Time.deltaTime;
            float avancement = Mathf.Clamp01((temps - dureeCle) / duree);
            charniere.localRotation = fermee * Quaternion.Euler(0f, rotation * Mathf.SmoothStep(0f, 1f, avancement), 0f);
            if (avancement > 0.45f) collision.SetActive(false);
        }

        // Son provisoire, fabriqué ici : deux petits claquements de métal.
        static AudioClip Serrure()
        {
            const int frequence = 22050;
            var hasard = new System.Random(7);
            var donnees = new float[(int)(frequence * 0.4f)];
            for (int i = 0; i < donnees.Length; i++)
            {
                float t = (float)i / frequence, son = 0f;
                foreach (float debut in new[] { 0.01f, 0.2f })
                    if (t > debut) son += (Mathf.Sin(2f * Mathf.PI * 1900f * t) * 0.4f + ((float)hasard.NextDouble() - 0.5f)) * Mathf.Exp(-(t - debut) * 70f);
                donnees[i] = Mathf.Clamp(son * 0.8f, -1f, 1f);
            }
            var clip = AudioClip.Create("Serrure provisoire", donnees.Length, 1, frequence, false);
            clip.SetData(donnees, 0);
            return clip;
        }
    }
}
