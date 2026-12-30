using UnityEngine;

namespace Belhorizon
{
    /// <summary>Papier ou petit objet du décor. Avec la touche pour prendre, il vient devant les yeux ; on le repose avec la même, ou en s'éloignant.</summary>
    public class MotAffiche : Interactif
    {
        [Tooltip("Clé du texte dans fr.txt, pour ce que l'objet ne dit pas lui-même. Texte absent : l'objet suffit.")]
        [SerializeField] string texte;
        [Tooltip("Objet à prendre d'abord, posé au même endroit. Vide : aucun.")]
        [SerializeField] Interactif apres;
        [SerializeField] Interfaces interfaces;

        [Header("Lu de près")]
        [SerializeField] Lecture lecture;
        [Tooltip("Objet qui vient devant les yeux. Son parent ne bouge pas.")]
        [SerializeField] Transform modele;
        [Tooltip("Rotation du modèle, en degrés, quand sa face lisible est vers le haut.")]
        [SerializeField] Vector3 pose;
        [Tooltip("Milieu du modèle, dans son propre repère.")]
        [SerializeField] Vector3 milieu;
        [Tooltip("Largeur et hauteur de la face lisible, en mètres.")]
        [SerializeField] Vector2 mesure = Vector2.one;

        public bool Ouvert { get; protected set; }
        public Transform Modele => modele;

        protected override bool EnService => apres == null || !apres.gameObject.activeInHierarchy;
        public override string Invite => Ouvert ? "aide.reposer" : "aide.regarder";

        public override void Utiliser() => Montrer(!Ouvert);

        protected virtual void Montrer(bool ouvert)
        {
            Ouvert = ouvert;
            if (ouvert) Presenter(piratage.Textes.Existe(texte) ? piratage.Textes[texte] : null);
            else lecture.Fermer();
        }

        /// <summary>Amène l'objet devant les yeux, avec ce texte en bas. Null : aucun.</summary>
        internal void Presenter(string ligne) => lecture.Ouvrir(modele, Quaternion.Euler(pose), milieu, mesure, ligne);

        void OnDisable()
        {
            if (Ouvert && lecture != null) Montrer(false);
        }

        void Update()
        {
            if (Ouvert && (!APortee || interfaces.Ouvert != null)) Montrer(false);
        }
    }
}
