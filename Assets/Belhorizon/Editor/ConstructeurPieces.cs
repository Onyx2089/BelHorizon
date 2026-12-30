using System.Collections.Generic;
using UnityEngine;

namespace Belhorizon
{
    /// <summary>Apparence et lumières de la cuisine, des chambres, de la salle de bain, du palier et de l'atelier.</summary>
    public static partial class ConstructeurSalleDeTest
    {
        static readonly (string modele, float x, float y, float z, string[] cubes)[] ObjetsCuisine =
        {
            ("Cuisine", 0, 0, 0, new string[0]),
            ("CuisineObjets", 0, 0, 0, new string[0]),
            ("SuspensionCuisine", 2.2f, 0, 9.1f, new string[0]),
            ("PlantesCuisine", 0, 0, 0, new[] { "Plante de la cuisine", "Plante pendue, cuisine" }),
            ("PlanTravailHaut", 1.66f, 0, 11.565f, new[] { "Plan de travail, haut" }),
            ("PlanTravailGauche", 0.435f, 0, 10.425f, new[] { "Plan de travail, gauche" }),
            ("TableCuisine", 2.2f, 0, 9.1f, new[] { "Table de la cuisine" }),
            ("TableCuisineObjets", 2.2f, 0.75f, 9.1f, new string[0]),
            ("PhotoAnniversaire", 2.2f, 0.75f, 9, new string[0]),
        };

        // À part de la cuisine : Moka ne les allume pas avec les lampes.
        static readonly (string modele, float x, float y, float z, string[] cubes)[] ObjetsFour =
        {
            ("FourVentilateur", 2.54f, 0.42f, 11.727f, new string[0]),
            ("FourLampe", 2.54f, 0.6f, 11.565f, new string[0]),
        };

        static readonly (string modele, float x, float y, float z, string[] cubes)[] ObjetsElias =
        {
            ("ChambreElias", 0, 0, 0, new string[0]),
            ("EliasObjets", 0, 0, 0, new string[0]),
            ("PrisesElias", 0, 0, 0, new string[0]),
            ("ArmoireElias", 0.775f, 0, 7.05f, new[] { "Armoire d'Elias" }),
            ("LitElias", 0.775f, 0, 4.225f, new[] { "Lit d'Elias", "Oreiller d'Elias" }),
            ("CartesElias", 0.95f, 0.5f, 4.2f, new string[0]),
            ("DessinElias", 2.92f, 0.75f, 3.71f, new string[0]),
            ("BureauElias", 3.125f, 0, 3.525f, new[] { "Bureau d'Elias" }),
        };

        static readonly (string modele, float x, float y, float z, string[] cubes)[] ObjetsHelene =
        {
            ("ChambreHelene", 0, 0, 0, new string[0]),
            ("HeleneObjets", 0, 0, 0, new string[0]),
            ("PrisesHelene", 0, 0, 0, new string[0]),
            ("PlanteHelene", 0, 0, 0, new[] { "Plante pendue, Hélène" }),
            ("Bibliotheque", 9.31f, 0, 11.3f, new[] { "Bibliothèque" }),
            ("LitHelene", 11.925f, 0, 10.75f, new[] { "Lit d'Hélène", "Oreiller d'Hélène" }),
            ("Chevet", 12.475f, 0, 9.3f, new[] { "Chevet d'Hélène" }),
            ("CommodeHelene", 10.2f, 0, 7.425f, new[] { "Commode d'Hélène" }),
        };

        static readonly (string modele, float x, float y, float z, string[] cubes)[] ObjetsBain =
        {
            ("SalleDeBain", 0, 0, 0, new string[0]),
            ("BainObjets", 0, 0, 0, new string[0]),
            ("PlanteLavabo", 0, 0, 0, new string[0]),
            ("Toilettes", 0, 0, 0, new[] { "Toilettes" }),
            ("PorteBain", 9.155f, 0, 5.46f, new string[0]),
            ("Lavabo", 12.5f, 0, 5.65f, new[] { "Lavabo" }),
            ("Baignoire", 11.925f, 0, 3.625f, new[] { "Baignoire" }),
        };

        static readonly (string modele, float x, float y, float z, string[] cubes)[] ObjetsPalier =
        {
            ("Palier", 0, 0, 0, new string[0]),
            ("EscalierBeton", 0, 0, 0, new string[0]),
            ("GrillePalier", 0, 0, 0, new string[0]),
            ("PalierObjets", 0, 0, 0, new string[0]),
            ("Ascenseur", 6.69f, 0, 1.15f, new[] { "Ascenseur" }),
        };

