using System;
using System.Collections.Generic;
using System.Linq;
using UnityEngine;

namespace Belhorizon
{
    public enum Outil { Telephone, Ordinateur }

    /// <summary>Ce qu'un outil peut faire d'un appareil. Non visible : absent du plan.</summary>
    public readonly struct Acces
    {
        public readonly bool Visible, Utilisable, ParLink;
        public readonly string Etat;
        public Acces(bool utilisable, string etat, bool parLink = false)
        {
            Visible = true; Utilisable = utilisable; Etat = etat; ParLink = parLink;
        }
    }

    public readonly struct Reponse
    {
        public readonly string Commande, Texte;
        public readonly bool Reussie;
        public readonly Appareil Cible;
        public Reponse(string commande, string texte, bool reussie, Appareil cible = null)
        {
            Commande = commande; Texte = texte; Reussie = reussie; Cible = cible;
        }
    }

    /// <summary>Règles du piratage : ce qu'Elias a trouvé, ce qui est branché ou relié, et les commandes.</summary>
    public class Piratage : MonoBehaviour
    {
        const int TailleJournal = 9;
        const float HauteurMurs = 2.1f;

        [Tooltip("Distance à laquelle le téléphone commande un appareil public, en mètres. scan, lui, trouve tout l'étage.")]
        [SerializeField, Min(0)] float porteeTelephone = 12f;
        [Tooltip("Distance maximale pour brancher le câble, en mètres.")]
        [SerializeField, Min(0)] float distanceBranchement = 2f;
        [Tooltip("Longueur du câble : au-delà, il se débranche.")]
        [SerializeField, Min(0)] float longueurCable = 2.2f;
        [SerializeField, Min(1)] int liaisonsMax = 3;
        [Tooltip("Signal du téléphone quand rien ne le gêne. 0,5 : 2 barres sur 4.")]
        [SerializeField, Range(0, 1)] float signalNormal = 0.5f;
        [SerializeField] TextAsset fichierTextes;
        [SerializeField] PlanNiveau plan;
        [Tooltip("Plans des autres étages. Vide s'il n'y en a qu'un.")]
        [SerializeField] PlanNiveau[] autresPlans = Array.Empty<PlanNiveau>();
        [Tooltip("Commandes déjà apprises. Liste vide : toutes.")]
        [SerializeField] string[] commandes = Array.Empty<string>();
        [Tooltip("Commandes apprises en route, sur l'ordinateur. « info:read » : réussir info apprend read. « cable:info » : brancher le câble apprend info.")]
        [SerializeField] string[] lecons = Array.Empty<string>();
        [Header("Ce qu'Elias a en arrivant")]
        [SerializeField] bool telephone = true;
        [SerializeField] bool ordinateur = true;

        readonly HashSet<Appareil> trouves = new();
        readonly HashSet<Reseau> liaisons = new();
        readonly HashSet<PorteCode> codes = new();
        readonly HashSet<string> apprises = new();
        readonly List<Reponse> journal = new();
        Prise[] prises;
        ZoneBeton[] zonesBeton;
        ZoneSansSignal[] zonesSansSignal;
        ArmoireElectrique[] armoires;
        Textes textes;

        public Textes Textes => textes ??= new Textes(fichierTextes);
        public PlanNiveau Plan => plan;
        /// <summary>Un plan par étage.</summary>
        public PlanNiveau[] Plans { get; private set; }
        /// <summary>L'étage où se trouve Elias. Dans l'escalier, il change à mi-hauteur.</summary>
        public PlanNiveau EtageElias => EtageA(transform.position.y + 1.5f);
        public Appareil[] Appareils { get; private set; }
        public Prise[] Prises => prises;
        public Prise PriseBranchee { get; private set; }
        public IReadOnlyList<Reponse> Journal => journal;
        /// <summary>Message affiché sur l'ordinateur, ou null.</summary>
        public Document DocumentOuvert { get; private set; }
        public int Liaisons => liaisons.Count;
        public int LiaisonsMax => liaisonsMax;
        public float PorteeTelephone => porteeTelephone;
        public bool ATelephone => telephone;
        public bool AOrdinateur => ordinateur;
        /// <summary>Badge de technicien. Gardé même après un échec.</summary>
        public bool ABadge { get; private set; }
        /// <summary>Clé de l'appartement.</summary>
        public bool ACle { get; private set; }
        /// <summary>Armoire électrique devant laquelle se tient Elias, ou null.</summary>
        public ArmoireElectrique ArmoireProche => armoires.FirstOrDefault(a => Distance(a) <= a.DistanceBadge);
        /// <summary>De 0, plus rien, à 1.</summary>
        public float Signal => EntoureDeBeton ? 0f : signalNormal * zonesSansSignal.Select(z => z.Force(transform.position)).DefaultIfEmpty(1f).Min();
        public bool SansSignal => Signal <= 0f;
        public bool EntoureDeBeton => DansBeton(transform.position);
        public bool PeutRelier => Connait("link") && PriseBranchee != null && !liaisons.Contains(PriseBranchee.Reseau);

