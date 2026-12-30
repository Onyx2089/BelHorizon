using System.Linq;
using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Le retour dans l'appartement après la mission 1. À poser en dernier : il a besoin de tout le reste.</summary>
    public static partial class ConstructeurSalleDeTest
    {
        static void Retour(Transform racine, Transform meubles, Piratage piratage, Interfaces interfaces, UIDocument affichage)
        {
            var salon = racine.Find("Salon, objets");
            var atelier = racine.Find("Atelier, objets");
            T Seul<T>() where T : Object => Object.FindAnyObjectByType<T>(FindObjectsInactive.Include);
            T[] Tous<T>() where T : Object => Object.FindObjectsByType<T>(FindObjectsInactive.Include);
            Transform Point(string nom, float x, float y, float z)
            {
                var point = new GameObject(nom).transform;
                point.SetParent(racine, false);
                point.localPosition = new Vector3(x, y, z);
                return point;
            }

            var arrivee = new GameObject("Arrivée, au retour").AddComponent<ArriveeNiveau>();
            Regler(arrivee, ("interfaces", interfaces), ("piratage", piratage), ("affichage", affichage), ("titre", "retour.titre"), ("sousTitre", "fin.titre"));
            arrivee.enabled = false;

            // Moka reçoit le câble lui-même : c'est à lui qu'Elias donne la clé.
            var prise = Point("Prise de Moka, au retour", 6.2f, 0.9f, 11.2f);
            prise.localScale = Vector3.one * 0.3f;
            Regler(prise.gameObject.AddComponent<Prise>(), ("reseau", (int)Reseau.APP));
            prise.gameObject.SetActive(false);

            // Les deux galeries s'échangent : elles ne doivent pas être fixes.
            GameObject Galerie(string nom)
            {
                var galerie = salon.Find(nom).gameObject;
                foreach (var morceau in galerie.GetComponentsInChildren<Transform>()) morceau.gameObject.isStatic = false;
                return galerie;
            }
            var eteinte = Galerie("VilleGalerieEteinte");
            eteinte.SetActive(false);

            var pensees = Tous<Pensee>().Where(p => new SerializedObject(p).FindProperty("quand").enumValueIndex != (int)Pensee.Quand.SurOrdre);
            var pensee = Point("Pensée, galerie", 6.5f, 1.6f, 11.9f).gameObject.AddComponent<Pensee>();
            Regler(pensee, ("texte", "retour.pensee"), ("quand", (int)Pensee.Quand.SurOrdre), ("piratage", piratage), ("interfaces", interfaces), ("affichage", affichage));

            var pris = new[]
            {
                salon.Find("Telephone").gameObject, meubles.Find("Téléphone").gameObject, atelier.Find("Ordinateur").gameObject, meubles.Find("Ordinateur").gameObject,
                atelier.Find("Lueur de l'ordinateur").gameObject, Seul<CleAppartement>().gameObject, Seul<SortieDuNiveau>().gameObject,
            }.Concat(Tous<PieceTableau>().Select(p => p.gameObject));
            var finis = pensees.Cast<Object>().Append(Seul<Objectif>()).ToArray();

            var elias = Seul<DeplacementElias>();
            Regler(new GameObject("Retour de l'agence").AddComponent<RetourAppartement>(),
                ("elias", elias), ("piratage", piratage), ("interfaces", interfaces), ("affichage", affichage), ("arrivee", arrivee),
                ("moka", Seul<Moka>()), ("voix", Seul<VoixMoka>()), ("tableau", Seul<TableauEnquete>()), ("lampeSalon", salon.Find("Lampe").GetComponent<Eclairage>()),
                ("chambre", Tous<Appareil>().First(a => a.Id == "P-02").GetComponent<PorteCode>()), ("retenue", Seul<RetenueSortie>()),
                ("depart", Point("Arrivée au retour, entrée", 5.8f, 0.05f, 3.9f)), ("prise", prise.gameObject), ("pris", pris.Cast<Object>().ToArray()), ("finis", finis),
                ("allumee", Galerie("VilleGalerie")), ("eteinte", eteinte), ("fenetre", Point("Fenêtre du salon, à regarder", 6.5f, 1.6f, 12)), ("pensee", pensee));
        }
    }
}
