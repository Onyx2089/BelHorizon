using System.Collections.Generic;
using UnityEngine;

namespace Belhorizon
{
    /// <summary>Fait bouger le corps d'Elias d'après ce qu'il fait : marche, accroupi, assis, téléphone, ordinateur, objets.
    /// La tête n'est vue que par les caméras de surveillance.</summary>
    [DefaultExecutionOrder(100)] // après le téléphone et l'ordinateur, que les mains suivent
    public class CorpsElias : MonoBehaviour
    {
        [SerializeField] DeplacementElias elias;
        [SerializeField] Interfaces interfaces;
        [SerializeField] Transform yeux;
        [Tooltip("Modèle avec son squelette.")]
        [SerializeField] Transform modele;
        [SerializeField] Transform telephone;
        [SerializeField] Transform ordinateur;

        [Header("Place du corps")]
        [Tooltip("Recul du visage derrière la vue, en mètres : debout, puis accroupi.")]
        [SerializeField] Vector2 recul = new(0.175f, 0.06f);

        [Header("Marche")]
        [Tooltip("Distance parcourue en deux pas, en mètres : debout, puis accroupi.")]
        [SerializeField] Vector2 foulee = new(1.5f, 0.9f);
        [SerializeField, Min(0)] float hauteurPas = 0.1f;

        [Header("Prendre un objet")]
        [Tooltip("Durée du geste, en secondes réelles.")]
        [SerializeField, Min(0.1f)] float dureeGeste = 0.55f;

        const float LargeurTelephoneModele = 0.0785f, LargeurOrdinateurModele = 0.36f;
        static readonly Vector3 Oeil = new(0f, 1.65f, 0.09f); // dans le modèle au repos

        class Cote
        {
            public float m; // -1 : gauche, 1 : droite
            public Transform bras, avantBras, main, pouce1, pouce2, cuisse, tibia, pied;
            public Transform[] doigtsA = new Transform[4], doigtsB = new Transform[4];
            public Quaternion mainRepos, piedRepos;
        }

        readonly Dictionary<string, Transform> os = new();
        readonly List<(Transform t, Vector3 place, Quaternion rotation)> repos = new();
        Cote gauche, droite;
        Transform bassin, dos, poitrine, cou, tete;
        Vector3 oeilTete, derniere, sensMarche;
        float phase, ampleur, finGeste;
        Vector3 pointGeste;

        /// <summary>Position des mains et des chevilles, pour les tests.</summary>
        public Vector3 MainDroite => droite.main.position;
        public Vector3 MainGauche => gauche.main.position;
        public Vector3 ChevilleDroite => droite.pied.position;
        public Vector3 ChevilleGauche => gauche.pied.position;
        public Vector3 Tete => tete.position;

        void Awake()
        {
            foreach (var t in modele.GetComponentsInChildren<Transform>(true))
            {
                os[t.name] = t;
                repos.Add((t, t.localPosition, t.localRotation));
            }
            bassin = os["Bassin"]; dos = os["Dos"]; poitrine = os["Poitrine"]; cou = os["Cou"]; tete = os["Tete"];
            gauche = Trouver("G", -1f);
            droite = Trouver("D", 1f);
            oeilTete = tete.InverseTransformPoint(transform.TransformPoint(Oeil));
            derniere = transform.position;
            sensMarche = transform.forward;
        }

        void OnEnable() => interfaces.Geste += Tendre;
        void OnDisable() => interfaces.Geste -= Tendre;

        void Tendre(Vector3 point)
        {
            pointGeste = point;
            finGeste = Time.unscaledTime + dureeGeste;
        }

        Cote Trouver(string lettre, float m)
        {
            var c = new Cote
            {
                m = m, bras = os["Bras." + lettre], avantBras = os["AvantBras." + lettre], main = os["Main." + lettre],
                pouce1 = os["Pouce1." + lettre], pouce2 = os["Pouce2." + lettre],
                cuisse = os["Cuisse." + lettre], tibia = os["Tibia." + lettre], pied = os["Pied." + lettre],
            };
            for (int i = 0; i < 4; i++)
            {
                c.doigtsA[i] = os[$"Doigt{i + 1}a.{lettre}"];
                c.doigtsB[i] = os[$"Doigt{i + 1}b.{lettre}"];
            }
            // Au repos, les bras sont écartés de 40° et les paumes regardent le corps.
            float a = 40f * Mathf.Deg2Rad;
            Quaternion modeleVersMonde = transform.rotation;
            var sens = modeleVersMonde * new Vector3(m * Mathf.Sin(a), -Mathf.Cos(a), 0f);
            var paume = modeleVersMonde * new Vector3(-m * Mathf.Cos(a), -Mathf.Sin(a), 0f);
            c.mainRepos = Quaternion.Inverse(Quaternion.LookRotation(sens, paume)) * c.main.rotation;
            c.piedRepos = Quaternion.Inverse(transform.rotation) * c.pied.rotation;
            return c;
        }

