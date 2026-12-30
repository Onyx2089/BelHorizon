using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;
using UnityEngine;
using UnityEngine.Rendering;

namespace Belhorizon
{
    /// <summary>
    /// La rue devant l'agence : plan C, « La cour de service » (docs/propositions/rue-plan-C.png). Objets de Blender/rue.py.
    /// Ce qui est à Altéa (agence, cour) est un peu high tech, tout le reste est en vieux Paris.
    /// Elias ne marche que sur le trottoir de l'agence et dans la cour. Le reste est du décor, sans collision.
    /// </summary>
    public static partial class ConstructeurSalleDeTest
    {
        // Bord du trottoir et du mur de la cour. L'agence commence à Z = 0.
        const float BordRue = -5;
        // La cour est ouverte sur le trottoir : du départ, on voit les deux entrées.
        const float GaucheTrottoir = -0.4f, DebutMurCour = 11.4f, HautCour = 2.6f;

        // Murs de la rue, dessinés aussi sur le plan du joueur : de (X ; Z) à (X ; Z), hauteur.
        static readonly (string nom, float x1, float z1, float x2, float z2, float haut)[] MursRue =
        {
            ("Mur de la cour, côté rue", DebutMurCour, -5.2f, 17, -4.8f, HautCour),
            ("Bâtiment de droite", 17.1f, -5.2f, 23, 10.1f, 7.5f),
            ("Clôture du jardin", -3, -0.1f, -0.1f, 0.1f, 1.8f),
            ("Camionnette", 12.65f, -2.3f, 16.85f, -0.4f, 2.1f),
            ("Poubelles", 14.75f, -4.8f, 16.65f, -3.8f, 1.1f),
        };

        // Objets de la rue : modèle, place, et les cubes dont ils ne gardent que la collision.
        // Les voitures sont sur la route, plus basse que le trottoir, et regardent vers la gauche.
        static readonly (string modele, float x, float y, float z, string[] cubes)[] ObjetsRue =
        {
            ("RueFacade", 0, 0, 0, new string[0]),
            ("RueCloture", 12.75f, 0, -5, new[] { "Mur de la cour, côté rue" }),
            ("RueCamionnette", 14.75f, 0, -1.35f, new[] { "Camionnette" }),
            ("RuePoubelles", 15.7f, 0, -4.3f, new[] { "Poubelles" }),
            ("RueCoin", 7.1f, 0, -0.115f, new string[0]),
            ("RueReverbere", 3.6f, 0, -4.75f, new[] { "Réverbère" }),
            // Les places en pavés, de chaque côté de l'entrée de la cour, et le bord en pierre des trottoirs.
            ("RuePlaces", 0, 0, 0, new string[0]),
            ("RueSol", 0, 0, 0, new[] { "Sol, dehors" }),
            ("RueJardin", 0, 0, 0, new[] { "Clôture du jardin" }),
            ("RueToit", 0, 0, 0, new string[0]),
            ("RueBatiment", 0, 0, 0, new[] { "Bâtiment de droite" }),
            ("RueImmeubles", 0, 0, 0, new string[0]),
            ("RueBreak", -0.6f, -0.15f, -6.1f, new string[0]),
            ("RueVoitureElias", 4.9f, -0.15f, -6.02f, new string[0]),
            ("RueBerline", 14.7f, -0.15f, -6.12f, new string[0]),
            ("RueBenne", 20.2f, -0.15f, -6.17f, new string[0]),
        };

