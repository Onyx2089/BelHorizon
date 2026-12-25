using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Papier collé dans le décor. On le lit en grand avec la touche pour prendre, et on le repose avec la même, ou en s'éloignant.</summary>
    public class MotAffiche : Interactif
    {
        [Tooltip("Clé du texte dans fr.txt.")]
        [SerializeField] string texte;
        [Tooltip("Style du papier dans Piratage.uss. Vide : papier jaune.")]
        [SerializeField] string style;
        [Tooltip("Objet à prendre d'abord, posé au même endroit. Vide : aucun.")]
        [SerializeField] Interactif apres;
        [SerializeField] UIDocument affichage;
        [SerializeField] Interfaces interfaces;

        public bool Ouvert { get; private set; }

        protected override bool EnService => apres == null || !apres.gameObject.activeInHierarchy;
        public override string Invite => Ouvert ? "aide.reposer" : "aide.lire";

        public override void Utiliser() => Montrer(!Ouvert);

        protected void Montrer(bool ouvert)
        {
            Ouvert = ouvert;
            var papier = affichage.rootVisualElement.Q("mot");
            papier.style.display = ouvert ? DisplayStyle.Flex : DisplayStyle.None;
            papier.EnableInClassList("mot-altea", ouvert && style == "altea");
            papier.EnableInClassList("mot-blanc", ouvert && style == "blanc");
            if (ouvert) papier.Q<Label>("motTexte").text = piratage.Textes[texte];
        }

        void OnDisable()
        {
            if (Ouvert && affichage != null && affichage.rootVisualElement != null) Montrer(false);
        }

        void Update()
        {
            if (Ouvert && (!APortee || interfaces.Ouvert != null)) Montrer(false);
        }
    }
}
