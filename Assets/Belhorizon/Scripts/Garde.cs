using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.AI;

namespace Belhorizon
{
    public enum EtatGarde
    {
        /// <summary>Il fait son aller-retour.</summary>
        Ronde,
        /// <summary>Il a aperçu Elias, sans être encore sûr.</summary>
        Doute,
        /// <summary>Il va voir un endroit suspect.</summary>
        Verification,
        Poursuite,
        /// <summary>Il a perdu Elias et regarde autour de lui.</summary>
        Recherche,
        /// <summary>Il rejoint sa ronde.</summary>
        Retour,
        /// <summary>Il a attrapé Elias.</summary>
        Attrape,
    }

    /// <summary>Le garde : sa ronde, puis ce qu'il fait quand il voit Elias.</summary>
    public class Garde : Observateur
    {
        [Header("Ronde")]
        [Tooltip("Points de passage au sol (X, Z), parcourus en aller-retour, ou en boucle.")]
        [SerializeField] Vector2[] ronde = Array.Empty<Vector2>();
        [Tooltip("Coché : après le dernier point, il repart vers le premier.")]
        [SerializeField] bool enBoucle;
        [Tooltip("En boucle seulement : numéros des points où il s'arrête. Le premier point est le 0.")]
        [SerializeField] int[] arrets = Array.Empty<int>();
        [Tooltip("En m/s.")]
        [SerializeField, Min(0)] float vitesse = 1.5f;
        [Tooltip("Durée de chaque arrêt, en secondes. Il regarde à gauche, à droite, puis se retourne pour repartir.")]
        [SerializeField, Min(0)] float pause = 5f;
        [Tooltip("Quand il regarde autour de lui : jusqu'où il tourne de chaque côté, en degrés.")]
        [SerializeField, Range(0, 90)] float angleRegard = 45f;
        [Tooltip("En degrés par seconde.")]
        [SerializeField, Min(1)] float vitesseRotation = 180f;

        [Header("Tête")]
        [Tooltip("Vide : tout le corps tourne d'un bloc.")]
        [SerializeField] Transform tete;
        [Tooltip("Pendant un arrêt de la ronde : jusqu'où va son regard de chaque côté, en degrés. À 150, avec sa vision de 70°, il voit tout autour de lui.")]
        [SerializeField, Range(0, 175)] float angleCoupOeil = 150f;
        [Tooltip("Jusqu'où la tête tourne seule, en degrés. Au-delà, les épaules suivent.")]
        [SerializeField, Range(10, 90)] float angleTete = 75f;
        [Tooltip("Petites irrégularités du regard (bruit de Perlin). 0 : mouvement de machine.")]
        [SerializeField, Range(0, 1)] float naturel = 1f;

        [Header("Quand il voit Elias")]
        [Tooltip("Décoché : il regarde sans réagir. Utile pour tester.")]
        [SerializeField] bool reagit = true;
        [Tooltip("Temps pour être sûr d'avoir vu Elias au bout de sa vision, en secondes.")]
        [SerializeField, Min(0.01f)] float delaiLoin = 1.5f;
        [Tooltip("Même chose quand Elias est à 2 m ou moins.")]
        [SerializeField, Min(0.01f)] float delaiPres = 0.5f;

        [Tooltip("Vitesse pour aller vérifier un endroit, en m/s.")]
        [SerializeField, Min(0)] float vitesseVerification = 2f;

        [Header("Poursuite")]
        [Tooltip("En m/s. Elias debout marche à 3 m/s.")]
        [SerializeField, Min(0)] float vitessePoursuite = 3.5f;
        [Tooltip("Il attrape Elias en dessous de cette distance, en mètres.")]
        [SerializeField, Min(0.1f)] float distanceAttraper = 1f;
        [Tooltip("Il devine encore où va Elias pendant ce temps après l'avoir perdu de vue, en secondes.")]
        [SerializeField, Min(0)] float intuition = 0.5f;
        [Tooltip("Il abandonne la poursuite après ce temps sans voir Elias, en secondes.")]
        [SerializeField, Min(0)] float delaiPerdu = 5f;
        [Tooltip("Il regarde autour de lui pendant ce temps après une poursuite ou une vérification, en secondes.")]
        [SerializeField, Min(0.1f)] float dureeRecherche = 3f;

        const float DistancePres = 2f;

