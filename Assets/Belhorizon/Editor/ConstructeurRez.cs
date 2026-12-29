using System.Collections.Generic;
using System.Linq;
using UnityEngine;

namespace Belhorizon
{
    /// <summary>
    /// Construit le rez-de-chaussée dans la scène de l'appartement et dans le repère de son propre plan.
    /// Les cubes gris servent aux collisions, les objets de Blender à l'apparence.
    /// L'escalier et sa cage viennent de l'appartement.
    /// </summary>
    public static partial class ConstructeurSalleDeTest
    {
        const float PlafondRez = 2.7f;

        // Murs, d'axe en axe.
        static readonly (string nom, float x1, float z1, float x2, float z2)[] MursRez =
        {
            ("Façade, bas", 0, 2.4f, 0, 3),
            ("Façade, haut", 0, 4.2f, 0, 4.8f),
            ("Couloir et escalier", 0, 4.8f, 5.8f, 4.8f),
            ("Couloir, bas, gauche", 0, 2.4f, 7, 2.4f),
            ("Couloir, bas, droite", 8.2f, 2.4f, 13.5f, 2.4f),
            ("Fond de l'ascenseur et des vélos", 5.7f, 7.9f, 13.5f, 7.9f),
            ("Ascenseur et vélos", 9.5f, 4.8f, 9.5f, 7.9f),
            ("Vélos, bas, gauche", 9.5f, 4.8f, 10.9f, 4.8f),
            ("Vélos, bas, droite", 12.1f, 4.8f, 13.5f, 4.8f),
            ("Vélos, droite", 13.5f, 4.8f, 13.5f, 7.9f),
            ("Local, gauche, bas", 13.5f, 1, 13.5f, 3),
            ("Local, gauche, haut", 13.5f, 4.2f, 13.5f, 4.8f),
            ("Local, haut", 13.5f, 6, 18, 6),
            ("Local, droite", 18, 1, 18, 6),
            ("Local, bas", 13.5f, 1, 18, 1),
            ("Poubelles, gauche", 5, 0, 5, 2.4f),
            ("Poubelles, droite", 10, 0, 10, 2.4f),
            ("Poubelles, bas", 5, 0, 10, 0),
        };

        // Passages : le mur reprend au-dessus de 2,2 m.
        static readonly (string nom, float x1, float z1, float x2, float z2)[] PassagesRez =
        {
            ("Dessus de la sortie", 0, 3, 0, 4.2f),
            ("Dessus, vélos", 10.9f, 4.8f, 12.1f, 4.8f),
            ("Dessus, poubelles", 7, 2.4f, 8.2f, 2.4f),
            ("Dessus, local technique", 13.5f, 3, 13.5f, 4.2f),
        };

        // Positions du document. Compteurs, meuble, vélos et poubelles : lus sur le plan, hauteurs choisies d'après la vue 3D.
        static readonly (string nom, float x1, float z1, float x2, float z2, float haut, bool fonce)[] MeublesRez =
        {
            ("Porte de sortie", -0.1f, 3, 0.1f, 4.2f, 2.2f, true),
            ("Interphone de la sortie", 0.15f, 4.325f, 0.55f, 4.675f, 1, true),
            ("Boîtes aux lettres", 1, 2.5f, 4, 2.9f, 1.2f, false),
            ("Ascenseur du bas", 8.475f, 5.08f, 9.4f, 7.02f, 2.7f, true),
            ("Vélo, gauche", 9.8f, 7.16f, 11.5f, 7.8f, 1, false),
            ("Vélo, droite", 11.7f, 7.16f, 13.4f, 7.8f, 1, false),
            ("Petit vélo", 12.95f, 5.4f, 13.4f, 6.5f, 0.65f, false),
            ("Carton de lettres", 9.08f, 0.3f, 9.62f, 0.7f, 0.33f, false),
            ("Seau du robinet", 9.53f, 1.24f, 9.9f, 1.56f, 0.8f, false),
            ("Poubelle, gauche", 5.2f, 0.13f, 6.2f, 1.16f, 1.1f, true),
            ("Poubelle, milieu", 6.5f, 0.13f, 7.5f, 1.16f, 1.15f, true),
            ("Poubelle, droite", 7.8f, 0.13f, 8.8f, 1.16f, 1.1f, true),
            ("Compteurs", 14.4f, 5.15f, 16.6f, 5.88f, 1.4f, false),
            ("Meuble du local", 14.2f, 1.13f, 16.2f, 1.75f, 1, false),
            ("Armoire réseau du local", 17.2f, 2.8f, 17.9f, 4.4f, 1.6f, true),
        };

