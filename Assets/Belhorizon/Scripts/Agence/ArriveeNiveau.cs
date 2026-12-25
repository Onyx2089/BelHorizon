using System.Collections;
using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Début d'un lieu : l'écran de chargement s'efface.</summary>
    public class ArriveeNiveau : MonoBehaviour
    {
        [SerializeField] Interfaces interfaces;
        [SerializeField] Piratage piratage;
        [SerializeField] UIDocument affichage;
        [Header("Textes (clés de fr.txt)")]
        [SerializeField] string titre;
        [SerializeField] string sousTitre;
        [Tooltip("Durée pour que l'écran s'efface, en secondes réelles.")]
        [SerializeField, Min(0.01f)] float duree = 1.2f;

        /// <summary>Vrai une fois l'écran effacé.</summary>
        public bool Finie { get; private set; }

        IEnumerator Start()
        {
            // Le même écran que celui d'avant : on ne voit pas le changement de lieu.
            var ecran = new EcranChargement(affichage.rootVisualElement, piratage.Textes, titre, sousTitre);
            ecran.Avancer(1f);
            ecran.Opacite = 1f;
            // La première image d'un lieu est longue à calculer : elle ne compte pas dans la durée.
            yield return null;
            interfaces.Bloquees = true;
            yield return null;
            for (float t = 0f; t < duree; t += interfaces.EnPause ? 0f : Time.unscaledDeltaTime)
            {
                ecran.Opacite = 1f - t / duree;
                yield return null;
            }
            ecran.Cacher();
            interfaces.Bloquees = false;
            Finie = true;
        }
    }
}