        void LateUpdate()
        {
            Marcher();
            foreach (var (t, place, rotation) in repos)
            {
                t.SetLocalPositionAndRotation(place, rotation);
            }
            droite.main.localScale = gauche.main.localScale = Vector3.one;

            float debout = elias.TailleDebout - elias.TailleAccroupi, hauteur = yeux.localPosition.y;
            float baisse = Mathf.Clamp01((Oeil.y - hauteur) / debout);
            // Assis, les yeux descendent d'environ 40 cm.
            float assis = elias.EstAssis ? Mathf.Clamp01((Oeil.y - hauteur) / 0.4f) : 0f;
            float accroupi = elias.EstAssis ? 0f : baisse;

            Buste(accroupi, assis);
            Jambe(gauche, accroupi, assis, 0f);
            Jambe(droite, accroupi, assis, 0.5f);
            Bras(gauche, accroupi, assis, 0.5f);
            Bras(droite, accroupi, assis, 0f);
            Geste();
            if (telephone.gameObject.activeSelf) TenirTelephone();
            if (ordinateur != null && ordinateur.gameObject.activeSelf) TenirOrdinateur();
        }

        void Marcher()
        {
            Vector3 pas = transform.position - derniere;
            derniere = transform.position;
            pas.y = 0f;
            float distance = pas.magnitude, vitesse = Time.deltaTime > 0f ? distance / Time.deltaTime : 0f;
            if (distance > 0.5f || elias.EstAssis) distance = vitesse = 0f; // déplacé d'un coup : pas un pas
            ampleur = Mathf.MoveTowards(ampleur, Mathf.Clamp01(vitesse / 1.2f), Time.deltaTime * 6f);
            if (vitesse > 0.1f) sensMarche = Vector3.Slerp(sensMarche, pas.normalized, Mathf.Clamp01(Time.deltaTime * 12f)).normalized;
            phase = Mathf.Repeat(phase + distance / Foulee, 1f);
        }

        float Foulee => Mathf.Lerp(foulee.x, foulee.y, Mathf.Clamp01((Oeil.y - yeux.localPosition.y) / 0.9f));

        void Buste(float accroupi, float assis)
        {
            Vector3 cote = transform.right;
            void Pencher(Transform t, float degres) => t.rotation = Quaternion.AngleAxis(degres, cote) * t.rotation;
            Pencher(bassin, 20f * accroupi - 4f * assis + 2f * ampleur);
            Pencher(dos, 26f * accroupi + 4f * assis);
            Pencher(poitrine, 20f * accroupi);
            Pencher(cou, -25f * accroupi);
            Pencher(tete, -41f * accroupi - 2f * ampleur);
            // Le visage se place juste derrière la vue, et le reste du corps suit.
            Vector3 visage = yeux.position - transform.forward * Mathf.Lerp(recul.x, recul.y, accroupi);
            bassin.position += visage - tete.TransformPoint(oeilTete);
            float regard = Mathf.DeltaAngle(0f, yeux.localEulerAngles.x);
            Pencher(cou, regard * 0.25f);
            Pencher(tete, regard * 0.45f);
        }

