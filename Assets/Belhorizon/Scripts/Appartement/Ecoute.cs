using System.Linq;
using UnityEngine;

namespace Belhorizon
{
    /// <summary>Dit si Elias est dans une pièce d'où on entend un son. Le son lui-même multiplie son volume par Niveau.</summary>
    public class Ecoute : MonoBehaviour
    {
        [SerializeField] Transform elias;
        [SerializeField] ZoneAuSol[] pieces;
        [Tooltip("Temps pour apparaître ou disparaître en changeant de pièce, en secondes.")]
        [SerializeField, Min(0.01f)] float fondu = 0.5f;

        /// <summary>0 : on n'entend rien. 1 : on entend tout.</summary>
        public float Niveau { get; private set; }

        void Update() => Niveau = Mathf.MoveTowards(Niveau, pieces.Any(p => p.Contient(elias.position)) ? 1f : 0f, Time.unscaledDeltaTime / fondu);
    }
}
