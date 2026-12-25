using System;
using System.Collections.Generic;
using UnityEngine;

namespace Belhorizon
{
    /// <summary>
    /// Radio du salon. L'émission commence quand on l'allume pour la première fois. Ensuite elle continue, même éteinte :
    /// en la rallumant, on tombe là où elle en est. Les morceaux passent dans le désordre, avec un fondu de l'un à l'autre.
    /// </summary>
    [RequireComponent(typeof(AudioSource))]
    public class Radio : MonoBehaviour
    {
        [SerializeField] AudioClip[] morceaux;
        [Tooltip("Volume de chaque morceau, pour qu'ils s'entendent aussi fort les uns que les autres.")]
        [SerializeField] float[] volumes = Array.Empty<float>();
        [SerializeField, Range(0, 1)] float volume = 0.5f;
        [Tooltip("Durée du passage d'un morceau au suivant, en secondes.")]
        [SerializeField, Min(0.1f)] float fondu = 5f;
        [Tooltip("D'où on l'entend.")]
        [SerializeField] Ecoute ecoute;
        [Tooltip("Cadran, éclairé quand la radio joue.")]
        [SerializeField] Lampes cadran;

        // Deux sources : pendant un fondu, l'ancien morceau finit pendant que le nouveau commence.
        AudioSource[] sources;
        int actif;
        double positionPrecedent;
        readonly List<int> file = new();

        public bool Allumee { get; private set; }
        /// <summary>Numéro du morceau en cours, même si on ne l'entend pas. -1 tant que la radio n'a jamais servi.</summary>
        public int Morceau { get; private set; } = -1;
        /// <summary>Morceau qui finit pendant un fondu, ou -1.</summary>
        public int Precedent { get; private set; } = -1;
        /// <summary>Où en est le morceau en cours, en secondes.</summary>
        public double Position { get; private set; }

        void Awake()
        {
            var premiere = GetComponent<AudioSource>();
            var seconde = gameObject.AddComponent<AudioSource>();
            seconde.playOnAwake = false;
            seconde.spatialBlend = premiere.spatialBlend;
            seconde.minDistance = premiere.minDistance;
            seconde.maxDistance = premiere.maxDistance;
            seconde.rolloffMode = premiere.rolloffMode;
            sources = new[] { premiere, seconde };
        }

        public void Basculer()
        {
            Allumee = !Allumee;
            cadran.Allumer(Allumee, true);
            if (Allumee) { if (Morceau < 0) Morceau = Tirer(); }
            else foreach (var source in sources) source.Stop();
        }

        // Chaque morceau passe une fois avant de revenir, et jamais deux fois de suite.
        int Tirer()
        {
            if (file.Count == 0)
            {
                for (int i = 0; i < morceaux.Length; i++) file.Insert(UnityEngine.Random.Range(0, file.Count + 1), i);
                if (file.Count > 1 && file[0] == Morceau) { file.RemoveAt(0); file.Add(Morceau); }
            }
            int tire = file[0];
            file.RemoveAt(0);
            return tire;
        }

        void Update()
        {
            if (Morceau < 0) return;
            bool pause = Time.timeScale == 0f;
            if (!pause) Avancer(Time.unscaledDeltaTime);
            if (!Allumee) return;
            if (pause) { foreach (var source in sources) source.Pause(); return; }

            float part = Precedent < 0 ? 1f : Mathf.Clamp01((float)Position / fondu);
            Jouer(sources[actif], Morceau, Position, Mathf.Sin(part * Mathf.PI / 2f));
            if (Precedent >= 0) Jouer(sources[1 - actif], Precedent, positionPrecedent, Mathf.Cos(part * Mathf.PI / 2f));
        }

        // Temps réel : le ralenti du téléphone ne change pas la musique.
        void Avancer(float duree)
        {
            Position += duree;
            positionPrecedent += duree;
            if (Precedent >= 0 && Position >= fondu)
            {
                Precedent = -1;
                sources[1 - actif].Stop();
            }
            double suite = Math.Max(fondu, morceaux[Morceau].length - fondu);
            if (Position < suite) return;
            Precedent = Morceau;
            positionPrecedent = Position;
            Position -= suite;
            Morceau = Tirer();
            actif = 1 - actif;
        }

        void Jouer(AudioSource source, int morceau, double position, float part)
        {
            var clip = morceaux[morceau];
            source.volume = volume * (morceau < volumes.Length ? volumes[morceau] : 1f) * part * ecoute.Niveau;
            if (source.clip == clip && source.isPlaying && Math.Abs(source.time - position) < 0.5) return;
            if (clip.length - position < 0.2) return;
            source.clip = clip;
            source.time = (float)position;
            source.Play();
        }
    }
}