        void Jambe(Cote c, float accroupi, float assis, float decalage)
        {
            Vector3 avant = transform.forward, dehors = transform.right * c.m;
            Vector3 sousBassin = bassin.position + dehors * 0.1f;
            sousBassin.y = transform.position.y;
            // Accroupi, un pied devant et l'autre sur la pointe. Assis, les deux pieds devant la chaise.
            float devant = Mathf.Lerp(c.m < 0f ? 0.34f : 0.12f, 0.22f, ampleur) * accroupi + 0.4f * assis;
            float talon = (c.m < 0f ? 0f : 0.07f) * accroupi * (1f - ampleur);
            Vector3 pied = sousBassin + avant * devant;

            // Au sol, le pied reste en place pendant que le corps avance. En l'air, il revient devant.
            float f = Mathf.Repeat(phase + decalage, 1f), demi = Foulee / 4f, levee = 0f, trajet;
            if (f < 0.5f) trajet = demi * (1f - 4f * f);
            else
            {
                float t = (f - 0.5f) * 2f;
                trajet = Mathf.Lerp(-demi, demi, Mathf.SmoothStep(0f, 1f, t));
                levee = Mathf.Sin(t * Mathf.PI) * hauteurPas * ampleur;
            }
            pied += sensMarche * (trajet * ampleur);
            if (assis <= 0f && Physics.Raycast(pied + Vector3.up * 0.45f, Vector3.down, out var sol, 0.75f, Physics.DefaultRaycastLayers, QueryTriggerInteraction.Ignore)
                && sol.normal.y > 0.7f && Mathf.Abs(sol.point.y - transform.position.y) < 0.28f) pied.y = sol.point.y;

            Plier(c.cuisse, c.tibia, c.pied, pied + Vector3.up * (0.09f + levee + talon), avant + dehors * (0.12f + 0.3f * accroupi) + Vector3.up * (0.5f * accroupi));
            float bascule = ampleur * (26f * Bosse(f, 0.56f, 0.2f) - 14f * Bosse(Mathf.Repeat(f + 0.5f, 1f), 0.5f, 0.12f)) + talon * 420f;
            c.pied.rotation = Quaternion.AngleAxis(bascule, transform.right) * transform.rotation * c.piedRepos;
        }

        static float Bosse(float x, float centre, float largeur) => Mathf.Clamp01(1f - Mathf.Abs(x - centre) / largeur);

        void Bras(Cote c, float accroupi, float assis, float decalage)
        {
            Vector3 avant = transform.forward, dehors = transform.right * c.m;
            float balance = Mathf.Cos((phase + decalage) * 2f * Mathf.PI) * ampleur * Vector3.Dot(sensMarche, avant);
            Viser(c.bras, c.avantBras, Vector3.down + dehors * 0.17f + avant * (0.3f * balance + 0.3f * accroupi + 0.3f * assis));
            Vector3 sens = Vector3.down * (1f - 0.8f * accroupi) + dehors * (0.04f - 0.25f * accroupi - 0.15f * assis) + avant * (0.2f + 0.2f * ampleur + 0.35f * balance + 0.9f * accroupi + 2.4f * assis);
            Viser(c.avantBras, c.main, sens);
            Orienter(c, sens + Vector3.down * 0.3f, Vector3.Lerp(-dehors - avant * 0.2f, Vector3.down, assis));
            for (int i = 0; i < 4; i++) Replier(c, i, 14f + 2f * i, 22f + 2f * i);
        }

        // La main droite va vers l'objet, puis revient.
        void Geste()
        {
            float reste = (finGeste - Time.unscaledTime) / dureeGeste;
            if (reste <= 0f || reste > 1f) return;
            Vector3 epaule = droite.bras.position, vers = Vector3.ClampMagnitude(pointGeste - epaule, 0.5f);
            Vector3 cible = Vector3.Lerp(droite.main.position, epaule + vers, Mathf.Sin(reste * Mathf.PI));
            Plier(droite.bras, droite.avantBras, droite.main, cible, Vector3.down + transform.right * 0.6f);
            Orienter(droite, Vector3.Lerp(droite.main.position - droite.avantBras.position, vers, 0.5f), Vector3.down - transform.right);
            for (int i = 0; i < 4; i++) Replier(droite, i, 14f, 26f);
        }

        // ---------- Téléphone et ordinateur ----------

        void TenirTelephone()
        {
            // 380 : largeur du téléphone en points d'interface. La main grandit avec lui.
            float k = 380f * telephone.lossyScale.x / LargeurTelephoneModele;
            Quaternion r = telephone.rotation;
            // x : vers la droite de l'écran, y : vers le haut, z : derrière le téléphone.
            Vector3 P(float x, float y, float z) => telephone.position + r * new Vector3(x * k, y * k, z * k - 0.005f);
            Plier(droite.bras, droite.avantBras, droite.main, P(0.058f, -0.062f, 0.030f), Vector3.down + transform.right * 1.6f - transform.forward * 0.1f);
            droite.main.localScale = Vector3.one * k;
            Orienter(droite, r * new Vector3(-0.92f, 0.39f, 0f), r * Vector3.back);
            for (int i = 0; i < 4; i++)
            {
                Viser(droite.doigtsA[i], droite.doigtsB[i], r * new Vector3(-1f, 0.16f, -0.08f));
                Vector3 q = Quaternion.Inverse(r) * (droite.doigtsB[i].position - telephone.position) / k;
                ViserBout(droite.doigtsB[i], droite.doigtsA[i], P(q.x + 0.002f, q.y + 0.003f, -0.014f) - droite.doigtsB[i].position);
            }
            Viser(droite.pouce1, droite.pouce2, P(0.053f, -0.004f, -0.008f) - droite.pouce1.position);
            ViserBout(droite.pouce2, droite.pouce1, P(0.029f, 0.022f, -0.014f) - droite.pouce2.position);
        }

