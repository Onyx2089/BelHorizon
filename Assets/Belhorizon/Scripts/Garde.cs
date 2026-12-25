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
        [Tooltip("Points de passage au sol (X, Z), parcourus en aller-retour.")]
        [SerializeField] Vector2[] ronde = Array.Empty<Vector2>();
        [Tooltip("En m/s.")]
        [SerializeField, Min(0)] float vitesse = 1.5f;
        [Tooltip("Arrêt à chaque bout, en secondes. Il regarde à gauche, à droite, puis se retourne pour repartir.")]
        [SerializeField, Min(0)] float pause = 5f;
        [Tooltip("Quand il regarde autour de lui : jusqu'où il tourne de chaque côté, en degrés.")]
        [SerializeField, Range(0, 90)] float angleRegard = 45f;
        [Tooltip("En degrés par seconde.")]
        [SerializeField, Min(1)] float vitesseRotation = 180f;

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

        int prochain = 1;
        int sens = 1;
        float attente;
        Quaternion regardDroitDevant;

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
            if (ronde.Length < 2) return;
            transform.position = Sol(ronde[0]);
            transform.rotation = Quaternion.LookRotation(Sol(ronde[1]) - Sol(ronde[0]));
        }

        protected override void Bouger()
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

            bool auBout = prochain + sens < 0 || prochain + sens >= ronde.Length;
            if (auBout)
            {
                sens = -sens;
                attente = pause;
                regardDroitDevant = transform.rotation;
            }
            prochain += sens;
        }

        void CommencerBalayage()
        {
            minuterie = 0f;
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
            float angle = -angleRegard * Mathf.Sin(avancement * 2f * Mathf.PI);
            transform.rotation = regardDroitDevant * Quaternion.Euler(0f, angle, 0f);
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
        }
    }
}
