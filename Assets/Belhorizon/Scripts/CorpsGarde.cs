using System.Collections.Generic;
using UnityEngine;

namespace Belhorizon
{
    /// <summary>Fait bouger le corps du garde d'après ses déplacements : marche, course, demi-tour, regard.
    /// Seulement l'apparence : sa vision, sa ronde et ses collisions sont dans <see cref="Garde"/>.</summary>
    [DefaultExecutionOrder(100)] // après le garde
    public class CorpsGarde : MonoBehaviour
    {
        [SerializeField] Garde garde;
        [Tooltip("Modèle avec son squelette.")]
        [SerializeField] Transform modele;
        [Tooltip("Repère tourné par le garde. La vraie tête le suit.")]
        [SerializeField] Transform regard;

        [Header("Marche et course")]
        [Tooltip("Distance parcourue en deux pas, en mètres : en marchant, puis en courant.")]
        [SerializeField] Vector2 foulee = new(1.5f, 2.5f);
        [Tooltip("Vitesse où il commence à courir, puis où il court vraiment, en m/s.")]
        [SerializeField] Vector2 course = new(2.2f, 3.2f);
        [Tooltip("Hauteur du pied levé, en mètres : en marchant, puis en courant.")]
        [SerializeField] Vector2 hauteurPas = new(0.09f, 0.24f);

        class Cote
        {
            public float m; // -1 : gauche, 1 : droite
            public Transform bras, avantBras, main, cuisse, tibia, pied;
            public Transform[] doigtsA = new Transform[4], doigtsB = new Transform[4];
            public Quaternion mainRepos, piedRepos;
        }

        readonly Dictionary<string, Transform> os = new();
        readonly List<(Transform t, Vector3 place, Quaternion rotation)> repos = new();
        Cote gauche, droite;
        Transform bassin, dos, poitrine, cou, tete;
        Quaternion teteDroite, couDroit; // au repos, dans le repère du garde
        Vector3 derniere, sensMarche, visageRepos;
        float dernierCap, phase, ampleur, elan, pivot, saisie;

        /// <summary>Position des chevilles et direction du visage, pour les tests.</summary>
        public Vector3 ChevilleDroite => droite.pied.position;
        public Vector3 ChevilleGauche => gauche.pied.position;
        public Vector3 Visage => tete.rotation * visageRepos;

        void Awake()
        {
            foreach (var t in modele.GetComponentsInChildren<Transform>(true))
            {
                os[t.name] = t;
                repos.Add((t, t.localPosition, t.localRotation));
            }
            bassin = os["Bassin"]; dos = os["Dos"]; poitrine = os["Poitrine"]; cou = os["Cou"]; tete = os["Tete"];
            visageRepos = Quaternion.Inverse(tete.rotation) * transform.forward;
            teteDroite = Quaternion.Inverse(transform.rotation) * tete.rotation;
            couDroit = Quaternion.Inverse(transform.rotation) * cou.rotation;
            gauche = Trouver("G", -1f);
            droite = Trouver("D", 1f);
            derniere = transform.position;
            dernierCap = transform.eulerAngles.y;
            sensMarche = transform.forward;
        }

        Cote Trouver(string lettre, float m)
        {
            var c = new Cote
            {
                m = m, bras = os["Bras." + lettre], avantBras = os["AvantBras." + lettre], main = os["Main." + lettre],
                cuisse = os["Cuisse." + lettre], tibia = os["Tibia." + lettre], pied = os["Pied." + lettre],
            };
            for (int i = 0; i < 4; i++)
            {
                c.doigtsA[i] = os[$"Doigt{i + 1}a.{lettre}"];
                c.doigtsB[i] = os[$"Doigt{i + 1}b.{lettre}"];
            }
            // Au repos, les bras sont écartés de 40° et les paumes regardent le corps.
            float a = 40f * Mathf.Deg2Rad;
            var sens = transform.rotation * new Vector3(m * Mathf.Sin(a), -Mathf.Cos(a), 0f);
            var paume = transform.rotation * new Vector3(-m * Mathf.Cos(a), -Mathf.Sin(a), 0f);
            c.mainRepos = Quaternion.Inverse(Quaternion.LookRotation(sens, paume)) * c.main.rotation;
            c.piedRepos = Quaternion.Inverse(transform.rotation) * c.pied.rotation;
            return c;
        }

