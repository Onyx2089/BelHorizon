using System.Collections.Generic;
using System.Linq;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Appartement dans le noir, Moka à rallumer, et téléphone à prendre à côté de lui.</summary>
    public static partial class ConstructeurSalleDeTest
    {
        static void ReveilDeMoka(Transform racine, Transform meubles, GameObject elias)
        {
            var salon = racine.Find("Salon, objets");
            var vue = elias.GetComponentInChildren<Camera>();

            // ---------- Groupes de lumières. Le palier, commun à l'immeuble, reste éclairé. ----------
            Lampes Groupe(string nom, string ligne, string piece, string[] lumieres, params string[] objets)
            {
                var parent = racine.Find(piece);
                var groupe = new GameObject(nom).AddComponent<Lampes>();
                groupe.transform.SetParent(parent, false);
                var ampoules = parent.GetComponentsInChildren<Light>().Where(l => lumieres == null || lumieres.Contains(l.name)).ToArray();
                if (lumieres != null && ampoules.Length != lumieres.Length) throw new System.ArgumentException(nom + " : lumière introuvable");
                var brillants = parent.GetComponentsInChildren<MeshRenderer>()
                    .Where(r => !r.name.StartsWith("Ville") && r.sharedMaterials.Any(m => m.IsKeywordEnabled("_EMISSION")))
                    .Where(r => objets.Length == 0 || objets.Contains(r.name)).ToArray();
                if (brillants.Length < objets.Length) throw new System.ArgumentException(nom + " : objet lumineux introuvable");
                Regler(groupe, ("ligne", ligne), ("lumieres", ampoules.Cast<Object>().ToArray()), ("lueurs", brillants.Cast<Object>().ToArray()));
                return groupe;
            }
            var pieces = new Object[]
            {
                Groupe("Lampes de l'entrée", "moka.lampe.entree", "Entrée, objets", new[] { "Lumière de l'applique", "Rebond de l'applique" }, "Applique"),
                Groupe("Lampes de la cuisine", "moka.lampe.cuisine", "Cuisine, objets", null),
                Groupe("Lampes de la chambre d'Elias", "moka.lampe.elias", "Chambre d'Elias, objets", null),
                Groupe("Lampes de la chambre d'Hélène", "moka.lampe.helene", "Chambre d'Hélène, objets", null),
                Groupe("Lampes de la salle de bain", "moka.lampe.bain", "Salle de bain, objets", null),
            };
            var appareils = new Object[]
            {
                Groupe("Appareils du salon", "", "Salon, objets", new string[0], "PriseReseau", "Cable", "CadenasFerme", "CadenasOuvert"),
                Groupe("Interphone allumé", "", "Entrée, objets", new string[0], "Interphone"),
                Groupe("Lampes de l'atelier", "", "Atelier, objets", null),
            };
            var lampeSalon = Groupe("Lampe du salon", "moka.lampe.salon", "Salon, objets", new[] { "Lumière de la lampe", "Rebond de la lampe" }, "Lampe");
            Ampoule("Lueur du voyant", salon, new Vector3(6.54f, 1.125f, 10.97f), new Color32(0xff, 0x6a, 0x20, 255), 0.015f, 0.6f, LightShadows.None);
            var voyant = Groupe("Voyant de Moka", "", "Salon, objets", new[] { "Lueur du voyant" }, "MokaVoyant");
            Regler(voyant, ("eclat", 6f));
            var lueur = Groupe("Écran de Moka allumé", "", "Salon, objets", new[] { "Lueur de Moka" }, "MokaVoyant");
            Regler(lueur, ("lueurs", new Object[0]));

            // ---------- Appareils publics, trouvés par scan ----------
            var entree = racine.Find("Entrée, objets");
            var lampe = Appareil(salon.Find("Lampe"), "LAM-01", Reseau.Public, Icone.Lumiere, 5, 6.4f);
            Regler(lampe.gameObject.AddComponent<Eclairage>(), ("zone", "salon"), ("lampes", lampeSalon));

            var radio = Appareil(salon.Find("Radio"), "RAD-01", Reseau.Public, Icone.Radio, 6.35f, 8.05f);
            Haut(radio, 1, 14);
            var (morceaux, volumes) = Musiques();
            Regler(radio.gameObject.AddComponent<Radio>(), ("morceaux", morceaux), ("volumes", volumes),
                // Ni l'entrée ni la salle de bain, qui donne dessus.
                ("ecoute", Entendre(radio, racine, elias, Rect.MinMaxRect(4, 5.4f, 9, 12), Rect.MinMaxRect(0, 3, 4, 12), Rect.MinMaxRect(9, 7, 13, 12))),
                ("cadran", Groupe("Cadran de la radio", "", "Salon, objets", new[] { "Lueur de la radio" }, "Radio")));

            var interphone = Appareil(entree.Find("Interphone"), "INT-01", Reseau.Public, Icone.Interphone, 4.8f, 3.9f);
            Haut(interphone, 1.5f, 14).loop = true;
            Regler(interphone.gameObject.AddComponent<Sonnerie>(), ("duree", 4f), ("son", Clip("Interphone")));

            AudioSource Haut(Component objet, float pres, float loin)
            {
                var source = objet.gameObject.AddComponent<AudioSource>();
                source.playOnAwake = false;
                source.spatialBlend = 1;
                source.volume = 0.4f;
                source.minDistance = pres;
                source.maxDistance = loin;
                return source;
            }

            // ---------- Téléphone ----------
            var plan = PlanAppartement();
            var planRez = AppareilsDesEtages(racine, elias);
            var piratage = elias.AddComponent<Piratage>();
            Regler(piratage, ("fichierTextes", AssetDatabase.LoadAssetAtPath<TextAsset>(Dossier + "/Textes/fr.txt")), ("plan", plan), ("autresPlans", new Object[] { planRez }), ("telephone", 0), ("ordinateur", 0), ("signalNormal", 1f),
                ("commandes", new[] { "scan", "light", "ring" }), ("lecons", new[] { "cable:info", "info:read", "read:login", "login:door", "door P-03:link" }));
            var tel = Objet("Téléphone", vue.transform, new Vector2(380, 782), Vector2.zero, new Vector2(358, 760));
            var ecranTel = Ecran(tel, Outil.Telephone, "Telephone", piratage);
            var ordi = OrdinateurEnMain(vue.transform);
            var ecranOrdi = Ecran(ordi, Outil.Ordinateur, "Ordinateur", piratage);

            var pause = new GameObject("Affichage de la pause").AddComponent<UIDocument>();
            pause.panelSettings = Panneau("Pause", null);
            pause.visualTreeAsset = AssetDatabase.LoadAssetAtPath<VisualTreeAsset>(Dossier + "/Interface/Pause.uxml");
            var marche = elias.GetComponent<DeplacementElias>();
            var interfaces = new GameObject("Interfaces").AddComponent<Interfaces>();
            Regler(interfaces,
                ("marcher", Commande("Marcher")), ("accroupir", Commande("Accroupir")),
                ("telephone", Commande("Telephone")), ("ordinateur", Commande("Ordinateur")), ("ecrire", Commande("Ecrire")),
                ("fermer", Commande("Fermer")), ("pause", Commande("Pause")), ("pivoter", Commande("Pivoter")), ("prendre", Commande("Prendre")),
                ("elias", marche), ("ecranTelephone", ecranTel), ("vue", vue), ("objetTelephone", tel.parent), ("ecranOrdinateur", ecranOrdi), ("objetOrdinateur", ordi.parent),
                ("affichagePause", pause), ("piratage", piratage));
            Corps(elias.transform, vue, interfaces, tel.parent, ordi.parent);

            // ---------- Moka ----------
            var ecran = GameObject.CreatePrimitive(PrimitiveType.Quad);
            Object.DestroyImmediate(ecran.GetComponent<Collider>());
            ecran.name = "Image de Moka";
            ecran.transform.SetParent(salon, false);
            ecran.transform.localPosition = new Vector3(6.18f, 1.18f, 11.0955f);
            ecran.transform.localScale = new Vector3(0.386f, 0.296f, 1);
            var rendu = ecran.GetComponent<MeshRenderer>();
            rendu.shadowCastingMode = ShadowCastingMode.Off;
            var image = Image("EcranMoka", 780, 600);
            var mat = CouleurUnie("EcranMoka", Color.white);
            mat.SetTexture("_BaseMap", image);
            rendu.sharedMaterial = mat;
            var document = new GameObject("Interface, Moka").AddComponent<UIDocument>();
            document.panelSettings = Panneau("Moka", image);
            document.visualTreeAsset = AssetDatabase.LoadAssetAtPath<VisualTreeAsset>(Dossier + "/Interface/Moka.uxml");

            // Devant l'écran : c'est le point qu'Elias doit regarder.
            var moka = new GameObject("Moka, à allumer").AddComponent<Moka>();
            moka.transform.SetParent(salon, false);
            moka.transform.localPosition = new Vector3(6.25f, 1.15f, 11.04f);
            var son = moka.gameObject.AddComponent<AudioSource>();
            son.playOnAwake = false;
            son.spatialBlend = 1;
            son.minDistance = 1.5f;
            son.maxDistance = 14;
            var chaise = new GameObject("Place assise").transform;
            chaise.SetParent(salon, false);
            chaise.localPosition = new Vector3(6.18f, 0, 10.5f);
            Regler(moka, ("piratage", piratage), ("elias", marche), ("chaise", chaise), ("vue", vue), ("ecran", rendu), ("affichage", document),
                ("voyant", voyant), ("lueurEcran", lueur), ("pieces", pieces), ("appareils", appareils), ("son", son), ("bipVoyant", Clip("MokaVoyant")), ("touches", Enumerable.Range(1, 6).Select(i => (Object)Clip("MokaLigne" + i)).ToArray()), ("ecoute", Entendre(moka, racine, elias, ToutAppartement)));

            // Le téléphone vibre : il ne doit pas être fixe.
            var telephone = salon.Find("Telephone");
            foreach (var morceau in telephone.GetComponentsInChildren<Transform>()) morceau.gameObject.isStatic = false;
            Haut(telephone, 1, 10).volume = 1;
            var ecranPose = GameObject.CreatePrimitive(PrimitiveType.Quad);
            Object.DestroyImmediate(ecranPose.GetComponent<Collider>());
            ecranPose.name = "Écran qui appelle";
            ecranPose.transform.SetParent(telephone, false);
            ecranPose.transform.localPosition = new Vector3(0, 0.0165f, 0);
            ecranPose.transform.localRotation = Quaternion.Euler(90, 12, 0);
            ecranPose.transform.localScale = new Vector3(0.09f, 0.19f, 1);
            var renduPose = ecranPose.GetComponent<MeshRenderer>();
            renduPose.shadowCastingMode = ShadowCastingMode.Off;
            renduPose.sharedMaterial = CouleurUnie("EcranAppel", new Color32(0xa9, 0xd0, 0xff, 255));
            Ampoule("Lueur du téléphone", salon, new Vector3(7.125f, 0.95f, 11.36f), new Color32(0x7d, 0xb8, 0xff, 255), 0.09f, 1.3f, LightShadows.None);
            var lueurPose = Groupe("Appel du téléphone", "", "Salon, objets", new[] { "Lueur du téléphone" }, "MokaVoyant");
            Regler(lueurPose, ("lueurs", new Object[0]), ("duree", 0.3f));

            var pose = telephone.gameObject.AddComponent<TelephonePose>();
            Regler(pose, ("piratage", piratage), ("coup", Clip("VibrationTable")), ("moka", moka), ("elias", marche), ("collision", meubles.Find("Téléphone").gameObject), ("ecran", renduPose), ("lueur", lueurPose));

            // ---------- Pièce secrète ----------
            void Zone<T>(string nom, float x1, float z1, float x2, float z2) where T : ZoneAuSol
            {
                var zone = new GameObject(nom).AddComponent<T>().transform;
                zone.SetParent(racine, false);
                zone.localPosition = new Vector3((x1 + x2) / 2, 0, (z1 + z2) / 2);
                zone.localScale = new Vector3(x2 - x1, 1, z2 - z1);
                // Le rez-de-chaussée, juste dessous, capte bien.
                Regler(zone.GetComponent<T>(), ("hauteur", 2.6f));
            }
            Zone<ZoneBeton>("Béton armé, atelier", 7.2f, 0.1f, 11.2f, 3);
            Zone<ZoneSansSignal>("Sans signal, devant la penderie", 7.1f, 2.9f, 8.9f, 4.4f);
            Haut(marche, 1, 10).spatialBlend = 0;
            var vibreur = elias.AddComponent<VibreurTelephone>();
            elias.GetComponent<AudioSource>().volume = 1;
            Regler(vibreur, ("piratage", piratage), ("coup", Clip("VibrationPoche")));

            var fond = entree.Find("FondPenderie");
            foreach (var morceau in fond.GetComponentsInChildren<Transform>()) morceau.gameObject.isStatic = false;
            var collisionFond = meubles.Find("Penderie, fond");
            collisionFond.gameObject.isStatic = false;
            var vetements = new Object[Vetements];
            for (int i = 0; i < Vetements; i++)
            {
                var vetement = entree.Find("Vetement" + (i + 1));
                foreach (var morceau in vetement.GetComponentsInChildren<Transform>()) morceau.gameObject.isStatic = false;
                vetements[i] = vetement;
            }
            var pousser = new GameObject("Vêtements du dressing, à écarter").transform;
            pousser.SetParent(entree, false);
            pousser.localPosition = new Vector3(8.1f, 1.4f, 3.425f);
            var zoneVetements = pousser.gameObject.AddComponent<BoxCollider>();
            zoneVetements.size = new Vector3(1.24f, 1.2f, 0.4f);
            Haut(pousser, 1, 10).volume = 1;
            Regler(pousser.gameObject.AddComponent<FondSecret>(), ("piratage", piratage), ("frottement", Clip("PassageSecret")), ("fond", fond), ("collision", collisionFond),
                ("vetements", vetements), ("zone", zoneVetements), ("distance", 1.1f));

            var atelier = racine.Find("Atelier, objets");
            Regler(atelier.Find("Ordinateur").gameObject.AddComponent<OrdinateurPose>(), ("piratage", piratage), ("collision", meubles.Find("Ordinateur").gameObject),
                ("lueur", atelier.Find("Lueur de l'ordinateur").GetComponent<Light>()));

            // ---------- Réseau privé, vu depuis la prise du salon ----------
            Regler(meubles.Find("Prise réseau").gameObject.AddComponent<Prise>(), ("reseau", (int)Reseau.APP));
            var ancien = Appareil(salon.Find("Moka"), "MOK-01", Reseau.APP, Icone.Ordinateur, 5.7f, 11.1f);
            var message = ancien.gameObject.AddComponent<Document>();
            Regler(message, ("nom", "elias.txt"), ("texte", "message.elias"));

            // ---------- Chambre d'Elias. Le code est la date écrite sur la photo. ----------
            var battant = salon.Find("PorteElias");
            Transform ferme = salon.Find("CadenasFerme"), ouvert = salon.Find("CadenasOuvert");
            ferme.SetParent(battant, true);
            ouvert.SetParent(battant, true);
            var collisionPorte = meubles.Find("Porte d'Elias");
            foreach (var morceau in battant.GetComponentsInChildren<Transform>()) morceau.gameObject.isStatic = false;
            collisionPorte.gameObject.isStatic = false;
            var porte = Appareil(battant, "P-02", Reseau.APP, Icone.Porte, 3.25f, 6.6f);
            Regler(porte, ("lies", new Object[] { ancien }));
            Regler(ancien, ("lies", new Object[] { porte }));
            var serrure = battant.gameObject.AddComponent<PorteBattante>();
            Regler(serrure, ("code", "1406"), ("dureeOuverture", 0f), ("dureeMouvement", 1.4f), ("elias", elias.GetComponent<CharacterController>()), ("collision", collisionPorte),
                ("cadenasFerme", ferme.GetComponentInChildren<Renderer>()), ("cadenasOuvert", ouvert.GetComponentInChildren<Renderer>()));
            Regler(racine.Find("Cuisine, objets/PhotoAnniversaire").gameObject.AddComponent<NoteCode>(), ("porte", serrure), ("piratage", piratage), ("apres", message), ("origine", "photo.journal"));

            // ---------- Chambre d'Hélène : fermée jusqu'à la fin de la mission 2. ----------
            // Ouverte pour l'instant, le temps de refaire la chambre : remettre true pour la refermer.
            bool heleneFermee = false;
            salon.Find("PorteHelene").gameObject.SetActive(heleneFermee);
            meubles.Find("Porte d'Hélène").gameObject.SetActive(heleneFermee);
            var poignee = new GameObject("Poignée").transform;
            poignee.SetParent(salon.Find("PorteHelene"), false);
            poignee.position = racine.TransformPoint(new Vector3(8.9f, 1.45f, 9.9f));
            Regler(poignee.gameObject.AddComponent<PorteVerrouillee>(), ("piratage", piratage), ("distance", 1.6f), ("angle", 40f));

            // ---------- Moka parle ----------
            var voix = new GameObject("Voix de Moka").AddComponent<VoixMoka>();
            voix.transform.SetParent(racine, false);
            Haut(voix, 1, 10).spatialBlend = 0;
            voix.GetComponent<AudioSource>().volume = 1;
            Regler(voix, ("moka", moka), ("voix", Clip("MokaVoix")), ("piratage", piratage), ("affichage", pause), ("lampe", lampe.GetComponent<Eclairage>()), ("message", message), ("porte", serrure));
            Regler(interfaces, ("indice", Commande("Indice")), ("moka", voix));
            MotEtSortie(elias, piratage, interfaces, pause);
            Histoire(racine, meubles, piratage, interfaces, pause);
        }

        // Les trois morceaux, réglés pour s'entendre aussi fort les uns que les autres.
        static (Object[] morceaux, float[] volumes) Musiques()
        {
            var chemins = AssetDatabase.FindAssets("t:AudioClip", new[] { Dossier + "/Sons/Radio" }).Select(AssetDatabase.GUIDToAssetPath).OrderBy(c => c).ToArray();
            if (chemins.Length != 3) throw new System.InvalidOperationException("Il faut trois musiques, trouvées : " + chemins.Length);
            void Charger(string chemin, AudioClipLoadType type)
            {
                var import = (AudioImporter)AssetImporter.GetAtPath(chemin);
                var reglages = import.defaultSampleSettings;
                if (import.forceToMono && reglages.loadType == type) return;
                import.forceToMono = true;
                reglages.loadType = type;
                reglages.compressionFormat = AudioCompressionFormat.Vorbis;
                reglages.quality = 0.6f;
                import.defaultSampleSettings = reglages;
                import.SaveAndReimport();
            }
            var forces = chemins.Select(chemin =>
            {
                Charger(chemin, AudioClipLoadType.DecompressOnLoad);
                var clip = AssetDatabase.LoadAssetAtPath<AudioClip>(chemin);
                var donnees = new float[clip.samples * clip.channels];
                clip.LoadAudioData();
                if (!clip.GetData(donnees, 0)) throw new System.InvalidOperationException("Musique illisible : " + chemin);
                double total = donnees.Sum(d => (double)d * d);
                Charger(chemin, AudioClipLoadType.Streaming);
                return (float)System.Math.Sqrt(total / donnees.Length);
            }).ToArray();
            var volumes = forces.Select(f => forces.Min() / f).ToArray();
            Debug.Log("Musiques : " + string.Join(" ; ", chemins.Select((c, i) => $"{System.IO.Path.GetFileName(c)} force {forces[i]:0.000} volume {volumes[i]:0.00}")));
            return (chemins.Select(c => (Object)AssetDatabase.LoadAssetAtPath<AudioClip>(c)).ToArray(), volumes);
        }

        // Plan du téléphone. Rien n'y laisse deviner l'atelier : le mur est plein derrière la penderie.
        static PlanNiveau PlanAppartement()
        {
            var plan = new GameObject("Plan").AddComponent<PlanNiveau>();
            plan.origine = new Vector2(PlaceAppartement.x, PlaceAppartement.z);
            plan.taille = new Vector2(13, 12);
            plan.etage = "plan.appartement";
            plan.hauteur = PlaceAppartement.y;
            var murs = MursAppartement.Where(m => !m.nom.StartsWith("Atelier"))
                .Select(m => new PlanNiveau.Mur { de = new(m.x1, m.z1), a = new(m.x2, m.z2), interieur = !m.nom.StartsWith("Façade") }).ToList();
            murs.AddRange(Fenetres.Select(f => new PlanNiveau.Mur { de = new(f.x1, f.z1), a = new(f.x2, f.z2), interieur = true }));
            murs.Add(new PlanNiveau.Mur { de = new(7.6f, 3), a = new(8.6f, 3), interieur = true });
            plan.murs = murs.ToArray();
            // Ce qui est piratable, ou caché, n'est pas dessiné : le joueur le découvre avec ses outils.
            var absents = new HashSet<string> { "Lampe", "Radio", "Interphone", "Prise réseau", "Téléphone", "Moka", "Chaise de Moka", "Mur d'enquête", "Porte d'Elias", "Ordinateur", "Bureau de l'atelier", "Petit meuble de l'atelier" };
            var meubles = Meubles.Where(m => !absents.Contains(m.nom) && !m.nom.StartsWith("Penderie") && !m.nom.StartsWith("Oreiller"))
                .Select(m => new PlanNiveau.Meuble { rect = Rect.MinMaxRect(m.x1, m.z1, m.x2, m.z2) }).ToList();
            meubles.Add(new PlanNiveau.Meuble { rect = Rect.MinMaxRect(7.4f, 3.1f, 8.8f, 3.75f) });
            plan.meubles = meubles.ToArray();
            plan.noms = new[]
            {
                new PlanNiveau.Nom { cle = "plan.salon", place = new(7.3f, 9.9f) }, new PlanNiveau.Nom { cle = "plan.entree", place = new(8, 4.6f) },
                new PlanNiveau.Nom { cle = "plan.cuisine", place = new(2.2f, 9.95f) }, new PlanNiveau.Nom { cle = "plan.elias", place = new(2.6f, 4.75f) },
                new PlanNiveau.Nom { cle = "plan.helene", place = new(10.4f, 9) }, new PlanNiveau.Nom { cle = "plan.bain", place = new(10.6f, 5.3f) },
                new PlanNiveau.Nom { cle = "plan.palier", place = new(5.1f, 0.75f) },
            };
            plan.zoneAbsente = Rect.MinMaxRect(7.2f, 0, 11.3f, 2.95f);
            plan.echelle = new Vector2(9.9f, 0.9f);
            plan.nord = new Vector2(12.7f, 2.1f);
            return plan;
        }
    }
}
