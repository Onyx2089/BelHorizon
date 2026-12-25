using UnityEngine;
using UnityEngine.InputSystem;

namespace Belhorizon
{
    /// <summary>Elias à la première personne : regarder, marcher, s'accroupir.</summary>
    [RequireComponent(typeof(CharacterController))]
    public class DeplacementElias : MonoBehaviour
    {
        [Header("Vitesses (m/s)")]
        [SerializeField, Min(0)] float vitesseDebout = 3f;
        [SerializeField, Min(0)] float vitesseAccroupi = 1.5f;

        [Header("Hauteurs (m)")]
        [SerializeField, Min(0.6f)] float tailleDebout = 1.8f;
        [SerializeField, Min(0.6f)] float tailleAccroupi = 0.9f;
        [Tooltip("Distance entre le haut du corps et les yeux.")]
        [SerializeField, Min(0)] float yeuxSousLeSommet = 0.15f;
        [Tooltip("Vitesse à laquelle Elias se baisse ou se relève, en m/s.")]
        [SerializeField, Min(0.1f)] float vitesseChangementPosture = 5f;

        [Tooltip("Durée pour s'asseoir ou se lever, en secondes.")]
        [SerializeField, Min(0.05f)] float dureeAssise = 0.9f;

        [Header("Regard")]
        [Tooltip("Degrés par point de déplacement de la souris.")]
        [SerializeField, Min(0)] float sensibilite = 0.1f;
        [SerializeField, Range(0, 90)] float angleVerticalMax = 85f;

        [Header("Commandes")]
        [Tooltip("Coché : garder la touche enfoncée. Décoché : un appui pour se baisser, un autre pour se relever.")]
        [SerializeField] bool maintenirPourSAccroupir;
        [SerializeField] InputActionReference marcher;
        [SerializeField] InputActionReference regarder;
        [SerializeField] InputActionReference accroupir;
        [SerializeField] Transform yeux;

        CharacterController corps;
        float angleVertical;
        float vitesseChute;
        Vector3 dernierAppui;

        public float TailleDebout => tailleDebout;
        public float TailleAccroupi => tailleAccroupi;
        public bool EstAccroupi { get; private set; }
        /// <summary>Vrai tant que ce qu'il fait l'oblige à rester accroupi. Après, il reprend sa posture.</summary>
        public bool AccroupiForce { get; set; }
        public bool EstAssis { get; private set; }
        /// <summary>Assis pour de bon : ni en train de s'asseoir, ni en train de se lever.</summary>
        public bool Installe => EstAssis && avancement >= 1f;
        /// <summary>Faux quand Elias, assis, garde les yeux sur ce qu'il a devant lui.</summary>
        public bool RegardLibre { get; set; } = true;
        /// <summary>Faux quand le clavier sert à autre chose (ordinateur ouvert, commande en cours de frappe).</summary>
        public bool PeutMarcher { get; set; } = true;
        /// <summary>Faux quand la souris sert à autre chose (téléphone ou ordinateur ouvert).</summary>
        public bool PeutRegarder { get; set; } = true;

        void Awake()
        {
            corps = GetComponent<CharacterController>();
            AppliquerTaille(tailleDebout);
            dernierAppui = transform.position;
        }

        void OnEnable()
        {
            marcher.action.Enable();
            regarder.action.Enable();
            accroupir.action.Enable();
            Cursor.lockState = CursorLockMode.Locked;
        }

        void OnDisable()
        {
            marcher.action.Disable();
            regarder.action.Disable();
            accroupir.action.Disable();
            Cursor.lockState = CursorLockMode.None;
        }

        void Update()
        {
            if (Time.timeScale == 0f) return;
            if (EstAssis) { ResterAssis(); return; }
            if (PeutRegarder) Regarder();
            ChangerPosture();
            Marcher();
        }

        // ---------- Assis ----------

        struct Pose { public Vector3 place; public float direction, regard, yeux; }

        Pose depuis, vers, debout;
        float avancement;
        bool seLeve;

        Pose PoseActuelle => new() { place = transform.position, direction = transform.eulerAngles.y, regard = angleVertical, yeux = yeux.localPosition.y };

        /// <summary>S'assoit à cette place, les yeux tournés vers la cible. Il se relèvera là où il était.</summary>
        public void Asseoir(Vector3 place, float hauteurYeux, Vector3 cible)
        {
            if (EstAssis) return;
            debout = depuis = PoseActuelle;
            debout.yeux = tailleDebout - yeuxSousLeSommet;
            Vector3 angles = Quaternion.LookRotation(cible - (place + Vector3.up * hauteurYeux)).eulerAngles;
            vers = new Pose { place = place, direction = angles.y, regard = Mathf.DeltaAngle(0f, angles.x), yeux = hauteurYeux };
            EstAssis = true;
            EstAccroupi = seLeve = false;
            avancement = 0f;
            corps.enabled = false;
        }

