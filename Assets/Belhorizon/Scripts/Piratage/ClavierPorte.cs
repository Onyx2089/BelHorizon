using UnityEngine;

namespace Belhorizon
{
    /// <summary>
    /// Clavier à côté d'une porte à code. Il ne sert que pendant une coupure de courant :
    /// la serrure tient sur sa batterie, mais le réseau ne répond plus.
    /// </summary>
    public class ClavierPorte : Interactif
    {
        [SerializeField] PorteCode porte;
        [Tooltip("Voyant allumé seulement sur batterie.")]
        [SerializeField] Renderer voyant;
        [SerializeField] Material verrouille;
        [SerializeField] Material ouvert;

        protected override bool EnService => porte.SansCourant;
        public override string Invite => porte.Ouverte ? "aide.refermer" : piratage.ConnaitCode(porte) ? "aide.clavier" : "aide.sansCode";
        public override void Utiliser() => piratage.TaperAuClavier(porte);

        void LateUpdate()
        {
            voyant.enabled = porte.SansCourant;
            voyant.sharedMaterial = porte.Ouverte ? ouvert : verrouille;
        }
    }
}
