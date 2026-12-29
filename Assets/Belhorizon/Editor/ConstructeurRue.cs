using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Rendering;

namespace Belhorizon
{
    /// <summary>
    /// La rue devant l'agence : plan C, « La cour de service » (docs/propositions/rue-plan-C.png). Objets de Blender/rue.py ;
    /// le sol, le jardin et les immeubles sont encore des cubes gris.
    /// Elias ne marche que sur le trottoir de l'agence et dans la cour. Le reste est du décor, sans collision.
    /// </summary>
    public static partial class ConstructeurSalleDeTest
    {
        // Bord du trottoir et du mur de la cour. L'agence commence à Z = 0.
        const float BordRue = -5;
        // La cour est ouverte sur le trottoir : du départ, on voit les deux entrées.
        const float GaucheTrottoir = -0.4f, DebutPortail = 8.5f, HautCour = 2.6f;

        // Murs de la rue, dessinés aussi sur le plan du joueur : de (X ; Z) à (X ; Z), hauteur.
        static readonly (string nom, float x1, float z1, float x2, float z2, float haut)[] MursRue =
        {
            ("Mur de la cour, côté rue", 11.4f, -5.2f, 17, -4.8f, HautCour),
            ("Portail fermé", DebutPortail, -5.1f, 11.4f, -4.9f, 2.2f),
            ("Bâtiment de droite", 17.1f, -5.2f, 23, 10.1f, 7.5f),
            ("Clôture du jardin", -3, -0.1f, -0.1f, 0.1f, 1.8f),
            ("Camionnette", 12.6f, -4.5f, 16.8f, -2.6f, 2.1f),
            ("Poubelles", 14.9f, -1.1f, 16.8f, -0.2f, 1.1f),
        };

        // Objets de la rue : modèle, place, et les cubes dont ils ne gardent que la collision.
        // Les voitures sont sur la route, plus basse que le trottoir, et regardent vers la gauche.
        static readonly (string modele, float x, float y, float z, string[] cubes)[] ObjetsRue =
        {
            ("RueFacade", 0, 0, 0, new string[0]),
            ("RueCloture", 12.75f, 0, -5, new[] { "Mur de la cour, côté rue", "Portail fermé" }),
            ("RueCamionnette", 14.7f, 0, -3.55f, new[] { "Camionnette" }),
            ("RuePoubelles", 15.85f, 0, -0.62f, new[] { "Poubelles" }),
            ("RueCoin", 7.1f, 0, -0.115f, new string[0]),
            ("RueReverbere", 3.6f, 0, -4.75f, new[] { "Réverbère" }),
            ("RueBreak", -0.6f, -0.15f, -5.98f, new string[0]),
            ("RueVoitureElias", 4.9f, -0.15f, -5.9f, new string[0]),
            ("RueBerline", 14.7f, -0.15f, -6, new string[0]),
            ("RueBenne", 20.2f, -0.15f, -6.05f, new string[0]),
        };