        // Le coup d'œil d'un arrêt : à gauche en deux temps, puis à droite en deux temps.
        // X : moment, de 0 à 1. Y : direction, de -1 (à gauche) à 1 (à droite). Deux fois la même direction : il s'y attarde.
        static readonly Vector2[] CoupOeil =
        {
            new(0f, 0f), new(0.10f, -0.5f), new(0.15f, -0.5f), new(0.27f, -1f), new(0.35f, -1f),
            new(0.67f, 0.5f), new(0.72f, 0.5f), new(0.86f, 1f), new(1f, 1f),
        };

        int prochain = 1;
        int sens = 1;
        float attente;
        Quaternion regardDroitDevant;
        // Tête : côté, hauteur et penché, en degrés. La graine change le bruit à chaque arrêt.
        Vector3 poseTete;
        float graine;
        bool teteOccupee;

        float sansVoir, minuterie;
        bool surPlace;
        (Vector3 endroit, string motif)? obligation;
        Vector3 dernierePosition, pointQuitte, but;
        int zones;
        Navigation navigation;
        NavMeshPath chemin;
        readonly List<Vector3> etapes = new();

        public EtatGarde Etat { get; private set; }
        public bool Reagit { get => reagit; set => reagit = value; }
        /// <summary>Pourquoi il va vérifier : « verification », « bruit » ou « coupure ». Sert à choisir le texte.</summary>
        public string Motif { get; private set; }
        /// <summary>De 0 à 1. À 1, il est sûr d'avoir vu Elias.</summary>
        public float Certitude { get; private set; }
        /// <summary>De 1 à 0 : ce qu'il reste avant qu'il abandonne la poursuite.</summary>
        public float Acharnement => delaiPerdu > 0f ? Mathf.Clamp01(1f - sansVoir / delaiPerdu) : 0f;
        /// <summary>Vrai tant que l'alerte est donnée.</summary>
        public bool EnAlerte => Etat is EtatGarde.Poursuite or EtatGarde.Recherche or EtatGarde.Attrape;

        public override Vector3 Regard => Quaternion.Euler(0f, poseTete.y, 0f) * transform.forward;

        void Start()
        {
            chemin = new NavMeshPath();
            navigation = FindAnyObjectByType<Navigation>();
            Reinitialiser();
        }

        /// <summary>Remet le garde au début de sa ronde, sans aucun souvenir d'Elias.</summary>
        public void Reinitialiser()
        {
            Oublier();
            Etat = EtatGarde.Ronde;
            prochain = sens = 1;
            attente = Certitude = sansVoir = 0f;
            etapes.Clear();
            obligation = null;
            OrienterTete(Vector3.zero);
            if (ronde.Length < 2) return;
            transform.position = Sol(ronde[0]);
            transform.rotation = Quaternion.LookRotation(Sol(ronde[1]) - Sol(ronde[0]));
        }

        protected override void Bouger()
        {
            teteOccupee = false;
            Agir();
            // Dès qu'il fait autre chose, sa tête revient dans l'axe du corps. Sans se presser, si tout est calme.
            if (!teteOccupee) OrienterTete(Vector3.MoveTowards(poseTete, Vector3.zero, vitesseRotation * (Etat == EtatGarde.Ronde ? 0.5f : 1f) * Time.deltaTime));
        }

        void Agir()
        {
            bool vu = VoitElias && reagit;
            Vector3 elias = Elias.transform.position;
            elias.y = 0f;
            switch (Etat)
            {
                case EtatGarde.Ronde:
                    if (vu) Douter();
                    else if (ronde.Length >= 2) Avancer();
                    break;
                case EtatGarde.Doute:
                    Hesiter(vu, elias);
                    break;
                case EtatGarde.Verification:
                    if (vu) Douter();
                    else Inspecter();
                    break;
                case EtatGarde.Poursuite:
                    Poursuivre(vu, elias);
                    break;
                case EtatGarde.Recherche:
                    if (vu) Poursuivre();
                    else if (Balayer(dureeRecherche)) Revenir();
                    break;
                case EtatGarde.Retour:
                    if (vu) Douter();
                    else if (AllerVers(pointQuitte, vitesse)) Etat = EtatGarde.Ronde;
                    break;
                case EtatGarde.Attrape:
                    Tourner(elias - transform.position);
                    break;
            }
        }

        // ---------- Elias est vu ----------

        void Douter()
        {
            if (Etat == EtatGarde.Ronde) pointQuitte = transform.position;
            attente = 0f;
            Certitude = 0f;
            Etat = EtatGarde.Doute;
        }

