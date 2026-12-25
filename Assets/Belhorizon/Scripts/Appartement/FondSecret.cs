using UnityEngine;

namespace Belhorizon
{
    /// <summary>Fond de la penderie : poussé, il coulisse dans l'épaisseur du mur et reste ouvert.</summary>
    [RequireComponent(typeof(AudioSource))]
    public class FondSecret : Interactif
    {
        [SerializeField] Transform fond;
        [SerializeField] Transform collision;
        [Tooltip("Déplacement vers la droite, en mètres.")]
        [SerializeField, Min(0)] float course = 1f;
        [Tooltip("Durée pour s'ouvrir, en secondes.")]
        [SerializeField, Min(0.1f)] float duree = 1.6f;
        [SerializeField, Range(0, 1)] float volume = 0.4f;

        AudioSource source;
        Collider surface;
        AudioClip frottement;
        Vector3 placeFond, placeCollision;
        float avancement;
        bool pousse;

        public bool Ouvert => avancement >= 1f;
        // Le téléphone d'abord : c'est lui qui donne l'indice.
        protected override bool EnService => !pousse && piratage.ATelephone;
        // Le fond est grand et on est tout contre : regarder n'importe quel endroit de sa surface suffit.
        public override bool APortee => isActiveAndEnabled && EnService && yeux != null
            && surface.Raycast(new Ray(yeux.position, yeux.forward), out _, distance);
        public override string Invite => "aide.pousser";

        void Awake()
        {
            source = GetComponent<AudioSource>();
            surface = collision.GetComponent<Collider>();
            frottement = Frottement(duree);
            placeFond = fond.localPosition;
            placeCollision = collision.localPosition;
        }

        void OnDestroy() => Destroy(frottement);

        public override void Utiliser()
        {
            if (pousse) return;
            pousse = true;
            source.PlayOneShot(frottement, volume);
        }

        void Update()
        {
            if (!pousse || Ouvert) return;
            avancement = Mathf.Min(1f, avancement + Time.deltaTime / duree);
            Vector3 glisse = Vector3.right * (course * Mathf.SmoothStep(0f, 1f, avancement));
            fond.localPosition = placeFond + glisse;
            collision.localPosition = placeCollision + glisse;
        }

        // Son provisoire, fabriqué ici : du bois qui glisse, puis un petit choc.
        static AudioClip Frottement(float duree)
        {
            const int frequence = 22050;
            var hasard = new System.Random(4);
            var donnees = new float[(int)(frequence * (duree + 0.15f))];
            float grave = 0f;
            for (int i = 0; i < donnees.Length; i++)
            {
                float t = (float)i / frequence, bruit = (float)hasard.NextDouble() * 2f - 1f;
                grave += (bruit - grave) * 0.09f;
                float force = t < duree ? Mathf.Sin(Mathf.PI * t / duree) * (0.75f + 0.25f * Mathf.Sin(t * 38f)) : 0f;
                float choc = t > duree - 0.05f ? Mathf.Sin(2f * Mathf.PI * 95f * t) * Mathf.Exp(-(t - duree + 0.05f) * 30f) * 0.6f : 0f;
                donnees[i] = Mathf.Clamp(grave * 1.6f * force + choc, -1f, 1f);
            }
            var clip = AudioClip.Create("Frottement provisoire", donnees.Length, 1, frequence, false);
            clip.SetData(donnees, 0);
            return clip;
        }
    }
}