        static readonly (string modele, float x, float y, float z, string[] cubes)[] ObjetsRez =
        {
            ("RezCouloir", 0, 0, 0, new string[0]),
            ("RezLocaux", 0, 0, 0, new string[0]),
            ("RezObjets", 0, 0, 0, new string[0]),
            ("PorteSortie", 0, 0, 3.6f, new[] { "Porte de sortie" }),
            ("SortieCadenas", 0, 0, 3.6f, new string[0]),
            ("SortieCadenasOuvert", 0, 0, 3.6f, new string[0]),
            ("RezLampeCouloir", 0, 0, 0, new string[0]),
            ("RezLampeVelos", 0, 0, 0, new string[0]),
            ("RezLampePoubelles", 0, 0, 0, new string[0]),
            ("RezLampeLocal", 0, 0, 0, new string[0]),
            ("BorneSortie", 0.35f, 0, 4.5f, new[] { "Interphone de la sortie" }),
            ("BoitesLettres", 2.5f, 0, 2.7f, new[] { "Boîtes aux lettres" }),
            ("AscenseurBas", 9, 0, 6.05f, new[] { "Ascenseur du bas" }),
            ("VeloGauche", 10.65f, 0, 7.46f, new[] { "Vélo, gauche" }),
            ("VeloDroite", 12.55f, 0, 7.46f, new[] { "Vélo, droite" }),
            ("VeloPetit", 13.17f, 0, 5.95f, new[] { "Petit vélo" }),
            ("CartonLettres", 9.35f, 0, 0.5f, new[] { "Carton de lettres" }),
            ("LettreAuSol", 9.4f, 0, 0.92f, new string[0]),
            ("Robinet", 9.892f, 0, 1.4f, new[] { "Seau du robinet" }),
            ("Extincteur", 9.6f, 0, 2.508f, new string[0]),
            ("PorteCasques", 9.608f, 1.66f, 6.15f, new string[0]),
            ("CourrierMorel", 2.5f, 0, 2.7f, new string[0]),
            ("AfficheRez", 2, 1.7f, 4.692f, new string[0]),
            ("LiegeRez", 5.3f, 1.65f, 2.508f, new string[0]),
            ("CleMorel", 3.1575f, 0.922f, 2.894f, new string[0]),
            ("BacGauche", 5.7f, 0, 0.625f, new[] { "Poubelle, gauche" }),
            ("BacMilieu", 7, 0, 0.625f, new[] { "Poubelle, milieu" }),
            ("BacDroite", 8.3f, 0, 0.625f, new[] { "Poubelle, droite" }),
            ("Compteurs", 15.5f, 0, 5.515f, new[] { "Compteurs" }),
            ("EtabliLocal", 15.2f, 0, 1.415f, new[] { "Meuble du local" }),
            ("CartonsLocal", 15.2f, 0.232f, 1.415f, new string[0]),
            ("OutilsLocal", 15.2f, 0.812f, 1.415f, new string[0]),
            ("RezPlafond", 0, 0, 0, new string[0]),
            ("ArmoireRez", 17.55f, 0, 3.6f, new[] { "Armoire réseau du local" }),
        };

