using UnityEngine;

namespace Belhorizon
{
    /// <summary>Endroit où brancher le câble de l'ordinateur. Ne montre que sa partie du réseau.</summary>
    public class Prise : MonoBehaviour
    {
        [SerializeField] Reseau reseau;
        public Reseau Reseau => reseau;
    }
}
