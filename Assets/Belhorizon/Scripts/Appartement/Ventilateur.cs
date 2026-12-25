using UnityEngine;

namespace Belhorizon
{
    /// <summary>Appareil que ring met en marche ou arrête : ses pales tournent, il souffle, et sa lumière s'allume, s'il en a.</summary>
    [RequireComponent(typeof(AudioSource))]
    public class Ventilateur : MonoBehaviour
    {
        [Tooltip("Vide si on ne les voit pas.")]
        [SerializeField] Transform pales;
        [SerializeField] Vector3 axe = Vector3.up;
        [Tooltip("En tours par seconde, une fois lancé.")]
        [SerializeField, Min(0)] float vitesse = 4f;
        [Tooltip("Durée pour se lancer ou s'arrêter, en secondes.")]
        [SerializeField, Min(0.01f)] float duree = 1.2f;
        [Tooltip("Vide s'il n'a pas de lumière.")]
        [SerializeField] Lampes lumiere;
        [Tooltip("0 : il ne fait aucun bruit.")]
        [SerializeField, Range(0, 1)] float volume = 0.35f;
        [Tooltip("D'où on l'entend. Vide : de partout.")]
        [SerializeField] Ecoute ecoute;
        [Tooltip("Note du moteur, en hertz.")]
        [SerializeField, Min(20)] int moteur = 100;

        const int Frequence = 22050;

        AudioSource source;
        AudioClip son;

        public bool Allume { get; private set; }
        /// <summary>0 : arrêté, 1 : à pleine vitesse.</summary>
        public float Regime { get; private set; }

        void Awake()
        {
            source = GetComponent<AudioSource>();
            source.clip = son = Souffle(moteur);
            source.loop = true;
        }

        void OnDestroy() => Destroy(son);

        public void Basculer()
        {
            Allume = !Allume;
            if (lumiere != null) lumiere.Allumer(Allume, true);
        }

        void Update()
        {
            Regime = Mathf.MoveTowards(Regime, Allume ? 1f : 0f, Time.deltaTime / duree);
            // Muet pendant la pause.
            source.mute = Time.timeScale == 0f;
            if (Regime <= 0f) { if (source.isPlaying) source.Stop(); return; }
            if (volume > 0f && !source.isPlaying) source.Play();
            source.volume = volume * Regime * (ecoute != null ? ecoute.Niveau : 1f);
            source.pitch = Mathf.Lerp(0.6f, 1f, Regime);
            if (pales != null) pales.Rotate(axe, 360f * vitesse * Regime * Time.deltaTime, Space.World);
        }

        // Son provisoire, fabriqué ici : un souffle grave et le ronron du moteur. Deux secondes qui bouclent sans accroc.
        static AudioClip Souffle(int moteur)
        {
            var donnees = new float[Frequence * 2];
            var hasard = new System.Random(5);
            var bruit = new float[donnees.Length];
            for (int i = 0; i < bruit.Length; i++) bruit[i] = (float)hasard.NextDouble() * 2f - 1f;
            float grave = 0f, plusGrave = 0f;
            // Deux passages : le deuxième part de la fin du premier, donc la boucle est continue.
            for (int i = 0; i < donnees.Length * 2; i++)
            {
                int k = i % donnees.Length;
                grave += (bruit[k] - grave) * 0.12f;
                plusGrave += (grave - plusGrave) * 0.25f;
                float t = (float)k / Frequence;
                donnees[k] = plusGrave * 1.8f + Mathf.Sin(2f * Mathf.PI * moteur * t) * 0.08f + Mathf.Sin(4f * Mathf.PI * moteur * t) * 0.04f;
            }
            var clip = AudioClip.Create("Souffle provisoire", donnees.Length, 1, Frequence, false);
            clip.SetData(donnees, 0);
            return clip;
        }
    }
}
