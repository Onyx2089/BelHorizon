using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Une phrase qu'Elias pense, une seule fois, en regardant cet endroit ou après un événement.</summary>
    public class Pensee : MonoBehaviour
    {
        public enum Quand { Regarde, ApresLaCle, ApresLecture, Proche, SurOrdre, RegardeSansTelephone }

        [Tooltip("Clé du texte dans fr.txt.")]
        [SerializeField] string texte;
        [SerializeField] Quand quand;
        [Tooltip("Fichier à lire d'abord, pour « après lecture ».")]
        [SerializeField] Document document;
        [SerializeField] Piratage piratage;
        [SerializeField] Interfaces interfaces;
        [SerializeField] UIDocument affichage;

        [Header("Regard")]
        [SerializeField, Min(0)] float distance = 2f;
        [SerializeField, Range(1, 90)] float angle = 20f;
        [Tooltip("Temps à regarder avant d'y penser, en secondes.")]
        [SerializeField, Min(0)] float attente = 0.5f;

        [Header("Affichage")]
        [Tooltip("Durée en secondes réelles, plus un temps par lettre.")]
        [SerializeField, Min(0)] float duree = 2.5f;
        [SerializeField, Min(0)] float dureeParLettre = 0.06f;

        Transform yeux;
        Label ligne;
        float vu, reste;
        bool active, demandee;

        public bool Dite { get; private set; }
        /// <summary>Vrai tant que la phrase est à l'écran.</summary>
        public bool Affichee => active;
        /// <summary>Pour « sur ordre » : il y pense dès qu'il a les mains libres.</summary>
        public void Penser() => demandee = true;
        /// <summary>Pareil, même s'il l'a déjà dit.</summary>
        public void Repenser()
        {
            if (!active) Dite = false;
            demandee = true;
        }

        void Start()
        {
            yeux = Camera.main.transform;
            ligne = affichage.rootVisualElement.Q<Label>("pensee");
        }

        bool Prete => quand switch
        {
            Quand.ApresLaCle => piratage.ACle,
            Quand.ApresLecture => document.Lu,
            Quand.Proche => Vector3.Distance(yeux.position, transform.position) < distance,
            Quand.SurOrdre => demandee,
            Quand.RegardeSansTelephone => !piratage.ATelephone && Regard.Vise(yeux, transform.position, distance, angle),
            _ => Regard.Vise(yeux, transform.position, distance, angle),
        };

        // Une seule pensée à la fois, les mains libres, et jamais pendant une lecture.
        bool Libre => ligne.resolvedStyle.display == DisplayStyle.None && !interfaces.Occupe && !Lit;
        bool Lit => affichage.rootVisualElement.ClassListContains("lecture");

        void Update()
        {
            if (Time.timeScale == 0f) return;
            if (active)
            {
                // Cachée pendant une lecture : elle attend qu'il repose l'objet.
                if (!Lit) reste -= Time.unscaledDeltaTime;
                if (reste > 0f && !interfaces.Bloquees && !interfaces.Assis) return;
                Cacher();
                return;
            }
            if (Dite) return;
            vu = Prete && Libre ? vu + Time.deltaTime : 0f;
            if (vu < attente || vu <= 0f) return;
            Dite = true;
            active = true;
            ligne.text = piratage.Textes[texte];
            reste = duree + dureeParLettre * ligne.text.Length;
            ligne.style.display = DisplayStyle.Flex;
        }

        void OnDisable()
        {
            if (active) Cacher();
        }

        void Cacher()
        {
            active = false;
            ligne.style.display = DisplayStyle.None;
        }
    }
}
