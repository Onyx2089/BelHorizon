using System;
using System.Collections.Generic;
using UnityEngine;

namespace Belhorizon
{
    /// <summary>
    /// Aide de test : montre au sol ce que voit un garde ou une caméra, et un signe au-dessus quand Elias est vu.
    /// Les obstacles coupent le cône selon leur hauteur, comme pour la vraie détection d'Elias accroupi.
    /// Debout derrière un meuble bas, Elias peut donc être vu hors du cône.
    /// </summary>
    [RequireComponent(typeof(MeshFilter), typeof(MeshRenderer))]
    public class AffichageVision : MonoBehaviour
    {
        // Tranches fines, pour suivre le bord des obstacles.
        const float DegresParTranche = 0.5f;
        // Assez bas pour rencontrer tous les meubles, et passer sous le dessus des portes.
        const float HauteurRayon = 0.3f;

        [SerializeField] Observateur observateur;
        [SerializeField] GameObject signe;
        [SerializeField] Material normal;
        [SerializeField] Material alerte;

        // Distance le long d'une tranche : sur son bord gauche, au centre, sur son bord droit.
        struct Bord : IComparable<Bord>
        {
            public float gauche, centre, droite;
            public Bord(float d) => gauche = centre = droite = d;
            public Bord Fois(float k) => new(0) { gauche = gauche * k, centre = centre * k, droite = droite * k };
            public int CompareTo(Bord autre) => centre.CompareTo(autre.centre);
        }

        // Partie d'une tranche cachée par un obstacle.
        struct Cache { public float de, a; }

        Mesh mesh;
        MeshRenderer rendu;
        DeplacementElias elias;
        readonly List<Vector3> sommets = new();
        readonly List<int> triangles = new();
        readonly List<Bord> bords = new();
        readonly List<Cache> caches = new();

        void Awake()
        {
            rendu = GetComponent<MeshRenderer>();
            mesh = new Mesh { name = "Vision" };
            mesh.MarkDynamic();
            GetComponent<MeshFilter>().sharedMesh = mesh;
            elias = observateur.Elias.GetComponent<DeplacementElias>();
        }

        void OnDestroy() => Destroy(mesh);

        void LateUpdate()
        {
            sommets.Clear(); triangles.Clear();
            int tranches = Mathf.CeilToInt(observateur.Ouverture / DegresParTranche);
            if (observateur.EnService)
                for (int i = 0; i < tranches; i++) Tranche(i, tranches);

            mesh.Clear();
            mesh.SetVertices(sommets);
            mesh.SetTriangles(triangles, 0);

            bool vu = observateur.VoitElias;
            rendu.sharedMaterial = vu ? alerte : normal;
            signe.SetActive(vu);
        }

