using UnityEngine;

namespace Belhorizon
{
    /// <summary>Ordinateur d'Hélène, posé dans l'atelier. Une fois pris, il se sort avec sa touche.</summary>
    public class OrdinateurPose : Interactif
    {
        [Tooltip("Collision de l'ordinateur sur le bureau.")]
        [SerializeField] GameObject collision;
        [SerializeField] Light lueur;

        public override string Invite => "aide.prendreOrdinateur";

        public override void Utiliser()
        {
            piratage.PrendreOrdinateur();
            collision.SetActive(false);
            lueur.gameObject.SetActive(false);
            gameObject.SetActive(false);
        }
    }
}