        // Il s'arrête et se tourne vers Elias, de plus en plus sûr de lui tant qu'il le voit.
        void Hesiter(bool vu, Vector3 elias)
        {
            if (vu) dernierePosition = elias;
            Tourner(dernierePosition - transform.position);
            float loin = Mathf.InverseLerp(DistancePres, Portee, Vector3.Distance(transform.position, dernierePosition));
            float delai = Mathf.Lerp(delaiPres, delaiLoin, loin);
            Certitude = Mathf.Clamp01(Certitude + (vu ? 1f : -1f) * Time.deltaTime / delai);
            if (Certitude >= 1f) Poursuivre();
            else if (Certitude <= 0f && !vu) Verifier(dernierePosition);
        }

        /// <summary>
        /// Envoie le garde voir un endroit. Sans effet s'il voit déjà Elias ou le poursuit,
        /// sauf si c'est obligatoire : il ira alors plus tard.
        /// </summary>
        public void Verifier(Vector3 endroit, string motif = "verification", bool obligatoire = false)
        {
            endroit.y = 0f;
            if (obligatoire && reagit) obligation = (endroit, motif);
            if (!reagit || EnAlerte || (Etat == EtatGarde.Doute && VoitElias)) return;
            if (Etat == EtatGarde.Ronde) pointQuitte = transform.position;
            Motif = motif;
            attente = Certitude = 0f;
            dernierePosition = endroit;
            surPlace = false;
            Etat = EtatGarde.Verification;
        }

        void Inspecter()
        {
            if (!AllerVers(dernierePosition, vitesseVerification)) { surPlace = false; return; }
            if (!surPlace) { surPlace = true; CommencerBalayage(); }
            if (!Balayer(dureeRecherche)) return;
            if (obligation?.endroit == dernierePosition) obligation = null;
            Revenir();
        }

        void Poursuivre()
        {
            Certitude = 1f;
            sansVoir = 0f;
            surPlace = false;
            Etat = EtatGarde.Poursuite;
        }

        void Poursuivre(bool vu, Vector3 elias)
        {
            sansVoir = vu ? 0f : sansVoir + Time.deltaTime;
            if (sansVoir <= intuition) dernierePosition = elias;

            if (Vector3.Distance(transform.position, elias) <= distanceAttraper && Elias.LigneDegagee(Yeux))
            {
                Etat = EtatGarde.Attrape;
                return;
            }
            if (sansVoir >= delaiPerdu)
            {
                Chercher();
                return;
            }

            bool arrive = AllerVers(dernierePosition, vitessePoursuite, vu ? elias : null);
            if (vu || !arrive) surPlace = false;
            else
            {
                if (!surPlace) { surPlace = true; CommencerBalayage(); }
                if (Balayer(dureeRecherche)) CommencerBalayage();
            }
        }

        void Chercher()
        {
            Etat = EtatGarde.Recherche;
            CommencerBalayage();
        }

        void Revenir()
        {
            Certitude = 0f;
            etapes.Clear();
            Etat = EtatGarde.Retour;
            if (obligation is { } reste) Verifier(reste.endroit, reste.motif, true);
        }

        // ---------- Déplacements ----------

        /// <summary>Marche en contournant les obstacles. Vrai une fois arrivé, ou au plus près.</summary>
        bool AllerVers(Vector3 cible, float allure, Vector3? regard = null)
        {
            // Une porte vient de s'ouvrir ou de se fermer : le chemin change.
            int permises = navigation.ZonesPermises(transform.position);
            if (etapes.Count == 0 || permises != zones || Vector3.Distance(cible, but) > 0.1f)
            {
                but = cible;
                zones = permises;
                navigation.Chemin(transform.position, cible, zones, chemin, etapes);
            }
            float reste = allure * Time.deltaTime;
            Vector3 sensMarche = Vector3.zero;
            while (etapes.Count > 0 && reste > 0f)
            {
                Vector3 vers = etapes[0] - transform.position;
                if (vers.sqrMagnitude > 0.000001f) sensMarche = vers;
                float pas = Mathf.Min(reste, vers.magnitude);
                transform.position = Vector3.MoveTowards(transform.position, etapes[0], pas);
                reste -= pas;
                if (transform.position == etapes[0]) etapes.RemoveAt(0);
            }
            Tourner(regard.HasValue ? regard.Value - transform.position : sensMarche);
            return etapes.Count == 0;
        }