        public void SeLever()
        {
            if (!Installe) return;
            depuis = PoseActuelle;
            vers = debout;
            // Le regard reste où le joueur l'a mis. S'il était tenu sur l'écran, il revient comme avant de s'asseoir.
            if (RegardLibre) { vers.direction = depuis.direction; vers.regard = depuis.regard; }
            seLeve = true;
            avancement = 0f;
        }

        void ResterAssis()
        {
            if (avancement >= 1f)
            {
                if (PeutRegarder && RegardLibre) Regarder();
                return;
            }
            avancement = Mathf.Min(1f, avancement + Time.deltaTime / dureeAssise);
            float t = Mathf.SmoothStep(0f, 1f, avancement);
            transform.SetPositionAndRotation(Vector3.Lerp(depuis.place, vers.place, t), Quaternion.Euler(0f, Mathf.LerpAngle(depuis.direction, vers.direction, t), 0f));
            angleVertical = Mathf.Lerp(depuis.regard, vers.regard, t);
            yeux.localRotation = Quaternion.Euler(angleVertical, 0f, 0f);
            yeux.localPosition = Vector3.up * Mathf.Lerp(depuis.yeux, vers.yeux, t);
            if (avancement < 1f || !seLeve) return;
            EstAssis = false;
            Placer(debout.place, vers.direction, false);
            angleVertical = vers.regard;
            yeux.localRotation = Quaternion.Euler(angleVertical, 0f, 0f);
        }

        // Pas de deltaTime ici : le regard doit rester normal pendant le ralenti.
        void Regarder()
        {
            Vector2 souris = regarder.action.ReadValue<Vector2>() * sensibilite;
            transform.Rotate(0f, souris.x, 0f);
            angleVertical = Mathf.Clamp(angleVertical - souris.y, -angleVerticalMax, angleVerticalMax);
            yeux.localRotation = Quaternion.Euler(angleVertical, 0f, 0f);
        }

        void ChangerPosture()
        {
            if (PeutMarcher)
            {
                if (maintenirPourSAccroupir) EstAccroupi = accroupir.action.IsPressed();
                else if (accroupir.action.WasPressedThisFrame()) EstAccroupi = !EstAccroupi;
            }

            float cible = EstAccroupi || AccroupiForce ? tailleAccroupi : tailleDebout;
            if (!Mathf.Approximately(corps.height, cible))
                AppliquerTaille(Mathf.MoveTowards(corps.height, cible, vitesseChangementPosture * Time.deltaTime));
        }

        void Marcher()
        {
            Vector2 entree = PeutMarcher ? Vector2.ClampMagnitude(marcher.action.ReadValue<Vector2>(), 1f) : Vector2.zero;
            Vector3 direction = transform.right * entree.x + transform.forward * entree.y;
            float vitesse = EstAccroupi ? vitesseAccroupi : vitesseDebout;

            vitesseChute = corps.isGrounded ? -1f : vitesseChute + Physics.gravity.y * Time.deltaTime;
            float hauteur = transform.position.y;
            corps.Move((direction * vitesse + Vector3.up * vitesseChute) * Time.deltaTime);

            // Dans un angle entre deux meubles, le corps peut se percher sur leur bord : ni sol sous les pieds, ni chute.
            // Il reprend alors sa place d'avant. Une marche d'escalier, plus basse, compte comme un sol.
            if (SolSousLesPieds()) dernierAppui = transform.position;
            else if (transform.position.y > hauteur - 0.001f) Deplacer(dernierAppui);
        }

        bool SolSousLesPieds() => Physics.Raycast(transform.position + Vector3.up * 0.05f, Vector3.down,
            0.05f + corps.stepOffset - corps.skinWidth, Physics.DefaultRaycastLayers, QueryTriggerInteraction.Ignore);

        void Deplacer(Vector3 position)
        {
            corps.enabled = false;
            transform.position = position;
            corps.enabled = true;
            Physics.SyncTransforms();
        }

        /// <summary>Déplace Elias d'un coup, sans traverser le décor.</summary>
        public void Placer(Vector3 position, float direction, bool accroupi)
        {
            transform.rotation = Quaternion.Euler(0f, direction, 0f);
            Deplacer(position);
            dernierAppui = position;
            angleVertical = vitesseChute = 0f;
            yeux.localRotation = Quaternion.identity;
            EstAccroupi = accroupi;
            AppliquerTaille(accroupi ? tailleAccroupi : tailleDebout);
        }

        void AppliquerTaille(float taille)
        {
            corps.height = taille;
            corps.center = new Vector3(0f, taille / 2f, 0f);
            yeux.localPosition = new Vector3(0f, taille - yeuxSousLeSommet, 0f);
        }
    }
}
