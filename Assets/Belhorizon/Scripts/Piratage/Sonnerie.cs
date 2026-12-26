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

        [Tooltip("Tourne en boucle tant que l'appareil sonne.")]
        [SerializeField] AudioClip son;

        AudioSource source;
        float fin;

        public bool AttireGarde => alerte != null;
        public float Restante => Mathf.Max(0f, fin - Time.time);

        void Awake()
        {
            source = GetComponent<AudioSource>();
            source.clip = son;
            if (signe != null) signe.SetActive(false);
        }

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
    }
}
