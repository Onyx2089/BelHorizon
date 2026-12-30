using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>
    /// Objet lu de près : il vient devant les yeux d'Elias, le décor devient un peu flou,
    /// et le texte s'écrit dans une bande en bas. En refermant, il retourne à sa place.
    /// </summary>
    public class Lecture : MonoBehaviour
    {
        [SerializeField] Camera vue;
        [SerializeField] UIDocument affichage;
        [Tooltip("Réglage du flou. Son poids va de 0 à 1 pendant le mouvement.")]
        [SerializeField] Volume flou;
        [Tooltip("Petite lumière près des yeux : elle n'éclaire que l'objet tenu.")]
        [SerializeField] Light lumiere;
        [SerializeField, Min(0)] float intensite = 0.05f;

        [Tooltip("Durée du mouvement, en secondes réelles.")]
        [SerializeField, Min(0.01f)] float duree = 0.35f;
        [Tooltip("Distance des yeux, en mètres : assez près pour ne jamais toucher un mur.")]
        [SerializeField, Min(0.1f)] float distance = 0.26f;
        [Tooltip("Largeur la plus grande de l'objet, en part de la hauteur de l'écran.")]
        [SerializeField, Range(0.1f, 1.5f)] float largeurMax = 1.05f;
        [Tooltip("Vide laissé au-dessus et au-dessous de l'objet, en part de l'écran.")]
        [SerializeField, Range(0, 0.3f)] float marge = 0.07f;

        Transform objet;
        Vector3 place, centre, echelle;
        Vector2 taille;
        Quaternion repos, redresse;
        float avance, bande = 0.2f;

        /// <summary>L'objet devant les yeux : ses axes vont vers la droite, le haut et le fond de l'écran.</summary>
        public readonly struct Prise
        {
            public readonly Vector3 centre;
            public readonly Quaternion rotation;
            public readonly Vector2 taille;
            public Prise(Vector3 centre, Quaternion rotation, Vector2 taille) =>
                (this.centre, this.rotation, this.taille) = (centre, rotation, taille);
        }

        /// <summary>Où est l'objet, ou null s'il n'y en a pas devant les yeux.</summary>
        public Prise? Tenu { get; private set; }
        public bool Ouverte { get; private set; }
        /// <summary>L'objet est arrivé devant les yeux.</summary>
        public bool Installee => Ouverte && avance >= 1f;

        /// <param name="modele">Objet à montrer, avec un parent qui ne bouge pas.</param>
        /// <param name="pose">Rotation du modèle quand sa face lisible est vers le haut et son texte vers l'avant.</param>
        /// <param name="milieu">Milieu de l'objet, dans son propre repère.</param>
        /// <param name="mesure">Largeur et hauteur de sa face lisible, en mètres.</param>
        /// <param name="texte">Ce que l'objet ne dit pas lui-même. Null : rien à ajouter.</param>
        public void Ouvrir(Transform modele, Quaternion pose, Vector3 milieu, Vector2 mesure, string texte)
        {
            if (objet != modele)
            {
                Ranger();
                objet = modele;
                place = modele.localPosition;
                repos = modele.localRotation;
                echelle = modele.localScale;
                redresse = pose;
                centre = milieu;
                taille = mesure;
                foreach (var rendu in modele.GetComponentsInChildren<Renderer>()) rendu.shadowCastingMode = ShadowCastingMode.Off;
                // D'une feuille à la suivante, le trajet est plus court et le flou reste.
                avance = Ouverte ? 0.6f : 0f;
            }
            Ouverte = true;
            Afficher(true, texte);
        }

        public void Fermer()
        {
            Ouverte = false;
            Afficher(false, null);
            // Objet gardé dans la poche : il n'y a plus rien à remettre en place.
            if (objet != null && !objet.gameObject.activeInHierarchy) Ranger();
        }

        void Afficher(bool ouverte, string texte)
        {
            var racine = affichage != null ? affichage.rootVisualElement : null;
            if (racine == null) return;
            racine.EnableInClassList("lecture", ouverte);
            racine.Q("bande").style.display = ouverte ? DisplayStyle.Flex : DisplayStyle.None;
            var ligne = racine.Q<Label>("bandeTexte");
            ligne.text = texte ?? "";
            ligne.style.display = texte != null ? DisplayStyle.Flex : DisplayStyle.None;
        }

        // Part de l'écran prise par la bande. Au premier instant, elle n'est pas encore mesurée.
        float PartBande()
        {
            var racine = affichage.rootVisualElement;
            float part = racine.Q("bande").layout.height / racine.layout.height;
            return part > 0f && part < 0.6f ? part : 0.2f;
        }

        void Ranger()
        {
            if (objet != null)
            {
                objet.localPosition = place;
                objet.localRotation = repos;
                objet.localScale = echelle;
                foreach (var rendu in objet.GetComponentsInChildren<Renderer>(true)) rendu.shadowCastingMode = ShadowCastingMode.On;
            }
            objet = null;
        }

        // Après la vue, pour que l'objet la suive sans trembler.
        void LateUpdate()
        {
            if (Time.timeScale > 0f) avance = Mathf.MoveTowards(avance, Ouverte ? 1f : 0f, Time.unscaledDeltaTime / duree);
            float a = Mathf.SmoothStep(0f, 1f, avance);
            flou.weight = a;
            lumiere.enabled = a > 0f;
            lumiere.intensity = intensite * a;
            Tenu = null;
            if (objet == null) return;
            if (!objet.gameObject.activeInHierarchy || !Ouverte && avance <= 0f) { Ranger(); return; }

            Transform t = vue.transform;
            if (Ouverte) bande = PartBande();
            float visible = 2f * distance * Mathf.Tan(vue.fieldOfView * 0.5f * Mathf.Deg2Rad);
            // Le plus grand possible, au milieu de ce que la bande laisse libre.
            float grandi = Mathf.Lerp(1f, visible * Mathf.Min((1f - bande - 2f * marge) / taille.y, largeurMax / taille.x), a);
            objet.localScale = echelle * grandi;
            Quaternion rotation = Quaternion.LookRotation(t.up, -t.forward) * redresse;
            Vector3 devant = t.TransformPoint(0f, visible * bande * 0.5f, distance) - rotation * Vector3.Scale(centre, objet.lossyScale);
            Transform parent = objet.parent;
            objet.SetPositionAndRotation(Vector3.Lerp(parent.TransformPoint(place), devant, a), Quaternion.Slerp(parent.rotation * repos, rotation, a));

            Quaternion face = objet.rotation * Quaternion.Inverse(redresse);
            Tenu = new Prise(objet.TransformPoint(centre), Quaternion.LookRotation(face * Vector3.down, face * Vector3.forward), taille * grandi);
        }
    }
}
