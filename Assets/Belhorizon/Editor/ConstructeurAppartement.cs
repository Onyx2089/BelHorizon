using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

namespace Belhorizon
{
    /// <summary>
    /// Construit l'appartement dans le repère du plan complet : les cubes gris servent aux collisions, les objets de Blender à l'apparence.
    /// L'ensemble est ensuite posé à sa place au-dessus du rez-de-chaussée.
    /// </summary>
    public static partial class ConstructeurSalleDeTest
    {
        const string CheminAppartement = Dossier + "/Scenes/Appartement.unity";
        const float Plafond = 2.6f, BasEscalier = -3f;
        static readonly Vector3 PlaceAppartement = new(2.3f, 3f, 4.9f);
        // Il vient d'entrer dans l'immeuble, dos à la porte de sortie.
        static readonly Vector3 DepartHall = new(1.1f, 0.05f, 3.6f);

        // Murs, d'axe en axe. « bas » : 0 pour l'étage, -3 pour la cage d'escalier.
        static readonly (string nom, float x1, float z1, float x2, float z2, float bas)[] MursAppartement =
        {
            ("Façade, haut, gauche", 0, 12, 5.15f, 12, 0),
            ("Façade, haut, milieu", 7.85f, 12, 10.35f, 12, 0),
            ("Façade, haut, droite", 11.85f, 12, 13, 12, 0),
            ("Façade, gauche, bas", 0, 3, 0, 4.55f, 0),
            ("Façade, gauche, milieu", 0, 6.05f, 0, 9.15f, 0),
            ("Façade, gauche, haut", 0, 10.65f, 0, 12, 0),
            ("Façade, droite", 13, 3, 13, 12, 0),
            ("Mur du palier, gauche", 0, 3, 5, 3, 0),
            ("Mur du palier, milieu", 6, 3, 7.6f, 3, 0),
            ("Mur du bas, droite", 8.6f, 3, 13, 3, 0),
            ("Chambre d'Elias, bas", 4, 3, 4, 6, 0),
            ("Chambre d'Elias, haut", 4, 7, 4, 9.2f, 0),
            ("Cuisine, haut", 4, 10.6f, 4, 12, 0),
            ("Cuisine et chambre d'Elias", 0, 7.6f, 4, 7.6f, 0),
            ("Entrée et salon, gauche", 4, 5.4f, 5.4f, 5.4f, 0),
            ("Entrée et salon, droite", 7.6f, 5.4f, 9, 5.4f, 0),
            ("Salle de bain, bas", 9, 3, 9, 3.9f, 0),
            ("Salle de bain, haut", 9, 4.9f, 9, 9.4f, 0),
            ("Chambre d'Hélène, haut", 9, 10.4f, 9, 12, 0),
            ("Chambre d'Hélène et salle de bain", 9, 7, 13, 7, 0),
            ("Palier, gauche", 0.2f, 0.1f, 0.2f, 3, BasEscalier),
            ("Palier, bas, escalier", 0.2f, 0.1f, 3.4f, 0.1f, BasEscalier),
            ("Palier, bas", 3.4f, 0.1f, 7.2f, 0.1f, 0),
            ("Palier et atelier", 7.2f, 0.1f, 7.2f, 3, 0),
            ("Atelier, bas", 7.2f, 0.1f, 11.2f, 0.1f, 0),
            ("Atelier, droite", 11.2f, 0.1f, 11.2f, 3, 0),
        };

        // Passages : le mur reprend au-dessus de 2,2 m.
        static readonly (string nom, float x1, float z1, float x2, float z2)[] PassagesAppartement =
        {
            ("Dessus de la porte d'entrée", 5, 3, 6, 3),
            ("Dessus du passage secret", 7.6f, 3, 8.6f, 3),
            ("Dessus, entrée vers salon", 5.4f, 5.4f, 7.6f, 5.4f),
            ("Dessus, salon vers cuisine", 4, 9.2f, 4, 10.6f),
            ("Dessus, chambre d'Elias", 4, 6, 4, 7),
            ("Dessus, chambre d'Hélène", 9, 9.4f, 9, 10.4f),
            ("Dessus, salle de bain", 9, 3.9f, 9, 4.9f),
        };

