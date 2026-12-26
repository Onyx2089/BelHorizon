using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Départ dans le hall, clé de l'appartement, et traces laissées par Hélène : papiers à lire, fichiers et pensées d'Elias.</summary>
    public static partial class ConstructeurSalleDeTest
    {
        static void Histoire(Transform racine, Transform meubles, Piratage piratage, Interfaces interfaces, UIDocument affichage)
        {
            Transform rez = GameObject.Find("Rez-de-chaussée").transform, objets = rez.Find("Rez-de-chaussée, objets");
            Transform Point(string nom, Transform parent, float x, float y, float z)
            {
                var point = new GameObject(nom).transform;
                point.SetParent(parent, false);
                point.localPosition = new Vector3(x, y, z);
                return point;
            }
            void Papier(string nom, string style, Transform parent, float x, float y, float z, float distance = 1.7f, float angle = 22, Interactif apres = null)
            {
                var papier = Point("Papier, " + nom, parent, x, y, z).gameObject.AddComponent<MotAffiche>();
                Regler(papier, ("piratage", piratage), ("texte", "mot." + nom), ("style", style), ("affichage", affichage), ("interfaces", interfaces), ("distance", distance), ("angle", angle));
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
            Papier("colis", "", rez, 3.2f, 1.08f, 2.95f, 2, 25, cle);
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
            Papier("travaux", "altea", rez, 8.5f, 1.58f, 5.49f);
            Papier("velo", "blanc", rez, 13, 0.45f, 5.8f, 2, 25);
            Penser("velo", Pensee.Quand.Regarde, rez, 13, 0.5f, 5.95f, 2.4f, 25);
            Papier("lettres", "blanc", rez, 9.35f, 0.33f, 0.5f, 2, 22);
            Document Fichier(string id, string nom, string texte)
            {
                foreach (var appareil in Object.FindObjectsByType<Appareil>(FindObjectsInactive.Include))
                {
                    if (appareil.Id != id) continue;
                    var document = appareil.gameObject.AddComponent<Document>();
                    Regler(document, ("nom", nom), ("texte", texte));
                    return document;
                }
                throw new System.ArgumentException(id + " introuvable");
            }
            Fichier("CPT-01", "compteurs.txt", "message.compteurs");
            Penser("regle", Pensee.Quand.ApresLecture, rez, 1, 1.5f, 3.6f, document: Fichier("P-03", "regle7.txt", "message.regle"));

            // ---------- Appartement ----------
            Penser("fenetre", Pensee.Quand.Regarde, racine, 7.1f, 1.6f, 11.85f, 2.6f, 18);
            Penser("plante", Pensee.Quand.Regarde, racine, 4.5f, 0.7f, 11.5f, 1.9f, 18);
            Penser("porte", Pensee.Quand.Regarde, racine, 8.88f, 1.45f, 9.9f, 1.5f, 30);
            Penser("tableau", Pensee.Quand.Regarde, racine, 8.7f, 1.4f, 7.1f, 2, 25);
            var tableau = Enquete(racine, piratage, interfaces, affichage, nom => Penser(nom, Pensee.Quand.SurOrdre, racine, 8.7f, 1.4f, 7.1f));
            Regler(new GameObject("Objectif").AddComponent<Objectif>(), ("piratage", piratage), ("porte", serrure), ("tableau", tableau), ("affichage", affichage));
            Papier("cartes", "blanc", racine, 0.97f, 0.6f, 4.2f, 1.9f, 20);
            Papier("dessin", "blanc", racine, 2.92f, 0.78f, 3.71f, 1.7f, 18);
            Papier("carnet", "blanc", racine, 10.87f, 0.78f, 1.8f, 1.7f, 18);
        }
    }
}
