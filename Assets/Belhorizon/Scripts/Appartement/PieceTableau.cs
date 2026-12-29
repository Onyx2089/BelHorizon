using UnityEngine;

namespace Belhorizon
{
    /// <summary>Pièce qui manque au tableau d'enquête. Elias la lit d'abord en grand, puis la garde avec la même touche.</summary>
    public class PieceTableau : MotAffiche
    {
        [Tooltip("Nom de la pièce, le même que sur le tableau.")]
        [SerializeField] string nom;
        [SerializeField] TableauEnquete tableau;
        [Tooltip("Meuble qui la cache tant qu'il est fermé. Vide : aucun.")]
        [SerializeField] PorteArmoire cache;

        public string Nom => nom;

        protected override bool EnService => cache == null || cache.Ouverte;
        public override string Invite => Ouvert ? "aide.garder" : "aide.regarder";

        public override void Utiliser()
        {
            if (!Ouvert) { Montrer(true); return; }
            tableau.Prendre(nom);
            // En le retirant du décor, on referme aussi le texte.
            gameObject.SetActive(false);
        }
    }
}