        static readonly (string nom, float x1, float z1, float x2, float z2)[] Fenetres =
        {
            ("Fenêtre du salon", 5.15f, 12, 7.85f, 12),
            ("Fenêtre d'Hélène", 10.35f, 12, 11.85f, 12),
            ("Fenêtre d'Elias", 0, 4.55f, 0, 6.05f),
            ("Fenêtre de la cuisine", 0, 9.15f, 0, 10.65f),
        };

        // X min, Z min, X max, Z max lus sur le plan complet. Bas et haut choisis d'après la vue 3D.
        static readonly (string nom, float x1, float z1, float x2, float z2, float bas, float haut, bool fonce)[] Meubles =
        {
            ("Plan de travail, haut", 0.12f, 11.25f, 3.2f, 11.88f, 0, 0.9f, false),
            ("Plan de travail, gauche", 0.12f, 9.6f, 0.75f, 11.25f, 0, 0.9f, false),
            ("Plante de la cuisine", 0.25f, 7.87f, 0.75f, 8.37f, 0, 0.6f, true),
            // Une plante pendue arrive à hauteur des yeux : on ne passe pas la tête dedans.
            ("Plante pendue, cuisine", 0.12f, 9.24f, 0.45f, 9.6f, 1.3f, 2.1f, true),
            ("Plante pendue, Hélène", 9.75f, 11.3f, 10.15f, 11.7f, 1.05f, 2.1f, true),
            ("Table de la cuisine", 1.5f, 8.6f, 2.9f, 9.6f, 0, 0.75f, false),
            ("Armoire d'Elias", 0.15f, 6.7f, 1.4f, 7.4f, 0, 2f, true),
            ("Lit d'Elias", 0.15f, 3.15f, 1.4f, 5.3f, 0, 0.5f, false),
            ("Oreiller d'Elias", 0.27f, 4.8f, 1.28f, 5.18f, 0.5f, 0.6f, true),
            ("Bureau d'Elias", 2.4f, 3.15f, 3.85f, 3.9f, 0, 0.75f, false),
            ("Plante", 4.2f, 11.2f, 4.8f, 11.8f, 0, 1.1f, true),
            ("Bureau de Moka", 5.2f, 10.9f, 7.8f, 11.8f, 0, 0.75f, false),
            ("Moka", 5.9f, 11.1f, 6.6f, 11.7f, 0.75f, 1.4f, true),
            ("Chaise de Moka", 5.97f, 10.22f, 6.39f, 10.66f, 0, 0.9f, true),
            ("Téléphone", 7, 11.15f, 7.25f, 11.6f, 0.75f, 0.77f, true),
            ("Prise réseau", 8.35f, 11.3f, 8.88f, 11.8f, 0, 0.5f, true),
            ("Dossier du canapé", 4.6f, 7.7f, 4.95f, 9, 0, 0.85f, true),
            ("Canapé", 4.95f, 7.7f, 5.5f, 9, 0, 0.42f, false),
            ("Table basse", 6, 7.6f, 7.2f, 8.8f, 0, 0.45f, false),
            ("Radio", 6.1f, 7.85f, 6.6f, 8.25f, 0.45f, 0.7f, true),
            ("Lampe", 4.2f, 5.65f, 4.65f, 6, 0, 0.6f, true),
            ("Mur d'enquête", 8.67f, 5.9f, 8.88f, 8.3f, 0, 2f, false),
            ("Meuble de l'entrée", 4.25f, 3.15f, 4.6f, 3.5f, 0, 0.71f, true),
            ("Interphone", 4.28f, 3.1f, 4.57f, 3.2f, 1.35f, 1.69f, true),
            // La penderie est creuse : on la traverse pour aller à l'atelier.
            ("Penderie, côté gauche", 7.4f, 3.1f, 7.46f, 3.75f, 0, 2.2f, true),
            ("Penderie, côté droit", 8.74f, 3.1f, 8.8f, 3.75f, 0, 2.2f, true),
            ("Penderie, dessus", 7.4f, 3.1f, 8.8f, 3.75f, 2.2f, 2.26f, true),
            ("Penderie, fond", 7.6f, 3.05f, 8.6f, 3.09f, 0, 2.2f, true),
            ("Porte d'entrée", 5, 2.95f, 6, 3.1f, 0, 2.2f, true),
            ("Porte d'Elias", 3.925f, 6, 4.075f, 7, 0, 2.2f, true),
            ("Porte d'Hélène", 8.925f, 9.4f, 9.075f, 10.4f, 0, 2.2f, true),
            ("Bibliothèque", 9.12f, 10.8f, 9.5f, 11.8f, 0, 1.9f, true),
            ("Lit d'Hélène", 11, 10, 12.85f, 11.5f, 0, 0.5f, false),
            ("Oreiller d'Hélène", 12.35f, 10.12f, 12.73f, 11.38f, 0.5f, 0.6f, true),
            ("Chevet d'Hélène", 12.1f, 8.9f, 12.85f, 9.7f, 0, 0.6f, true),
            ("Commode d'Hélène", 9.4f, 7.15f, 11, 7.7f, 0, 0.9f, true),
            ("Lavabo", 12.15f, 5.2f, 12.85f, 6.1f, 0, 0.85f, false),
            ("Toilettes", 9.84f, 3.12f, 10.32f, 3.85f, 0, 0.9f, false),
            ("Baignoire", 11, 3.15f, 12.85f, 4.1f, 0, 0.6f, false),
            ("Ascenseur", 6.165f, 0.18f, 7.09f, 2.12f, 0, Plafond, true),
            ("Bureau de l'atelier", 9.2f, 1.55f, 11.05f, 2.25f, 0, 0.75f, false),
            ("Ordinateur", 9.7f, 1.65f, 10.4f, 2.15f, 0.75f, 0.8f, true),
            ("Petit meuble de l'atelier", 7.4f, 1.4f, 7.8f, 1.8f, 0, 0.75f, true),
        };

