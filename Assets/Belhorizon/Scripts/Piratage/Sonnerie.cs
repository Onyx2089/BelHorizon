using UnityEngine;

namespace Belhorizon
{
    /// <summary>Appareil que ring fait sonner. Le garde le plus proche va voir.</summary>
    [RequireComponent(typeof(AudioSource))]
    public class Sonnerie : MonoBehaviour
    {
        [Tooltip("En secondes.")]
        [SerializeField, Min(0.1f)] float duree = 8f;
        [Tooltip("Où le garde vient regarder (X, Z).")]
        [SerializeField] Vector2 endroit;
        [Tooltip("Clignote pendant la sonnerie. Peut être vide.")]
        [SerializeField] GameObject signe;
        [Tooltip("Vide s'il n'y a pas de garde.")]
        [SerializeField] Alerte alerte;

        public enum Timbre { Bips, Carillon }
        [SerializeField] Timbre timbre;

        const int Frequence = 22050;

        AudioSource source;
        AudioClip son;
        float fin;

        public bool AttireGarde => alerte != null;
        public float Restante => Mathf.Max(0f, fin - Time.time);

        void Awake()
        {
            source = GetComponent<AudioSource>();
            source.clip = son = timbre == Timbre.Carillon ? Carillon() : Son();
            if (signe != null) signe.SetActive(false);
        }

        void OnDestroy() => Destroy(son);

        public void Sonner()
        {
            fin = Time.time + duree;
            source.Play();
            if (AttireGarde) alerte.Appeler(new Vector3(endroit.x, 0f, endroit.y), "bruit");
        }

        public void Arreter() => fin = 0f;

        void Update()
        {
            bool sonne = Restante > 0f;
            if (signe != null) signe.SetActive(sonne && Mathf.Repeat(Time.time, 0.5f) < 0.3f);
            if (!sonne) { if (source.isPlaying) source.Stop(); return; }
            // Muet pendant la pause.
            source.mute = Time.timeScale == 0f;
        }

        // Son provisoire de l'ascenseur : « ding, dong », deux notes de cloche qui s'éteignent doucement.
        static AudioClip Carillon()
        {
            var donnees = new float[Frequence * 3 / 2];
            for (int i = 0; i < donnees.Length; i++)
            {
                float t = (float)i / Frequence;
                float Cloche(float note, float debut)
                {
                    float d = t - debut;
                    if (d < 0f) return 0f;
                    return Mathf.Clamp01(d * 200f) * (Mathf.Sin(2f * Mathf.PI * note * d) * Mathf.Exp(-3.5f * d) + 0.25f * Mathf.Sin(2f * Mathf.PI * note * 2.76f * d) * Mathf.Exp(-9f * d));
                }
                donnees[i] = (Cloche(659f, 0f) + Cloche(523f, 0.5f)) * 0.45f * Mathf.Clamp01((1.5f - t) * 20f);
            }
            var clip = AudioClip.Create("Carillon provisoire", donnees.Length, 1, Frequence, false);
            clip.SetData(donnees, 0);
            return clip;
        }

        // Son provisoire, fabriqué ici : deux notes qui alternent, puis un silence.
        static AudioClip Son()
        {
            var donnees = new float[Frequence];
            for (int i = 0; i < donnees.Length; i++)
            {
                float t = (float)i / Frequence;
                if (t > 0.6f) continue;
                float note = Mathf.Repeat(t, 0.1f) < 0.05f ? 880f : 1175f;
                float bords = Mathf.Clamp01(Mathf.Min(t, 0.6f - t) * 50f);
                donnees[i] = Mathf.Sin(2f * Mathf.PI * note * t) * 0.5f * bords;
            }
            var clip = AudioClip.Create("Sonnerie provisoire", donnees.Length, 1, Frequence, false);
            clip.SetData(donnees, 0);
            return clip;
        }
    }
}
