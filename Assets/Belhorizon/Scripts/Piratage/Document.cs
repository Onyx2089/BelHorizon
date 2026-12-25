using UnityEngine;

namespace Belhorizon
{
    /// <summary>Message rangé sur un appareil, à lire avec la commande read. Son texte est dans fr.txt.</summary>
    public class Document : MonoBehaviour
    {
        [SerializeField] string nom;
        [Tooltip("Clé du texte dans fr.txt.")]
        [SerializeField] string texte;

        public string Nom => nom;
        public string Texte => texte;
        public bool Lu { get; set; }
    }
}
