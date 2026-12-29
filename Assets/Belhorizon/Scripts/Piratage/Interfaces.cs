using System.Linq;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Ouvre et ferme le téléphone et l'ordinateur, ralentit le temps et gère la pause.</summary>
    public class Interfaces : MonoBehaviour
    {
        [Header("Temps")]
        [Tooltip("Vitesse du jeu quand le téléphone ou l'ordinateur est ouvert.")]
        [SerializeField, Range(0.05f, 1f)] float ralenti = 0.3f;
        [Tooltip("Option : tout s'arrête dès qu'on ouvre le téléphone ou l'ordinateur.")]
        [SerializeField] bool pauseAutomatique;

        [Header("Place à l'écran")]
        [Tooltip("Hauteur du téléphone, en part de la hauteur de la vue.")]
        [SerializeField, Range(0.3f, 1f)] float hauteurTelephone = 0.92f;
        [Tooltip("Part de la vue que l'ordinateur remplit.")]
        [SerializeField, Range(0.3f, 1f)] float tailleOrdinateur = 0.87f;
        [Tooltip("De combien l'ordinateur est remonté pour laisser voir les mains, en part de la hauteur de la vue.")]
        [SerializeField, Range(0f, 0.2f)] float remonteeOrdinateur = 0.05f;

        [Tooltip("Durée pour sortir ou ranger l'objet, en secondes réelles. 0 : pas d'animation.")]
        [SerializeField, Min(0)] float dureeSortie = 0.25f;

        [Tooltip("Option : affiche les touches utiles en bas de l'écran.")]
        [SerializeField] bool afficherTouches = true;

        [Tooltip("Durée d'un message comme « Code noté », en secondes réelles.")]
        [SerializeField, Min(0)] float dureeAnnonce = 4f;

        [Header("Commandes")]
        [SerializeField] InputActionReference marcher;
        [SerializeField] InputActionReference accroupir;
        [SerializeField] InputActionReference telephone;
        [SerializeField] InputActionReference ordinateur;
        [Tooltip("Entrée : allumer Moka, passer, recommencer.")]
        [SerializeField] InputActionReference ecrire;
        [SerializeField] InputActionReference fermer;
        [Tooltip("Prendre un objet, ou utiliser un clavier.")]
        [SerializeField] InputActionReference prendre;
        [SerializeField] InputActionReference pause;
        [Tooltip("Demander un indice à Moka. Vide s'il n'est pas dans ce lieu.")]
        [SerializeField] InputActionReference indice;
        [Tooltip("À maintenir pour tourner la tête quand le téléphone est ouvert.")]
        [SerializeField] InputActionReference pivoter;

        [Header("Objets")]
        [SerializeField] DeplacementElias elias;
        [SerializeField] EcranPiratage ecranTelephone;
        [Tooltip("Vide si l'ordinateur n'existe pas dans ce lieu.")]
        [SerializeField] EcranPiratage ecranOrdinateur;
        [SerializeField] Camera vue;
        [SerializeField] Transform objetTelephone;
        [SerializeField] Transform objetOrdinateur;
        [SerializeField] UIDocument affichagePause;
        [SerializeField] Piratage piratage;
        [SerializeField] VoixMoka moka;

        // Taille des objets avant mise à l'échelle, coque comprise (1 unité = 1 point d'interface).
        static Vector2 TailleTelephone => new(380, 782);
        static Vector2 TailleOrdinateur => new(1108, 698);

        InputActionReference[] Actions => new[] { telephone, ordinateur, ecrire, fermer, prendre, pause, pivoter, indice }.Where(a => a != null).ToArray();

        // 0 : rangé, 1 : devant les yeux.
        float sortieTelephone, sortieOrdinateur;

        /// <summary>Vrai pendant qu'un objet monte ou descend.</summary>
        public bool EnMouvement => sortieTelephone != (ecranTelephone.Ouvert ? 1f : 0f) || sortieOrdinateur != (OrdinateurOuvert ? 1f : 0f);
        bool OrdinateurOuvert => ecranOrdinateur != null && ecranOrdinateur.Ouvert;
        public bool EnPause { get; private set; }
        /// <summary>Vrai quand Elias ne peut plus rien faire, par exemple attrapé. Seule la pause marche encore.</summary>
        public bool Bloquees
        {
            get => bloquees;
            set { bloquees = value; if (value) Basculer(null); }
        }
        bool bloquees;
        /// <summary>Vrai pendant une animation que la touche pour valider peut passer.</summary>
        public bool Passable { get; set; }
        /// <summary>Vrai quand une pensée d'Elias gênerait : il lit un écran, ou une animation passe.</summary>
        public bool Occupe => bloquees || Ouvert != null || Assis;
        public bool Assis => elias.EstAssis;
        public bool AfficherTouches { get => afficherTouches; set => afficherTouches = value; }
        public bool PauseAutomatique { get => pauseAutomatique; set => pauseAutomatique = value; }
        public EcranPiratage Ouvert => ecranTelephone.Ouvert ? ecranTelephone : OrdinateurOuvert ? ecranOrdinateur : null;

        void OnEnable()
        {
            foreach (var action in Actions) action.action.Enable();
            piratage.Annonce += Annoncer;
        }

        void OnDisable()
        {
            foreach (var action in Actions) action.action.Disable();
            Time.timeScale = 1f;
            piratage.Annonce -= Annoncer;
        }

        Interactif[] interactifs;
        Label textePause, aide, annonce, invite, pensee;
        VisualElement voix;
        float finAnnonce;
        (EcranPiratage, bool, bool, bool, bool, bool, bool, bool, string) situationAide;

        void Start()
        {
            interactifs = FindObjectsByType<Interactif>(FindObjectsInactive.Include);
            textePause = affichagePause.rootVisualElement.Q<Label>("pause");
            textePause.text = piratage.Textes["ui.pause"];
            aide = affichagePause.rootVisualElement.Q<Label>("aide");
            invite = affichagePause.rootVisualElement.Q<Label>("invite");
            annonce = affichagePause.rootVisualElement.Q<Label>("annonce");
            pensee = affichagePause.rootVisualElement.Q<Label>("pensee");
            voix = affichagePause.rootVisualElement.Q("voixFond");
        }

        void Annoncer(string texte)
        {
            annonce.text = texte;
            finAnnonce = Time.unscaledTime + dureeAnnonce;
        }

        void Update()
        {
            if (pause.action.WasPressedThisFrame()) EnPause = !EnPause;

            if (!bloquees && !elias.EstAssis)
            {
                if (telephone.action.WasPressedThisFrame() && piratage.ATelephone) Basculer(ecranTelephone);
                else if (ordinateur.action.WasPressedThisFrame() && piratage.AOrdinateur && ecranOrdinateur != null) Basculer(ecranOrdinateur);
                else if (fermer.action.WasPressedThisFrame()) Basculer(null);
            }
            if (AIndice && !bloquees && !EnPause && indice.action.WasPressedThisFrame()) moka.DonnerIndice();
            Interagir();
            Appliquer();
        }

        bool AIndice => moka != null && moka.AUnIndice;

        // Prendre un objet ou utiliser un clavier demande d'avoir les mains libres.
        void Interagir()
        {
            Interactif proche = null;
            if (!bloquees && !EnPause && Ouvert == null)
                foreach (var objet in interactifs)
                    // Deux objets côte à côte : celui qu'il regarde le mieux.
                    if (objet.APortee && (proche == null || objet.Ecart < proche.Ecart)) proche = objet;
            if (proche != null && proche.InviteValider != null && ecrire.action.WasPressedThisFrame()) { proche.Valider(); proche = null; }
            else if (proche != null && proche.Invite != null && prendre.action.WasPressedThisFrame()) { Utiliser(proche); proche = null; }
            invite.style.display = proche != null ? DisplayStyle.Flex : DisplayStyle.None;
            if (proche == null) return;
            // Quand on lit un papier ou l'écran de Moka : ne pas cacher le texte.
            invite.parent.EnableInClassList("invite-bas", proche.Invite == null || proche is MotAffiche { Ouvert: true });
            invite.text = string.Join("  ·  ", new[]
            {
                proche.InviteValider is { } valider ? Aide(valider, ecrire) : null, proche.Invite is { } utiliser ? Aide(utiliser, prendre) : null,
            }.Where(l => l != null));
        }

        /// <summary>Elias vient de prendre ou d'utiliser quelque chose à cet endroit.</summary>
        public event System.Action<Vector3> Geste;

        void Utiliser(Interactif objet)
        {
            Vector3 place = objet.transform.position;
            objet.Utiliser();
            // Un objet lu vient seul devant les yeux, sans la main.
            if (!elias.EstAssis && objet is not MotAffiche) Geste?.Invoke(place);
        }

        void Basculer(EcranPiratage ecran)
        {
            bool ouvrir = ecran != null && !ecran.Ouvert;
            ecranTelephone.Ouvrir(ouvrir && ecran == ecranTelephone);
            if (ecranOrdinateur != null) ecranOrdinateur.Ouvrir(ouvrir && ecran == ecranOrdinateur);
            if (pauseAutomatique) EnPause = ouvrir;
        }

        void Appliquer()
        {
            var ouvert = Ouvert;
            Time.timeScale = EnPause ? 0f : ouvert != null ? ralenti : 1f;

            bool tourne = ouvert == ecranTelephone && pivoter.action.IsPressed();
            // L'ordinateur se pose sur les genoux : pas besoin de table.
            elias.AccroupiForce = OrdinateurOuvert;
            elias.PeutRegarder = !bloquees && (ouvert == null || tourne);
            elias.PeutMarcher = !bloquees && (ouvert == null || ouvert == ecranTelephone);
            UnityEngine.Cursor.lockState = ouvert == null || tourne ? CursorLockMode.Locked : CursorLockMode.None;
            textePause.style.display = EnPause ? DisplayStyle.Flex : DisplayStyle.None;
            bool annoncee = Time.unscaledTime < finAnnonce;
            annonce.style.display = annoncee ? DisplayStyle.Flex : DisplayStyle.None;
            // La touche est en bas : l'annonce monte au-dessus, et y reste jusqu'à la fin, sauf si Elias pense quelque chose à cet endroit.
            if (!annoncee || pensee.style.display == DisplayStyle.Flex) annonce.parent.RemoveFromClassList("annonce-haut");
            else if (invite.style.display == DisplayStyle.Flex && invite.parent.ClassListContains("invite-bas")) annonce.parent.AddToClassList("annonce-haut");
            // Le bandeau de Moka laisse la place au téléphone, et aux onglets de l'ordinateur.
            voix.EnableInClassList("voix-tel", ouvert == ecranTelephone);
            voix.EnableInClassList("voix-ordi", OrdinateurOuvert);
            AfficherAide(ouvert);
        }

        // ---------- Touches affichées ----------

        void AfficherAide(EcranPiratage ouvert)
        {
            aide.style.display = afficherTouches && (!bloquees || Passable) ? DisplayStyle.Flex : DisplayStyle.None;
            var situation = (ouvert, elias.EstAccroupi, EnPause, elias.EstAssis, piratage.ATelephone, piratage.AOrdinateur, AIndice, Passable, Keyboard.current?.keyboardLayout);
            if (aide.text != "" && situation.Equals(situationAide)) return;
            situationAide = situation;

            string pauseOuReprendre = Aide(EnPause ? "aide.reprendre" : "aide.pause", pause);
            string aideMoka = AIndice ? Aide("aide.indice", indice) : null;
            string[] lignes;
            if (Passable)
                lignes = new[] { Aide("aide.passer", ecrire), pauseOuReprendre };
            else if (ouvert == ecranTelephone)
                lignes = new[] { Aide("aide.pivoter", pivoter), Aide("aide.ranger", fermer), aideMoka, pauseOuReprendre };
            else if (ouvert != null)
                lignes = new[] { Aide("aide.ranger", fermer), aideMoka, pauseOuReprendre };
            else if (elias.EstAssis)
                lignes = new[] { aideMoka, pauseOuReprendre };
            else
                lignes = new[]
                {
                    Aide("aide.marcher", marcher), Aide(elias.EstAccroupi ? "aide.relever" : "aide.accroupir", accroupir),
                    piratage.ATelephone ? Aide("aide.telephone", telephone) : null, piratage.AOrdinateur ? Aide("aide.ordinateur", ordinateur) : null, aideMoka, pauseOuReprendre,
                };
            aide.text = string.Join("  ·  ", lignes.Where(l => l != null));
        }

        /// <summary>La touche pour valider vient d'être appuyée.</summary>
        public bool Valide => ecrire.action.WasPressedThisFrame();
        /// <summary>Texte où {0} devient la touche pour valider.</summary>
        public string AideValider(string cle) => Aide(cle, ecrire);

        string Aide(string cle, InputActionReference action) => piratage.Textes.Avec(cle, NomTouche(action.action));

        // Nom de la touche réglée, tel qu'il est écrit sur le clavier du joueur.
        string NomTouche(InputAction action)
        {
            if (!action.bindings[0].isComposite) return NomTouche(action, 0);
            string nom = "";
            foreach (string sens in new[] { "up", "left", "down", "right" })
                nom += NomTouche(action, action.bindings.IndexOf(b => b.isPartOfComposite && b.name == sens));
            return nom;
        }

        string NomTouche(InputAction action, int i)
        {
            string chemin = action.bindings[i].effectivePath;
            string cle = "touche." + chemin[(chemin.LastIndexOf('/') + 1)..];
            return piratage.Textes.Existe(cle) ? piratage.Textes[cle] : action.GetBindingDisplayString(i);
        }

        // Tenus tout près des yeux, à l'intérieur du corps d'Elias : ils ne traversent jamais un mur.
        void LateUpdate()
        {
            const float distance = 0.17f;
            float hauteur = 2f * distance * Mathf.Tan(vue.fieldOfView * 0.5f * Mathf.Deg2Rad);
            float largeur = hauteur * vue.aspect;

            float echelle = hauteur * hauteurTelephone / TailleTelephone.y;
            float marge = hauteur * (1f - hauteurTelephone) / 2f;
            objetTelephone.localScale = Vector3.one * echelle;
            Vector3 place = new(largeur / 2f - marge - TailleTelephone.x * echelle / 2f, 0f, distance);
            Animer(objetTelephone, ecranTelephone.Ouvert, ref sortieTelephone, place, hauteur);

            if (ecranOrdinateur == null) return;
            objetOrdinateur.localScale = Vector3.one * Mathf.Min(hauteur / TailleOrdinateur.y, largeur / TailleOrdinateur.x) * tailleOrdinateur;
            Animer(objetOrdinateur, ecranOrdinateur.Ouvert, ref sortieOrdinateur, new Vector3(0f, hauteur * remonteeOrdinateur, distance), hauteur);
        }

        // L'objet monte depuis le bas de la vue. En temps réel : ni le ralenti ni la pause ne le freinent.
        void Animer(Transform objet, bool ouvert, ref float sortie, Vector3 place, float hauteurVue)
        {
            float pas = dureeSortie > 0f ? Time.unscaledDeltaTime / dureeSortie : 1f;
            sortie = Mathf.MoveTowards(sortie, ouvert ? 1f : 0f, pas);
            objet.gameObject.SetActive(sortie > 0f);
            float reste = 1f - Mathf.SmoothStep(0f, 1f, sortie);
            objet.localPosition = place + Vector3.down * (hauteurVue * 1.05f * reste);
        }
    }
}
