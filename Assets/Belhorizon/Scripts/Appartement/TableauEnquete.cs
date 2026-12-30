using System;
using System.Collections;
using System.Linq;
using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>
    /// Tableau d'enquête d'Hélène. Il lui manque des pièces : Elias les trouve dans l'appartement et les épingle une par une.
    /// À la dernière, la vue passe d'une pièce à l'autre et Elias comprend où aller.
    /// </summary>
    [RequireComponent(typeof(AudioSource))]
    public class TableauEnquete : Interactif
    {
        enum Etat { Absente, EnMain, Epinglee }

        [Serializable]
        struct Plan
        {
            [Tooltip("Clé du texte dans fr.txt.")]
            public string texte;
            [Tooltip("Ce que la vue regarde, depuis le centre du tableau : vers la droite, puis vers le haut, en mètres.")]
            public Vector2 place;
            [Tooltip("Distance entre la vue et le tableau, en mètres.")]
            public float recul;
            [Tooltip("La zone devient orange à ce moment.")]
            public bool premiereZone;
        }

        [Header("Pièces, dans le même ordre partout")]
        [SerializeField] string[] noms;
        [SerializeField] GameObject[] places;
        [SerializeField] GameObject[] pieces;
        [Tooltip("Ce qu'Elias pense en épinglant chaque pièce.")]
        [SerializeField] Pensee[] pensees;
        [Tooltip("Pièce à écouter sur Moka avant de l'épingler.")]
        [SerializeField] string cassette = "cassette";

        [Header("Tableau")]
        [SerializeField] GameObject zoneAvant;
        [SerializeField] GameObject zoneApres;
        [SerializeField] Lampes lampe;

        [Header("Animation de fin")]
        [SerializeField] Plan[] plans =
        {
            new() { texte = "tableau.badge", place = new(-0.93f, 0.3f), recul = 0.5f },
            new() { texte = "tableau.lettre", place = new(0.95f, 0.28f), recul = 0.55f },
            new() { texte = "tableau.cassette", place = new(0.95f, -0.2f), recul = 0.5f },
            new() { texte = "tableau.coeur", place = new(0f, -0.12f), recul = 0.85f },
            new() { texte = "tableau.zones", place = new(0f, 0f), recul = 1.3f },
            new() { texte = "tableau.agence", place = new(-0.45f, 0.2f), recul = 0.7f, premiereZone = true },
            new() { texte = "tableau.sortir", place = new(0f, 0f), recul = 1.45f },
        };
        [Header("Après la mission 1")]
        [Tooltip("La deuxième zone, orange elle aussi.")]
        [SerializeField] GameObject zoneSuivante;
        [SerializeField] Plan[] plansSuivants =
        {
            new() { texte = "retour.tableau", place = new(0.45f, 0.2f), recul = 0.7f, premiereZone = true },
        };

        [Header("Rythme")]
        [Tooltip("Durée pour aller d'un endroit à l'autre, en secondes.")]
        [SerializeField, Min(0.1f)] float trajet = 1.3f;
        [Tooltip("Durée d'une phrase, en secondes, plus un temps par lettre.")]
        [SerializeField, Min(0)] float duree = 1.6f;
        [SerializeField, Min(0)] float dureeParLettre = 0.05f;
        [Tooltip("Vue de l'animation. Éteinte le reste du temps.")]
        [SerializeField] Camera vue;

        [Header("Objets")]
        [SerializeField] Camera vueElias;
        [SerializeField] DeplacementElias elias;
        [SerializeField] Interfaces interfaces;
        [SerializeField] UIDocument affichage;
        [SerializeField] AudioClip punaise;
        [SerializeField, Range(0, 1)] float volume = 0.8f;

        Etat[] etats;
        AudioSource source;
        bool ecoutee, passe;

        public int Total => noms.Length;
        public int Epinglees => etats.Count(e => e == Etat.Epinglee);
        /// <summary>La lampe du tableau s'est allumée : Elias sait qu'il doit le compléter.</summary>
        public bool Eclaire => lampe.Allume;
        /// <summary>Vrai pendant l'animation de fin.</summary>
        public bool Joue { get; private set; }
        /// <summary>Tout est épinglé et l'animation est finie.</summary>
        public bool Complet { get; private set; }
        /// <summary>Elias a la cassette mais ne l'a pas encore écoutée.</summary>
        public bool AEcouter => !ecoutee && etats[Array.IndexOf(noms, cassette)] == Etat.EnMain;
        public bool AEpingler => Prochaine >= 0;
        /// <summary>Première pièce que l'on n'a pas encore trouvée, ou null.</summary>
        public string Manque => Array.IndexOf(etats, Etat.Absente) is >= 0 and var i ? noms[i] : null;
        public Camera Vue => vue;

        /// <summary>La deuxième zone est épinglée et l'animation est finie.</summary>
        public bool SuiteFinie { get; private set; }
        /// <summary>Elias peut épingler la deuxième zone.</summary>
        public bool SuiteAEpingler { get; set; }

        int Prochaine => Array.FindIndex(noms, n => etats[Array.IndexOf(noms, n)] == Etat.EnMain && (n != cassette || ecoutee));

        protected override bool EnService => (AEpingler || SuiteAEpingler) && !Joue;
        public override string Invite => "aide.epingler";

        void Awake()
        {
            etats = new Etat[noms.Length];
            source = GetComponent<AudioSource>();
            vue.enabled = false;
            foreach (var piece in pieces) piece.SetActive(false);
            zoneApres.SetActive(false);
            zoneSuivante.SetActive(false);
        }

        /// <summary>Le tableau tel qu'Elias l'a laissé : tout est épinglé, sans animation.</summary>
        public void DejaComplet()
        {
            for (int i = 0; i < etats.Length; i++)
            {
                etats[i] = Etat.Epinglee;
                places[i].SetActive(false);
                pieces[i].SetActive(true);
            }
            ecoutee = true;
            zoneAvant.SetActive(false);
            zoneApres.SetActive(true);
            lampe.Allumer(true, true);
            Complet = true;
        }

        public void Eclairer()
        {
            if (!Eclaire) lampe.Allumer(true);
        }

        public void Prendre(string nom)
        {
            etats[Array.IndexOf(noms, nom)] = Etat.EnMain;
            piratage.Annoncer(piratage.Textes[nom == cassette ? "tableau.priseCassette" : "tableau.prise"]);
        }

        public void CassetteEcoutee() => ecoutee = true;

        public override void Utiliser()
        {
            if (SuiteAEpingler)
            {
                SuiteAEpingler = false;
                StartCoroutine(Comprendre(plansSuivants, zoneSuivante, () => SuiteFinie = true));
                return;
            }
            int i = Prochaine;
            etats[i] = Etat.Epinglee;
            places[i].SetActive(false);
            pieces[i].SetActive(true);
            source.PlayOneShot(punaise, volume);
            if (Epinglees < Total) pensees[i].Penser();
            else StartCoroutine(Comprendre(plans, zoneApres, () => Complet = true));
        }

        IEnumerator Comprendre(Plan[] etapes, GameObject zone, Action fin)
        {
            Joue = true;
            passe = false;
            Eclairer();
            interfaces.Bloquees = interfaces.Passable = true;
            // Laisse à une pensée encore affichée le temps de s'effacer.
            yield return null;
            var phrase = affichage.rootVisualElement.Q<Label>("pensee");
            var corps = elias.GetComponentsInChildren<Renderer>();
            foreach (var rendu in corps) rendu.forceRenderingOff = true;
            Transform depart = vueElias.transform, t = vue.transform;
            t.SetPositionAndRotation(depart.position, depart.rotation);
            vue.fieldOfView = vueElias.fieldOfView;
            vue.enabled = true;
            vueElias.enabled = false;

            foreach (var plan in etapes)
            {
                phrase.style.display = DisplayStyle.None;
                yield return Aller(transform.TransformPoint(new Vector3(plan.place.x, plan.place.y, -plan.recul)), transform.rotation);
                if (passe) break;
                if (plan.premiereZone) MontrerZone(zone);
                phrase.text = piratage.Textes[plan.texte];
                phrase.style.display = DisplayStyle.Flex;
                yield return Attendre(duree + dureeParLettre * phrase.text.Length);
                if (passe) break;
            }
            phrase.style.display = DisplayStyle.None;
            MontrerZone(zone);
            yield return Aller(depart.position, depart.rotation);

            vueElias.enabled = true;
            vue.enabled = false;
            foreach (var rendu in corps) rendu.forceRenderingOff = false;
            interfaces.Bloquees = interfaces.Passable = false;
            Joue = false;
            fin();
        }

        void MontrerZone(GameObject zone)
        {
            if (zone.activeSelf) return;
            zoneAvant.SetActive(false);
            zone.SetActive(true);
            source.PlayOneShot(punaise, volume);
        }

        IEnumerator Aller(Vector3 place, Quaternion rotation)
        {
            Transform t = vue.transform;
            Vector3 p = t.position;
            Quaternion r = t.rotation;
            for (float temps = 0f; temps < trajet && !passe; temps += Time.deltaTime)
            {
                float a = Mathf.SmoothStep(0f, 1f, temps / trajet);
                t.SetPositionAndRotation(Vector3.Lerp(p, place, a), Quaternion.Slerp(r, rotation, a));
                yield return null;
                EcouterPasser();
            }
            t.SetPositionAndRotation(place, rotation);
        }

        IEnumerator Attendre(float secondes)
        {
            for (float temps = 0f; temps < secondes && !passe; temps += Time.deltaTime)
            {
                yield return null;
                EcouterPasser();
            }
        }

        void EcouterPasser() => passe |= !interfaces.EnPause && interfaces.Valide;
    }
}
