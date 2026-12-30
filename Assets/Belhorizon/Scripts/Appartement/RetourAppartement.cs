using System.Collections;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>
    /// Retour chez Hélène après l'agence. L'appartement est tel qu'Elias l'a laissé. Il donne la clé à Moka,
    /// la galerie s'éteint dehors, il l'épingle au tableau, puis « À suivre ». Au premier passage, ce script ne fait rien.
    /// </summary>
    public class RetourAppartement : MonoBehaviour
    {
        /// <summary>À mettre à vrai avant de charger l'appartement. Sert une seule fois.</summary>
        public static bool Demande { get; set; }

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        static void Oublier() => Demande = false;

        [Header("Objets")]
        [SerializeField] DeplacementElias elias;
        [SerializeField] Piratage piratage;
        [SerializeField] Interfaces interfaces;
        [SerializeField] UIDocument affichage;
        [SerializeField] ArriveeNiveau arrivee;
        [SerializeField] Moka moka;
        [SerializeField] VoixMoka voix;
        [SerializeField] TableauEnquete tableau;
        [SerializeField] Eclairage lampeSalon;
        [Tooltip("La porte de la chambre d'Elias, déjà ouverte.")]
        [SerializeField] PorteCode chambre;
        [SerializeField] RetenueSortie retenue;
        [Tooltip("Où il arrive.")]
        [SerializeField] Transform depart;

        [Header("Ce qui a changé depuis le premier passage")]
        [Tooltip("Déjà pris : ils ne sont plus là.")]
        [SerializeField] GameObject[] pris;
        [Tooltip("Buts et pensées du premier passage : ils se taisent.")]
        [SerializeField] MonoBehaviour[] finis;
        [Tooltip("Prise de Moka, seulement au retour.")]
        [SerializeField] GameObject prise;

        [Header("La galerie, dehors")]
        [SerializeField] GameObject allumee;
        [SerializeField] GameObject eteinte;
        [Tooltip("Milieu de la fenêtre du salon.")]
        [SerializeField] Transform fenetre;
        [SerializeField] Pensee pensee;
        [Tooltip("Attente maximale pour qu'il regarde dehors avant l'extinction, en secondes.")]
        [SerializeField, Min(0)] float attenteRegard = 4f;
        [SerializeField, Min(0)] float avantMoka = 1.2f;

        [Header("Fin")]
        [Tooltip("Durée du passage au noir, en secondes réelles.")]
        [SerializeField, Min(0.01f)] float duree = 1.5f;

        /// <summary>Vrai pendant le retour.</summary>
        public bool EnCours { get; private set; }
        /// <summary>Clé du but affiché, ou null.</summary>
        public string But { get; private set; }
        public bool GalerieEteinte => eteinte.activeSelf;
        /// <summary>Vrai une fois « À suivre » affiché.</summary>
        public bool Finie { get; private set; }

        void Awake()
        {
            EnCours = Demande;
            Demande = false;
            if (EnCours) arrivee.enabled = true;
        }

        IEnumerator Start()
        {
            if (!EnCours) yield break;
            Preparer();
            while (!arrivee.Finie) yield return null;

            Montrer("retour.but");
            while (piratage.PriseBranchee == null || piratage.PriseBranchee.Reseau != Reseau.APP) yield return null;
            Montrer(null);
            yield return Dire("retour.cle");
            piratage.ApprendreCommande("cam");
            yield return Dire("retour.cam");

            // L'ordinateur remplit la vue : il doit le ranger pour voir la fenêtre.
            Montrer("retour.ranger");
            while (interfaces.Occupe) yield return null;
            Montrer(null);
            Transform yeux = Camera.main.transform;
            for (float t = 0f; t < attenteRegard && !Regard.Vise(yeux, fenetre.position, 8f, 25f); t += Time.deltaTime) yield return null;
            allumee.SetActive(false);
            eteinte.SetActive(true);
            yield return new WaitForSeconds(avantMoka);
            yield return Dire("retour.galerie");

            Montrer("retour.fenetre");
            while (interfaces.Occupe || !Regard.Vise(yeux, fenetre.position, 4f, 25f)) yield return null;
            pensee.Penser();
            while (!pensee.Dite || pensee.Affichee) yield return null;

            Montrer("retour.epingler");
            tableau.SuiteAEpingler = true;
            while (!tableau.Joue) yield return null;
            Montrer(null);
            while (!tableau.SuiteFinie) yield return null;
            yield return ASuivre();
        }

        void Preparer()
        {
            foreach (var objet in pris) objet.SetActive(false);
            foreach (var fini in finis) fini.enabled = false;
            prise.SetActive(true);
            piratage.Reprendre(chambre, "info", "read", "login", "door", "link", "copy");
            chambre.Identifier(chambre.Code);
            chambre.Ouvrir();
            moka.DejaAllume();
            voix.SurOrdre = true;
            lampeSalon.Allumer();
            tableau.DejaComplet();
            retenue.Retient = true;
            elias.Placer(depart.position, depart.eulerAngles.y, false);
        }

        IEnumerator Dire(string cle)
        {
            voix.Dire(piratage.Textes[cle]);
            while (voix.Phrase != null) yield return null;
        }

        void Montrer(string cle)
        {
            But = cle;
            var cadre = affichage.rootVisualElement.Q("objectif");
            cadre.style.display = cle != null ? DisplayStyle.Flex : DisplayStyle.None;
            if (cle != null) cadre.Q<Label>("objectifTexte").text = piratage.Textes[cle];
        }

        IEnumerator ASuivre()
        {
            interfaces.Bloquees = true;
            var voile = affichage.rootVisualElement.Q("voile");
            voile.AddToClassList("dehors");
            voile.Q<Label>("echecTitre").text = piratage.Textes["retour.suivre"];
            voile.Q<Label>("echecInfo").text = piratage.Textes["retour.mission"] + "\n\n" + interfaces.AideValider("retour.recommencer");
            voile.style.opacity = 0f;
            voile.style.display = DisplayStyle.Flex;
            for (float t = 0f; t < duree; t += interfaces.EnPause ? 0f : Time.unscaledDeltaTime)
            {
                voile.style.opacity = t / duree;
                yield return null;
            }
            voile.style.opacity = 1f;
            Finie = true;
            while (!interfaces.Valide || interfaces.EnPause) yield return null;
            SceneManager.LoadScene(gameObject.scene.name);
        }
    }
}
