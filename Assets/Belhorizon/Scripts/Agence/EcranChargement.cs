using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Écran noir entre deux lieux : le nom du lieu, et une barre qui se remplit.</summary>
    public class EcranChargement
    {
        readonly VisualElement voile, niveau;
        readonly Label texte;
        readonly Textes textes;

        public EcranChargement(VisualElement racine, Textes textes, string titre, string sousTitre)
        {
            this.textes = textes;
            voile = racine.Q("voile");
            voile.AddToClassList("dehors");
            voile.AddToClassList("charge");
            // Au-dessus des messages encore affichés, mais sous le mot « Pause ».
            voile.BringToFront();
            racine.Q("pause").parent.BringToFront();
            voile.Q<Label>("echecTitre").text = textes[titre];
            voile.Q<Label>("echecInfo").text = textes[sousTitre];
            niveau = voile.Q("chargementNiveau");
            texte = voile.Q<Label>("chargementTexte");
            Avancer(0f);
            Opacite = 0f;
            voile.style.display = DisplayStyle.Flex;
        }

        public float Opacite { set => voile.style.opacity = value; }

        /// <param name="part">De 0 à 1.</param>
        public void Avancer(float part)
        {
            niveau.style.width = Length.Percent(part * 100f);
            texte.text = textes.Avec("chargement", Mathf.RoundToInt(part * 100f));
        }

        public void Cacher()
        {
            voile.style.display = DisplayStyle.None;
            voile.style.opacity = 1f;
            voile.RemoveFromClassList("dehors");
            voile.RemoveFromClassList("charge");
        }
    }
}