        static void Rue(Transform dehors, Dictionary<string, Material> couleurs)
        {
            Transform loin = new GameObject("Loin").transform;
            // Tous ces cubes sont remplacés par les objets de Blender : il n'en reste que la collision.
            Material gris = Gris("GrisMoyen", 0.48f);

            // ---------- Où l'on marche ----------
            Cube("Sol, dehors", dehors, new Vector3(8.35f, -0.11f, BordRue / 2), new Vector3(17.5f, 0.18f, -BordRue), gris);
            foreach (var m in MursRue)
                Cube(m.nom, dehors, new Vector3((m.x1 + m.x2) / 2, m.haut / 2, (m.z1 + m.z2) / 2), new Vector3(m.x2 - m.x1, m.haut, m.z2 - m.z1),
                    gris);
            // Les bacs à fleurs et le vélo, contre la façade : trop bas pour cacher Elias.
            var bacs = new GameObject("Bacs à fleurs et vélo").AddComponent<BoxCollider>();
            bacs.transform.SetParent(dehors);
            bacs.transform.position = new Vector3(7.33f, 0.22f, -0.33f);
            bacs.size = new Vector3(3.65f, 0.44f, 0.46f);
            // Les murs invisibles : le bord du trottoir et l'entrée de la cour, ouverte sur la rue, et le trottoir de gauche.
            void Invisible(string nom, float x1, float z1, float x2, float z2)
            {
                var mur = new GameObject("Mur invisible, " + nom).AddComponent<BoxCollider>();
                mur.transform.SetParent(dehors);
                mur.transform.position = new Vector3((x1 + x2) / 2, 1.5f, (z1 + z2) / 2);
                mur.size = new Vector3(x2 - x1, 3, z2 - z1);
            }
            Invisible("bord du trottoir", GaucheTrottoir - 0.2f, BordRue - 0.2f, DebutMurCour, BordRue);
            Invisible("trottoir de gauche", GaucheTrottoir - 0.2f, BordRue, GaucheTrottoir, 0);

            // ---------- Les fenêtres qui s'allument au loin : la vitre, avec son rideau (écrit par Blender/rue.py) ----------
            foreach (string ligne in File.ReadAllLines(DossierModeles + "/rue-fenetres.txt"))
            {
                float[] v = ligne.Split(' ').Select(n => float.Parse(n, CultureInfo.InvariantCulture)).ToArray();
                GameObject Pan(string nom, int i, string couleur)
                {
                    var pan = Piece(nom, loin, new Vector3((v[i] + v[i + 1]) / 2, (v[i + 4] + v[i + 5]) / 2, (v[i + 2] + v[i + 3]) / 2), new Vector3(v[i + 1] - v[i], v[i + 5] - v[i + 4], v[i + 3] - v[i + 2]), couleurs[couleur]);
                    pan.GetComponent<Renderer>().shadowCastingMode = ShadowCastingMode.Off;
                    return pan;
                }
                var fenetre = Pan("Fenêtre", 0, "LampeOmbre");
                Pan("Rideau", 6, "LampeClaire").transform.SetParent(fenetre.transform, true);
                fenetre.SetActive(v[12] > 0);
            }

            // ---------- Les lumières : la rue claire, la cour sombre ----------
            Cube("Réverbère", dehors, new Vector3(3.6f, 2.1f, -4.75f), new Vector3(0.14f, 4.2f, 0.14f), gris);
            Projecteur("Lumière du réverbère", dehors, new Vector3(3.6f, 4.02f, -4.36f), new Color32(0xff, 0xc4, 0x80, 255), 14, 9);
            Projecteur("Lumière de la porte de service", dehors, new Vector3(10.4f, 2.25f, -0.3f), new Color32(0xc4, 0xda, 0xff, 255), 2.2f, 5);
            Projecteur("Lumière de l'entrée", dehors, new Vector3(2, 2.38f, -0.78f), new Color32(0xc4, 0xda, 0xff, 255), 1.4f, 4);

            Piece("Rue, objets", dehors, dehors, ObjetsRue, couleurs);
            EffetsDeNuit(loin);
        }

        // Lampe tournée vers le sol.
        static void Projecteur(string nom, Transform parent, Vector3 place, Color couleur, float force, float portee)
        {
            Ampoule(nom, parent, place, couleur, force, portee, LightShadows.Soft);
            var lampe = parent.Find(nom).GetComponent<Light>();
            lampe.type = LightType.Spot;
            lampe.spotAngle = 135;
            lampe.innerSpotAngle = 60;
            lampe.transform.rotation = Quaternion.Euler(90, 0, 0);
        }
    }
}