        void LateUpdate()
        {
            Avancer();
            foreach (var (t, place, rotation) in repos) t.SetLocalPositionAndRotation(place, rotation);
            Buste();
            Jambe(gauche, 0f);
            Jambe(droite, 0.5f);
            Bras(gauche, 0.5f);
            Bras(droite, 0f);
            if (saisie > 0f) Saisir();
        }

        void Avancer()
        {
            Vector3 pas = transform.position - derniere;
            float tour = Mathf.Abs(Mathf.DeltaAngle(dernierCap, transform.eulerAngles.y)), dt = Time.deltaTime;
            derniere = transform.position;
            dernierCap = transform.eulerAngles.y;
            pas.y = 0f;
            float distance = pas.magnitude;
            if (distance > 0.5f) distance = tour = 0f; // remis au début de sa ronde : pas un pas
            float vitesse = dt > 0f ? distance / dt : 0f;
            ampleur = Mathf.MoveTowards(ampleur, Mathf.Clamp01(vitesse / 1.2f), dt * 5f);
            elan = Mathf.MoveTowards(elan, Mathf.InverseLerp(course.x, course.y, vitesse), dt * 4f);
            pivot = Mathf.MoveTowards(pivot, dt > 0f ? Mathf.Clamp01(tour / dt / 90f) * (1f - ampleur) : 0f, dt * 6f);
            saisie = Mathf.MoveTowards(saisie, garde.Etat == EtatGarde.Attrape ? 1f : 0f, dt * 5f);
            if (vitesse > 0.1f) sensMarche = Vector3.Slerp(sensMarche, pas.normalized, Mathf.Clamp01(dt * 12f)).normalized;
            // Un demi-tour sur place se fait en petits pas.
            phase = Mathf.Repeat(phase + distance / Foulee + tour / 130f * (1f - ampleur), 1f);
        }

        float Foulee => Mathf.Lerp(foulee.x, foulee.y, elan);
        /// <summary>Part du temps où chaque pied est au sol.</summary>
        float Appui => Mathf.Lerp(0.55f, 0.36f, elan);

        void Buste()
        {
            Vector3 cote = transform.right;
            void Pencher(Transform t, float degres) => t.rotation = Quaternion.AngleAxis(degres, cote) * t.rotation;
            void Vriller(Transform t, float degres) => t.rotation = Quaternion.AngleAxis(degres, Vector3.up) * t.rotation;

            float souffle = Mathf.Sin(Time.time * 1.7f), pas = Mathf.Sin(phase * 2f * Mathf.PI);
            // Plus haut quand il passe au-dessus du pied posé, ou en l'air quand il court.
            float rebond = Mathf.Cos(4f * Mathf.PI * (phase - Mathf.Lerp(0.275f, 0.43f, elan)));
            bassin.position += Vector3.up * (-0.012f - ampleur * (0.02f + 0.035f * elan - rebond * Mathf.Lerp(0.012f, 0.03f, elan)) - 0.01f * pivot)
                - cote * (0.014f * pas * ampleur * (1f - elan));

            // Le bassin tourne avec la jambe avant, les épaules dans l'autre sens.
            float vrille = Mathf.Cos(phase * 2f * Mathf.PI) * ampleur * Mathf.Lerp(4f, 8f, elan);
            Vriller(bassin, vrille);
            Pencher(bassin, 1.5f * ampleur + 5f * elan);
            Vriller(dos, -vrille);
            Pencher(dos, 1f * ampleur + 5f * elan);
            Vriller(poitrine, -vrille);
            Pencher(poitrine, 3f * elan - 0.7f * souffle);

            // Le regard : un tiers dans le cou, le reste dans la tête, bien droite quel que soit le buste.
            Quaternion couVise = transform.rotation * Quaternion.Slerp(Quaternion.identity, regard.localRotation, 0.35f) * couDroit;
            cou.rotation = Quaternion.Slerp(cou.rotation, couVise, 0.6f);
            tete.rotation = transform.rotation * regard.localRotation * teteDroite;
        }

