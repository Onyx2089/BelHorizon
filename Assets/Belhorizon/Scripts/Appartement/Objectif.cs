using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Ce qu'Elias doit faire en arrivant, écrit en haut à gauche jusqu'à ce qu'il soit chez lui. Ensuite, c'est Moka qui guide.</summary>
    public class Objectif : MonoBehaviour
    {
        [SerializeField] Piratage piratage;
        [SerializeField] PorteACle porte;
        [SerializeField] UIDocument affichage;

        /// <summary>Clé du texte affiché, ou null.</summary>
        public string Actuel => porte.Deverrouillee ? null : piratage.ACle ? "objectif.ouvrir" : porte.Essayee ? "objectif.cle" : "objectif.appartement";

        string montre = "";

        void Update()
        {
            if (Actuel == montre) return;
            montre = Actuel;
            var cadre = affichage.rootVisualElement.Q("objectif");
            cadre.style.display = montre != null ? DisplayStyle.Flex : DisplayStyle.None;
            if (montre != null) cadre.Q<Label>("objectifTexte").text = piratage.Textes[montre];
        }
    }
}
