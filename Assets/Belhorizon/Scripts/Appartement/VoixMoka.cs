using System.Linq;
using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>
    /// Ce que Moka dit dans un bandeau, une fois allumé : une phrase par nouveauté, jamais répétée,
    /// et un indice seulement si on le demande. Les textes sont dans fr.txt.
    /// </summary>
    [RequireComponent(typeof(AudioSource))]
    public class VoixMoka : MonoBehaviour
    {
        // Avancée d'Elias dans l'appartement. Textes : « voix.scan » et « indice.scan », par exemple. Sans texte : Moka se tait.
        static readonly string[] Etapes = { "allume", "telephone", "scan", "lampe", "ordinateur", "cable", "info", "message", "photo", "code", "porte", "signal", "cassette", "fin" };
        static readonly int Signal = System.Array.IndexOf(Etapes, "signal");

        [SerializeField] Moka moka;
        [SerializeField] Piratage piratage;
        [SerializeField] UIDocument affichage;
        [SerializeField] Eclairage lampe;
        [SerializeField] Document message;
        [SerializeField] PorteCode porte;
        [SerializeField] TableauEnquete tableau;

        [Header("Bandeau")]
        [Tooltip("Attente avant de parler, en secondes réelles.")]
        [SerializeField, Min(0)] float delai = 0.8f;
        [Tooltip("Durée d'affichage, en secondes réelles, plus un temps par lettre.")]
        [SerializeField, Min(0)] float duree = 3f;
        [SerializeField, Min(0)] float dureeParLettre = 0.07f;

        [Tooltip("Silence entre la chambre d'Elias ouverte et le signal d'Hélène, en secondes réelles.")]
        [SerializeField, Min(0)] float avantSignal = 3f;

        [Header("Bips")]
        [SerializeField, Range(0, 1)] float volume = 0.12f;
        [SerializeField, Min(1)] int nombreBips = 3;
        [SerializeField, Min(0.05f)] float entreBips = 0.11f;

        AudioSource son;
        AudioClip bip;
        VisualElement bandeau;
        Label texte;
        int etape = -1, bips;
        float attente, reste, prochainBip, silence;

        string Cle(string genre) => etape < 0 ? null : genre + "." + Etapes[etape];
        // Une fois le signal capté, il aide à compléter le tableau, dans n'importe quel ordre.
        string CleIndice => etape < Signal || tableau.Complet ? Cle("indice") : tableau.AEcouter ? "indice.ecouter" : tableau.AEpingler ? "indice.epingler" : "indice.piece." + tableau.Manque;
        /// <summary>Phrase affichée, ou null.</summary>
        public string Phrase => reste > 0f ? texte.text : null;
        /// <summary>Vrai si Moka peut aider maintenant.</summary>
        public bool AUnIndice => etape >= 0 && !tableau.Joue && piratage.Textes.Existe(CleIndice);

        void Awake()
        {
            son = GetComponent<AudioSource>();
            bip = Moka.Bip(760f, 0.05f);
        }

        void OnEnable()
        {
            bandeau = affichage.rootVisualElement.Q("voix");
            texte = affichage.rootVisualElement.Q<Label>("voixTexte");
        }

        void Start() => affichage.rootVisualElement.Q<Label>("voixNom").text = piratage.Textes["MOK-01.nom"];

        void OnDestroy() => Destroy(bip);

        bool Atteinte(string nom) => nom switch
        {
            "allume" => true,
            "telephone" => piratage.ATelephone,
            "scan" => piratage.Appareils.Any(piratage.EstTrouve),
            "lampe" => lampe.Allume,
            "ordinateur" => piratage.AOrdinateur,
            "cable" => piratage.PriseBranchee != null,
            "info" => piratage.Connait("read"),
            "message" => message.Lu,
            "photo" => piratage.ConnaitCode(porte),
            "code" => porte.CodeAccepte,
            "porte" => porte.Ouverte,
            "signal" => silence >= avantSignal,
            "cassette" => etape >= Signal && tableau.AEcouter,
            "fin" => tableau.Complet,
            _ => false,
        };

        public void DonnerIndice()
        {
            if (AUnIndice) Dire(piratage.Textes[CleIndice]);
        }

        void Dire(string phrase)
        {
            texte.text = phrase;
            attente = 0f;
            reste = duree + dureeParLettre * phrase.Length;
            bips = nombreBips;
            prochainBip = 0f;
        }

        void Update()
        {
            // En temps réel : le ralenti ne le freine pas, la pause l'arrête.
            if (!moka.Allume || Time.timeScale == 0f) return;
            if (moka.Demarre || tableau.Joue)
            {
                reste = 0f;
                bandeau.style.display = DisplayStyle.None;
                return;
            }
            // On ne revient jamais en arrière, et sauter une étape ne le fait pas parler deux fois.
            for (int i = Etapes.Length - 1; i > etape; i--)
            {
                if (!Atteinte(Etapes[i])) continue;
                etape = i;
                attente = piratage.Textes.Existe(Cle("voix")) ? Mathf.Max(delai, 0.001f) : 0f;
                reste = 0f;
                break;
            }

            if (etape >= Signal && attente <= 0f) tableau.Eclairer();
            float pas = Time.unscaledDeltaTime;
            reste = Mathf.Max(0f, reste - pas);
            if (etape >= 0 && Etapes[etape] == "porte" && attente <= 0f && reste <= 0f) silence += pas;
            if (attente > 0f && (attente -= pas) <= 0f) Dire(piratage.Textes[Cle("voix")]);
            if (bips > 0 && (prochainBip -= pas) <= 0f)
            {
                son.pitch = Random.Range(0.85f, 1.25f);
                son.PlayOneShot(bip, volume);
                bips--;
                prochainBip = entreBips;
            }
            bandeau.style.display = reste > 0f ? DisplayStyle.Flex : DisplayStyle.None;
        }
    }
}
