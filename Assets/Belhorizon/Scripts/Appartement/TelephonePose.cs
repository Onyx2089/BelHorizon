using UnityEngine;

namespace Belhorizon
{
    /// <summary>
    /// Téléphone posé à côté de Moka. Une fois Moka prêt, son écran s'allume et il vibre jusqu'à ce qu'Elias le prenne.
    /// </summary>
    [RequireComponent(typeof(AudioSource))]
    public class TelephonePose : Interactif
    {
        [SerializeField] Moka moka;
        [SerializeField] DeplacementElias elias;
        [Tooltip("Collision du téléphone sur le bureau.")]
        [SerializeField] GameObject collision;

        [Header("Appel")]
        [SerializeField] Renderer ecran;
        [SerializeField] Lampes lueur;
        [Tooltip("Temps entre deux vibrations, en secondes.")]
        [SerializeField, Min(1)] float periode = 3f;
        [Tooltip("Durée d'une vibration, en secondes. La même que le son.")]
        [SerializeField, Min(0.05f)] float dureeCoup = 1.5f;
        [Tooltip("Déplacement pendant la vibration, en mètres.")]
        [SerializeField, Min(0)] float amplitude = 0.0015f;
        [Tooltip("Joué à chaque vibration.")]
        [SerializeField] AudioClip coup;
        [SerializeField, Range(0, 1)] float volume = 0.6f;

        AudioSource source;
        Vector3 place;
        float debut;

        public bool Appelle { get; private set; }
        public bool Vibre { get; private set; }

        protected override bool EnService => moka.Allume && !elias.EstAssis;
        public override string Invite => "aide.prendreTelephone";

        void Awake()
        {
            source = GetComponent<AudioSource>();
            place = transform.localPosition;
            ecran.enabled = false;
        }

        void Update()
        {
            if (!Appelle)
            {
                if (!moka.Allume || moka.Demarre) return;
                Appelle = ecran.enabled = true;
                lueur.Allumer(true);
                debut = Time.time;
            }
            // Une vibration, puis le silence.
            float t = Mathf.Repeat(Time.time - debut, periode);
            bool vibre = t < dureeCoup;
            if (vibre && !Vibre) source.PlayOneShot(coup, volume);
            Vibre = vibre;
            transform.localPosition = place + (vibre ? new Vector3(Mathf.Sin(Time.time * 190f), 0f, Mathf.Sin(Time.time * 143f)) * amplitude : Vector3.zero);
        }

        public override void Utiliser()
        {
            piratage.PrendreTelephone();
            lueur.Allumer(false, true);
            collision.SetActive(false);
            gameObject.SetActive(false);
        }
    }
}
