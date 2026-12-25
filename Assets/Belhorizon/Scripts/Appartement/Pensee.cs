using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Une phrase qu'Elias pense, une seule fois, en regardant cet endroit ou après un événement.</summary>
    public class Pensee : MonoBehaviour
    {
        public enum Quand { Regarde, ApresLaCle, ApresLecture }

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
        bool active;

        public bool Dite { get; private set; }

        void Start()
        {
            yeux = Camera.main.transform;
            ligne = affichage.rootVisualElement.Q<Label>("pensee");
        }

        bool Prete => quand switch
        {
            Quand.ApresLaCle => piratage.ACle,
            Quand.ApresLecture => document.Lu,
            _ => Regard.Vise(yeux, transform.position, distance, angle),
        };

        // Une seule pensée à la fois, les mains libres, et jamais par-dessus un papier.
        bool Libre => ligne.resolvedStyle.display == DisplayStyle.None && !interfaces.Bloquees && interfaces.Ouvert == null && affichage.rootVisualElement.Q("mot").resolvedStyle.display == DisplayStyle.None;

        void Update()
        {
            if (Time.timeScale == 0f) return;
            if (active)
            {
                reste -= Time.unscaledDeltaTime;
                if (reste > 0f && !interfaces.Bloquees) return;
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
