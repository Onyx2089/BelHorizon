using UnityEngine;

namespace Belhorizon
{
    /// <summary>Lecteur de cassette relié à Moka : Elias y met la cassette d'Hélène, et son message passe sur l'écran.</summary>
    public class LecteurCassette : Interactif
    {
        [SerializeField] Moka moka;
        [SerializeField] TableauEnquete tableau;
        [SerializeField] DeplacementElias elias;
        [Tooltip("Visible seulement pendant l'écoute.")]
        [SerializeField] GameObject cassette;
        [Tooltip("Clé du message dans fr.txt, une phrase par ligne.")]
        [SerializeField] string message = "cassette.helene";

        protected override bool EnService => tableau.AEcouter && moka.Allume && !moka.Demarre && !elias.EstAssis;
        public override string Invite => "aide.ecouter";

        void Awake() => cassette.SetActive(false);

        public override void Utiliser()
        {
            cassette.SetActive(true);
            moka.Ecouter(message, () =>
            {
                cassette.SetActive(false);
                tableau.CassetteEcoutee();
            });
        }
    }
}
