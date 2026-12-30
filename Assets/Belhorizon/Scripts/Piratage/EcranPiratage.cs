using System.Collections.Generic;
using System.Linq;
using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Écran du téléphone ou de l'ordinateur : plan, fiche, bouton et commandes proposées.</summary>
    [RequireComponent(typeof(UIDocument))]
    public class EcranPiratage : MonoBehaviour
    {
        [SerializeField] Outil outil;
        [SerializeField] Piratage piratage;
        [Tooltip("Surface 3D sur laquelle l'écran est affiché.")]
        [SerializeField] Transform surface;
        [Tooltip("Durée d'une commande, en secondes réelles.")]
        [SerializeField, Min(0)] float dureeCommande = 0.7f;
        [Header("Ordinateur seulement. Vide s'il n'y a pas de caméra.")]
        [SerializeField] Camera video;
        [SerializeField] Appareil appareilVideo;

        VisualElement racine, agir, progres, suggestions, point, signal, journal, cable, videoCadre, feuille;
        Label nom, etat, info, agirTexte, agirCommande, puce, reponse, liaisons, sousTitre, cableTexte, videoVide, videoNom, documentNom, documentTexte;
        VuePlan plan;
        readonly List<(PlanNiveau etage, VisualElement onglet, VisualElement ici)> onglets = new();
        Camera vueElias;
        CameraSurveillance surveillance;

        string commandePrincipale, enCours;
        float avancement;
        string cleSuggestions, cleJournal;
        Reponse derniere;

        Textes Textes => piratage.Textes;
        public VuePlan Plan => plan;
        public VisualElement Racine => racine;
        public Reponse DerniereReponse => derniere;
        public bool Ouvert { get; private set; }
        public bool Occupe => enCours != null;

        void Start()
        {
            vueElias = Camera.main;
            var document = GetComponent<UIDocument>();
            document.panelSettings.SetScreenToPanelSpaceFunction(SourisVersPanneau);
            racine = document.rootVisualElement;
            T Trouver<T>(string n) where T : VisualElement => racine.Q<T>(n);

            nom = Trouver<Label>("nom"); etat = Trouver<Label>("etat"); info = Trouver<Label>("info");
            agirTexte = Trouver<Label>("agirTexte"); agirCommande = Trouver<Label>("agirCommande");
            puce = Trouver<Label>("puce"); reponse = Trouver<Label>("reponse"); liaisons = Trouver<Label>("liaisons");
            sousTitre = Trouver<Label>("sousTitre"); cableTexte = Trouver<Label>("cableTexte");
            videoVide = Trouver<Label>("videoVide"); videoNom = Trouver<Label>("videoNom");
            agir = Trouver<VisualElement>("agir"); progres = Trouver<VisualElement>("progres");
            suggestions = Trouver<VisualElement>("suggestions");
            point = Trouver<VisualElement>("point"); signal = Trouver<VisualElement>("signal");
            journal = Trouver<VisualElement>("journal"); cable = Trouver<VisualElement>("cable"); videoCadre = Trouver<VisualElement>("video");

            plan = new VuePlan(piratage, outil);
            Trouver<VisualElement>("plan").Add(plan);
            agir.RegisterCallback<PointerDownEvent>(_ => Proposer(commandePrincipale));
            PreparerEtages(Trouver<VisualElement>("etages"));

            bool tel = outil == Outil.Telephone;
            Trouver<Label>("titre").text = Textes[tel ? "ui.titreTel" : "ui.titreOrdi"];
            if (tel)
            {
                Trouver<Label>("heure").text = Textes["ui.heure"];
                sousTitre.text = Textes.Avec("ui.sousTitreTel", piratage.PorteeTelephone);
                foreach (int hauteur in new[] { 5, 8, 11, 15 }) signal.Add(new VisualElement { style = { height = hauteur } });
            }
            else
            {
                feuille = Trouver<VisualElement>("document"); documentNom = Trouver<Label>("documentNom"); documentTexte = Trouver<Label>("documentTexte");
                cable.RegisterCallback<PointerDownEvent>(_ => ActionCable());
                if (appareilVideo != null)
                {
                    surveillance = appareilVideo.GetComponent<CameraSurveillance>();
                    videoNom.text = Textes.Avec("ui.camera", appareilVideo.Id);
                }
            }
            // ZQSD et les flèches servent à marcher, pas à changer de bouton.
            racine.RegisterCallback<NavigationMoveEvent>(e => { e.StopPropagation(); racine.focusController.IgnoreEvent(e); }, TrickleDown.TrickleDown);
            Ouvrir(false);
        }

        // Un onglet par étage. Le point blanc marque celui où se trouve Elias.
        void PreparerEtages(VisualElement barre)
        {
            if (piratage.Plans.Length < 2) { barre.style.display = DisplayStyle.None; return; }
            foreach (var etage in piratage.Plans.OrderByDescending(p => p.hauteur))
            {
                var onglet = new VisualElement();
                onglet.AddToClassList("etage");
                var ici = new VisualElement();
                ici.AddToClassList("etage-ici");
                onglet.Add(ici);
                onglet.Add(new Label(Textes[etage.etage]));
                onglet.RegisterCallback<PointerDownEvent>(_ => plan.Voir(etage));
                barre.Add(onglet);
                onglets.Add((etage, onglet, ici));
            }
        }

        void AfficherEtages()
        {
            foreach (var (etage, onglet, ici) in onglets)
            {
                onglet.EnableInClassList("etage-vu", etage == plan.Etage);
                ici.style.display = etage == piratage.EtageElias ? DisplayStyle.Flex : DisplayStyle.None;
            }
        }

        public void Ouvrir(bool ouvert)
        {
            Ouvert = ouvert;
            if (ouvert) plan.Voir(piratage.EtageElias);
            if (video != null) video.enabled = false;
        }

        // L'écran est un objet 3D : on cherche quel point de l'image se trouve sous la souris.
        Vector2 SourisVersPanneau(Vector2 position)
        {
            var hors = new Vector2(float.NaN, float.NaN);
            if (!Ouvert || vueElias == null) return hors;
            Ray rayon = vueElias.ScreenPointToRay(new Vector3(position.x, Screen.height - position.y));
            if (!new Plane(surface.forward, surface.position).Raycast(rayon, out float distance)) return hors;
            Vector3 local = surface.InverseTransformPoint(rayon.GetPoint(distance));
            if (Mathf.Abs(local.x) > 0.5f || Mathf.Abs(local.y) > 0.5f) return hors;
            var image = GetComponent<UIDocument>().panelSettings.targetTexture;
            return new Vector2((local.x + 0.5f) * image.width, (0.5f - local.y) * image.height);
        }

        // ---------- Commandes ----------

        public void Proposer(string commande)
        {
            if (enCours != null || string.IsNullOrWhiteSpace(commande)) return;
            enCours = commande.Trim();
            avancement = 0;
        }

        void Terminer()
        {
            bool annonce = false;
            void Vu(string _) => annonce = true;
            piratage.Annonce += Vu;
            derniere = piratage.Executer(enCours, outil);
            piratage.Annonce -= Vu;
            // Rangé avant la fin : la réponse s'affiche à l'écran, sauf si une annonce plus utile y est déjà.
            if (!Ouvert && !annonce) piratage.Annoncer(derniere.Texte);
            // scan ne regarde que l'étage d'Elias : on le montre.
            if (enCours.Trim().ToLowerInvariant() == "scan") plan.Voir(piratage.EtageElias);
            enCours = null;
            if (derniere.Cible != null) plan.Choisir(derniere.Cible, true);
        }

        void ActionCable()
        {
            if (piratage.PriseBranchee != null) piratage.Debrancher();
            else piratage.Brancher();
        }

        // Commandes proposées, de la plus utile à la moins utile.
        IEnumerable<string> Actions() => ToutesLesActions().Where(piratage.Connait).Distinct();

        IEnumerable<string> ToutesLesActions()
        {
            // La clé d'abord : elle ne se copie que tant que le câble est branché.
            if (plan.Selection == null && ACopier is { } cle) yield return cle;
            // link garde l'accès à tout ce que montre la prise, l'appareil choisi compris.
            if (outil == Outil.Ordinateur && piratage.PeutRelier) yield return "link";
            if (plan.Selection is { } choisi)
            {
                // Seulement les commandes de cet appareil.
                if (piratage.AccesA(choisi, outil).Utilisable)
                {
                    if (Action(choisi).commande is { } commande) yield return commande;
                    if (FichierDePorte(choisi) is { } lire) yield return lire;
                }
                yield return "info " + choisi.Id;
                yield break;
            }
            if (CourantACouper) yield return "power off";
            yield return "scan";
        }

        // Le bouton d'une porte sert à l'ouvrir : son fichier se lit avec une suggestion.
        string FichierDePorte(Appareil appareil) =>
            outil == Outil.Ordinateur && appareil.TryGetComponent(out PorteCode _) && appareil.TryGetComponent(out Document document) ? "read " + document.Nom : null;

        // Fichier que le câble branché permet de copier maintenant, même sans choisir l'appareil sur le plan.
        string FichierACopier => outil != Outil.Ordinateur || !piratage.Connait("copy") ? null
            : piratage.Appareils.Where(piratage.ParCable).Select(a => a.GetComponent<Fichier>()).FirstOrDefault(f => f != null && !f.Copie)?.Nom;
        string ACopier => FichierACopier is { } fichier ? "copy " + fichier : null;

        bool CourantACouper => piratage.ArmoireProche is { } armoire && armoire.Restante <= 0f;

        // Ce qu'on fait d'abord avec un appareil, en dehors de info.
        (string texte, string commande) Action(Appareil appareil)
        {
            if (appareil.TryGetComponent(out PorteCode porte))
                return porte.SansCourant ? default
                    : porte.CodeAccepte ? Porte(porte.OuvertureRestante > 0f, appareil.Id[(appareil.Id.IndexOf('-') + 1)..])
                    : piratage.ConnaitCode(porte) ? ("action.login", $"login {appareil.Id} {porte.Code}")
                    // Il faut d'abord trouver le code dans le décor.
                    : default;
            if (outil == Outil.Ordinateur && appareil.TryGetComponent(out Fichier fichier) && !fichier.Copie && piratage.ParCable(appareil))
                return ("action.copier", "copy " + fichier.Nom);
            if (outil == Outil.Ordinateur && appareil.TryGetComponent(out Document message)) return ("action.lire", "read " + message.Nom);
            if (appareil.TryGetComponent(out Sonnerie _)) return ("action.ring", "ring " + appareil.Id);
            if (appareil.TryGetComponent(out Radio radio)) return (radio.Allumee ? "action.radio.off" : "action.radio.on", "ring " + appareil.Id);
            if (appareil.TryGetComponent(out Ventilateur ventilateur)) return (ventilateur.Allume ? "action.arret" : "action.marche", "ring " + appareil.Id);
            if (appareil.TryGetComponent(out Eclairage lumiere) && !lumiere.SansCourant)
                return !lumiere.Allume ? (lumiere.SansDuree ? "action.allumer" : "action.rallumer", $"light {lumiere.Zone} on") : ("action.eteindre", $"light {lumiere.Zone} off");
            if (appareil.TryGetComponent(out CameraSurveillance camera) && !camera.SansCourant)
            {
                string numero = appareil.Id[(appareil.Id.IndexOf('-') + 1)..];
                return camera.ArretRestant > 0f ? ("action.rallumer", $"cam {numero} on") : ("action.camera", $"cam {numero} off");
            }
            return default;
        }

        // Seulement ce qu'Elias a déjà appris.
        (string texte, string commande) ActionConnue(Appareil appareil)
        {
            var action = Action(appareil);
            if (action.commande != null && piratage.Connait(action.commande)) return action;
            return piratage.Connait("info") ? ("action.info", "info " + appareil.Id) : ("action.rien", null);
        }

        static (string, string) Porte(bool ouverte, string numero) =>
            ouverte ? ("action.fermer", $"door {numero} close") : ("action.ouvrir", $"door {numero} open");

        // ---------- Affichage ----------

        void LateUpdate()
        {
            // Reste dessiné pendant que l'objet redescend.
            racine.style.display = Ouvert || surface.gameObject.activeInHierarchy ? DisplayStyle.Flex : DisplayStyle.None;
            // Une commande lancée va jusqu'au bout, même si Elias range l'appareil.
            if (enCours != null)
            {
                avancement += Time.unscaledDeltaTime;
                if (avancement >= dureeCommande) Terminer();
            }
            if (!Ouvert) return;
            plan.Rafraichir();
            AfficherEtages();
            AfficherFiche();
            AfficherSuggestions();
            if (outil == Outil.Telephone) AfficherTelephone();
            else AfficherOrdinateur();
        }

        void AfficherFiche()
        {
            int utilisables = piratage.Appareils.Count(a => piratage.EtageDe(a) == plan.Etage && piratage.AccesA(a, outil).Utilisable);
            puce.text = utilisables < 2 ? Textes["ui.disponibles." + utilisables] : Textes.Avec("ui.disponibles.n", utilisables);
            puce.EnableInClassList("puce-non", utilisables == 0);

            Appareil choisi = plan.Selection;
            string bouton;
            if (choisi != null)
            {
                Acces acces = piratage.AccesA(choisi, outil);
                Fiche(Textes.Avec("fiche.nom", choisi.Id, Textes[choisi.Id + ".nom"]), acces.Etat, acces.Utilisable ? "#5fe39a" : "#93a3c7",
                    piratage.Description(choisi) + (acces.Utilisable && FichierDePorte(choisi) != null && piratage.Connait("read") ? " " + Textes.Avec("fiche.fichier", choisi.GetComponent<Document>().Nom) : "") + (plan.HaloVisible && piratage.Liens(choisi) is { } liens ? " " + Textes.Avec("fiche.relie", liens) : ""));
                (bouton, commandePrincipale) = acces.Utilisable ? ActionConnue(choisi)
                    : outil == Outil.Telephone && !piratage.EstTrouve(choisi) ? (piratage.EtageDe(choisi) == piratage.EtageElias ? ("action.scan", "scan") : ("action.etage", null))
                    : (outil == Outil.Telephone && piratage.SansSignal ? "action.sansSignal" : "action.loin", null);
            }
            else
            {
                if (piratage.ArmoireProche is { } armoire) FicheArmoire(armoire);
                else if (outil == Outil.Telephone) FicheTelephoneVide();
                else FicheOrdinateurVide(utilisables > 0);
                (bouton, commandePrincipale) = ACopier is { } copie ? ("action.copier", copie) : outil == Outil.Ordinateur && piratage.PeutRelier ? ("action.link", "link") : CourantACouper ? ("action.courant", "power off") : ("action.scan", "scan");
            }

            bool occupe = enCours != null;
            agirTexte.text = Textes[occupe ? "action.encours" : bouton];
            agirCommande.text = occupe ? enCours : commandePrincipale ?? (bouton == "action.loin" ? Textes["action.approche"] : "");
            agir.EnableInClassList("bouton-non", occupe || commandePrincipale == null);
            progres.style.width = Length.Percent(occupe ? Mathf.Clamp01(avancement / dureeCommande) * 100 : 0);
        }

        void Fiche(string titre, string texteEtat, string couleur, string texteInfo)
        {
            ColorUtility.TryParseHtmlString(couleur, out Color c);
            nom.text = titre;
            etat.text = texteEtat;
            etat.style.color = c;
            point.style.backgroundColor = c;
            info.text = texteInfo;
        }

        void FicheArmoire(ArmoireElectrique armoire)
        {
            if (armoire.Restante > 0f) Fiche(Textes["armoire.nom"], Textes["armoire.coupee"], "#ff9a45", Textes.Avec("armoire.retour", Mathf.CeilToInt(armoire.Restante)));
            else if (piratage.ABadge) Fiche(Textes["armoire.nom"], Textes["armoire.badge"], "#5fe39a", Textes.Avec("armoire.info", Mathf.CeilToInt(armoire.Duree)));
            else Fiche(Textes["armoire.nom"], Textes["armoire.sansBadge"], "#ff6f61", Textes["armoire.cherche"]);
        }

        // Barres allumées, sur 4.
        int Barres => Mathf.CeilToInt(piratage.Signal * 4f - 0.001f);

        void FicheTelephoneVide() => Fiche(Textes["fiche.telVide"], Textes[piratage.EntoureDeBeton ? "fiche.sansSignal" : piratage.SansSignal ? "fiche.signalPerdu" : Barres > 2 ? "fiche.signalBon" : "fiche.signal"],
            piratage.SansSignal ? "#ff6f61" : "#8fa6d6", Textes["fiche.telVideInfo"]);

        void FicheOrdinateurVide(bool liaisonActive)
        {
            if (piratage.PriseBranchee != null)
                Fiche(Textes["fiche.branche"], Textes["prise." + piratage.PriseBranchee.Reseau], "#5fe39a",
                    FichierACopier is { } fichier ? Textes.Avec("fiche.conseilCopie", fichier) : Textes[piratage.PeutRelier ? "fiche.conseilLink" : "fiche.conseilPlan"]);
            else if (liaisonActive) Fiche(Textes["fiche.liaison"], Textes["fiche.sansCable"], "#5fe39a", Textes["fiche.conseilPlan"]);
            else Fiche(Textes["fiche.requis"], Textes["fiche.aucunAcces"], "#ff6f61", Textes["fiche.conseilPrise"]);
        }

        void AfficherSuggestions()
        {
            var liste = Actions().ToList();
            string cle = string.Join("|", liste);
            if (cle == cleSuggestions) return;
            cleSuggestions = cle;
            suggestions.Clear();
            foreach (string commande in liste)
            {
                var label = new Label(commande);
                label.RegisterCallback<PointerDownEvent>(_ => Proposer(commande));
                suggestions.Add(label);
            }
        }

        void AfficherTelephone()
        {
            for (int i = 0; i < signal.childCount; i++) signal[i].EnableInClassList("plein", i < Barres);
            reponse.text = derniere.Texte ?? "";
            Colorer(reponse, derniere);
        }

        void AfficherOrdinateur()
        {
            sousTitre.text = Textes[piratage.PriseBranchee != null ? "cable.oui" : "cable.non"];
            liaisons.style.display = piratage.Connait("link") ? DisplayStyle.Flex : DisplayStyle.None;
            liaisons.text = Textes.Avec("ui.liaisons", piratage.Liaisons, piratage.LiaisonsMax);
            bool branche = piratage.PriseBranchee != null, proche = piratage.PriseProche() != null;
            cableTexte.text = Textes[branche ? "cable.debrancher" : proche ? "cable.brancher" : "cable.aucune"];
            cable.EnableInClassList("cable-non", !branche && !proche);

            bool acces = appareilVideo != null && piratage.AccesA(appareilVideo, outil).Utilisable;
            bool image = acces && surveillance.EnService;
            videoVide.text = acces ? Textes.Avec("ui.cameraCoupee", appareilVideo.Id) : Textes["ui.cameraAucune"];
            if (video != null) video.enabled = image;
            videoCadre.style.backgroundImage = image ? Background.FromRenderTexture(video.targetTexture) : new StyleBackground(StyleKeyword.None);
            videoNom.style.display = image ? DisplayStyle.Flex : DisplayStyle.None;
            videoVide.style.display = image ? DisplayStyle.None : DisplayStyle.Flex;

            var ouvert = piratage.DocumentOuvert;
            feuille.style.display = ouvert != null ? DisplayStyle.Flex : DisplayStyle.None;
            if (ouvert != null)
            {
                documentNom.text = ouvert.Nom;
                documentTexte.text = Textes[ouvert.Texte];
            }

            string cle = string.Join("|", piratage.Journal.Select(l => l.Commande + l.Texte));
            if (cle == cleJournal) return;
            cleJournal = cle;
            journal.Clear();
            if (piratage.Journal.Count == 0) journal.Add(new Label(Textes["ui.sessionVide"]) { style = { whiteSpace = WhiteSpace.Normal } });
            foreach (var ligne in piratage.Journal)
            {
                journal.Add(new Label("› " + ligne.Commande) { enableRichText = false });
                var texte = new Label(ligne.Texte) { enableRichText = false };
                Colorer(texte, ligne);
                journal.Add(texte);
            }
        }

        static void Colorer(Label label, Reponse r)
        {
            label.enableRichText = false;
            label.EnableInClassList("ok", r.Reussie);
            label.EnableInClassList("erreur", !r.Reussie);
        }
    }
}
