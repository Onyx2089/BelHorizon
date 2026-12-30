using System.Collections;
using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>
    /// Moka, la vieille tour du salon. Éteint, seul son voyant clignote. Elias s'assoit devant lui et valide :
    /// le texte défile sur l'écran, puis les lampes des autres pièces se rallument une par une.
    /// </summary>
    public class Moka : Interactif
    {
        [Header("Chaise")]
        [SerializeField] DeplacementElias elias;
        [Tooltip("Sol sous la chaise.")]
        [SerializeField] Transform chaise;
        [SerializeField, Min(0.5f)] float hauteurYeuxAssis = 1.22f;
        [SerializeField] Camera vue;
        [Tooltip("Champ de vision pendant qu'Elias lit l'écran, en degrés.")]
        [SerializeField, Range(20, 90)] float champLecture = 40f;

        [Header("Écran")]
        [SerializeField] Renderer ecran;
        [SerializeField] UIDocument affichage;
        [Tooltip("Lettres affichées par seconde.")]
        [SerializeField, Min(1)] float lettresParSeconde = 20f;
        [Tooltip("Attente entre deux lignes, en secondes.")]
        [SerializeField, Min(0)] float entreLignes = 0.7f;
        [Tooltip("Attente après chaque lampe rallumée, en secondes.")]
        [SerializeField, Min(0)] float entreLampes = 1f;
        [Tooltip("Attente sur le dernier message avant de pouvoir se lever, en secondes.")]
        [SerializeField, Min(0)] float finDeLecture = 2f;

        [Header("Cassette")]
        [Tooltip("Durée d'une phrase d'Hélène, en secondes, plus un temps par lettre.")]
        [SerializeField, Min(0)] float dureePhrase = 1.4f;
        [SerializeField, Min(0)] float dureeParLettre = 0.03f;
        [Tooltip("Hauteur des barres de la voix, en points.")]
        [SerializeField, Min(1)] float hauteurVoix = 26f;

        [Header("Voyant")]
        [SerializeField] Lampes voyant;
        [Tooltip("Temps entre deux clignotements, en secondes.")]
        [SerializeField, Min(0.2f)] float periodeVoyant = 1.6f;
        [SerializeField, Min(0.05f)] float dureeVoyant = 0.3f;

        [Header("Lumières")]
        [SerializeField] Lampes lueurEcran;
        [Tooltip("Rallumées l'une après l'autre, dans cet ordre.")]
        [SerializeField] Lampes[] pieces;
        [Tooltip("Rallumées à la fin, sans rien afficher.")]
        [SerializeField] Lampes[] appareils;
        [Tooltip("Clarté de la nuit tant que tout est éteint. 1 : comme lampes allumées.")]
        [SerializeField, Range(0, 1)] float clarteEteinte = 0.4f;

        [Header("Sons")]
        [SerializeField] AudioSource son;
        [SerializeField] AudioClip bipVoyant;
        [Tooltip("Touches de clavier, une au hasard par ligne.")]
        [SerializeField] AudioClip[] touches;
        [Tooltip("D'où on entend le bip du voyant.")]
        [SerializeField] Ecoute ecoute;
        [SerializeField, Range(0, 1)] float volumeVoyant = 0.12f;
        [SerializeField, Range(0, 1)] float volumeLigne = 0.5f;

        VisualElement lignes, visage, barres;
        Label parole;
        Color ambiance;
        float clarte, clarteVoulue, champ;
        bool passe;

        public bool Allume { get; private set; }
        public bool Demarre { get; private set; }
        public VisualElement Lignes => lignes;

        public override string Invite => Demarre ? null : elias.EstAssis ? "aide.lever" : "aide.asseoir";
        public override bool APortee => !dejaAllume && (elias.EstAssis ? elias.Installe : base.APortee);
        // Au retour, on ne s'assoit plus : on branche l'ordinateur sur lui.
        bool dejaAllume;

        void Awake()
        {
            champ = vue.fieldOfView;
            ambiance = RenderSettings.ambientLight;
            clarte = clarteVoulue = clarteEteinte;
            RenderSettings.ambientLight = ambiance * clarte;
            ecran.enabled = false;
        }

        void OnEnable()
        {
            lignes = affichage.rootVisualElement.Q("moka");
            visage = affichage.rootVisualElement.Q("visage");
            barres = visage.Q("barres");
            parole = visage.Q<Label>("parole");
        }

        public override void Utiliser()
        {
            if (Demarre) return;
            if (elias.EstAssis) { elias.SeLever(); return; }
            elias.Asseoir(chaise.position, hauteurYeuxAssis, ecran.transform.position);
            elias.RegardLibre = Allume;
        }

        public override string InviteValider => Demarre ? "aide.passer" : elias.EstAssis && !Allume ? "aide.demarrer" : null;
        public override void Valider()
        {
            if (Demarre) passe = true;
            else if (!Allume) StartCoroutine(Demarrer());
        }

        void Update()
        {
            if (!Allume && !Demarre)
            {
                bool brille = Mathf.Repeat(Time.time, periodeVoyant) < dureeVoyant;
                if (brille != voyant.Puissance > 0f)
                {
                    voyant.Allumer(brille, true);
                    if (brille && ecoute.Niveau > 0f) son.PlayOneShot(bipVoyant, volumeVoyant * ecoute.Niveau);
                }
            }

            if (clarte != clarteVoulue)
            {
                clarte = Mathf.MoveTowards(clarte, clarteVoulue, Time.deltaTime * 0.2f);
                RenderSettings.ambientLight = ambiance * clarte;
            }
            bool lit = Demarre || (elias.EstAssis && !elias.RegardLibre);
            vue.fieldOfView = Mathf.Lerp(vue.fieldOfView, lit ? champLecture : champ, 1f - Mathf.Exp(-4f * Time.deltaTime));
        }

        /// <summary>Allumé d'un coup, sans rien raconter : il l'était déjà quand Elias est parti.</summary>
        public void DejaAllume()
        {
            dejaAllume = true;
            voyant.Allumer(true, true);
            ecran.enabled = true;
            lueurEcran.Allumer(true, true);
            foreach (var groupe in pieces) groupe.Allumer(true, true);
            foreach (var appareil in appareils) appareil.Allumer(true, true);
            clarte = clarteVoulue = 1f;
            RenderSettings.ambientLight = ambiance;
            lignes.Clear();
            lignes.Add(new Label(piratage.Textes["moka.pret"]) { enableRichText = false, pickingMode = PickingMode.Ignore });
            lignes.AddToClassList("moka-pret");
            Allume = true;
        }

        IEnumerator Demarrer()
        {
            Demarre = true;
            voyant.Allumer(true, true);
            yield return Attendre(0.4f);

            lignes.Clear();
            ecran.enabled = true;
            lueurEcran.Allumer(true);
            var textes = piratage.Textes;
            foreach (string ligne in textes["moka.demarrage"].Split('\n')) yield return Ecrire(ligne, entreLignes);
            clarteVoulue = 1f;
            foreach (var piece in pieces)
            {
                piece.Allumer(true);
                yield return Ecrire(textes[piece.Ligne], entreLampes);
            }
            // La lampe du salon reste éteinte : Elias l'allumera avec light.
            yield return Ecrire(textes["moka.lampe.salon"], entreLampes);
            foreach (var appareil in appareils) appareil.Allumer(true);
            yield return Ecrire("", 0f);
            yield return Ecrire(textes["moka.pret"], 0f);
            lignes.AddToClassList("moka-pret");
            Allume = true;
            yield return Attendre(finDeLecture);
            elias.RegardLibre = true;
            Demarre = false;
        }

        /// <summary>Elias s'assoit et écoute un message d'Hélène : son visage à l'écran, une phrase à la fois.</summary>
        public void Ecouter(string message, System.Action fin)
        {
            if (Demarre || !Allume) return;
            elias.Asseoir(chaise.position, hauteurYeuxAssis, ecran.transform.position);
            elias.RegardLibre = false;
            StartCoroutine(Jouer(piratage.Textes[message].Split('\n'), fin));
        }

        IEnumerator Jouer(string[] phrases, System.Action fin)
        {
            Demarre = true;
            passe = false;
            parole.text = "";
            Parler(false);
            while (!elias.Installe) yield return null;
            lignes.style.display = DisplayStyle.None;
            visage.style.display = DisplayStyle.Flex;
            yield return Attendre(0.8f);
            foreach (string phrase in phrases)
            {
                son.PlayOneShot(touches[Random.Range(0, touches.Length)], volumeLigne);
                for (float n = 0f; n < phrase.Length && !passe;)
                {
                    yield return null;
                    n += lettresParSeconde * Time.deltaTime;
                    parole.text = phrase[..Mathf.Min(phrase.Length, (int)n)];
                    Parler(true);
                }
                parole.text = phrase;
                Parler(false);
                yield return Attendre(dureePhrase + dureeParLettre * phrase.Length);
            }
            // La dernière phrase reste à l'écran.
            elias.RegardLibre = true;
            Demarre = false;
            fin();
        }

        // Barres de la voix : elles bougent quand elle parle, et se couchent quand elle se tait.
        void Parler(bool parle)
        {
            for (int i = 0; i < barres.childCount; i++)
                barres[i].style.height = parle ? 3f + hauteurVoix * Mathf.PerlinNoise(Time.time * 7f, i * 3.7f) : 3f;
        }

        IEnumerator Ecrire(string texte, float attente)
        {
            var ligne = new Label { enableRichText = false, pickingMode = PickingMode.Ignore };
            lignes.Add(ligne);
            if (passe) { ligne.text = texte; yield break; }
            if (texte != "") son.PlayOneShot(touches[Random.Range(0, touches.Length)], volumeLigne);
            for (float n = 0f; n < texte.Length;)
            {
                yield return null;
                n = passe ? texte.Length : Mathf.Min(texte.Length, n + lettresParSeconde * Time.deltaTime);
                ligne.text = texte[..(int)n];
            }
            yield return Attendre(attente);
        }

        // S'arrête dès que le joueur passe la suite.
        IEnumerator Attendre(float secondes)
        {
            for (float t = 0f; t < secondes && !passe; t += Time.deltaTime) yield return null;
        }
    }
}