        /// <summary>Texte à montrer un instant à l'écran.</summary>
        public event Action<string> Annonce;
        /// <summary>Le câble vient d'être branché.</summary>
        public event Action Branchement;

        void Awake()
        {
            Plans = autresPlans.Prepend(plan).ToArray();
            Appareils = FindObjectsByType<Appareil>(FindObjectsInactive.Include).OrderBy(a => a.Id).ToArray();
            prises = FindObjectsByType<Prise>(FindObjectsInactive.Include);
            armoires = FindObjectsByType<ArmoireElectrique>(FindObjectsInactive.Include);
            zonesBeton = FindObjectsByType<ZoneBeton>(FindObjectsInactive.Include);
            zonesSansSignal = FindObjectsByType<ZoneSansSignal>(FindObjectsInactive.Include);
        }

        void Update()
        {
            EtageElias.Visiter(transform.position);
            if (PriseBranchee != null && (Distance(PriseBranchee) > longueurCable || MurDevant(PriseBranchee))) Debrancher();
        }

        // ---------- Accès ----------

        public Acces AccesA(Appareil appareil, Outil outil)
        {
            bool relie = liaisons.Contains(appareil.Reseau);
            if (outil == Outil.Ordinateur)
            {
                if (appareil.Reseau == Reseau.Public) return default;
                if (PriseBranchee != null && PriseBranchee.Reseau == appareil.Reseau) return new Acces(true, Textes["acces.cable"], relie);
                return relie ? new Acces(true, Textes["acces.link"], true) : default;
            }
            if (appareil.Reseau != Reseau.Public) return relie ? new Acces(true, Textes["acces.link"], true) : default;
            if (!trouves.Contains(appareil)) return new Acces(false, Textes[EtageDe(appareil) == EtageElias ? "acces.nonDetecte" : "acces.autreEtage"]);
            if (!SignalPasse(appareil)) return new Acces(false, Textes["acces.beton"]);
            if (SansSignal && !EntoureDeBeton) return new Acces(false, Textes["acces.sansSignal"]);
            float distance = Distance(appareil);
            return distance > porteeTelephone
                ? new Acces(false, Textes.Avec("acces.loin", Mathf.CeilToInt(distance)))
                : new Acces(true, Textes["acces.portee"]);
        }

        /// <summary>Vrai si le câble est branché sur le réseau de cet appareil. Une liaison link ne compte pas.</summary>
        public bool ParCable(Appareil appareil) => PriseBranchee != null && PriseBranchee.Reseau == appareil.Reseau;

        /// <summary>Vrai si link garde ce réseau ouvert.</summary>
        public bool EstRelie(Reseau reseau) => liaisons.Contains(reseau);

        public bool EstTrouve(Appareil appareil) => trouves.Contains(appareil);

        // Le plus haut étage dont le sol est sous cette hauteur.
        PlanNiveau EtageA(float y) => Plans.Where(p => p.hauteur <= y + 0.05f).OrderByDescending(p => p.hauteur).FirstOrDefault() ?? Plans.OrderBy(p => p.hauteur).First();

        public PlanNiveau EtageDe(Component objet) => EtageA(objet.transform.position.y);

        // Le câble ne traverse ni un mur ni une porte fermée. On regarde juste sous le haut des portes :
        // au-dessus des meubles, que le câble contourne.
        bool MurDevant(Prise prise)
        {
            Vector3 depuis = transform.position + Vector3.up * HauteurMurs, vers = prise.transform.position;
            vers.y = depuis.y;
            return Physics.Linecast(depuis, vers, Physics.DefaultRaycastLayers, QueryTriggerInteraction.Ignore);
        }

