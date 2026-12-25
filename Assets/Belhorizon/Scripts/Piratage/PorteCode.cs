using UnityEngine;

namespace Belhorizon
{
    /// <summary>Porte à code : identification avec login, puis ouverture un moment avec door.</summary>
    public class PorteCode : MonoBehaviour
    {
        [Header("Code")]
        [Tooltip("Vide : pas de code, le réseau suffit pour l'ouvrir.")]
        [SerializeField] string code = "4719";
        [SerializeField, Min(1)] int erreursMax = 3;
        [Tooltip("Durée du blocage après trop d'erreurs, en secondes. Aucune alarme.")]
        [SerializeField, Min(0)] float dureeBlocage = 15f;

        [Header("Ouverture")]
        [Tooltip("En secondes. 0 : elle reste ouverte.")]
        [SerializeField, Min(0)] float dureeOuverture = 10f;
        [Tooltip("Durée du mouvement, en secondes.")]
        [SerializeField, Min(0.01f)] float dureeMouvement = 0.4f;
        [Tooltip("Déplacement de la porte ouverte. Elle glisse dans le mur.")]
        [SerializeField] Vector3 glissement = new(0f, 0f, 1.21f);
        [Tooltip("La porte ne se referme pas tant qu'Elias est dans le passage.")]
        [SerializeField] CharacterController elias;
        [Tooltip("La salle derrière la porte. Tant qu'un garde s'y trouve, la porte ne se referme pas seule, et elle s'ouvre pour le laisser sortir.")]
        [SerializeField] ZoneAuSol salle;
        [Tooltip("Distance à laquelle elle s'ouvre pour un garde qui sort, en mètres.")]
        [SerializeField, Min(0)] float distanceSortie = 1.8f;

        Garde[] gardes;
        Vector3 positionFermee, tailleFermee;
        Bounds passage;
        float glisse;
        int erreurs;

        public string Code => code;
        public bool SansCode => string.IsNullOrEmpty(code);
        public float DureeBlocage => dureeBlocage;
        public float DureeOuverture => dureeOuverture;
        /// <summary>Elle reste ouverte tant qu'on ne la referme pas.</summary>
        public bool SansDuree => dureeOuverture <= 0f;
        public int EssaisRestants => erreursMax - erreurs;
        public int ErreursMax => erreursMax;
        public bool CodeAccepte { get; private set; }
        public float BlocageRestant { get; private set; }
        public float OuvertureRestante { get; private set; }
        /// <summary>Vrai quand un garde peut s'y engager : grande ouverte, et pas en train de se refermer.</summary>
        public bool Praticable { get; private set; }
        public bool Ouverte => OuvertureRestante > 0f || glisse > 0f;

        void Awake()
        {
            passage = Preparer();
            CodeAccepte = SansCode;
            gardes = FindObjectsByType<Garde>(FindObjectsInactive.Include);
        }

        /// <summary>Retient la place de la porte fermée. Renvoie l'espace qui doit être libre pour qu'elle bouge.</summary>
        protected virtual Bounds Preparer()
        {
            positionFermee = transform.position;
            tailleFermee = transform.localScale;
            return new Bounds(positionFermee, tailleFermee);
        }

        /// <summary>Vrai si le code est bon. À la dernière erreur permise, la porte se bloque.</summary>
        public bool Identifier(string essai)
        {
            if (essai == code)
            {
                CodeAccepte = true;
                erreurs = 0;
                return true;
            }
            if (++erreurs >= erreursMax)
            {
                erreurs = 0;
                BlocageRestant = dureeBlocage;
            }
            return false;
        }

        /// <summary>Vrai pendant une alerte : fermée, la porte refuse de s'ouvrir. Ouverte, on peut encore la refermer.</summary>
        public bool Verrouillee { get; set; }
        /// <summary>Coupure : la serrure tient sur sa batterie, mais seul le clavier de la porte répond.</summary>
        public bool SansCourant { get; set; }

        public void Ouvrir()
        {
            if (!Verrouillee) OuvertureRestante = SansDuree ? Mathf.Infinity : dureeOuverture;
        }

        /// <summary>Referme sans attendre la fin du délai. Faux si quelqu'un est dans le passage.</summary>
        public bool Fermer()
        {
            if (PassageOccupe()) return false;
            OuvertureRestante = 0f;
            Praticable = false;
            return true;
        }

        public bool EstDansLaSalle(Vector3 position) => salle != null && salle.Contient(position);

        /// <summary>Remet la porte fermée, d'un coup. Le code reste accepté.</summary>
        public void Refermer()
        {
            Verrouillee = Praticable = false;
            OuvertureRestante = 0f;
            Glisser(0f);
        }

        void Update()
        {
            BlocageRestant = Mathf.Max(0f, BlocageRestant - Time.deltaTime);
            GardeDansLaSalle(out bool dedans, out bool sort);
            if (!dedans) OuvertureRestante = Mathf.Max(0f, OuvertureRestante - Time.deltaTime);

            bool ouvrir = OuvertureRestante > 0f || sort || (glisse > 0f && PassageOccupe());
            float suivant = Mathf.MoveTowards(glisse, ouvrir ? 1f : 0f, Time.deltaTime / dureeMouvement);
            if (suivant != glisse && !(SArreteSiOccupe && PassageOccupe())) Glisser(suivant);
            Praticable = ouvrir && glisse > 0.9f;
        }

        void Glisser(float avancement)
        {
            glisse = avancement;
            Placer(glisse);
        }

        /// <summary>Vrai si elle attend qu'on s'écarte, au lieu de repartir dans l'autre sens.</summary>
        protected virtual bool SArreteSiOccupe => false;

        /// <summary>Place la porte. 0 : fermée, 1 : ouverte.</summary>
        protected virtual void Placer(float avancement)
        {
            transform.position = positionFermee + glissement * Mathf.SmoothStep(0f, 1f, avancement);
            // Un peu plus fine que le mur dans lequel elle glisse, pour y disparaître.
            transform.localScale = avancement > 0f ? Vector3.Scale(tailleFermee, new Vector3(0.9f, 1f, 1f)) : tailleFermee;
        }

        void GardeDansLaSalle(out bool dedans, out bool sort)
        {
            dedans = sort = false;
            foreach (var garde in gardes)
            {
                if (!garde.isActiveAndEnabled || !EstDansLaSalle(garde.transform.position)) continue;
                dedans = true;
                Vector3 vers = garde.transform.position - positionFermee;
                vers.y = 0f;
                sort |= vers.magnitude <= distanceSortie;
            }
        }

        bool PassageOccupe()
        {
            if (passage.Intersects(elias.bounds)) return true;
            foreach (var garde in gardes)
                if (garde.isActiveAndEnabled && passage.Intersects(garde.GetComponent<Collider>().bounds)) return true;
            return false;
        }
    }
}
