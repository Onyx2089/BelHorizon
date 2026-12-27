using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Rendering;

namespace Belhorizon
{
    /// <summary>
    /// La rue devant l'agence, en cubes gris : plan C, « La cour de service » (docs/propositions/rue-plan-C.png).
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

        // Chaque voiture a sa forme. Toutes regardent vers la gauche, dans le sens de la circulation.
        // Bout avant et bout arrière, largeur, bas de caisse et capot, puis l'habitacle : début, fin et hauteur. Coffre : hauteur de l'arrière.
        static readonly (string nom, float x1, float x2, float large, float capot, float cabine1, float cabine2, float haut, float coffre, float gris)[] Voitures =
        {
            ("Voiture garée, break", -2.9f, 1.7f, 1.75f, 0.9f, -1.5f, 1.6f, 1.45f, 0.9f, 0.34f),
            ("Voiture d'Elias, petite et haute", 3.1f, 6.7f, 1.6f, 0.95f, 4, 6.6f, 1.6f, 0.95f, 0.62f),
            ("Voiture garée, berline", 12.4f, 17, 1.8f, 0.85f, 13.8f, 15.9f, 1.38f, 0.95f, 0.2f),
            ("Voiture garée, à benne", 18, 22.6f, 1.9f, 1.1f, 19, 20.5f, 1.8f, 1.05f, 0.46f),
        };

        static void Rue(Transform dehors, Transform noms, Textes textes)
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
            foreach (var v in Voitures) Voiture(dehors, v, fonce, route);
            // La camionnette de la cour : la cabine devant, la caisse derrière.
            Decor("Vitre de la camionnette", dehors, 12.58f, -4.35f, 12.9f, -2.75f, 1.2f, 1.8f, fonce);
            foreach (float x in new[] { 13.3f, 16.1f }) Decor("Roue", dehors, x - 0.3f, -4.54f, x + 0.3f, -2.56f, 0, 0.6f, route);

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
                        if ((int)(k = k * 7 + 3 - 17 * Mathf.Floor((k * 7 + 3) / 17)) % 5 == 0) Decor("Fenêtre allumée", loin, x, -13.6f, x + 0.9f, -13.57f, y, y + 1.2f, fenetre);
            }
            // La lune passe : elle doit encore entrer par la vitrine, comme avant.
            foreach (var r in loin.GetComponentsInChildren<Renderer>()) r.shadowCastingMode = ShadowCastingMode.Off;

            // ---------- Les lumières : la rue claire, la cour sombre ----------
            Cube("Réverbère", dehors, new Vector3(3.6f, 2.1f, -4.75f), new Vector3(0.14f, 4.2f, 0.14f), fonce);
            Decor("Tête du réverbère", dehors, 3.35f, -4.85f, 3.85f, -4.25f, 4.1f, 4.25f, fonce);
            Decor("Verre du réverbère", dehors, 3.42f, -4.7f, 3.78f, -4.3f, 4.06f, 4.1f, fenetre);
            Projecteur("Lumière du réverbère", dehors, new Vector3(3.6f, 4.02f, -4.45f), new Color32(0xff, 0xc4, 0x80, 255), 14, 9);
            Decor("Lampe de la cour", dehors, 8.88f, -0.3f, 9.12f, -0.1f, 2.4f, 2.55f, fenetre);
            Projecteur("Lumière de la cour", dehors, new Vector3(9, 2.38f, -0.4f), new Color32(0xff, 0xb4, 0x70, 255), 2.2f, 5);

            // ---------- Les noms, le temps des cubes gris ----------
            void Nom(string cle, Vector3 place, float haut) => Ecriteau(noms, textes[cle], place, Quaternion.Euler(90, 0, 0), haut);
            Ecriteau(noms, textes["agence.enseigne"], new Vector3(2.9f, 2.7f, -0.12f), Quaternion.identity, 0.4f);
            Nom("agence.porteAuto", new Vector3(2, 0, -1.4f), 0.3f);
            Nom("agence.service", new Vector3(10.4f, 0, -1.4f), 0.3f);
            Nom("agence.cour", new Vector3(10.4f, 0, -3.4f), 0.3f);
            Nom("agence.voiture", new Vector3(4.9f, 0, -4.7f), 0.25f);
        }

        static IEnumerable<(T valeur, int rang)> Numeroter<T>(IEnumerable<T> suite)
        {
            int i = 0;
            foreach (var v in suite) yield return (v, i++);
        }

        static void Voiture(Transform dehors, (string nom, float x1, float x2, float large, float capot, float cabine1, float cabine2, float haut, float coffre, float gris) v, Material vitre, Material pneu)
        {
            var voiture = new GameObject(v.nom).transform;
            voiture.SetParent(dehors);
            // Garée contre le trottoir, sur la route, un peu plus basse que lui.
            voiture.position = new Vector3(0, -0.15f, BordRue - 0.1f - v.large / 2);
            // Orange : celle d'Elias.
            var peinture = v.nom.Contains("Elias") ? Materiau("OrangeVoiture") : Gris("GrisVoiture" + Mathf.RoundToInt(v.gris * 100), v.gris);
            if (v.nom.Contains("Elias")) peinture.SetColor("_BaseColor", new Color32(0xc8, 0x6a, 0x2e, 255));
            void Bout(string nom, float x1, float x2, float bas, float haut, float large, Material mat) =>
                Piece(nom, voiture, new Vector3((x1 + x2) / 2, (bas + haut) / 2, 0), new Vector3(x2 - x1, haut - bas, large), mat);
            Bout("Avant", v.x1, v.cabine1, 0.25f, v.capot, v.large, peinture);
            Bout("Milieu", v.cabine1, v.cabine2, 0.25f, Mathf.Max(v.capot, v.coffre), v.large, peinture);
            if (v.x2 - v.cabine2 > 0.01f) Bout("Arrière", v.cabine2, v.x2, 0.25f, v.coffre, v.large, peinture);
            float bas = Mathf.Max(v.capot, v.coffre);
            Bout("Vitres", v.cabine1 + 0.12f, v.cabine2 - 0.12f, bas, v.haut - 0.08f, v.large - 0.16f, vitre);
            Bout("Toit", v.cabine1 + 0.2f, v.cabine2 - 0.1f, v.haut - 0.08f, v.haut, v.large - 0.2f, peinture);
            foreach (float x in new[] { v.x1 + 0.75f, v.x2 - 0.75f }) Bout("Roues", x - 0.3f, x + 0.3f, 0, 0.6f, v.large + 0.04f, pneu);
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
