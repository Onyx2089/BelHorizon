using System;
using System.Collections;
using UnityEngine;
using UnityEngine.SceneManagement;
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

        /// <summary>Passe au noir, charge la scène en montrant l'avancée, puis y entre. noir : appelé une fois l'écran tout noir.</summary>
        public static IEnumerator Changer(VisualElement racine, Textes textes, Interfaces interfaces, string titre, string sousTitre, string scene, float duree, float chargementMin, Action noir = null)
        {
            float Pas() => interfaces.EnPause ? 0f : Time.unscaledDeltaTime;
            var ecran = new EcranChargement(racine, textes, titre, sousTitre);
            for (float t = 0f; t < duree; t += Pas())
            {
                ecran.Opacite = t / duree;
                yield return null;
            }
            ecran.Opacite = 1f;
            noir?.Invoke();

            // Unity s'arrête à 90 % tant qu'on n'accepte pas de changer de scène.
            const float pret = 0.9f;
            var chargement = SceneManager.LoadSceneAsync(scene);
            chargement.allowSceneActivation = false;
            for (float t = 0f; t < chargementMin || chargement.progress < pret; t += Pas())
            {
                ecran.Avancer(Mathf.Min(t / chargementMin, chargement.progress / pret));
                yield return null;
            }
            ecran.Avancer(1f);
            yield return null;
            chargement.allowSceneActivation = true;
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
