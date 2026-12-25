using System;
using UnityEngine;

namespace Belhorizon
{
    /// <summary>
    /// Radio du salon. Les morceaux s'enchaînent sans fin, même éteinte : en la rallumant, on tombe là où l'émission en est.
    /// </summary>
    [RequireComponent(typeof(AudioSource))]
    public class Radio : MonoBehaviour
    {
        [SerializeField] AudioClip[] morceaux;
        [Tooltip("Volume de chaque morceau, pour qu'ils s'entendent aussi fort les uns que les autres.")]
        [SerializeField] float[] volumes = Array.Empty<float>();
        [SerializeField, Range(0, 1)] float volume = 0.5f;
        [Tooltip("Où en est le premier morceau au début du jeu, en secondes.")]
        [SerializeField, Min(0)] float debut = 20f;
        [Tooltip("Cadran, éclairé quand la radio joue.")]
        [SerializeField] Lampes cadran;

        AudioSource source;

        public bool Allumee { get; private set; }
        /// <summary>Numéro du morceau en cours, même si on ne l'entend pas.</summary>
        public int Morceau { get; private set; }
        /// <summary>Où en est ce morceau, en secondes.</summary>
        public double Position { get; private set; }

        void Awake()
        {
            source = GetComponent<AudioSource>();
            Position = debut;
        }

        public void Basculer()
        {
            Allumee = !Allumee;
            cadran.Allumer(Allumee);
            if (!Allumee) source.Stop();
        }

        void Update()
        {
            bool pause = Time.timeScale == 0f;
            // Temps réel : le ralenti du téléphone ne change pas la musique.
            if (!pause) Position += Time.unscaledDeltaTime;
            while (Position >= morceaux[Morceau].length)
            {
                Position -= morceaux[Morceau].length;
                Morceau = (Morceau + 1) % morceaux.Length;
            }
            if (!Allumee) return;
            if (pause) { source.Pause(); return; }

            var clip = morceaux[Morceau];
            if (source.clip == clip && source.isPlaying && Math.Abs(source.time - Position) < 0.5) return;
            if (clip.length - Position < 0.2) return;
            source.clip = clip;
            source.volume = volume * (Morceau < volumes.Length ? volumes[Morceau] : 1f);
            source.time = (float)Position;
            source.Play();
        }
    }
}
