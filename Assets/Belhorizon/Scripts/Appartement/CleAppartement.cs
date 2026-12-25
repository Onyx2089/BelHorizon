using UnityEngine;

namespace Belhorizon
{
    /// <summary>Clé de l'appartement, pendue à la boîte aux lettres d'Hélène.</summary>
    public class CleAppartement : Interactif
    {
        public override string Invite => "aide.prendreCle";

        public override void Utiliser()
        {
            piratage.PrendreCle();
            gameObject.SetActive(false);
        }
    }
}
