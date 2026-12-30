using UnityEngine;

namespace Belhorizon
{
    /// <summary>Plusieurs papiers rangés ensemble. Le premier vient devant les yeux, puis la touche pour valider passe au suivant.</summary>
    public class PaquetDeLettres : MotAffiche
    {
        [Tooltip("Les papiers, dans l'ordre. Leur composant est désactivé : il garde seulement leurs réglages.")]
        [SerializeField] MotAffiche[] feuilles;
        [Tooltip("Ce qu'Elias pense en reposant le paquet, une fois tout lu. Vide : rien.")]
        [SerializeField] Pensee pensee;

        int page;
        bool toutLu;

        public int Page => page;
        public int Nombre => feuilles.Length;

        public override string InviteValider => Ouvert ? "aide.lettre" : null;

        public override void Valider()
        {
            page = (page + 1) % feuilles.Length;
            Montrer(true);
        }

        protected override void Montrer(bool ouvert)
        {
            if (ouvert)
            {
                Ouvert = true;
                toutLu |= page == feuilles.Length - 1;
                feuilles[page].Presenter(piratage.Textes.Avec("aide.page", page + 1, feuilles.Length));
                return;
            }
            base.Montrer(false);
            page = 0;
            if (toutLu && pensee != null) pensee.Penser();
        }
    }
}