        void Jambe(Cote c, float decalage)
        {
            Vector3 avant = transform.forward, dehors = transform.right * c.m;
            Vector3 pied = transform.position + dehors * Mathf.Lerp(0.115f, 0.075f, ampleur) + avant * (c.m * -0.03f * (1f - ampleur));

            // Au sol, le pied reste en place pendant que le corps avance. En l'air, il revient devant.
            float appui = Appui, f = Mathf.Repeat(phase + decalage, 1f), demi = Foulee * appui / 2f, levee = 0f, trajet;
            if (f < appui) trajet = demi * (1f - 2f * f / appui);
            else
            {
                float t = (f - appui) / (1f - appui);
                trajet = Mathf.Lerp(-demi, demi, Mathf.SmoothStep(0f, 1f, t));
                levee = Mathf.Sin(t * Mathf.PI) * (Mathf.Lerp(hauteurPas.x, hauteurPas.y, elan) * ampleur + 0.05f * pivot);
            }
            pied += sensMarche * (trajet * ampleur);

            Plier(c.cuisse, c.tibia, c.pied, pied + Vector3.up * (0.09f + levee), avant + dehors * 0.1f);
            // Le talon se lève avant que le pied parte, et se pose le premier.
            float bascule = ampleur * (Mathf.Lerp(28f, 48f, elan) * Bosse(f, appui + 0.06f, 0.2f) - Mathf.Lerp(15f, 6f, elan) * Bosse(Mathf.Repeat(f + 0.5f, 1f), 0.5f, 0.12f));
            c.pied.rotation = Quaternion.AngleAxis(bascule, transform.right) * transform.rotation * c.piedRepos;
        }

        static float Bosse(float x, float centre, float largeur) => Mathf.Clamp01(1f - Mathf.Abs(x - centre) / largeur);

        void Bras(Cote c, float decalage)
        {
            Vector3 avant = transform.forward, dehors = transform.right * c.m;
            float balance = Mathf.Cos((phase + decalage) * 2f * Mathf.PI) * ampleur * Vector3.Dot(sensMarche, avant);
            Viser(c.bras, c.avantBras, Vector3.down + dehors * 0.24f + avant * (Mathf.Lerp(0.3f, 0.75f, elan) * balance - 0.25f * elan));
            // En courant, les coudes sont pliés.
            Vector3 marche = Vector3.down + dehors * 0.1f + avant * (0.2f + 0.15f * ampleur + 0.3f * balance);
            Vector3 court = avant + Vector3.up * (0.02f + 0.5f * balance) - dehors * 0.12f;
            Vector3 sens = Vector3.Lerp(marche, court, elan);
            Viser(c.avantBras, c.main, sens);
            Orienter(c, sens + Vector3.down * (0.3f * (1f - elan)), -dehors - avant * (0.2f * (1f - elan)));
            float ferme = elan * 34f;
            for (int i = 0; i < 4; i++) Replier(c, i, 16f + 2f * i + ferme, 24f + 2f * i + ferme);
        }

        // Il attrape Elias : la main droite se tend devant lui.
        void Saisir()
        {
            Vector3 epaule = droite.bras.position, vers = (transform.forward + Vector3.up * 0.16f - transform.right * 0.1f).normalized;
            Plier(droite.bras, droite.avantBras, droite.main, Vector3.Lerp(droite.main.position, epaule + vers * 0.52f, Mathf.SmoothStep(0f, 1f, saisie)), Vector3.down + transform.right * 0.6f);
            Orienter(droite, Vector3.Slerp(droite.main.position - droite.avantBras.position, vers, saisie), -transform.right + Vector3.down * 0.5f);
        }

        // ---------- Os ----------

        // Tourne un os pour que le suivant soit dans cette direction.
        static void Viser(Transform os, Transform suivant, Vector3 sens) =>
            os.rotation = Quaternion.FromToRotation(suivant.position - os.position, sens) * os.rotation;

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
