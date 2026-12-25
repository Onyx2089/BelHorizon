using UnityEngine;

namespace Belhorizon
{
    /// <summary>La salle est réussie quand Elias revient au départ avec la clé.</summary>
    public class RetourAuDepart : MonoBehaviour
    {
        [SerializeField] Piratage piratage;
        [SerializeField] Fichier cle;
        [SerializeField, Min(0)] float rayon = 1.2f;

        Vector3 depart;

        public bool Reussi { get; private set; }

        void Awake() => depart = transform.position;

        void Update()
        {
            if (Reussi || !cle.Copie || Vector3.Distance(transform.position, depart) > rayon) return;
            Reussi = true;
            piratage.Annoncer(piratage.Textes["annonce.reussie"]);
        }
    }
}