        float Distance(Component objet)
        {
            Vector3 vers = objet.transform.position - transform.position;
            vers.y = 0f;
            return vers.magnitude;
        }

        bool DansBeton(Vector3 position) => zonesBeton.Any(z => z.Contient(position));

        bool SignalPasse(Component objet) =>
            zonesBeton.All(z => z.Contient(transform.position) == z.Contient(objet.transform.position));

        // ---------- Ce qu'Elias sait ----------

        public bool ConnaitCode(PorteCode porte) => codes.Contains(porte);

        public void RetenirCode(PorteCode porte, string origine = "note.journal")
        {
            if (!codes.Add(porte)) return;
            Noter(new Reponse(Textes[origine], Textes.Avec("note.lue", porte.Code), true));
            Annoncer(Textes.Avec("annonce.code", porte.Code));
        }

        public void PrendreTelephone()
        {
            telephone = true;
            Annoncer(Textes["annonce.telephone"]);
        }

        public void PrendreOrdinateur()
        {
            ordinateur = true;
            Annoncer(Textes["annonce.ordinateur"]);
        }

        public void PrendreCle()
        {
            ACle = true;
            Annoncer(Textes["annonce.cle"]);
        }

        public void PrendreBadge()
        {
            ABadge = true;
            Annoncer(Textes["annonce.badge"]);
        }

        public void Annoncer(string texte) => Annonce?.Invoke(texte);

        /// <summary>Ce que dit la fiche d'un appareil, selon son état du moment.</summary>
        public string Description(Appareil appareil)
        {
            if (appareil.TryGetComponent(out PorteCode porte))
            {
                if (porte.BlocageRestant > 0f) return Textes.Avec("porte.bloquee", Mathf.CeilToInt(porte.BlocageRestant));
                if (porte.OuvertureRestante > 0f && porte.SansDuree) return Textes["porte.ouverteSansDuree"];
                if (porte.OuvertureRestante > 0f) return Textes.Avec("porte.ouverte", Mathf.CeilToInt(porte.OuvertureRestante));
                if (porte.Verrouillee) return Textes["porte.alerte"];
                if (porte.SansCourant) return Textes["porte.batterie"];
                if (porte.SansCode) return Textes["porte.reseau"];
                if (porte.CodeAccepte) return Textes["porte.acceptee"];
                return ConnaitCode(porte) ? Textes.Avec("porte.codeConnu", porte.Code) : Textes["porte.fermee"];
            }
            if (appareil.TryGetComponent(out Fichier fichier)) return Textes.Avec(fichier.Copie ? "fichier.copie" : ParCable(appareil) ? "fichier.present" : "fichier.sansCable", fichier.Nom);
            if (appareil.TryGetComponent(out Sonnerie sonnerie) && sonnerie.Restante > 0f) return Textes["ring.sonne"];
            if (appareil.TryGetComponent(out Ventilateur ventilateur) && ventilateur.Allume) return Textes[appareil.Id + ".marche"];
            if (appareil.TryGetComponent(out Radio radio)) return Textes[radio.Allumee ? "radio.allumee" : "radio.eteinte"];
            if (appareil.TryGetComponent(out Eclairage eclairage))
            {
                if (eclairage.SansDuree) return Textes[eclairage.Allume ? appareil.Id + ".info" : "light.eteinte"];
                if (eclairage.SansCourant) return Textes["courant.absent"];
                if (eclairage.Restante > 0f) return Textes.Avec("light.eteint", Mathf.CeilToInt(eclairage.Restante));
            }
            if (appareil.TryGetComponent(out CameraSurveillance camera))
            {
                if (camera.SansCourant) return Textes["courant.absent"];
                if (camera.ArretRestant > 0f) return Textes.Avec("cam.coupee", Mathf.CeilToInt(camera.ArretRestant));
            }
            return Textes[appareil.Id + ".info"];
        }

        // ---------- Câble ----------

        public Prise PriseProche() => prises
            .Where(p => p.isActiveAndEnabled && EtageDe(p) == EtageElias && Distance(p) <= distanceBranchement && SignalPasse(p) && !MurDevant(p))
            .OrderBy(Distance).FirstOrDefault();

