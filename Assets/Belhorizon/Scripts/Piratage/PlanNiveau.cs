using System;
using UnityEngine;

namespace Belhorizon
{
    /// <summary>Dessin du plan affiché sur le téléphone et l'ordinateur, en mètres.</summary>
    public class PlanNiveau : MonoBehaviour
    {
        [Serializable] public struct Mur { public Vector2 de, a; public bool interieur; }
        [Serializable] public struct Meuble { public Rect rect; public bool cachette, bureau; }

        [Serializable] public struct Passage { public PorteCode porte; public Mur place; }
        [Serializable] public struct Nom { public string cle; public Vector2 place; }

        [Tooltip("Nom de l'étage (clé de fr.txt), sur le bouton qui change d'étage. Vide s'il n'y en a qu'un.")]
        public string etage = "";
        [Tooltip("Hauteur du sol de cet étage, en mètres.")]
        public float hauteur;
        [Tooltip("Coin en bas à gauche du plan, dans la scène (X, Z).")]
        public Vector2 origine;
        public Vector2 taille;
        public Mur[] murs;
        public Meuble[] meubles;
        [Tooltip("Post-it dessiné tant qu'il n'est pas lu.")]
        public NoteCode note;
        public PorteCode porteCode;
        [Tooltip("Porte dessinée en rouge tant qu'elle est verrouillée.")]
        public Mur porte;
        [Tooltip("Les autres portes du même genre, s'il y en a.")]
        public Passage[] autresPortes = Array.Empty<Passage>();
        [Tooltip("Zone en pointillés tant qu'Elias n'y est pas entré.")]
        public Rect zoneInconnue;
        [Tooltip("Endroit absent du plan : quand Elias s'y trouve, son point disparaît aussi.")]
        public Rect zoneAbsente;
        public Vector2 nomSalle;
        [Tooltip("Noms des pièces. S'il y en a, ils remplacent le nom unique de la salle.")]
        public Nom[] noms = Array.Empty<Nom>();
        [Tooltip("Milieu du trait de 5 m, et haut de la flèche du nord.")]
        public Vector2 echelle = new(12.9f, 9.1f), nord = new(14.9f, 13f);
        [Tooltip("Armoire électrique : cadre jaune et éclair.")]
        public Rect armoireElectrique;

        public bool ZoneDecouverte { get; private set; }

        public Vector2 VersPlan(Vector3 position) => new Vector2(position.x, position.z) - origine;

        public void Visiter(Vector3 position)
        {
            if (zoneInconnue.Contains(VersPlan(position))) ZoneDecouverte = true;
        }
    }
}
