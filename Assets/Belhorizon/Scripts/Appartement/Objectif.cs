using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Ce qu'Elias doit faire, écrit en haut à gauche : entrer chez lui, ouvrir sa chambre, compléter le tableau d'Hélène, puis sortir.</summary>
    public class Objectif : MonoBehaviour
    {
        [SerializeField] Piratage piratage;
        [SerializeField] PorteACle porte;
        [SerializeField] Moka moka;
        [Tooltip("La porte de sa chambre.")]
        [SerializeField] PorteCode chambre;
        [SerializeField] TableauEnquete tableau;
        [SerializeField] UIDocument affichage;

        /// <summary>Clé du texte affiché, ou null.</summary>
        public string Actuel => porte.Deverrouillee ? ChezLui : piratage.ACle ? "objectif.ouvrir" : porte.Essayee ? "objectif.cle" : "objectif.appartement";

        string ChezLui => tableau.Complet ? Sortie : tableau.Joue ? null : tableau.AEcouter ? "objectif.cassette"
            : tableau.AEpingler ? "objectif.epingler" : tableau.Eclaire ? "objectif.tableau" : Recherche;

        // Avant le signal d'Hélène : une étape à la fois.
        string Recherche => !moka.Allume ? "objectif.moka" : !piratage.ATelephone ? "objectif.telephone" : !piratage.AOrdinateur ? "objectif.ordinateur"
            : !chambre.Ouverte ? "objectif.chambre" : "objectif.helene";

        string Sortie => piratage.EstRelie(Reseau.RDC) ? "objectif.sortir"
            : piratage.PriseBranchee != null && piratage.PriseBranchee.Reseau == Reseau.RDC ? "objectif.link" : "objectif.agence";

        string montre = "";
        int epinglees;

        void Update()
        {
            if (Actuel == montre && tableau.Epinglees == epinglees) return;
            montre = Actuel;
            epinglees = tableau.Epinglees;
            var cadre = affichage.rootVisualElement.Q("objectif");
            cadre.style.display = montre != null ? DisplayStyle.Flex : DisplayStyle.None;
            if (montre != null) cadre.Q<Label>("objectifTexte").text = piratage.Textes.Avec(montre, epinglees, tableau.Total);
        }
    }
}