        public void Brancher()
        {
            PriseBranchee = PriseProche();
            if (PriseBranchee == null) return;
            Noter(new Reponse(Textes["cable.journal"], Textes[Branchement != null ? "cable.sauvegarde" : "cable.branche"], true));
            Branchement?.Invoke();
            Apprendre("cable");
            // Un branchement précis peut apprendre une commande, par exemple « cable SRV:copy ».
            Apprendre("cable " + PriseBranchee.Reseau);
        }

        public void Debrancher()
        {
            if (PriseBranchee == null) return;
            bool garde = liaisons.Contains(PriseBranchee.Reseau);
            PriseBranchee = null;
            DocumentOuvert = null;
            Noter(new Reponse(Textes["cable.journal"], Textes[garde ? "cable.garde" : "cable.perdu"], garde));
        }

        // ---------- Commandes ----------

        static readonly string[] Toutes = { "scan", "info", "link", "login", "door", "copy", "ring", "light", "cam", "power", "read", "alert" };

        /// <summary>Vrai si la commande est déjà apprise. Accepte aussi la ligne entière.</summary>
        public bool Connait(string commande)
        {
            string mot = commande.Split(' ')[0];
            return commandes.Length == 0 || Array.IndexOf(commandes, mot) >= 0 || apprises.Contains(mot);
        }

        /// <summary>Apprend une commande et l'annonce.</summary>
        public void ApprendreCommande(string commande)
        {
            if (!Connait(commande) && apprises.Add(commande)) Annoncer(Textes.Avec("annonce.commande", commande));
        }

        /// <summary>Elias revient avec ce qu'il a déjà : ses outils, sa clé, ses commandes et le code de cette porte. Sans rien annoncer.</summary>
        public void Reprendre(PorteCode porte, params string[] connues)
        {
            telephone = ordinateur = ACle = true;
            apprises.UnionWith(connues);
            codes.Add(porte);
        }

        void Apprendre(string apres)
        {
            foreach (string lecon in lecons)
            {
                string[] mots = lecon.Split(':');
                if (mots[0] == apres && !Connait(mots[1]) && apprises.Add(mots[1])) Annoncer(Textes.Avec("annonce.commande", mots[1]));
            }
        }

        public Reponse Executer(string saisie, Outil outil)
        {
            string[] mots = saisie.Trim().ToLowerInvariant().Split((char[])null, StringSplitOptions.RemoveEmptyEntries);
            string commande = string.Join(" ", mots);
            bool aApprendre = mots.Length > 0 && !Connait(mots[0]) && Array.IndexOf(Toutes, mots[0]) >= 0;
            Reponse reponse = aApprendre ? new Reponse(commande, Textes.Avec("cmd.bientot", mots[0]), false) : (mots.Length > 0 ? mots[0] : "") switch
            {
                "scan" => Scan(commande, outil),
                "info" => Info(commande, mots.Length > 1 ? mots[1].ToUpperInvariant() : "?", outil),
                "link" => Link(commande, outil),
                "login" => Login(commande, mots, outil),
                "door" => Door(commande, mots, outil),
                "copy" => Copy(commande, mots, outil),
                "ring" => Ring(commande, mots, outil),
                "light" => Light(commande, mots, outil),
                "cam" => Cam(commande, mots, outil),
                "power" => Power(commande, mots),
                "read" when Appareils.Any(a => a.TryGetComponent(out Document _)) => Read(commande, mots, outil),
                // Existent dans le jeu, mais pas dans ce lieu.
                var m and ("read" or "alert") =>
                    new Reponse(commande, Textes.Avec("cmd.bientot", m), false),
                var m => new Reponse(commande, Textes.Avec("cmd.inconnue", m), false),
            };
            if (outil == Outil.Ordinateur)
            {
                Noter(reponse);
                if (mots.Length > 0 && mots[0] != "read") DocumentOuvert = null;
                if (reponse.Reussie) Apprendre(mots[0]);
            }
            return reponse;
        }

        Reponse Scan(string commande, Outil outil)
        {
            if (outil == Outil.Telephone && SansSignal && !EntoureDeBeton) return new Reponse(commande, Textes["cmd.scan.signal"], false);
            // scan trouve tout l'étage où se tient Elias, sans limite de distance.
            int nombre;
            if (outil == Outil.Telephone)
            {
                var etage = Appareils.Where(a => a.Reseau == Reseau.Public && SignalPasse(a) && EtageDe(a) == EtageElias).ToList();
                trouves.UnionWith(etage);
                nombre = etage.Count;
            }
            else nombre = Appareils.Count(a => AccesA(a, outil).Visible && EtageDe(a) == EtageElias);

            if (nombre == 0) return new Reponse(commande, Textes[outil == Outil.Telephone ? "cmd.scan.0tel" : "cmd.scan.0ordi"], false);
            return new Reponse(commande, nombre == 1 ? Textes["cmd.scan.1"] : Textes.Avec("cmd.scan.n", nombre), true);
        }

