using UnityEngine;

namespace Belhorizon
{
    /// <summary>Fichier rangé sur un appareil, à copier avec la commande copy.</summary>
    public class Fichier : MonoBehaviour
    {
        [SerializeField] string nom;

        public string Nom => nom;
        public bool Copie { get; set; }
    }
}