        void Avancer()
        {
            Vector3 cible = Sol(ronde[prochain]);
            if (attente > 0f)
            {
                attente -= Time.deltaTime;
                float demiTour = 180f / vitesseRotation;
                if (attente > demiTour) RegarderAutour(1f - (attente - demiTour) / (pause - demiTour));
                else Tourner(cible - transform.position);
                return;
            }

            Tourner(cible - transform.position);
            transform.position = Vector3.MoveTowards(transform.position, cible, vitesse * Time.deltaTime);
            if (transform.position != cible) return;

            bool auBout = !enBoucle && (prochain + sens < 0 || prochain + sens >= ronde.Length);
            if (auBout) sens = -sens;
            if (auBout || (enBoucle && Array.IndexOf(arrets, prochain) >= 0))
            {
                attente = pause;
                CommencerBalayage();
            }
            prochain = enBoucle ? (prochain + 1) % ronde.Length : prochain + sens;
        }

        void CommencerBalayage()
        {
            minuterie = 0f;
            graine += 7.31f;
            regardDroitDevant = transform.rotation;
        }

        // Vrai quand il a fini de regarder à gauche puis à droite.
        bool Balayer(float duree)
        {
            minuterie += Time.deltaTime;
            RegarderAutour(Mathf.Clamp01(minuterie / duree));
            return minuterie >= duree;
        }

        // avancement de 0 à 1 : devant, gauche, devant, droite, devant.
        void RegarderAutour(float avancement)
        {
            if (tete != null)
            {
                TournerLaTete(avancement, Etat == EtatGarde.Ronde ? angleCoupOeil : angleRegard);
                return;
            }
            float angle = -angleRegard * Mathf.Sin(avancement * 2f * Mathf.PI);
            transform.rotation = regardDroitDevant * Quaternion.Euler(0f, angle, 0f);
        }

        // La tête part la première, les épaules suivent quand elle ne peut plus tourner.
        // Le bruit de Perlin change le rythme, la direction, et fait un peu bouger le menton.
        void TournerLaTete(float avancement, float amplitude)
        {
            float debutEtFin = Mathf.Sin(avancement * Mathf.PI);
            float moment = Mathf.Clamp01(avancement + 0.04f * debutEtFin * Bruit(0, 0.6f));
            float regard = amplitude * Suivre(moment) + 4f * debutEtFin * Bruit(1, 0.9f);
            float cote = angleTete * (float)Math.Tanh(regard / angleTete);
            transform.rotation = regardDroitDevant * Quaternion.Euler(0f, regard - cote, 0f);
            Vector3 pose = new((3f + 7f * Bruit(2, 0.7f)) * debutEtFin, cote, 4f * Bruit(3, 0.5f) * debutEtFin);
            OrienterTete(Vector3.MoveTowards(poseTete, pose, 2f * vitesseRotation * Time.deltaTime));
            teteOccupee = true;
        }

        static float Suivre(float moment)
        {
            for (int i = 1; i < CoupOeil.Length; i++)
                if (moment <= CoupOeil[i].x)
                    return Mathf.SmoothStep(CoupOeil[i - 1].y, CoupOeil[i].y, Mathf.InverseLerp(CoupOeil[i - 1].x, CoupOeil[i].x, moment));
            return CoupOeil[^1].y;
        }

        // Entre -1 et 1, sans à-coup. Un canal par mouvement, pour qu'ils ne bougent pas ensemble.
        float Bruit(int canal, float rythme) =>
            naturel * Mathf.Clamp(2f * Mathf.PerlinNoise(graine + 17.3f * canal, Time.time * rythme) - 1f, -1f, 1f);

        void OrienterTete(Vector3 pose)
        {
            poseTete = pose;
            if (tete != null) tete.localRotation = Quaternion.Euler(pose);
        }

        void Tourner(Vector3 direction)
        {
            direction.y = 0f;
            if (direction.sqrMagnitude < 0.0001f) return;
            transform.rotation = Quaternion.RotateTowards(transform.rotation, Quaternion.LookRotation(direction), vitesseRotation * Time.deltaTime);
        }

        static Vector3 Sol(Vector2 p) => new(p.x, 0f, p.y);

        void OnDrawGizmosSelected()
        {
            Gizmos.color = Color.white;
            for (int i = 1; i < ronde.Length; i++) Gizmos.DrawLine(Sol(ronde[i - 1]) + Vector3.up * 0.1f, Sol(ronde[i]) + Vector3.up * 0.1f);
            if (enBoucle && ronde.Length > 2) Gizmos.DrawLine(Sol(ronde[^1]) + Vector3.up * 0.1f, Sol(ronde[0]) + Vector3.up * 0.1f);
        }
    }
}