        Reponse Info(string commande, string id, Outil outil)
        {
            Appareil appareil = Appareils.FirstOrDefault(a => a.Id == id && AccesA(a, outil).Visible);
            if (appareil == null) return new Reponse(commande, Textes.Avec("cmd.inconnu", id), false);
            return new Reponse(commande, Textes.Avec("cmd.info", Liens(appareil) ?? Textes["cmd.rien"]), true, appareil);
        }

        /// <summary>Ce à quoi l'appareil est relié, ou null.</summary>
        public string Liens(Appareil appareil) => Textes.Existe(appareil.Id + ".liens") ? Textes[appareil.Id + ".liens"] : null;

        Reponse Link(string commande, Outil outil)
        {
            if (outil == Outil.Telephone) return new Reponse(commande, Textes["cmd.linkTel"], false);
            if (PriseBranchee == null) return new Reponse(commande, Textes["cmd.linkCable"], false);
            if (liaisons.Contains(PriseBranchee.Reseau)) return new Reponse(commande, Textes["cmd.linkDeja"], false);
            if (liaisons.Count >= liaisonsMax) return new Reponse(commande, Textes.Avec("cmd.linkMax", liaisonsMax), false);
            liaisons.Add(PriseBranchee.Reseau);
            return new Reponse(commande, Textes["cmd.link"], true);
        }

        // Réponse d'erreur si l'appareil n'est pas utilisable avec cet outil, sinon null.
        Reponse? Refus(string commande, Appareil appareil, Outil outil)
        {
            Acces acces = AccesA(appareil, outil);
            if (acces.Utilisable) return null;
            string texte = acces.Visible ? appareil.Id + " : " + acces.Etat
                : Textes.Avec(outil == Outil.Telephone ? "cmd.refusTel" : "cmd.refusOrdi", appareil.Id);
            return new Reponse(commande, texte, false);
        }

        PorteCode TrouverPorte(string id, out Appareil appareil)
        {
            appareil = Appareils.FirstOrDefault(a => a.Id == id);
            return appareil != null ? appareil.GetComponent<PorteCode>() : null;
        }

        Reponse Login(string commande, string[] mots, Outil outil)
        {
            PorteCode porte = TrouverPorte(mots.Length > 1 ? mots[1].ToUpperInvariant() : "", out Appareil appareil);
            if (porte == null) return new Reponse(commande, Textes["cmd.login.cible"], false);
            if (Refus(commande, appareil, outil) is { } refus) return refus;
            if (porte.SansCode) return new Reponse(commande, Textes.Avec("cmd.login.sansCode", appareil.Id), false);
            if (porte.SansCourant) return new Reponse(commande, Textes.Avec("cmd.door.batterie", appareil.Id), false);
            if (porte.BlocageRestant > 0f)
                return new Reponse(commande, Textes.Avec("cmd.login.attends", appareil.Id, Mathf.CeilToInt(porte.BlocageRestant)), false);
            if (mots.Length < 3) return new Reponse(commande, Textes["cmd.login.vide"], false);
            if (porte.Identifier(mots[2])) return new Reponse(commande, Textes["cmd.login"], true);
            if (porte.BlocageRestant > 0f)
                return new Reponse(commande, Textes.Avec("cmd.login.bloque", porte.ErreursMax, appareil.Id, Mathf.CeilToInt(porte.BlocageRestant)), false);
            return new Reponse(commande, porte.EssaisRestants == 1 ? Textes["cmd.login.refus1"] : Textes.Avec("cmd.login.refusN", porte.EssaisRestants), false);
        }