        static void RezDeChaussee(Material clair, Material moyen, Material fonce, Dictionary<string, Material> couleurs)
        {
            var rez = new GameObject("Rez-de-chaussée").transform;
            Transform Groupe(string nom) { var g = new GameObject(nom).transform; g.SetParent(rez); return g; }
            void Bloc(string nom, Transform parent, float x1, float z1, float x2, float z2, float bas, float haut, Material mat) =>
                Cube(nom, parent, new Vector3((x1 + x2) / 2, (bas + haut) / 2, (z1 + z2) / 2), new Vector3(x2 - x1, haut - bas, z2 - z1), mat);
            void Mur(string nom, Transform parent, float x1, float z1, float x2, float z2, float bas)
            {
                const float e = Epaisseur / 2;
                if (Mathf.Approximately(z1, z2)) Bloc(nom, parent, x1 - Fin(x1, z1), z1 - e, x2 + Fin(x2, z2), z1 + e, bas, PlafondRez, clair);
                else Bloc(nom, parent, x1 - e, z1 - Fin(x1, z1), x1 + e, z2 + Fin(x2, z2), bas, PlafondRez, clair);
            }
            // Net à côté d'un passage ou de l'escalier, sinon jusqu'au bord du mur voisin.
            float Fin(float x, float z) => PassagesRez.Any(p => (Mathf.Approximately(x, p.x1) && Mathf.Approximately(z, p.z1)) || (Mathf.Approximately(x, p.x2) && Mathf.Approximately(z, p.z2)))
                || Mathf.Approximately(x, 5.8f) || Mathf.Approximately(x, 5.7f) ? 0 : Epaisseur / 2;

            Transform sols = Groupe("Sols"), murs = Groupe("Murs"), plafonds = Groupe("Plafonds"), meubles = Groupe("Meubles"), lumieres = Groupe("Lumières");
            foreach (var m in MursRez) Mur(m.nom, murs, m.x1, m.z1, m.x2, m.z2, 0);
            foreach (var p in PassagesRez) Bloc(p.nom, murs, p.x1 - (p.x1 == p.x2 ? 0.1f : 0), p.z1 - (p.z1 == p.z2 ? 0.1f : 0), p.x2 + (p.x1 == p.x2 ? 0.1f : 0), p.z2 + (p.z1 == p.z2 ? 0.1f : 0), HauteurPorte, PlafondRez, clair);
            foreach (var m in MeublesRez) Bloc(m.nom, meubles, m.x1, m.z1, m.x2, m.z2, 0, m.haut, m.fonce ? fonce : moyen);

            // Chaque pièce : un sol et un plafond.
            void SolEtPlafond(string nom, float x1, float z1, float x2, float z2)
            {
                Bloc("Sol, " + nom, sols, x1, z1, x2, z2, -0.1f, 0, Damier("SolRez" + nom, x2 - x1, z2 - z1, new Vector2(x1, z1) / 2));
                Bloc("Plafond, " + nom, plafonds, x1, z1, x2, z2, PlafondRez, PlafondRez + 0.2f, clair);
            }
            SolEtPlafond("Couloir", 0, 2.4f, 13.5f, 4.9f);
            SolEtPlafond("Ascenseur", 5.7f, 4.9f, 9.5f, 7.9f);
            SolEtPlafond("Velos", 9.5f, 4.9f, 13.5f, 7.9f);
            SolEtPlafond("Poubelles", 5, 0, 10, 2.4f);
            SolEtPlafond("Local", 13.5f, 1, 18, 6);

            // Dehors n'est pas encore fait : un bout de sol, et le niveau finit dès qu'Elias y pose le pied.
            Bloc("Sol, dehors", sols, -3, 1.4f, 0, 5.8f, -0.1f, 0, fonce);

            Piece("Rez-de-chaussée, objets", rez, meubles, ObjetsRez, couleurs);

            // Tournées vers le bas, elles n'éclairent pas l'étage. Une petite lueur vers le haut éclaire le plafond.
            void Lampe(string nom, float x, float z, Color couleur, float force)
            {
                Faisceau(nom, x, PlafondRez - 0.1f, z, couleur, force, 6, 90);
                Faisceau(nom + ", plafond", x, 0.5f, z, couleur, force * 0.35f, 3.2f, -90);
            }
            void Faisceau(string nom, float x, float y, float z, Color couleur, float force, float portee, float angle)
            {
                Ampoule(nom, lumieres, new Vector3(x, y, z), couleur, force, portee, LightShadows.None);
                var lampe = lumieres.Find(nom).GetComponent<Light>();
                lampe.type = LightType.Spot;
                lampe.spotAngle = 170;
                lampe.innerSpotAngle = 110;
                lampe.transform.rotation = Quaternion.Euler(angle, 0, 0);
            }
            Color froid = new Color32(0xd2, 0xe2, 0xff, 255), chaud = new Color32(0xff, 0xb4, 0x70, 255);
            Lampe("Hublot de la sortie", 2.2f, 3.6f, froid, 3.4f);
            Lampe("Hublot du couloir", 7.6f, 3.6f, froid, 3.4f);
            Lampe("Hublot du local", 12.2f, 3.6f, froid, 3.4f);
            Lampe("Hublot de l'ascenseur", 7.4f, 6.4f, froid, 3.4f);
            Lampe("Hublot des vélos", 11.5f, 6.3f, chaud, 3);
            Lampe("Hublot des poubelles", 7.5f, 1.2f, froid, 2.6f);
            Lampe("Néon du local technique", 15.7f, 3.6f, froid, 5);

            // Les hublots sont trop loin du tableau en liège : ses papiers doivent pouvoir se lire.
            Faisceau("Lueur du tableau en liège", 5.3f, 2.35f, 3.8f, froid, 2.4f, 4, 30);
            var lueur = lumieres.Find("Lueur du tableau en liège").GetComponent<Light>();
            lueur.transform.rotation = Quaternion.Euler(30, 180, 0);
            lueur.spotAngle = 95;
            lueur.innerSpotAngle = 30;
        }
    }
}