        void Tranche(int i, int tranches)
        {
            float pas = observateur.Ouverture / tranches, angle = -observateur.Ouverture / 2f + (i + 0.5f) * pas;
            Vector3 Direction(float a) => Quaternion.Euler(0f, a, 0f) * observateur.transform.forward;
            Vector3 centre = Direction(angle), gauche = Direction(angle - pas / 2f), droite = Direction(angle + pas / 2f);
            Vector3 origine = observateur.transform.position;
            Vector3 depart = origine + Vector3.up * HauteurRayon;
            float portee = observateur.Portee;

            bords.Clear(); caches.Clear();
            bords.Add(new Bord(0f)); bords.Add(new Bord(portee));

            foreach (var touche in Physics.RaycastAll(depart, centre, portee, Physics.DefaultRaycastLayers, QueryTriggerInteraction.Ignore))
            {
                var obstacle = touche.collider;
                if (obstacle is CharacterController || obstacle.transform.IsChildOf(observateur.transform)) continue;

                // Le même obstacle, vu de derrière, donne l'endroit où il finit.
                const float loin = 60f;
                Bord entree = Aligner(touche.distance, touche.normal, centre, gauche, droite);
                Bord sortie = obstacle.Raycast(new Ray(depart + centre * loin, -centre), out RaycastHit arriere, loin)
                    ? Aligner(loin - arriere.distance, arriere.normal, centre, gauche, droite) : entree;
                bords.Add(entree);
                Cacher(entree, sortie, obstacle.bounds.max.y - origine.y);
            }

            // Dans l'ombre, Elias n'est vu que de près : le cône s'y arrête.
            foreach (var zone in observateur.Elias.ZonesOmbre)
            {
                if (!zone.isActiveAndEnabled || !zone.Traverse(origine, centre, out float de, out float a)) continue;
                float pres = observateur.PorteeDansOmbre;
                if (a <= pres) continue;
                if (!zone.Traverse(origine, gauche, out float deG, out float aG)) (deG, aG) = (de, a);
                if (!zone.Traverse(origine, droite, out float deD, out float aD)) (deD, aD) = (de, a);
                Bord debut = new(Mathf.Max(de, pres)) { gauche = Mathf.Max(deG, pres), droite = Mathf.Max(deD, pres) };
                Bord fin = new(a) { gauche = aG, droite = aD };
                bords.Add(debut);
                if (a < portee) bords.Add(fin);
                caches.Add(new Cache { de = debut.centre, a = fin.centre });
            }

            bords.Sort();
            for (int b = 0; b + 1 < bords.Count; b++)
            {
                Bord de = bords[b], a = bords[b + 1];
                if (de.centre >= portee || a.centre - de.centre < 0.001f) continue;
                if (!EstCache((de.centre + a.centre) / 2f)) Dessiner(de, a);
            }

            void Dessiner(Bord de, Bord a)
            {
                int n = sommets.Count;
                Sommet(gauche * Mathf.Min(de.gauche, portee));
                Sommet(gauche * Mathf.Min(a.gauche, portee));
                Sommet(droite * Mathf.Min(a.droite, portee));
                Sommet(droite * Mathf.Min(de.droite, portee));
                triangles.Add(n); triangles.Add(n + 1); triangles.Add(n + 2);
                triangles.Add(n); triangles.Add(n + 2); triangles.Add(n + 3);
            }

            void Sommet(Vector3 ecart)
            {
                Vector3 p = transform.InverseTransformPoint(origine + ecart);
                p.y = 0f;
                sommets.Add(p);
            }
        }

        // L'ombre d'un obstacle : derrière lui, jusqu'à ce que le regard repasse au-dessus.
        void Cacher(Bord entree, Bord sortie, float hauteur)
        {
            float yeux = observateur.Yeux.y - observateur.transform.position.y;
            float cible = observateur.Elias.HauteurVisee(elias.TailleAccroupi);
            Bord fin = new(float.MaxValue);
            if (yeux > hauteur)
            {
                float allonge = Mathf.Max(1f, (yeux - cible) / (yeux - hauteur));
                fin = sortie.Fois(allonge);
                if (fin.centre < observateur.Portee) bords.Add(fin);
            }
            caches.Add(new Cache { de = entree.centre, a = fin.centre });
        }

        bool EstCache(float distance)
        {
            foreach (var cache in caches)
                if (distance > cache.de && distance < cache.a) return true;
            return false;
        }

        // Prolonge la face touchée jusqu'aux bords de la tranche, pour un contour lisse.
        static Bord Aligner(float distance, Vector3 normale, Vector3 centre, Vector3 gauche, Vector3 droite)
        {
            float face = Vector3.Dot(normale, centre) * distance;
            float Sur(Vector3 direction)
            {
                float pente = Vector3.Dot(normale, direction);
                return Mathf.Abs(pente) < 0.01f ? distance : Mathf.Clamp(face / pente, distance - 0.3f, distance + 0.3f);
            }
            return new Bord(distance) { gauche = Sur(gauche), droite = Sur(droite) };
        }
    }
}
