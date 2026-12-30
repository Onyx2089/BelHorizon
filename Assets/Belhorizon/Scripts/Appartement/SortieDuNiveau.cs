using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Dès qu'Elias est dehors, l'écran devient noir et le lieu suivant se charge.</summary>
    public class SortieDuNiveau : ZoneAuSol
    {
        [SerializeField] Transform elias;
        [SerializeField] Interfaces interfaces;
        [SerializeField] Piratage piratage;
        [SerializeField] UIDocument affichage;
        [Header("Lieu suivant")]
        [Tooltip("Nom de la scène.")]
        [SerializeField] string scene;
        [Tooltip("Clé de fr.txt.")]
        [SerializeField] string titre;
        [Tooltip("Clé de fr.txt.")]
        [SerializeField] string sousTitre;
        [Tooltip("Durée du passage au noir, en secondes réelles.")]
        [SerializeField, Min(0.01f)] float duree = 1.5f;
        [Tooltip("Durée minimale du chargement, en secondes réelles : le temps de lire le nom du lieu.")]
        [SerializeField, Min(0.01f)] float chargementMin = 2.5f;

        /// <summary>Vrai une fois l'écran tout noir.</summary>
        public bool Finie { get; private set; }
        bool sorti;

        void Update()
        {
            if (!sorti && Contient(elias.position)) Sortir();
        }

        void Sortir()
        {
            sorti = true;
            interfaces.Bloquees = true;
            StartCoroutine(EcranChargement.Changer(affichage.rootVisualElement, piratage.Textes, interfaces, titre, sousTitre, scene, duree, chargementMin, () => Finie = true));
        }
    }
}
