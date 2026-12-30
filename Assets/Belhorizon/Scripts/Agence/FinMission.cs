using System.Collections;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>La mission est réussie quand Elias, avec la clé, remonte dans sa voiture. L'écran devient noir, puis on peut rejouer. À poser sur la portière.</summary>
    public class FinMission : Interactif
    {
        [SerializeField] Interfaces interfaces;
        [SerializeField] Alerte alerte;
        [SerializeField] Fichier cle;
        [SerializeField] UIDocument affichage;
        [Tooltip("Durée du passage au noir, en secondes réelles.")]
        [SerializeField, Min(0.01f)] float duree = 1.5f;

        public bool Reussie { get; private set; }

        // Sans la clé, il n'a aucune raison de repartir.
        protected override bool EnService => !Reussie && cle.Copie && !alerte.EnEchec;
        // Le mur invisible au bord du trottoir passe entre lui et la voiture : la distance et le regard suffisent.
        public override bool APortee => isActiveAndEnabled && EnService && yeux != null
                                        && Vector3.Distance(yeux.position, transform.position) <= distance && Ecart <= angle;
        public override string Invite => "aide.monter";
        public override void Utiliser() => StartCoroutine(Finir());

        IEnumerator Finir()
        {
            Reussie = true;
            interfaces.Bloquees = true;
            // Plus personne ne peut l'attraper.
            foreach (var garde in FindObjectsByType<Garde>(FindObjectsInactive.Exclude)) garde.Reagit = garde.enabled = false;
            var voile = affichage.rootVisualElement.Q("voile");
            voile.AddToClassList("dehors");
            voile.Q<Label>("echecTitre").text = piratage.Textes["fin.titre"];
            voile.Q<Label>("echecInfo").text = piratage.Textes["fin.info"] + "\n\n" + interfaces.AideValider("fin.rejouer");
            voile.style.opacity = 0f;
            voile.style.display = DisplayStyle.Flex;
            for (float t = 0f; t < duree; t += interfaces.EnPause ? 0f : Time.unscaledDeltaTime)
            {
                voile.style.opacity = t / duree;
                yield return null;
            }
            voile.style.opacity = 1f;
            while (!interfaces.Valide || interfaces.EnPause) yield return null;
            SceneManager.LoadScene(gameObject.scene.name);
        }
    }
}
