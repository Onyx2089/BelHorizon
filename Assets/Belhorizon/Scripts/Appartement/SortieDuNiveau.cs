using System.Collections;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Fin provisoire : dès qu'Elias est dehors, l'écran devient noir. La touche pour valider recommence du début.</summary>
    public class SortieDuNiveau : ZoneAuSol
    {
        [SerializeField] Transform elias;
        [SerializeField] Interfaces interfaces;
        [SerializeField] Piratage piratage;
        [SerializeField] UIDocument affichage;
        [Tooltip("Durée du passage au noir, en secondes réelles.")]
        [SerializeField, Min(0.01f)] float duree = 1.5f;

        /// <summary>Vrai une fois l'écran tout noir.</summary>
        public bool Finie { get; private set; }
        bool sorti;

        void Update()
        {
            if (!sorti && Contient(elias.position)) StartCoroutine(Sortir());
            else if (Finie && !interfaces.EnPause && interfaces.Valide) SceneManager.LoadScene(gameObject.scene.path);
        }

        IEnumerator Sortir()
        {
            sorti = true;
            interfaces.Bloquees = true;
            var voile = affichage.rootVisualElement.Q("voile");
            voile.AddToClassList("dehors");
            // Au-dessus des messages encore affichés, mais sous le mot « Pause ».
            voile.BringToFront();
            affichage.rootVisualElement.Q("pause").parent.BringToFront();
            voile.Q<Label>("echecTitre").text = piratage.Textes["sortie.titre"];
            voile.Q<Label>("echecInfo").text = interfaces.AideValider("sortie.info");
            voile.style.opacity = 0f;
            voile.style.display = DisplayStyle.Flex;
            for (float t = 0f; t < duree; t += interfaces.EnPause ? 0f : Time.unscaledDeltaTime)
            {
                voile.style.opacity = t / duree;
                yield return null;
            }
            voile.style.opacity = 1f;
            Finie = true;
        }
    }
}
