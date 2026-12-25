using System.Linq;
using UnityEditor;
using UnityEngine;

namespace Belhorizon
{
    /// <summary>
    /// Construit le rez-de-chaussée en cubes gris, dans la scène de l'appartement et dans le repère de son propre plan.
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
            ("Ascenseur du bas", 8.6f, 5.1f, 9.4f, 6.5f, 2.4f, true),
            ("Vélo, gauche", 9.8f, 7.15f, 11.5f, 7.45f, 1, false),
            ("Vélo, droite", 11.7f, 7.15f, 13.4f, 7.45f, 1, false),
            ("Poubelle, gauche", 5.2f, 0.15f, 6.2f, 1.1f, 1.1f, true),
            ("Poubelle, milieu", 6.5f, 0.15f, 7.5f, 1.1f, 1.1f, true),
            ("Poubelle, droite", 7.8f, 0.15f, 8.8f, 1.1f, 1.1f, true),
            ("Compteurs", 14.4f, 5.15f, 16.6f, 5.88f, 1.4f, false),
            ("Meuble du local", 14.2f, 1.13f, 16.2f, 1.7f, 1, false),
            ("Armoire réseau du local", 17.2f, 2.8f, 17.9f, 4.4f, 1.6f, true),
        };

        static void RezDeChaussee(Material clair, Material moyen, Material fonce)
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

            Transform sols = Groupe("Sols"), murs = Groupe("Murs"), plafonds = Groupe("Plafonds"), meubles = Groupe("Meubles"), noms = Groupe("Noms des pièces"), lumieres = Groupe("Lumières");
            foreach (var m in MursRez) Mur(m.nom, murs, m.x1, m.z1, m.x2, m.z2, 0);
            foreach (var p in PassagesRez) Bloc(p.nom, murs, p.x1 - (p.x1 == p.x2 ? 0.1f : 0), p.z1 - (p.z1 == p.z2 ? 0.1f : 0), p.x2 + (p.x1 == p.x2 ? 0.1f : 0), p.z2 + (p.z1 == p.z2 ? 0.1f : 0), HauteurPorte, PlafondRez, clair);
            foreach (var m in MeublesRez) Bloc(m.nom, meubles, m.x1, m.z1, m.x2, m.z2, 0, m.haut, m.fonce ? fonce : moyen);

            // Chaque pièce : un sol et un plafond, puis son nom et ses lumières.
            void Piece(string nom, float x1, float z1, float x2, float z2)
            {
                Bloc("Sol, " + nom, sols, x1, z1, x2, z2, -0.1f, 0, Damier("SolRez" + nom, x2 - x1, z2 - z1, new Vector2(x1, z1) / 2));
                Bloc("Plafond, " + nom, plafonds, x1, z1, x2, z2, PlafondRez, PlafondRez + 0.2f, clair);
            }
            Piece("Couloir", 0, 2.4f, 13.5f, 4.9f);
            Piece("Ascenseur", 5.7f, 4.9f, 9.5f, 7.9f);
            Piece("Velos", 9.5f, 4.9f, 13.5f, 7.9f);
            Piece("Poubelles", 5, 0, 10, 2.4f);
            Piece("Local", 13.5f, 1, 18, 6);

            // « angle » : le sens dans lequel on arrive en marchant.
            void Nom(string fichier, float x, float z, float angle)
            {
                string chemin = $"{Dossier}/Materiaux/Noms/{fichier}.png";
                var import = (TextureImporter)AssetImporter.GetAtPath(chemin);
                if (!import.alphaIsTransparency) { import.alphaIsTransparency = true; import.SaveAndReimport(); }
                var mat = Transparent("Noms/" + fichier, new Color(1, 1, 1, 0.85f));
                mat.SetTexture("_BaseMap", AssetDatabase.LoadAssetAtPath<Texture2D>(chemin));
                var plaque = GameObject.CreatePrimitive(PrimitiveType.Quad);
                Object.DestroyImmediate(plaque.GetComponent<Collider>());
                plaque.name = fichier;
                plaque.transform.SetParent(noms);
                plaque.transform.SetPositionAndRotation(new Vector3(x, 0.01f, z), Quaternion.Euler(90, angle, 0));
                plaque.transform.localScale = new Vector3(2.4f, 0.6f, 1);
                plaque.GetComponent<Renderer>().sharedMaterial = mat;
            }
            Nom("Couloir", 7.2f, 3.6f, 180); Nom("Escalier", 7, 6.6f, 270); Nom("Velos", 11.5f, 6.1f, 0);
            Nom("Poubelles", 7.6f, 1.7f, 180); Nom("Local", 15.4f, 3.6f, 90); Nom("Sortie", 1.7f, 3.6f, 270);

            // Lumières provisoires, tournées vers le bas pour ne pas éclairer l'étage.
            void Lampe(float x, float z, float force, float portee)
            {
                Ampoule($"Lampe {x} ; {z}", lumieres, new Vector3(x, PlafondRez - 0.08f, z), new Color32(0xc8, 0xda, 0xff, 255), force, portee, LightShadows.None);
                var lampe = lumieres.GetChild(lumieres.childCount - 1).GetComponent<Light>();
                lampe.type = LightType.Spot;
                lampe.spotAngle = 165;
                lampe.innerSpotAngle = 100;
                lampe.transform.rotation = Quaternion.Euler(90, 0, 0);
            }
            foreach (var (x, z) in new[] { (1.8f, 3.6f), (5.4f, 3.6f), (9.2f, 3.6f), (12.4f, 3.6f), (7.3f, 6.2f), (11.5f, 6.1f), (7.5f, 1.3f), (15.7f, 3.5f) }) Lampe(x, z, 3.2f, 5.5f);
        }
    }
}
