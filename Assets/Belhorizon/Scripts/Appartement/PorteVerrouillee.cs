using UnityEngine;

namespace Belhorizon
{
    /// <summary>Porte qu'Elias ne peut pas ouvrir à la main : elle dit pourquoi quand il s'en approche.</summary>
    public class PorteVerrouillee : Interactif
    {
        [Tooltip("Clé du texte dans fr.txt.")]
        [SerializeField] string message = "aide.verrouillee";
        [Tooltip("Porte ouverte par le réseau : le message disparaît tant qu'elle est ouverte. Vide : porte toujours fermée.")]
        [SerializeField] PorteCode porte;

        protected override bool EnService => porte == null || !porte.Ouverte;
        public override string Invite => message;
        public override void Utiliser() { }
    }
}
