using System.Collections;
using UnityEngine;
using UnityEngine.SceneManagement;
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
            if (!sorti && Contient(elias.position)) StartCoroutine(Sortir());
        }

        IEnumerator Sortir()
        {
            sorti = true;
            interfaces.Bloquees = true;
            var ecran = new EcranChargement(affichage.rootVisualElement, piratage.Textes, titre, sousTitre);
            for (float t = 0f; t < duree; t += Pas)
            {
                ecran.Opacite = t / duree;
                yield return null;
            }
            ecran.Opacite = 1f;
            Finie = true;

            // Unity s'arrête à 90 % tant qu'on n'accepte pas de changer de scène.
            const float pret = 0.9f;
            var chargement = SceneManager.LoadSceneAsync(scene);
            chargement.allowSceneActivation = false;
            for (float t = 0f; t < chargementMin || chargement.progress < pret; t += Pas)
            {
                ecran.Avancer(Mathf.Min(t / chargementMin, chargement.progress / pret));
                yield return null;
            }
            ecran.Avancer(1f);
            yield return null;
            chargement.allowSceneActivation = true;
        }

        float Pas => interfaces.EnPause ? 0f : Time.unscaledDeltaTime;
    }
}
