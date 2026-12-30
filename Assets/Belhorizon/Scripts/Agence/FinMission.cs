using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>La mission est réussie quand Elias, avec la clé, remonte dans sa voiture. L'écran devient noir et il rentre à l'appartement. À poser sur la portière.</summary>
    public class FinMission : Interactif
    {
        [SerializeField] Interfaces interfaces;
        [SerializeField] Alerte alerte;
        [SerializeField] Fichier cle;
        [SerializeField] UIDocument affichage;
        [Tooltip("Durée du passage au noir, en secondes réelles.")]
        [SerializeField, Min(0.01f)] float duree = 1.5f;
        [Tooltip("Durée minimale du chargement, en secondes réelles : le temps de lire le nom du lieu.")]
        [SerializeField, Min(0.01f)] float chargementMin = 2.5f;
        [Tooltip("Nom de la scène suivante.")]
        [SerializeField] string scene = "Appartement";

        public bool Reussie { get; private set; }

        // Sans la clé, il n'a aucune raison de repartir.
        protected override bool EnService => !Reussie && cle.Copie && !alerte.EnEchec;
        // Le mur invisible au bord du trottoir passe entre lui et la voiture : la distance et le regard suffisent.
        public override bool APortee => isActiveAndEnabled && EnService && yeux != null
                                        && Vector3.Distance(yeux.position, transform.position) <= distance && Ecart <= angle;
        public override string Invite => "aide.monter";
        public override void Utiliser()
        {
            Reussie = true;
            interfaces.Bloquees = true;
            // Plus personne ne peut l'attraper.
            foreach (var garde in FindObjectsByType<Garde>(FindObjectsInactive.Exclude)) garde.Reagit = garde.enabled = false;
            RetourAppartement.Demande = true;
            StartCoroutine(EcranChargement.Changer(affichage.rootVisualElement, piratage.Textes, interfaces, "retour.titre", "fin.titre", scene, duree, chargementMin));
        }
    }
}