        static readonly (string modele, float x, float y, float z, string[] cubes)[] ObjetsAtelier =
        {
            ("Atelier", 0, 0, 0, new string[0]),
            ("AtelierObjets", 0, 0, 0, new string[0]),
            ("PrisesAtelier", 0, 0, 0, new string[0]),
            ("CableAtelier", 0, 0, 0, new string[0]),
            ("SuspensionAtelier", 9.7f, 0, 1.75f, new string[0]),
            ("BureauAtelier", 10.125f, 0, 1.9f, new[] { "Bureau de l'atelier" }),
            ("Ordinateur", 10.05f, 0.75f, 1.9f, new[] { "Ordinateur" }),
            ("MeubleAtelier", 7.6f, 0, 1.6f, new[] { "Petit meuble de l'atelier" }),
        };

        static void HabillerAutresPieces(Transform racine, Transform meubles, Dictionary<string, Material> couleurs)
        {
            Color chaud = new Color32(0xff, 0xb4, 0x70, 255), rebond = new Color32(0xff, 0xba, 0x84, 255), froid = new Color32(0xd2, 0xe2, 0xff, 255);

            var piece = Piece("Cuisine, objets", racine, meubles, ObjetsCuisine, couleurs);
            Ampoule("Lumière de la suspension", piece, new Vector3(2.2f, 1.7f, 9.1f), chaud, 2.2f, 6, LightShadows.Soft);
            Ampoule("Rebond de la suspension", piece, new Vector3(1.9f, 1.9f, 10.3f), rebond, 0.6f, 3.2f, LightShadows.None);

            piece = Piece("Four et hotte", racine, meubles, ObjetsFour, couleurs);
            Ampoule("Lumière du four", piece, new Vector3(2.54f, 0.52f, 11.45f), new Color32(0xff, 0xa0, 0x50, 255), 0.5f, 1.3f, LightShadows.Soft);
            foreach (var morceau in piece.Find("FourVentilateur").GetComponentsInChildren<Transform>()) morceau.gameObject.isStatic = false;

            piece = Piece("Chambre d'Elias, objets", racine, meubles, ObjetsElias, couleurs);
            // La même ville, tournée, derrière les fenêtres de gauche : la chambre d'Elias et la cuisine.
            // 5 cm plus bas : les deux sols se croisent dans le coin, ils ne doivent pas clignoter.
            // « VilleCote » y remplit la place que la galerie prend de l'autre côté.
            foreach (string nom in new[] { "Ville", "VilleCote" })
            {
                var ville = Modele(nom, piece, new Vector3(12, -0.05f, -1.2f), couleurs);
                ville.name = nom + ", côté gauche";
                ville.transform.localRotation = Quaternion.Euler(0, -90, 0);
            }
            Ampoule("Lumière du bureau d'Elias", piece, new Vector3(2.7f, 1.02f, 3.46f), chaud, 1.1f, 5, LightShadows.Soft);
            Ampoule("Rebond du bureau d'Elias", piece, new Vector3(2.1f, 1.8f, 5.2f), rebond, 0.6f, 3.4f, LightShadows.None);

            piece = Piece("Chambre d'Hélène, objets", racine, meubles, ObjetsHelene, couleurs);
            Ampoule("Lumière du chevet", piece, new Vector3(12.62f, 0.95f, 9.5f), chaud, 1.8f, 6, LightShadows.Soft);
            Ampoule("Rebond du chevet", piece, new Vector3(11, 1.9f, 9.3f), rebond, 0.7f, 3.6f, LightShadows.None);

            piece = Piece("Salle de bain, objets", racine, meubles, ObjetsBain, couleurs);
            Ampoule("Lumière du miroir", piece, new Vector3(12.4f, 2.05f, 5.65f), new Color32(0xff, 0xdc, 0xb4, 255), 1.4f, 6, LightShadows.Soft);
            Ampoule("Rebond du miroir", piece, new Vector3(11, 1.9f, 5), rebond, 0.4f, 3, LightShadows.None);

            piece = Piece("Palier, objets", racine, meubles, ObjetsPalier, couleurs);
            Ampoule("Lumière du hublot", piece, new Vector3(5, 2.4f, 1.55f), froid, 2.6f, 7, LightShadows.Soft);
            Ampoule("Lumière de l'escalier", piece, new Vector3(1.1f, 0.6f, 1.3f), froid, 1.1f, 4.5f, LightShadows.None);
            Ampoule("Lueur des étages du haut", piece, new Vector3(1.1f, 3.3f, 1.4f), froid, 0.6f, 3.5f, LightShadows.None);

            piece = Piece("Atelier, objets", racine, meubles, ObjetsAtelier, couleurs);
            Ampoule("Lumière de l'atelier", piece, new Vector3(9.7f, 1.92f, 1.75f), chaud, 1.8f, 5, LightShadows.Soft);
            Ampoule("Lueur de l'ordinateur", piece, new Vector3(10.05f, 0.95f, 1.6f), new Color32(0x7d, 0xb8, 0xff, 255), 0.3f, 1.8f, LightShadows.None);
        }
    }
}