        Reponse Door(string commande, string[] mots, Outil outil)
        {
            if (mots.Length != 3 || mots[2] is not ("open" or "close") || !int.TryParse(mots[1], out int numero))
                return new Reponse(commande, Textes["cmd.door.ecris"], false);
            string id = $"P-{numero:00}";
            PorteCode porte = TrouverPorte(id, out Appareil appareil);
            if (porte == null) return new Reponse(commande, Textes.Avec("cmd.inconnu", id), false);
            if (Refus(commande, appareil, outil) is { } refus) return refus;
            if (porte.SansCourant) return new Reponse(commande, Textes.Avec("cmd.door.batterie", appareil.Id), false);
            if (!porte.CodeAccepte) return new Reponse(commande, Textes.Avec("cmd.door.login", id), false);
            if (mots[2] == "close")
            {
                if (!porte.Ouverte) return new Reponse(commande, Textes.Avec("cmd.door.deja", id), false);
                return porte.Fermer()
                    ? new Reponse(commande, Textes.Avec("cmd.door.fermee", id), true)
                    : new Reponse(commande, Textes.Avec("cmd.door.occupee", id), false);
            }
            if (porte.Verrouillee) return new Reponse(commande, Textes.Avec("cmd.door.alerte", id), false);
            porte.Ouvrir();
            // Une porte précise peut apprendre une commande, par exemple « door P-03:link ».
            if (outil == Outil.Ordinateur) Apprendre("door " + id);
            return new Reponse(commande, porte.SansDuree ? Textes.Avec("cmd.door.sansDuree", id) : Textes.Avec("cmd.door", id, Mathf.CeilToInt(porte.DureeOuverture)), true);
        }

        Reponse Read(string commande, string[] mots, Outil outil)
        {
            if (mots.Length != 2) return new Reponse(commande, Textes["cmd.copy.ecris"], false);
            // On ne dit pas qu'un fichier existe tant que son appareil est invisible.
            foreach (var appareil in Appareils)
            {
                if (!AccesA(appareil, outil).Utilisable || !appareil.TryGetComponent(out Document document) || document.Nom != mots[1]) continue;
                document.Lu = true;
                DocumentOuvert = document;
                return new Reponse(commande, Textes.Avec("cmd.read", document.Nom), true);
            }
            return new Reponse(commande, Textes.Avec("cmd.copy.absent", mots[1]), false);
        }

        Reponse Ring(string commande, string[] mots, Outil outil)
        {
            Appareil appareil = mots.Length == 2 ? Appareils.FirstOrDefault(a => a.Id == mots[1].ToUpperInvariant()) : null;
            Sonnerie sonnerie = null;
            Radio radio = null;
            Ventilateur ventilateur = null;
            if (appareil == null || !(appareil.TryGetComponent(out sonnerie) || appareil.TryGetComponent(out radio) || appareil.TryGetComponent(out ventilateur))) return new Reponse(commande, Textes["cmd.ring.cible"], false);
            if (Refus(commande, appareil, outil) is { } refus) return refus;
            if (radio != null)
            {
                radio.Basculer();
                return new Reponse(commande, Textes[radio.Allumee ? "cmd.radio.on" : "cmd.radio.off"], true);
            }
            if (ventilateur != null)
            {
                ventilateur.Basculer();
                return new Reponse(commande, Textes.Avec(ventilateur.Allume ? "cmd.marche" : "cmd.arret", appareil.Id), true);
            }
            sonnerie.Sonner();
            return new Reponse(commande, Textes.Avec(sonnerie.AttireGarde ? "cmd.ring" : "cmd.ring.seul", appareil.Id), true);
        }

        Reponse Light(string commande, string[] mots, Outil outil)
        {
            Eclairage eclairage = null;
            string aide = Textes.Avec("cmd.light.ecris", Appareils.Select(a => a.TryGetComponent(out Eclairage e) ? e.Zone : null).FirstOrDefault(z => z != null));
            if (mots.Length != 3 || mots[2] is not ("on" or "off")) return new Reponse(commande, aide, false);
            Appareil appareil = Appareils.FirstOrDefault(a => a.TryGetComponent(out eclairage) && eclairage.Zone == mots[1]);
            if (appareil == null) return new Reponse(commande, aide, false);
            if (Refus(commande, appareil, outil) is { } refus) return refus;
            if (eclairage.SansCourant) return new Reponse(commande, Textes.Avec("cmd.courant", appareil.Id), false);
            if (mots[2] == "on")
            {
                eclairage.Allumer();
                return new Reponse(commande, Textes.Avec("cmd.light.on", eclairage.Zone), true);
            }
            eclairage.Eteindre();
            if (eclairage.SansDuree) return new Reponse(commande, Textes.Avec("cmd.light.offSansDuree", eclairage.Zone), true);
            return new Reponse(commande, Textes.Avec("cmd.light.off", eclairage.Zone, Mathf.CeilToInt(eclairage.Duree)), true);
        }

