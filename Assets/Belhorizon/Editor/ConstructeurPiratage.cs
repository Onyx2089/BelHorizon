using System.Linq;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.TextCore.LowLevel;
using FontAsset = UnityEngine.TextCore.Text.FontAsset;
using DynamicDataPersistence = UnityEngine.TextCore.Text.DynamicDataPersistence;
using AtlasPopulationMode = UnityEngine.TextCore.Text.AtlasPopulationMode;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Partie piratage de la salle de test : appareils, prises, plan, téléphone et ordinateur.</summary>
    public static partial class ConstructeurSalleDeTest
    {
        const int CoucheEnMain = 6, CoucheCorps = 7;

        static void Piratage(VisibiliteElias elias, CameraSurveillance camera, Transform obstacles, GameObject noirEst, GameObject noirPartout)
        {
            Police();
            var plan = Plan();
            var beton = new GameObject("Béton armé, salle serveur").transform;
            beton.position = new Vector3(7, 0, 12.25f);
            beton.localScale = new Vector3(4, 1, 3.5f);
            var salleServeur = beton.gameObject.AddComponent<ZoneBeton>();

            var distributeur = Appareil(obstacles.Find("Distributeur DIS-01"), "DIS-01", Reseau.Public, Icone.Distributeur, 3.9f, 0.55f);
            var lumiere = Appareil(obstacles.Find("Éclairage LUM-01"), "LUM-01", Reseau.Public, Icone.Lumiere, 8.5f, 7.7f);
            var cam = Appareil(camera.transform, "CAM-01", Reseau.ARM, Icone.Camera, 0.75f, 13.2f);
            var porte = Appareil(obstacles.Find("Porte P-01"), "P-01", Reseau.ARM, Icone.Porte, 4.6f, 12.2f);
            var serveur = Appareil(obstacles.Find("Serveur SRV-01"), "SRV-01", Reseau.SRV, Icone.Serveur, 8.2f, 12.2f);
            Regler(cam, ("lies", new Object[] { porte }));
            Regler(porte, ("lies", new Object[] { cam }));
            Regler(obstacles.Find("Armoire réseau ARM-01").gameObject.AddComponent<Prise>(), ("reseau", (int)Reseau.ARM));
            Regler(serveur.gameObject.AddComponent<Prise>(), ("reseau", (int)Reseau.SRV));

            var piratage = elias.gameObject.AddComponent<Piratage>();
            Regler(piratage, ("fichierTextes", AssetDatabase.LoadAssetAtPath<TextAsset>(Dossier + "/Textes/fr.txt")), ("plan", plan));

            var serrure = porte.gameObject.AddComponent<PorteCode>();
            Regler(serrure, ("code", CodePorte), ("elias", elias.GetComponent<CharacterController>()), ("salle", salleServeur));
            var cle = serveur.gameObject.AddComponent<Fichier>();
            Regler(cle, ("nom", "cle-01.key"));
            Regler(elias.gameObject.AddComponent<RetourAuDepart>(), ("piratage", piratage), ("cle", cle));
            plan.porteCode = serrure;
            plan.note = Note(serrure, piratage, new Vector3(6.8f, 0.85f, 5.2f), "P-01", CodePorte);

            var vue = elias.GetComponentInChildren<Camera>();
            var video = Video(camera);

            // Dimensions de la maquette, en points d'interface : coque puis écran.
            var tel = Objet("Téléphone", vue.transform, new Vector2(380, 782), Vector2.zero, new Vector2(358, 760));
            var ordi = OrdinateurEnMain(vue.transform);

            var ecranTel = Ecran(tel, Outil.Telephone, "Telephone", piratage);
            var ecranOrdi = Ecran(ordi, Outil.Ordinateur, "Ordinateur", piratage);
            Regler(ecranOrdi, ("video", video), ("appareilVideo", cam));

            var pause = new GameObject("Affichage de la pause").AddComponent<UIDocument>();
            pause.panelSettings = Panneau("Pause", null);
            pause.visualTreeAsset = AssetDatabase.LoadAssetAtPath<VisualTreeAsset>(Dossier + "/Interface/Pause.uxml");

            var interfaces = new GameObject("Interfaces").AddComponent<Interfaces>();
            Regler(interfaces,
                ("marcher", Commande("Marcher")), ("accroupir", Commande("Accroupir")),
                ("telephone", Commande("Telephone")), ("ordinateur", Commande("Ordinateur")), ("ecrire", Commande("Ecrire")),
                ("fermer", Commande("Fermer")), ("pause", Commande("Pause")), ("pivoter", Commande("Pivoter")),
                ("elias", elias.GetComponent<DeplacementElias>()), ("ecranTelephone", ecranTel), ("ecranOrdinateur", ecranOrdi),
                ("vue", vue), ("objetTelephone", tel.parent), ("objetOrdinateur", ordi.parent), ("affichagePause", pause), ("piratage", piratage),
                ("prendre", Commande("Prendre")));
            Corps(elias.transform, vue, interfaces, tel.parent, ordi.parent);
            Badge(piratage);

            var sauvegarde = elias.gameObject.AddComponent<Sauvegarde>();
            Regler(sauvegarde, ("elias", elias.GetComponent<DeplacementElias>()), ("piratage", piratage));
            var alerte = new GameObject("Alerte").AddComponent<Alerte>();
            Regler(alerte,
                ("interfaces", interfaces), ("sauvegarde", sauvegarde), ("piratage", piratage), ("affichage", pause));

            // Distributeur, éclairage et armoire électrique.
            var orange = CouleurUnie("Signal", new Color32(0xff, 0x9a, 0x45, 255));
            var signe = Piece("Signe, il sonne", null, new Vector3(3.9f, 1.75f, 0.3f), new Vector3(0.5f, 0.18f, 0.18f), orange);
            signe.SetActive(false);
            var son = distributeur.gameObject.AddComponent<AudioSource>();
            son.playOnAwake = false;
            son.loop = true;
            son.spatialBlend = 1;
            son.volume = 0.5f;
            son.minDistance = 2;
            son.maxDistance = 25;
            Regler(distributeur.gameObject.AddComponent<Sonnerie>(), ("son", Clip("Interphone")), ("endroit", new Vector2(3.9f, 1.4f)), ("signe", signe), ("alerte", alerte));

            var eclairage = lumiere.gameObject.AddComponent<Eclairage>();
            Regler(eclairage, ("zone", "est"), ("noir", noirEst));
            Regler(obstacles.Find("Armoire électrique").gameObject.AddComponent<ArmoireElectrique>(),
                ("endroit", new Vector2(14.9f, 5.5f)), ("noir", noirPartout), ("alerte", alerte),
                ("eclairages", new Object[] { eclairage }), ("cameras", new Object[] { camera }), ("portes", new Object[] { serrure }));
            Clavier(serrure, piratage, new Vector3(4.88f, 1.35f, 11.35f), Vector3.left);
            Clavier(serrure, piratage, new Vector3(5.12f, 1.35f, 11.35f), Vector3.right);

            // Une plaque par armoire : éclair sur fond jaune, réseau sur fond bleu.
            var encre = CouleurUnie("Encre", new Color32(0x23, 0x26, 0x2d, 255));
            var electrique = Plaque("Plaque, électricité", new Vector3(15.39f, 1.2f, 5.5f), Vector3.left, new Color32(0xff, 0xd8, 0x4d, 255), "PostIt");
            Barre(electrique, new(-0.05f, 0.14f), new(0.06f, -0.01f), 0.05f, encre);
            Barre(electrique, new(0.07f, 0.0f), new(-0.07f, 0.0f), 0.05f, encre);
            Barre(electrique, new(-0.06f, 0.01f), new(0.05f, -0.14f), 0.05f, encre);
            var reseau = Plaque("Plaque, réseau", new Vector3(0.61f, 1.2f, 2.5f), Vector3.right, new Color32(0xa9, 0xc3, 0xf2, 255), "PlaqueReseau");
            Barre(reseau, new(0, 0.1f), new(0, 0), 0.025f, encre);
            Barre(reseau, new(-0.1f, 0), new(0.1f, 0), 0.025f, encre);
            foreach (float x in new[] { -0.1f, 0.1f }) { Barre(reseau, new(x, 0), new(x, -0.1f), 0.025f, encre); Barre(reseau, new(x - 0.04f, -0.1f), new(x + 0.04f, -0.1f), 0.08f, encre); }
            Barre(reseau, new(-0.04f, 0.1f), new(0.04f, 0.1f), 0.08f, encre);
        }

        static Transform OrdinateurEnMain(Transform vue)
        {
            var ordi = Objet("Ordinateur", vue, new Vector2(1080, 678), new Vector2(0, 10), new Vector2(1048, 640));
            // Le bas de la coque, plus large, comme un clavier vu de face.
            Piece("Socle", ordi.parent, new Vector3(0, -339, 6), new Vector3(1108, 20, 24), CouleurUnie("Coque", new Color32(0x2b, 0x2d, 0x32, 255))).layer = CoucheEnMain;
            // Le clavier, à plat devant l'écran, sous les mains.
            Piece("Clavier", ordi.parent, new Vector3(0, -352, -100), new Vector3(1108, 14, 230), CouleurUnie("Coque", new Color32(0x2b, 0x2d, 0x32, 255))).layer = CoucheEnMain;
            var touches = CouleurUnie("Touches", new Color32(0x4b, 0x52, 0x5f, 255));
            for (int i = 0; i < 36; i++)
                Piece("Touche", ordi.parent, new Vector3((i % 12 - 5.5f) * 84, -343, -48 - i / 12 * 42), new Vector3(74, 8, 33), touches).layer = CoucheEnMain;
            return ordi;
        }

        // Clavier d'une porte à code, avec un voyant qui perce le noir pendant une coupure.
        static void Clavier(PorteCode porte, Piratage piratage, Vector3 position, Vector3 face)
        {
            var clavier = new GameObject("Clavier de P-01").transform;
            clavier.SetPositionAndRotation(position, Quaternion.LookRotation(face));
            Piece("Boîtier", clavier, Vector3.zero, new Vector3(0.18f, 0.28f, 0.03f), Gris("GrisFonce", 0.25f));
            for (int i = 0; i < 12; i++)
                Piece("Touche", clavier, new Vector3((i % 3 - 1) * 0.048f, 0.03f - i / 3 * 0.042f, 0.018f), new Vector3(0.036f, 0.03f, 0.012f), Gris("GrisClair", 0.72f));
            var rouge = Transparent("VoyantRouge", new Color(1f, 0.25f, 0.2f, 0.98f));
            var voyant = Piece("Voyant", clavier, new Vector3(0, 0.1f, 0.018f), new Vector3(0.12f, 0.035f, 0.012f), rouge).GetComponent<Renderer>();
            voyant.shadowCastingMode = ShadowCastingMode.Off;
            voyant.enabled = false;
            Regler(clavier.gameObject.AddComponent<ClavierPorte>(), ("piratage", piratage), ("porte", porte), ("voyant", voyant),
                ("verrouille", rouge), ("ouvert", Transparent("VoyantVert", new Color(0.37f, 0.89f, 0.6f, 0.98f))));
        }

        // Petite plaque fixée sur une armoire, tournée vers la salle.
        static Transform Plaque(string nom, Vector3 position, Vector3 face, Color32 couleur, string materiau)
        {
            var plaque = new GameObject(nom).transform;
            plaque.SetPositionAndRotation(position, Quaternion.LookRotation(face));
            Piece("Fond", plaque, Vector3.zero, new Vector3(0.4f, 0.4f, 0.02f), CouleurUnie(materiau, couleur));
            return plaque;
        }

        static void Barre(Transform plaque, Vector2 a, Vector2 b, float epaisseur, Material mat)
        {
            var barre = Piece("Trait", plaque, new Vector3((a.x + b.x) / 2, (a.y + b.y) / 2, 0.015f), new Vector3(epaisseur, Vector2.Distance(a, b) + epaisseur * 0.3f, 0.01f), mat);
            barre.transform.localRotation = Quaternion.FromToRotation(Vector3.up, b - a);
        }

        // Badge oublié sur le bureau de gauche.
        static void Badge(Piratage piratage)
        {
            var badge = new GameObject("Badge de technicien").transform;
            badge.SetPositionAndRotation(new Vector3(1.6f, 0.85f, 7f), Quaternion.Euler(0, 25, 0));
            Piece("Carte", badge, new Vector3(0, 0.006f, 0), new Vector3(0.16f, 0.012f, 0.24f), CouleurUnie("Badge", new Color32(0xee, 0xf3, 0xff, 255)));
            Piece("Bande", badge, new Vector3(0, 0.008f, 0.08f), new Vector3(0.161f, 0.012f, 0.05f), CouleurUnie("Signal", new Color32(0xff, 0x9a, 0x45, 255)));
            Piece("Photo", badge, new Vector3(-0.03f, 0.008f, -0.01f), new Vector3(0.06f, 0.012f, 0.07f), Gris("GrisMoyen", 0.48f));
            Regler(badge.gameObject.AddComponent<BadgeTechnicien>(), ("piratage", piratage));
        }

        // Lettres enregistrées une fois pour toutes, à partir de la police fournie avec Unity.
        // La police automatique perd des lettres quand la scène est rechargée plusieurs fois.
        static void Police()
        {
            string chemin = Dossier + "/Interface/Police.asset";
            if (AssetDatabase.LoadAssetAtPath<FontAsset>(chemin) is { } connue)
            {
                // Fermée : plus rien ne peut y ajouter ni y effacer des lettres pendant le jeu.
                if (connue.atlasPopulationMode == AtlasPopulationMode.Static) return;
                connue.atlasPopulationMode = AtlasPopulationMode.Static;
                EditorUtility.SetDirty(connue);
                AssetDatabase.SaveAssets();
                return;
            }
            var source = Resources.GetBuiltinResource<Font>("LegacyRuntime.ttf");
            var police = FontAsset.CreateFontAsset(source, 60, 6, GlyphRenderMode.SDFAA, 1024, 1024, AtlasPopulationMode.Dynamic, false);
            police.dynamicDataPersistence = DynamicDataPersistence.Persistent;
            string lettres = new string(Enumerable.Range(32, 95).Concat(Enumerable.Range(160, 96)).Select(i => (char)i).ToArray()) + "ŒœŸ’‘“”…–—‹›•€";
            if (!police.TryAddCharacters(lettres, out string absentes)) Debug.LogWarning("Lettres absentes de la police : " + absentes);
            police.atlasPopulationMode = AtlasPopulationMode.Static;
            AssetDatabase.CreateAsset(police, chemin);
            police.atlasTexture.name = "Lettres";
            police.material.name = "Matière des lettres";
            AssetDatabase.AddObjectToAsset(police.atlasTexture, police);
            AssetDatabase.AddObjectToAsset(police.material, police);
            var so = new SerializedObject(police);
            so.FindProperty("m_ClearDynamicDataOnBuild").boolValue = false;
            so.ApplyModifiedPropertiesWithoutUndo();
            EditorUtility.SetDirty(police);
            AssetDatabase.SaveAssets();
            AssetDatabase.ImportAsset(Dossier + "/Interface/Piratage.uss", ImportAssetOptions.ForceUpdate);
        }

        const string CodePorte = "4719";

        // Post-it sur le bureau, lisible depuis le bas de la salle.
        static NoteCode Note(PorteCode porte, Piratage piratage, Vector3 place, string nom, string code)
        {
            var note = new GameObject("Post-it du code").transform;
            note.SetPositionAndRotation(place, Quaternion.Euler(0, -6, 0));
            Piece("Papier", note, new Vector3(0, 0.004f, 0), new Vector3(0.3f, 0.008f, 0.3f), CouleurUnie("PostIt", new Color32(0xff, 0xd8, 0x4d, 255)));
            var encre = CouleurUnie("Encre", new Color32(0x23, 0x26, 0x2d, 255));
            Ecrire(note, nom, new Vector2(0, 0.085f), 0.05f, encre);
            Ecrire(note, code, new Vector2(0, -0.04f), 0.11f, encre);
            var script = note.gameObject.AddComponent<NoteCode>();
            Regler(script, ("porte", porte), ("piratage", piratage));
            return script;
        }

        // Écrit à plat avec des traits droits, comme un affichage à 7 segments.
        static void Ecrire(Transform parent, string texte, Vector2 centre, float hauteur, Material encre)
        {
            // Segments : haut, haut droite, bas droite, bas, bas gauche, haut gauche, milieu.
            const string signes = "0123456789P-";
            string[] traits = { "1111110", "0110000", "1101101", "1111001", "0110011", "1011011", "1011111", "1110000", "1111111", "1111011", "1100111", "0000001" };
            Vector2[] milieux = { new(0, 0.5f), new(0.25f, 0.25f), new(0.25f, -0.25f), new(0, -0.5f), new(-0.25f, -0.25f), new(-0.25f, 0.25f), new(0, 0) };
            var groupe = new GameObject("Texte " + texte).transform;
            groupe.SetParent(parent, false);
            for (int i = 0; i < texte.Length; i++)
            {
                string signe = traits[signes.IndexOf(texte[i])];
                float x = centre.x + (i - (texte.Length - 1) / 2f) * hauteur * 0.62f;
                if (texte[i] == '1') x -= hauteur * 0.21f; // un seul trait, recentré
                for (int s = 0; s < 7; s++)
                {
                    if (signe[s] == '0') continue;
                    bool couche = s is 0 or 3 or 6;
                    float longueur = hauteur * 0.5f, trait = hauteur * 0.09f;
                    Vector2 m = milieux[s] * hauteur;
                    // Largeur du signe : 0,42 x hauteur.
                    Piece("Trait", groupe, new Vector3(x + m.x * 0.84f, 0.009f, centre.y + m.y),
                        new Vector3(couche ? longueur * 0.84f + trait : trait, 0.002f, couche ? trait : longueur + trait), encre);
                }
            }
        }

        static PlanNiveau Plan()
        {
            var plan = new GameObject("Plan").AddComponent<PlanNiveau>();
            plan.taille = new Vector2(16, 14);
            plan.murs = Murs.Select((m, i) => new PlanNiveau.Mur { de = new(m.x1, m.z1), a = new(m.x2, m.z2), interieur = i >= 7 }).ToArray();
            // Ce qui est piratable n'est pas dessiné comme un meuble : le joueur le découvre avec ses outils.
            plan.meubles = Elements
                .Where(e => e.nom.StartsWith("Bureau") || e.nom.StartsWith("Cachette") || e.nom == "Placard")
                .Select(e => new PlanNiveau.Meuble
                {
                    rect = new Rect(e.x - e.tx / 2, e.z - e.tz / 2, e.tx, e.tz),
                    bureau = e.nom.StartsWith("Bureau"),
                    cachette = e.nom.StartsWith("Cachette"),
                }).ToArray();
            plan.porte = new PlanNiveau.Mur { de = new(5, 11.6f), a = new(5, 12.8f) };
            plan.zoneInconnue = new Rect(5, 10.5f, 4, 3.5f);
            plan.nomSalle = new Vector2(11, 5);
            plan.armoireElectrique = new Rect(15.4f, 5, 0.6f, 1);
            return plan;
        }

        static Appareil Appareil(Transform objet, string id, Reseau reseau, Icone icone, float x, float z)
        {
            var appareil = objet.gameObject.AddComponent<Appareil>();
            Regler(appareil, ("id", id), ("reseau", (int)reseau), ("icone", (int)icone), ("surLePlan", new Vector2(x, z)));
            return appareil;
        }

        // Ce que filme CAM-01, montré sur l'ordinateur.
        static Camera Video(CameraSurveillance surveillance)
        {
            var objet = new GameObject("Image filmée");
            objet.transform.SetParent(surveillance.transform.Find("Tête"), false);
            objet.transform.localPosition = new Vector3(0, 0, 0.25f);
            var camera = objet.AddComponent<Camera>();
            camera.targetTexture = Image("ImageCAM-01", 880, 476);
            camera.fieldOfView = 42;
            camera.nearClipPlane = 0.05f;
            camera.clearFlags = CameraClearFlags.SolidColor;
            camera.backgroundColor = new Color32(0x07, 0x11, 0x2a, 0xff);
            camera.enabled = false;
            return camera;
        }

        // Le corps d'Elias. Sa tête n'est montrée que sur l'image des caméras : devant ses propres yeux, elle gênerait.
        static void Corps(Transform elias, Camera vue, Interfaces interfaces, Transform telephone, Transform ordinateur)
        {
            vue.cullingMask &= ~(1 << CoucheCorps);
            var modele = Modele("Elias", elias, Vector3.zero, Couleurs(), true);
            // CorpsElias bouge les os lui-même.
            if (modele.TryGetComponent(out Animator animateur)) Object.DestroyImmediate(animateur);
            foreach (var morceau in modele.GetComponentsInChildren<Transform>()) morceau.gameObject.isStatic = false;
            foreach (var peau in modele.GetComponentsInChildren<SkinnedMeshRenderer>())
            {
                peau.updateWhenOffscreen = true;
                if (peau.name != "EliasTete") continue;
                // Une copie invisible garde l'ombre de la tête.
                var ombre = Object.Instantiate(peau, peau.transform.parent);
                ombre.name = "EliasTete, ombre";
                ombre.shadowCastingMode = ShadowCastingMode.ShadowsOnly;
                peau.shadowCastingMode = ShadowCastingMode.Off;
                peau.gameObject.layer = CoucheCorps;
            }
            Regler(elias.gameObject.AddComponent<CorpsElias>(), ("elias", elias.GetComponent<DeplacementElias>()), ("interfaces", interfaces), ("yeux", vue.transform),
                ("modele", modele.transform), ("telephone", telephone), ("ordinateur", ordinateur));
        }

        // Coque et écran. L'écran est renvoyé, son parent est l'objet entier.
        static Transform Objet(string nom, Transform vue, Vector2 coque, Vector2 decalage, Vector2 ecran)
        {
            var objet = new GameObject(nom).transform;
            objet.SetParent(vue, false);
            Piece("Coque", objet, new Vector3(0, 10 * (decalage.y > 0 ? 1 : 0), 8), new Vector3(coque.x, coque.y, 14), CouleurUnie("CoqueSombre", new Color32(0x23, 0x26, 0x2d, 255))).layer = CoucheEnMain;
            var surface = GameObject.CreatePrimitive(PrimitiveType.Quad);
            Object.DestroyImmediate(surface.GetComponent<Collider>());
            surface.name = "Écran";
            surface.layer = CoucheEnMain;
            surface.transform.SetParent(objet, false);
            surface.transform.localPosition = new Vector3(decalage.x, decalage.y, 0);
            surface.transform.localScale = new Vector3(ecran.x, ecran.y, 1);
            foreach (var rendu in objet.GetComponentsInChildren<Renderer>()) rendu.shadowCastingMode = ShadowCastingMode.Off;
            return surface.transform;
        }

        static EcranPiratage Ecran(Transform surface, Outil outil, string nom, Piratage piratage)
        {
            Vector2 taille = surface.localScale;
            var image = Image("Ecran" + nom, (int)taille.x * 2, (int)taille.y * 2);
            var mat = CouleurUnie("Ecran" + nom, Color.white);
            mat.SetTexture("_BaseMap", image);
            surface.GetComponent<Renderer>().sharedMaterial = mat;

            var objet = new GameObject("Interface, " + surface.parent.name);
            var document = objet.AddComponent<UIDocument>();
            document.panelSettings = Panneau(nom, image);
            document.visualTreeAsset = AssetDatabase.LoadAssetAtPath<VisualTreeAsset>($"{Dossier}/Interface/{nom}.uxml");
            var ecran = objet.AddComponent<EcranPiratage>();
            Regler(ecran, ("outil", (int)outil), ("piratage", piratage), ("surface", surface));
            return ecran;
        }

        static PanelSettings Panneau(string nom, RenderTexture image)
        {
            string chemin = $"{Dossier}/Interface/Panneau{nom}.asset";
            var panneau = AssetDatabase.LoadAssetAtPath<PanelSettings>(chemin);
            if (panneau == null)
            {
                panneau = ScriptableObject.CreateInstance<PanelSettings>();
                AssetDatabase.CreateAsset(panneau, chemin);
            }
            panneau.themeStyleSheet = AssetDatabase.LoadAssetAtPath<ThemeStyleSheet>(Dossier + "/Interface/Theme.tss");
            // Affiché dans le décor : taille fixe. Affiché sur la vue : suit la taille de la fenêtre.
            panneau.scaleMode = image != null ? PanelScaleMode.ConstantPixelSize : PanelScaleMode.ScaleWithScreenSize;
            panneau.referenceResolution = new Vector2Int(1600, 900);
            panneau.match = 1;
            panneau.targetTexture = image;
            panneau.scale = image != null ? 2 : 1;
            panneau.clearColor = image != null;
            EditorUtility.SetDirty(panneau);
            return panneau;
        }

        static RenderTexture Image(string nom, int largeur, int hauteur)
        {
            string chemin = $"{Dossier}/Interface/{nom}.renderTexture";
            var image = AssetDatabase.LoadAssetAtPath<RenderTexture>(chemin);
            if (image != null) return image;
            image = new RenderTexture(largeur, hauteur, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB);
            AssetDatabase.CreateAsset(image, chemin);
            return image;
        }

        static Material CouleurUnie(string nom, Color couleur)
        {
            string chemin = Dossier + "/Materiaux/" + nom + ".mat";
            var mat = AssetDatabase.LoadAssetAtPath<Material>(chemin);
            if (mat == null)
            {
                mat = new Material(Shader.Find("Universal Render Pipeline/Unlit"));
                AssetDatabase.CreateAsset(mat, chemin);
            }
            mat.SetColor("_BaseColor", couleur);
            EditorUtility.SetDirty(mat);
            return mat;
        }

        static void Regler(Object cible, params (string champ, object valeur)[] reglages)
        {
            var so = new SerializedObject(cible);
            foreach (var (champ, valeur) in reglages)
            {
                var p = so.FindProperty(champ) ?? throw new System.ArgumentException($"{cible.GetType().Name} n'a pas de champ {champ}");
                switch (valeur)
                {
                    case int i: if (p.propertyType == SerializedPropertyType.Boolean) p.boolValue = i != 0; else p.intValue = i; break;
                    case float f: p.floatValue = f; break;
                    case string s: p.stringValue = s; break;
                    case Vector2 v: p.vector2Value = v; break;
                    case Vector3 v: p.vector3Value = v; break;
                    case int[] nombres:
                        p.arraySize = nombres.Length;
                        for (int n = 0; n < nombres.Length; n++) p.GetArrayElementAtIndex(n).intValue = nombres[n];
                        break;
                    case string[] mots:
                        p.arraySize = mots.Length;
                        for (int i = 0; i < mots.Length; i++) p.GetArrayElementAtIndex(i).stringValue = mots[i];
                        break;
                    case float[] nombres:
                        p.arraySize = nombres.Length;
                        for (int i = 0; i < nombres.Length; i++) p.GetArrayElementAtIndex(i).floatValue = nombres[i];
                        break;
                    case Object[] liste:
                        p.arraySize = liste.Length;
                        for (int i = 0; i < liste.Length; i++) p.GetArrayElementAtIndex(i).objectReferenceValue = liste[i];
                        break;
                    case Object o: p.objectReferenceValue = o; break;
                    default: throw new System.ArgumentException($"valeur non prévue pour {champ}");
                }
            }
            so.ApplyModifiedPropertiesWithoutUndo();
        }
    }
}
