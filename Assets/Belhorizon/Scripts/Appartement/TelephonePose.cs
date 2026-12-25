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
        [Tooltip("Durée d'un des deux petits coups, en secondes.")]
        [SerializeField, Min(0.05f)] float dureeCoup = 0.3f;
        [Tooltip("Déplacement pendant la vibration, en mètres.")]
        [SerializeField, Min(0)] float amplitude = 0.0015f;
        [SerializeField, Range(0, 1)] float volume = 0.3f;

        const int Frequence = 22050;

        AudioSource source;
        AudioClip coup;
        Vector3 place;
        float debut;

        public bool Appelle { get; private set; }
        public bool Vibre { get; private set; }

        protected override bool EnService => moka.Allume && !elias.EstAssis;
        public override string Invite => "aide.prendreTelephone";

        void Awake()
        {
            source = GetComponent<AudioSource>();
            coup = Bourdonnement(dureeCoup);
            place = transform.localPosition;
            ecran.enabled = false;
        }

        void OnDestroy() => Destroy(coup);

        void Update()
        {
            if (!Appelle)
            {
                if (!moka.Allume || moka.Demarre) return;
                Appelle = ecran.enabled = true;
                lueur.Allumer(true);
                debut = Time.time;
            }
            // Deux petits coups, puis le silence.
            float t = Mathf.Repeat(Time.time - debut, periode);
            bool vibre = t < dureeCoup || (t > dureeCoup * 1.6f && t < dureeCoup * 2.6f);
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

        // Son provisoire, fabriqué ici : un moteur de vibreur sur du bois.
        public static AudioClip Bourdonnement(float duree)
        {
            var donnees = new float[(int)(Frequence * duree)];
            for (int i = 0; i < donnees.Length; i++)
            {
                float t = (float)i / Frequence, tour = 2f * Mathf.PI * 165f * t;
                float son = Mathf.Sin(tour) * 0.5f + Mathf.Sin(tour * 2f) * 0.25f + Mathf.Sin(tour * 3f) * 0.15f;
                donnees[i] = son * (0.75f + 0.25f * Mathf.Sin(2f * Mathf.PI * 27f * t)) * Mathf.Clamp01(Mathf.Min(t, duree - t) * 60f);
            }
            var clip = AudioClip.Create("Vibration provisoire", donnees.Length, 1, Frequence, false);
            clip.SetData(donnees, 0);
            return clip;
        }
    }
}
