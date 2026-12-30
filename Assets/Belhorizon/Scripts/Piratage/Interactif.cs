using UnityEngine;

namespace Belhorizon
{
    /// <summary>Chose du décor qu'Elias utilise avec une touche, les mains libres, en la regardant de près.</summary>
    public abstract class Interactif : MonoBehaviour
    {
        [SerializeField] protected Piratage piratage;
        [Tooltip("Distance entre les yeux et l'objet, en mètres.")]
        [SerializeField, Min(0)] protected float distance = 2f;
        [Tooltip("Écart maximal avec le centre de la vue, en degrés.")]
        [SerializeField, Range(1, 90)] protected float angle = 25f;

        protected Transform yeux;

        /// <summary>Vrai quand Elias est assez près et le regarde.</summary>
        public virtual bool APortee => isActiveAndEnabled && EnService && yeux != null && Regard.Vise(yeux, transform.position, distance, angle);

        /// <summary>Écart entre l'objet et le centre de la vue, en degrés.</summary>
        public float Ecart => Vector3.Angle(yeux.forward, transform.position - yeux.position);

        protected virtual bool EnService => true;
        /// <summary>Clé du texte affiché. {0} : la touche.</summary>
        public abstract string Invite { get; }
        public abstract void Utiliser();

        /// <summary>Deuxième action, avec la touche pour valider. Null : aucune.</summary>
        public virtual string InviteValider => null;
        public virtual void Valider() { }

        void Start() => yeux = Camera.main.transform;
    }
}
