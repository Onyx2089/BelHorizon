using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Départ dans le hall, clé de l'appartement, et traces laissées par Hélène : papiers à lire, fichiers et pensées d'Elias.</summary>
    public static partial class ConstructeurSalleDeTest
    {
        static void Histoire(Transform racine, Transform meubles, Piratage piratage, Interfaces interfaces, UIDocument affichage, Lecture lecture)
        {
            Transform rez = GameObject.Find("Rez-de-chaussée").transform, objets = rez.Find("Rez-de-chaussée, objets");
            Transform Point(string nom, Transform parent, float x, float y, float z)
            {
                var point = new GameObject(nom).transform;
                point.SetParent(parent, false);
                point.localPosition = new Vector3(x, y, z);
                return point;
            }
            // face : du papier vers celui qui le lit. haut : le haut de son texte.
            void Papier(string nom, Transform modele, Vector3 face, Vector3 haut, Transform parent, float x, float y, float z, float distance = 1.7f, float angle = 22, Interactif apres = null, float recul = 1)
            {
                var papier = Point("Papier, " + nom, parent, x, y, z).gameObject.AddComponent<MotAffiche>();
                Regler(papier, ("piratage", piratage), ("texte", "mot." + nom), ("interfaces", interfaces), ("distance", distance), ("angle", angle));
                LuDePres(papier, lecture, modele, face, haut, recul);
                if (apres != null) Regler(papier, ("apres", apres));
            }
            Pensee Penser(string nom, Pensee.Quand quand, Transform parent, float x, float y, float z, float distance = 2, float angle = 20, Document document = null)
            {
                var pensee = Point("Pensée, " + nom, parent, x, y, z).gameObject.AddComponent<Pensee>();
                Regler(pensee, ("texte", "pensee." + nom), ("quand", (int)quand), ("piratage", piratage), ("interfaces", interfaces), ("affichage", affichage), ("distance", distance), ("angle", angle));
                if (document != null) Regler(pensee, ("document", document));
                return pensee;
            }

            // ---------- Au départ, il sait déjà pourquoi il vient ----------
            Regler(Penser("depart", Pensee.Quand.Proche, rez, 1.1f, 1.6f, 3.6f, 1), ("attente", 1.5f));

            // ---------- La clé, dans la boîte aux lettres des Morel ----------
            var objetCle = objets.Find("CleMorel");
            foreach (var morceau in objetCle.GetComponentsInChildren<Transform>()) morceau.gameObject.isStatic = false;
            var cle = objetCle.gameObject.AddComponent<CleAppartement>();
            Regler(cle, ("piratage", piratage), ("distance", 2f), ("angle", 25f));
            Papier("colis", Feuille("LuColis", objets, 2.5f, 0, 2.7f), new Vector3(0, 0.88f, 0.48f), new Vector3(0, 0.48f, -0.88f), rez, 3.2f, 1.08f, 2.95f, 2, 25, cle);
            Penser("boite", Pensee.Quand.ApresLaCle, rez, 3.2f, 1.08f, 2.95f);

            // ---------- La porte de l'appartement ----------
            var battant = racine.Find("Entrée, objets/PorteEntree");
            foreach (var morceau in battant.GetComponentsInChildren<Transform>()) morceau.gameObject.isStatic = false;
            var charniere = Point("Charnière", battant.parent, 6.025f, 0, 3.0825f);
            battant.SetParent(charniere, true);
            charniere.localRotation = Quaternion.Euler(0, -180, 0);
            var collision = meubles.Find("Porte d'entrée").gameObject;
            collision.isStatic = false;
            var serrure = Point("Serrure de l'entrée", racine, 5.15f, 1.1f, 2.86f).gameObject.AddComponent<PorteACle>();
            var son = serrure.GetComponent<AudioSource>();
            son.playOnAwake = false;
            son.spatialBlend = 1;
            Regler(serrure, ("piratage", piratage), ("serrure", Clip("PorteFermee")), ("charniere", charniere), ("collision", collision), ("cles", AssetDatabase.LoadAssetAtPath<AudioClip>(Dossier + "/Sons/Porte/Cle.wav")), ("ouverture", AssetDatabase.LoadAssetAtPath<AudioClip>(Dossier + "/Sons/Porte/Ouverture.ogg")), ("rotation", 180f), ("distance", 1.9f), ("angle", 45f));

            // ---------- Rez-de-chaussée ----------
            Papier("travaux", Feuille("LuTravaux", objets, 9, 0, 6.05f), Vector3.left, Vector3.up, rez, 8.46f, 1.58f, 5.74f);
            Papier("velo", Feuille("LuVelo", objets, 13.17f, 0, 5.95f), Vector3.left, new Vector3(0, 0.956f, -0.292f), rez, 13, 0.45f, 5.8f, 2, 25);
            Penser("velo", Pensee.Quand.Regarde, rez, 13, 0.5f, 5.95f, 2.4f, 25);
            Papier("lettres", Feuille("LuLettres", objets, 9.35f, 0, 0.5f), Vector3.up, new Vector3(-0.242f, 0, -0.97f), rez, 9.35f, 0.33f, 0.5f, 2, 22);
            Appareil Trouver(string id)
            {
                foreach (var appareil in Object.FindObjectsByType<Appareil>(FindObjectsInactive.Include))
                {
                    if (appareil.Id == id) return appareil;
                }
                throw new System.ArgumentException(id + " introuvable");
            }
            PorteCode PorteDe(string id) => Trouver(id).GetComponent<PorteCode>();
            Document Fichier(string id, string nom, string texte)
            {
                var document = Trouver(id).gameObject.AddComponent<Document>();
                Regler(document, ("nom", nom), ("texte", texte));
                return document;
            }
            Fichier("CPT-01", "compteurs.txt", "message.compteurs");
            Penser("regle", Pensee.Quand.ApresLecture, rez, 1, 1.5f, 3.6f, document: Fichier("P-03", "regle7.txt", "message.regle"));

            // ---------- Appartement ----------
            Penser("fenetre", Pensee.Quand.Regarde, racine, 7.1f, 1.6f, 11.85f, 2.6f, 18);
            Penser("plante", Pensee.Quand.Regarde, racine, 4.5f, 0.7f, 11.5f, 1.9f, 18);
            Penser("porte", Pensee.Quand.Regarde, racine, 8.88f, 1.45f, 9.9f, 1.5f, 30);
            Penser("tableau", Pensee.Quand.Regarde, racine, 8.7f, 1.4f, 7.1f, 2, 25);
            var tableau = Enquete(racine, piratage, interfaces, affichage, lecture, nom => Penser(nom, Pensee.Quand.SurOrdre, racine, 8.7f, 1.4f, 7.1f));
            Regler(new GameObject("Objectif").AddComponent<Objectif>(), ("piratage", piratage), ("porte", serrure), ("moka", Object.FindAnyObjectByType<Moka>()), ("chambre", PorteDe("P-02")), ("tableau", tableau), ("affichage", affichage));
            Penser("penderie", Pensee.Quand.RegardeSansTelephone, racine, 8.1f, 1.5f, 3.425f, 1.6f, 35);

            // ---------- La sortie, fermée par Elias lui-même tant que l'enquête n'est pas finie ----------
            var retenue = Point("Elias reste", rez, 0, 1.1f, 3.6f).gameObject;
            retenue.AddComponent<BoxCollider>().size = new Vector3(0.2f, 2.2f, 1.2f);
            Regler(retenue.AddComponent<RetenueSortie>(), ("elias", Object.FindAnyObjectByType<DeplacementElias>().transform), ("tableau", tableau), ("porte", PorteDe("P-03")), ("pensee", Penser("rester", Pensee.Quand.SurOrdre, rez, 0, 1.6f, 3.6f)));
            var chambre = racine.Find("Chambre d'Elias, objets");
            Papier("cartes", Feuille("LuCartes", chambre, 0.95f, 0.5f, 4.2f), Vector3.up, new Vector3(0.616f, 0, 0.788f), racine, 0.97f, 0.6f, 4.2f, 1.9f, 20);
            Papier("dessin", chambre.Find("DessinElias"), Vector3.up, new Vector3(0.07f, 0, -0.998f), racine, 2.92f, 0.78f, 3.71f, 1.7f, 18);
            // Le tampon fleur, sur la commode d'Hélène : vu un peu de côté, pour montrer la tulipe et le bouchon de liège. Aucun texte.
            var cote = new Vector3(0.865f, 0.22f, 0.499f).normalized;
            Papier("tampon", Feuille("LuTampon", racine.Find("Chambre d'Hélène, objets"), 9.97f, 0.9005f, 7.5f), cote, Vector3.ProjectOnPlane(Vector3.up, cote), racine, 9.92f, 0.92f, 7.54f, 1.7f, 18, recul: 2);
            Papier("carnet", Feuille("LuCarnet", racine.Find("Atelier, objets"), 0, 0, 0), Vector3.up, Vector3.forward, racine, 10.87f, 0.78f, 1.8f, 1.7f, 18);
        }
    }
}
