using UnityEngine;

namespace Belhorizon
{
    /// <summary>
    /// Dernier point de sauvegarde : l'entrée du lieu, puis chaque branchement par câble.
    /// Seule la place d'Elias est retenue. Ce qu'il sait ou possède n'est jamais repris.
    /// </summary>
    public class Sauvegarde : MonoBehaviour
    {
        [SerializeField] DeplacementElias elias;
        [SerializeField] Piratage piratage;

        Vector3 position;
        float direction;
        bool accroupi;

        void OnEnable() => piratage.Branchement += Enregistrer;
        void OnDisable() => piratage.Branchement -= Enregistrer;
        void Start() => Enregistrer();

        public void Enregistrer()
        {
            position = elias.transform.position;
            direction = elias.transform.eulerAngles.y;
            accroupi = elias.EstAccroupi;
        }

        public void Revenir() => elias.Placer(position, direction, accroupi);
    }
}