        // La main gauche porte l'ordinateur par-dessous, la droite tape.
        void TenirOrdinateur()
        {
            float k = 1108f * ordinateur.lossyScale.x / LargeurOrdinateurModele;
            Quaternion r = ordinateur.rotation;
            // En points d'interface. Dessus du clavier : y = -345, dessous : -359, bord gauche : x = -554.
            Vector3 P(float x, float y, float z) => ordinateur.TransformPoint(new Vector3(x, y, z));
            gauche.main.localScale = Vector3.one * k;
            droite.main.localScale = Vector3.one * (k * 0.72f); // plus près des yeux : sinon elle cacherait l'écran

            Vector3 sens = (r * new Vector3(0.62f, 0.03f, 1f)).normalized;
            Plier(gauche.bras, gauche.avantBras, gauche.main, P(-462f, -520f, -408f), Vector3.down - transform.right * 0.6f - transform.forward * 0.5f);
            Orienter(gauche, sens, r * Vector3.up);
            for (int i = 0; i < 4; i++) Replier(gauche, i, -14f, -6f);
            Viser(gauche.pouce1, gauche.pouce2, P(-590f, -400f, -190f) - gauche.pouce1.position);
            ViserBout(gauche.pouce2, gauche.pouce1, P(-575f, -325f, -110f) - gauche.pouce2.position);

            float t = Time.unscaledTime;
            sens = (r * new Vector3(-0.16f, -0.02f, 1f)).normalized;
            Vector3 frappe = r * new Vector3(0.012f * Mathf.Sin(t * 1.3f), 0.002f * Mathf.Sin(t * 9f), 0f) * k;
            Plier(droite.bras, droite.avantBras, droite.main, P(335f, -302f, -465f) + frappe, Vector3.down + transform.right * 0.7f - transform.forward * 0.3f);
            Orienter(droite, sens, r * Vector3.down);
            for (int i = 0; i < 4; i++) Replier(droite, i, -8f + 5f * Mathf.Sin(t * 11f + i * 1.7f), 10f);
            Viser(droite.pouce1, droite.pouce2, P(170f, -300f, -330f) - droite.pouce1.position);
            ViserBout(droite.pouce2, droite.pouce1, P(150f, -325f, -220f) - droite.pouce2.position);
        }

        // ---------- Os ----------

        // Tourne un os pour que le suivant soit dans cette direction.
        static void Viser(Transform os, Transform suivant, Vector3 sens) =>
            os.rotation = Quaternion.FromToRotation(suivant.position - os.position, sens) * os.rotation;

        // Dernier os d'un doigt : au repos, il prolonge le précédent.
        static void ViserBout(Transform os, Transform precedent, Vector3 sens) =>
            os.rotation = Quaternion.FromToRotation(os.position - precedent.position, sens) * os.rotation;

        // Deux os : l'extrémité atteint la cible, l'articulation va du côté indiqué.
        static void Plier(Transform haut, Transform bas, Transform bout, Vector3 cible, Vector3 coude)
        {
            float a = Vector3.Distance(haut.position, bas.position), b = Vector3.Distance(bas.position, bout.position);
            Vector3 vers = cible - haut.position;
            float d = Mathf.Clamp(vers.magnitude, Mathf.Abs(a - b) + 0.01f, (a + b) * 0.999f);
            Vector3 axe = vers.normalized, cote = Vector3.ProjectOnPlane(coude, axe).normalized;
            float x = (a * a - b * b + d * d) / (2f * d), h = Mathf.Sqrt(Mathf.Max(0f, a * a - x * x));
            Viser(haut, bas, axe * x + cote * h);
            Viser(bas, bout, haut.position + axe * d - bas.position);
        }

        static void Orienter(Cote c, Vector3 sens, Vector3 paume) => c.main.rotation = Quaternion.LookRotation(sens, paume) * c.mainRepos;

        static void Replier(Cote c, int i, float base_, float bout)
        {
            Quaternion q = c.main.rotation * Quaternion.Inverse(c.mainRepos); // avant : les doigts, haut : la paume
            Vector3 axe = Vector3.Cross(q * Vector3.forward, q * Vector3.up);
            c.doigtsA[i].rotation = Quaternion.AngleAxis(base_, axe) * c.doigtsA[i].rotation;
            c.doigtsB[i].rotation = Quaternion.AngleAxis(bout, axe) * c.doigtsB[i].rotation;
        }
    }
}