        Reponse Cam(string commande, string[] mots, Outil outil)
        {
            if (mots.Length == 3 && mots[2] == "loop") return new Reponse(commande, Textes.Avec("cmd.bientot", "cam loop"), false);
            if (mots.Length != 3 || mots[2] is not ("on" or "off") || !int.TryParse(mots[1], out int numero))
                return new Reponse(commande, Textes["cmd.cam.ecris"], false);
            string id = $"CAM-{numero:00}";
            Appareil appareil = Appareils.FirstOrDefault(a => a.Id == id);
            if (appareil == null || !appareil.TryGetComponent(out CameraSurveillance camera)) return new Reponse(commande, Textes.Avec("cmd.inconnu", id), false);
            if (Refus(commande, appareil, outil) is { } refus) return refus;
            if (camera.SansCourant) return new Reponse(commande, Textes.Avec("cmd.courant", id), false);
            if (mots[2] == "on")
            {
                camera.Allumer();
                return new Reponse(commande, Textes.Avec("cmd.cam.on", id), true);
            }
            camera.Eteindre();
            return new Reponse(commande, Textes.Avec("cmd.cam.off", id, Mathf.CeilToInt(camera.DureeArret)), true);
        }

        // Sur place seulement : aucune liaison ne permet de couper le courant à distance.
        Reponse Power(string commande, string[] mots)
        {
            if (mots.Length != 2 || mots[1] != "off") return new Reponse(commande, Textes["cmd.power.ecris"], false);
            ArmoireElectrique armoire = ArmoireProche;
            if (armoire == null) return new Reponse(commande, Textes["cmd.power.loin"], false);
            if (!ABadge) return new Reponse(commande, Textes["cmd.power.badge"], false);
            if (armoire.Restante > 0f) return new Reponse(commande, Textes["cmd.power.deja"], false);
            armoire.Couper();
            return new Reponse(commande, Textes.Avec("cmd.power", Mathf.CeilToInt(armoire.Duree)), true);
        }

        /// <summary>Tape le code sur le clavier de la porte, ou la referme. Marche sans réseau ni liaison.</summary>
        public void TaperAuClavier(PorteCode porte)
        {
            string id = porte.GetComponent<Appareil>().Id;
            if (porte.Ouverte) Annoncer(Textes.Avec(porte.Fermer() ? "cmd.door.fermee" : "cmd.door.occupee", id));
            else if (!ConnaitCode(porte)) Annoncer(Textes["porte.fermee"]);
            else if (porte.Verrouillee) Annoncer(Textes.Avec("cmd.door.alerte", id));
            else if (porte.BlocageRestant > 0f) Annoncer(Textes.Avec("cmd.login.attends", id, Mathf.CeilToInt(porte.BlocageRestant)));
            else
            {
                porte.Identifier(porte.Code);
                porte.Ouvrir();
                Annoncer(Textes.Avec("cmd.door", id, Mathf.CeilToInt(porte.DureeOuverture)));
            }
        }

        Reponse Copy(string commande, string[] mots, Outil outil)
        {
            if (outil == Outil.Telephone) return new Reponse(commande, Textes["cmd.copy.tel"], false);
            if (mots.Length != 2) return new Reponse(commande, Textes["cmd.copy.ecris"], false);
            // On ne dit pas qu'un fichier existe tant que son appareil est invisible.
            foreach (var appareil in Appareils)
            {
                if (!AccesA(appareil, outil).Utilisable || !appareil.TryGetComponent(out Fichier fichier) || fichier.Nom != mots[1]) continue;
                // Copier demande d'être sur place : link ne suffit pas.
                if (!ParCable(appareil)) return new Reponse(commande, Textes.Avec("cmd.copy.cable", appareil.Id), false);
                fichier.Copie = true;
                return new Reponse(commande, Textes.Avec("cmd.copy", fichier.Nom), true);
            }
            return new Reponse(commande, Textes.Avec("cmd.copy.absent", mots[1]), false);
        }

        void Noter(Reponse reponse)
        {
            journal.Add(reponse);
            if (journal.Count > TailleJournal) journal.RemoveAt(0);
        }
    }
}