        static void Rue(Transform dehors, Dictionary<string, Material> couleurs)
        {
            Transform loin = new GameObject("Loin").transform;
            Material clair = Gris("GrisClair", 0.72f), moyen = Gris("GrisMoyen", 0.48f), fonce = Gris("GrisFonce", 0.25f);
            Material route = Gris("GrisRoute", 0.16f), immeuble = Gris("GrisImmeuble", 0.3f), marque = Gris("GrisMarque", 0.8f);
            var fenetre = CouleurUnie("FenetreRue", new Color32(0xff, 0xc9, 0x86, 255));
            void Decor(string nom, Transform parent, float x1, float z1, float x2, float z2, float bas, float haut, Material mat) =>
                Piece(nom, parent, new Vector3((x1 + x2) / 2, (bas + haut) / 2, (z1 + z2) / 2), new Vector3(x2 - x1, haut - bas, z2 - z1), mat);

            // ---------- Où l'on marche ----------
            Cube("Sol, dehors", dehors, new Vector3(8.35f, -0.11f, BordRue / 2), new Vector3(17.5f, 0.18f, -BordRue), Damier("SolAgenceDehors", 17.5f, -BordRue, new Vector2(-0.2f, BordRue / 2)));
            foreach (var m in MursRue)
                Cube(m.nom, dehors, new Vector3((m.x1 + m.x2) / 2, m.haut / 2, (m.z1 + m.z2) / 2), new Vector3(m.x2 - m.x1, m.haut, m.z2 - m.z1),
                    m.nom.StartsWith("Mur") ? clair : m.nom.StartsWith("Bât") ? immeuble : m.nom.StartsWith("Portail") || m.nom.StartsWith("Poubelles") ? fonce : moyen);
            // Les bacs à fleurs et le vélo, contre la façade : trop bas pour cacher Elias.
            var bacs = new GameObject("Bacs à fleurs et vélo").AddComponent<BoxCollider>();
            bacs.transform.SetParent(dehors);
            bacs.transform.position = new Vector3(7.33f, 0.22f, -0.33f);
            bacs.size = new Vector3(3.65f, 0.44f, 0.46f);
            // Les murs invisibles : le bord du trottoir, devant les voitures garées, et le trottoir de gauche.
            void Invisible(string nom, float x1, float z1, float x2, float z2)
            {
                var mur = new GameObject("Mur invisible, " + nom).AddComponent<BoxCollider>();
                mur.transform.SetParent(dehors);
                mur.transform.position = new Vector3((x1 + x2) / 2, 1.5f, (z1 + z2) / 2);
                mur.size = new Vector3(x2 - x1, 3, z2 - z1);
            }
            Invisible("bord du trottoir", GaucheTrottoir - 0.2f, BordRue - 0.2f, DebutPortail, BordRue);
            Invisible("trottoir de gauche", GaucheTrottoir - 0.2f, BordRue, GaucheTrottoir, 0);

            // ---------- Le décor proche ----------
            Decor("Jardin", dehors, -3, 0.1f, -0.1f, 10.1f, -0.2f, -0.02f, moyen);
            Decor("Trottoir, gauche", dehors, -3, BordRue, -0.4f, 0.1f, -0.2f, -0.02f, moyen);
            Decor("Route", dehors, -3, -11, 23, BordRue, -0.35f, -0.15f, route);
            for (float x = -2; x < 22; x += 3) Decor("Ligne de la route", dehors, x, -8.06f, x + 1.5f, -7.94f, -0.15f, -0.145f, marque);

            // ---------- Le décor lointain : la rue continue, sans qu'on puisse y aller ----------
            Decor("Route, gauche", loin, -30, -11, -3, BordRue, -0.35f, -0.15f, route);
            Decor("Route, droite", loin, 23, -11, 48, BordRue, -0.35f, -0.15f, route);
            Decor("Trottoir, loin à gauche", loin, -30, BordRue, -3, 10, -0.2f, -0.02f, moyen);
            Decor("Trottoir, en face", loin, -30, -13.6f, 48, -11, -0.2f, -0.02f, moyen);
            for (float x = -29; x < 47; x += 3) if (x < -3 || x > 22) Decor("Ligne de la route", loin, x, -8.06f, x + 1.5f, -7.94f, -0.15f, -0.145f, marque);
            var immeubles = new (float x1, float z1, float x2, float z2, float haut)[]
            {
                (-30, -20, -18, -13.6f, 11), (-18, -20, -7, -13.6f, 8), (-7, -20, 5, -13.6f, 13), (5, -20, 14, -13.6f, 9), (14, -20, 27, -13.6f, 12), (27, -20, 48, -13.6f, 8.5f),
                (-30, 0, -14, 8, 9), (23, -5.2f, 48, 10, 10), (-34, -20, -30, 10, 12), (48, -20, 52, 10, 11),
            };
            foreach (var (b, i) in Numeroter(immeubles))
            {
                Decor("Immeuble " + (i + 1), loin, b.x1, b.z1, b.x2, b.z2, -0.2f, b.haut, immeuble);
                // Quelques fenêtres encore allumées, toujours les mêmes.
                if (b.z2 > -13) continue;
                for (float x = b.x1 + 1.2f, k = i; x < b.x2 - 1; x += 2.2f)
                    for (float y = 2; y < b.haut - 1.4f; y += 2.8f)
                    {
                        // Une sur trois peut s'allumer. Au départ, la moitié l'est.
                        int sorte = (int)(k = k * 7 + 3 - 17 * Mathf.Floor((k * 7 + 3) / 17)) % 5;
                        if (sorte > 1) continue;
                        Decor("Fenêtre", loin, x, -13.6f, x + 0.9f, -13.57f, y, y + 1.2f, fenetre);
                        loin.GetChild(loin.childCount - 1).GetComponent<Renderer>().enabled = sorte == 0;
                    }
            }
            // La lune passe : elle doit encore entrer par la vitrine, comme avant.
            foreach (var r in loin.GetComponentsInChildren<Renderer>()) r.shadowCastingMode = ShadowCastingMode.Off;

            // ---------- Les lumières : la rue claire, la cour sombre ----------
            Cube("Réverbère", dehors, new Vector3(3.6f, 2.1f, -4.75f), new Vector3(0.14f, 4.2f, 0.14f), fonce);
            Projecteur("Lumière du réverbère", dehors, new Vector3(3.6f, 4.02f, -4.36f), new Color32(0xff, 0xc4, 0x80, 255), 14, 9);
            Projecteur("Lumière de la porte de service", dehors, new Vector3(10.4f, 2.25f, -0.3f), new Color32(0xc4, 0xda, 0xff, 255), 2.2f, 5);
            Projecteur("Lumière de l'entrée", dehors, new Vector3(2, 2.38f, -0.78f), new Color32(0xc4, 0xda, 0xff, 255), 1.4f, 4);

            Piece("Rue, objets", dehors, dehors, ObjetsRue, couleurs);
            EffetsDeNuit(loin);
        }

        static IEnumerable<(T valeur, int rang)> Numeroter<T>(IEnumerable<T> suite)
        {
            int i = 0;
            foreach (var v in suite) yield return (v, i++);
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
