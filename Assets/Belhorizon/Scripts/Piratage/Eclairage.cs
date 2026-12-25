using UnityEngine;

namespace Belhorizon
{
    /// <summary>Lumières d'une zone, que light éteint un moment. Dans le noir, Elias est presque invisible.</summary>
    public class Eclairage : MonoBehaviour
    {
        [Tooltip("Nom de la zone dans la commande light.")]
        [SerializeField] string zone;
        [Tooltip("Durée d'extinction, en secondes.")]
        [SerializeField, Min(0.1f)] float duree = 15f;
        [Tooltip("Zone sombre, active seulement quand c'est éteint.")]
        [SerializeField] GameObject noir;
        [Tooltip("Lampe qui reste comme on la laisse, sans durée. Vide : la lumière revient toute seule.")]
        [SerializeField] Lampes lampes;

        float fin;

        public string Zone => zone;
        public float Duree => duree;
        public bool SansDuree => lampes != null;
        public bool Allume => SansDuree ? lampes.Allume : Restante <= 0f;
        /// <summary>Secondes avant que la lumière revienne. 0 : allumé.</summary>
        public float Restante => Mathf.Max(0f, fin - Time.time);
        /// <summary>Coupure de courant : toute la salle est déjà dans le noir.</summary>
        public bool SansCourant { get; set; }

        public void Eteindre()
        {
            if (SansDuree) { lampes.Allumer(false, true); return; }
            fin = Time.time + duree;
            Update();
        }

        public void Allumer()
        {
            if (SansDuree) { lampes.Allumer(true, true); return; }
            fin = 0f;
            Update();
        }

        void Update()
        {
            if (noir != null) noir.SetActive(Restante > 0f && !SansCourant);
        }
    }
}