        [MenuItem("Belhorizon/Reconstruire l'appartement")]
        static void AppartementDepuisLeMenu()
        {
            if (File.Exists(CheminAppartement) && !EditorUtility.DisplayDialog("Reconstruire l'appartement",
                    "La scène Appartement sera refaite à zéro. Les changements faits à la main dans cette scène seront perdus.",
                    "Reconstruire", "Annuler")) return;
            if (EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo()) ConstruireAppartement();
        }

        [MenuItem("Belhorizon/Jouer l'appartement")]
        public static void JouerAppartement() => Jouer(CheminAppartement);

        public static void ConstruireAppartement()
        {
            Directory.CreateDirectory(Dossier + "/Scenes");
            AssetDatabase.Refresh();
            Police();
            var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
            var racine = new GameObject("Appartement").transform;
            Transform Groupe(string nom) { var g = new GameObject(nom).transform; g.SetParent(racine); return g; }
            Material clair = Gris("GrisClair", 0.72f), moyen = Gris("GrisMoyen", 0.48f), fonce = Gris("GrisFonce", 0.25f);

            // Bloc défini par ses bords, comme sur le plan.
            void Bloc(string nom, Transform parent, float x1, float z1, float x2, float z2, float bas, float haut, Material mat) =>
                Cube(nom, parent, new Vector3((x1 + x2) / 2, (bas + haut) / 2, (z1 + z2) / 2), new Vector3(x2 - x1, haut - bas, z2 - z1), mat);
            // Pan de mur d'axe en axe. « debut » et « fin » : débord à chaque bout.
            void Pan(string nom, Transform parent, float x1, float z1, float x2, float z2, float bas, float haut, Material mat, float e = Epaisseur, float debut = 0, float fin = 0)
            {
                bool couche = Mathf.Approximately(z1, z2);
                if (couche) Bloc(nom, parent, x1 - debut, z1 - e / 2, x2 + fin, z2 + e / 2, bas, haut, mat);
                else Bloc(nom, parent, x1 - e / 2, z1 - debut, x2 + e / 2, z2 + fin, bas, haut, mat);
            }

            var sols = Groupe("Sols");
            void Sol(string nom, string mat, float x1, float z1, float x2, float z2) =>
                Bloc(nom, sols, x1, z1, x2, z2, -0.1f, 0, Damier(mat, x2 - x1, z2 - z1, new Vector2(x1, z1) / 2));
            Sol("Sol de l'appartement", "SolAppartement", 0, 3, 13, 12);
            Sol("Sol du palier", "SolPalier", 3.4f, 0.1f, 7.2f, 3);
            Sol("Sol de l'atelier", "SolAtelier", 7.2f, 0.1f, 11.2f, 3);

            var murs = Groupe("Murs");
            foreach (var m in MursAppartement) Pan(m.nom, murs, m.x1, m.z1, m.x2, m.z2, m.bas, Plafond, clair, Epaisseur, Bout(m.x1, m.z1), Bout(m.x2, m.z2));
            foreach (var p in PassagesAppartement) Pan(p.nom, murs, p.x1, p.z1, p.x2, p.z2, HauteurPorte, Plafond, clair);
            var vitre = Transparent("Vitre", new Color(0.3f, 0.45f, 0.8f, 0.02f));
            foreach (var f in Fenetres)
            {
                Pan(f.nom + ", dessous", murs, f.x1, f.z1, f.x2, f.z2, 0, 0.9f, clair);
                Pan(f.nom + ", dessus", murs, f.x1, f.z1, f.x2, f.z2, HauteurPorte, Plafond, clair);
                Pan(f.nom + ", vitre", murs, f.x1, f.z1, f.x2, f.z2, 0.9f, HauteurPorte, vitre, 0.02f);
            }

            var plafonds = Groupe("Plafonds");
            Bloc("Plafond de l'appartement", plafonds, -0.1f, 2.9f, 13.1f, 12.1f, Plafond, Plafond + 0.1f, clair);
            // Ouvert au-dessus de la cage : l'escalier continue vers le haut.
            Bloc("Plafond du palier", plafonds, 3.4f, 0, 11.3f, 2.9f, Plafond, Plafond + 0.1f, clair);

            var meubles = Groupe("Meubles");
            foreach (var m in Meubles) Bloc(m.nom, meubles, m.x1, m.z1, m.x2, m.z2, m.bas, m.haut, m.fonce ? fonce : moyen);

            var escalier = Groupe("Escalier");
            Escalier(escalier);
            foreach (Transform bloc in escalier) Invisible(bloc);

            void Escalier(Transform parent)
            {
                const float marche = 0.275f, hauteur = 1.5f / 8, bord = 3.4f, milieu = 1.6f;
                for (int i = 1; i <= 8; i++)
                {
                    // Première volée vers la gauche, puis demi-tour et deuxième volée vers la droite.
                    float x = bord - i * marche, y = -i * hauteur;
                    Bloc("Marche " + i, parent, x, milieu, x + marche, 2.9f, BasEscalier, y, i % 2 == 0 ? moyen : clair);
                    Bloc("Garde-corps " + i, parent, x, milieu - 0.05f, x + marche, milieu + 0.05f, y, y + 1, fonce);
                    float x2 = 1.2f + (i - 1) * marche, y2 = -1.5f - i * hauteur;
                    if (y2 > BasEscalier + 0.01f) Bloc("Marche " + (i + 8), parent, x2, 0.2f, x2 + marche, milieu, BasEscalier, y2, i % 2 == 0 ? moyen : clair);
                }
                Bloc("Demi-palier", parent, 0.3f, 0.2f, 1.2f, 2.9f, BasEscalier, -1.5f, moyen);
                // La grille ferme la montée, du sol au plafond.
                Bloc("Grille du palier", parent, bord, 0.2f, bord + 0.1f, milieu + 0.05f, 0, Plafond, fonce);
                Bloc("Bas de l'escalier", parent, 0.3f, 0.2f, 3.4f, 2.9f, BasEscalier - 0.1f, BasEscalier, moyen);
                Bloc("Mur sous l'appartement", parent, 0.3f, 2.9f, 3.4f, 3.1f, BasEscalier, -0.1f, clair);
            }

            var couleurs = Couleurs();
            HabillerSalon(racine, meubles, couleurs);
            HabillerEntree(racine, meubles, couleurs);
            HabillerAutresPieces(racine, meubles, couleurs);
            racine.position = PlaceAppartement;
            RezDeChaussee(clair, moyen, fonce, couleurs);
            var elias = Elias(DepartHall);
            elias.transform.rotation = Quaternion.Euler(0, 90, 0);
            Nuit(elias.GetComponentInChildren<Camera>());
            ReveilDeMoka(racine, meubles, elias);

            EditorSceneManager.SaveScene(scene, CheminAppartement);
            ScenesDuJeu();
            AssetDatabase.SaveAssets();
            Debug.Log("Appartement construit : " + CheminAppartement);
        }

        // Les bouts qui touchent un passage ou une fenêtre s'arrêtent net, les autres vont jusqu'au bord du mur voisin.
        static float Bout(float x, float z)
        {
            foreach (var p in PassagesAppartement.Concat(Fenetres))
                if ((Mathf.Approximately(x, p.x1) && Mathf.Approximately(z, p.z1)) || (Mathf.Approximately(x, p.x2) && Mathf.Approximately(z, p.z2))) return 0;
            return Epaisseur / 2;
        }
    }
}
