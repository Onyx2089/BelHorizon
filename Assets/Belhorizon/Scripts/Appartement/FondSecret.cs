using UnityEngine;

namespace Belhorizon
{
    /// <summary>Passage du dressing : on écarte les vêtements, le fond coulisse dans l'épaisseur du mur et reste ouvert.</summary>
    [RequireComponent(typeof(AudioSource))]
    public class FondSecret : Interactif
    {
        [SerializeField] Transform fond;
        [SerializeField] Transform collision;
        [Tooltip("Vêtements sur la tringle, au milieu tant que c'est fermé.")]
        [SerializeField] Transform[] vetements;
        [Tooltip("Zone à viser. Elle bloque aussi le passage jusqu'à l'ouverture.")]
        [SerializeField] Collider zone;
        [Tooltip("Place du vêtement le plus au bord une fois écarté, depuis le milieu, en mètres.")]
        [SerializeField, Min(0)] float bord = 0.612f;
        [Tooltip("Écart entre deux vêtements serrés, en mètres.")]
        [SerializeField, Min(0)] float serre = 0.078f;
        [Tooltip("Épaisseur d'un vêtement serré : 1 = inchangée.")]
        [SerializeField, Range(0.3f, 1)] float epaisseur = 0.72f;
        [Tooltip("Angle des vêtements serrés, en degrés.")]
        [SerializeField, Range(0, 45)] float angleSerre = 5f;
        [Tooltip("Déplacement vers la droite, en mètres.")]
        [SerializeField, Min(0)] float course = 1f;
        [Tooltip("Durée pour s'ouvrir, en secondes.")]
        [SerializeField, Min(0.1f)] float duree = 2.2f;
        [Tooltip("Joué quand on écarte les vêtements. Il dure le temps de l'ouverture.")]
        [SerializeField] AudioClip frottement;
        [SerializeField, Range(0, 1)] float volume = 0.4f;

        AudioSource source;
        Vector3 placeFond, placeCollision;
        (Vector3 place, Quaternion tour, Vector3 taille, float but, float angle)[] depart;
        float avancement;
        bool pousse;

        public bool Ouvert => avancement >= 1f;
        // Le téléphone d'abord : c'est lui qui donne l'indice.
        protected override bool EnService => !pousse && piratage.ATelephone;
        // On vise les vêtements, n'importe où. Le fond, lui, ne répond pas.
        public override bool APortee => isActiveAndEnabled && EnService && yeux != null
            && zone.Raycast(new Ray(yeux.position, yeux.forward), out _, distance);
        public override string Invite => "aide.ecarter";

        void Awake()
        {
            source = GetComponent<AudioSource>();
            placeFond = fond.localPosition;
            placeCollision = collision.localPosition;
            depart = new (Vector3, Quaternion, Vector3, float, float)[vetements.Length];
            for (int i = 0; i < vetements.Length; i++)
            {
                float x = vetements[i].localPosition.x;
                float cote = Mathf.Sign(x - placeFond.x);
                // Le plus près du bord d'abord, les autres se serrent contre lui.
                int rang = 0;
                foreach (var autre in vetements)
                    if ((autre.localPosition.x - x) * cote > 0) rang++;
                depart[i] = (vetements[i].localPosition, vetements[i].localRotation, vetements[i].localScale,
                    placeFond.x + cote * (bord - serre * rang), angleSerre * (i % 2 == 0 ? 1f : 0.3f));
            }
        }

        public override void Utiliser()
        {
            if (pousse) return;
            pousse = true;
            if (frottement) source.PlayOneShot(frottement, volume);
        }

        void Update()
        {
            if (!pousse || Ouvert) return;
            avancement = Mathf.Min(1f, avancement + Time.deltaTime / duree);
            // Les vêtements s'écartent d'abord, le fond suit.
            float ecart = Mathf.SmoothStep(0f, 1f, Mathf.InverseLerp(0f, 0.65f, avancement));
            for (int i = 0; i < vetements.Length; i++)
            {
                var d = depart[i];
                vetements[i].localPosition = new Vector3(Mathf.Lerp(d.place.x, d.but, ecart), d.place.y, d.place.z);
                vetements[i].localRotation = Quaternion.Slerp(d.tour, Quaternion.Euler(0, d.angle, 0), ecart);
                vetements[i].localScale = new Vector3(d.taille.x * Mathf.Lerp(1f, epaisseur, ecart), d.taille.y, d.taille.z);
            }
            Vector3 glisse = Vector3.right * (course * Mathf.SmoothStep(0f, 1f, Mathf.InverseLerp(0.35f, 1f, avancement)));
            fond.localPosition = placeFond + glisse;
            collision.localPosition = placeCollision + glisse;
            if (Ouvert) zone.enabled = false;
        }
    }
}
