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
        [Tooltip("Tourne en boucle.")]
        [SerializeField] AudioClip souffle;

        AudioSource source;

        public bool Allume { get; private set; }
        /// <summary>0 : arrêté, 1 : à pleine vitesse.</summary>
        public float Regime { get; private set; }

        void Awake()
        {
            source = GetComponent<AudioSource>();
            source.clip = souffle;
            source.loop = true;
        }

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
    }
}
