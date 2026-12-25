using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Ce qu'Elias doit faire dans l'agence, écrit en haut à gauche, une étape après l'autre. La zone est l'intérieur de l'agence.</summary>
    public class ObjectifAgence : ZoneAuSol
    {
        [SerializeField] Transform elias;
        [SerializeField] Piratage piratage;
        [SerializeField] ArriveeNiveau arrivee;
        [SerializeField] PorteCode porteServeur;
        [Tooltip("La salle serveur.")]
        [SerializeField] ZoneAuSol salleServeur;
        [SerializeField] Fichier cle;
        [SerializeField] UIDocument affichage;

        bool entre;
        string montre = "";

        /// <summary>Clé du texte affiché, ou null.</summary>
        public string Actuel => !arrivee.Finie ? null
            : cle.Copie ? "objectif.sortirAgence"
            : !entre ? "objectif.entrerAgence"
            : salleServeur.Contient(elias.position) ? "objectif.copierCle"
            : !piratage.EstRelie(Reseau.ARM) ? "objectif.armoire"
            : !piratage.ConnaitCode(porteServeur) ? "objectif.codeServeur"
            : "objectif.ouvrirServeur";

        void Update()
        {
            entre |= Contient(elias.position);
            if (Actuel == montre) return;
            montre = Actuel;
            var cadre = affichage.rootVisualElement.Q("objectif");
            cadre.style.display = montre != null ? DisplayStyle.Flex : DisplayStyle.None;
            if (montre != null) cadre.Q<Label>("objectifTexte").text = piratage.Textes[montre];
        }
    }
}
