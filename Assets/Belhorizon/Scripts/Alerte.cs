using System.Collections;
using UnityEngine;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>
    /// Dit à l'écran si Elias est vu, poursuivi ou attrapé. Verrouille les portes pendant l'alerte,
    /// et ramène Elias à la dernière sauvegarde quand il est attrapé.
    /// </summary>
    public class Alerte : MonoBehaviour
    {
        [Header("Attrapé (secondes)")]
        [Tooltip("L'écran s'assombrit doucement.")]
        [SerializeField, Min(0.01f)] float dureeAssombrir = 0.8f;
        [Tooltip("L'écran reste sombre, le temps de lire le message.")]
        [SerializeField, Min(0)] float dureeMessage = 1.8f;
        [SerializeField, Min(0.01f)] float dureeRetour = 0.6f;

        [SerializeField] Interfaces interfaces;
        [SerializeField] Sauvegarde sauvegarde;
        [SerializeField] Piratage piratage;
        [SerializeField] UIDocument affichage;

        Garde[] gardes;
        CameraSurveillance[] cameras;
        PorteCode[] portes;
        Eclairage[] eclairages;
        Sonnerie[] sonneries;
        ArmoireElectrique[] armoires;
        VisualElement bandeau, jauge, niveau, voile;
        Label icone, texte;

        /// <summary>Vrai depuis qu'Elias est attrapé jusqu'à son retour à la sauvegarde.</summary>
        public bool EnEchec { get; private set; }

        void Start()
        {
            gardes = FindObjectsByType<Garde>(FindObjectsInactive.Include);
            cameras = FindObjectsByType<CameraSurveillance>(FindObjectsInactive.Include);
            portes = FindObjectsByType<PorteCode>(FindObjectsInactive.Include);
            eclairages = FindObjectsByType<Eclairage>(FindObjectsInactive.Include);
            sonneries = FindObjectsByType<Sonnerie>(FindObjectsInactive.Include);
            armoires = FindObjectsByType<ArmoireElectrique>(FindObjectsInactive.Include);

            var racine = affichage.rootVisualElement;
            bandeau = racine.Q("alerte");
            jauge = racine.Q("alerteJauge");
            niveau = racine.Q("alerteNiveau");
            icone = racine.Q<Label>("alerteIcone");
            texte = racine.Q<Label>("alerteTexte");
            voile = racine.Q("voile");
            racine.Q<Label>("echecTitre").text = piratage.Textes["echec.titre"];
            racine.Q<Label>("echecInfo").text = piratage.Textes["echec.info"];
            voile.style.display = DisplayStyle.None;
        }

        void LateUpdate()
        {
            bool alerte = false;
            Garde garde = null;
            foreach (var g in gardes)
            {
                if (!g.isActiveAndEnabled) continue;
                alerte |= g.EnAlerte;
                if (g.Etat == EtatGarde.Attrape && !EnEchec) StartCoroutine(Echouer());
                if (Gravite(g) > Gravite(garde)) garde = g;
            }
            foreach (var porte in portes) porte.Verrouillee = alerte;
            if (!EnEchec) Prevenir();
            Afficher(garde);
        }

        // Une caméra sûre d'elle envoie le garde le plus proche voir où est Elias.
        void Prevenir()
        {
            foreach (var camera in cameras)
            {
                if (!camera.isActiveAndEnabled || !camera.VoitElias || camera.Certitude < 1f) continue;
                Appeler(camera.Elias.transform.position, "verification");
            }
        }

        /// <summary>Envoie le garde le plus proche voir un endroit. Obligatoire : il ira même après une poursuite.</summary>
        public void Appeler(Vector3 endroit, string motif, bool obligatoire = false)
        {
            Garde proche = null;
            foreach (var g in gardes)
                if (g.isActiveAndEnabled && (proche == null || Vector3.Distance(g.transform.position, endroit) < Vector3.Distance(proche.transform.position, endroit))) proche = g;
            if (proche != null) proche.Verifier(endroit, motif, obligatoire);
        }

        static int Gravite(Garde garde) => garde == null ? 0 : garde.Etat switch
        {
            EtatGarde.Attrape => 5,
            EtatGarde.Poursuite => 4,
            EtatGarde.Recherche => 3,
            EtatGarde.Doute => 2,
            EtatGarde.Verification => 1,
            _ => 0,
        };

        // ---------- Bandeau en haut de l'écran ----------

        void Afficher(Garde garde)
        {
            // La couleur est toujours doublée par l'icône et par le texte.
            if (EnEchec || interfaces.EnPause) Montrer(null);
            else if (garde == null || garde.Etat == EtatGarde.Verification)
            {
                foreach (var camera in cameras)
                {
                    if (!camera.isActiveAndEnabled || !camera.VoitElias) continue;
                    bool appel = camera.Certitude >= 1f;
                    Montrer(piratage.Textes.Avec(appel ? "alerte.appel" : "alerte.camera", camera.GetComponent<Appareil>().Id), false, appel ? null : camera.Certitude);
                    return;
                }
                Montrer(garde != null ? piratage.Textes["alerte." + garde.Motif] : null);
            }
            else if (garde.Etat == EtatGarde.Doute)
                Montrer(piratage.Textes[garde.VoitElias ? "alerte.vu" : "alerte.doute"], false, garde.Certitude);
            else if (garde.Etat == EtatGarde.Recherche) Montrer(piratage.Textes["alerte.recherche"]);
            else if (garde.VoitElias) Montrer(piratage.Textes["alerte.poursuite"], true);
            else Montrer(piratage.Textes["alerte.perdu"], true, garde.Acharnement);
        }

        void Montrer(string message, bool poursuite = false, float? avancement = null)
        {
            bandeau.style.display = message != null ? DisplayStyle.Flex : DisplayStyle.None;
            if (message == null) return;
            texte.text = message;
            icone.text = piratage.Textes[poursuite ? "alerte.icone.poursuite" : "alerte.icone.vu"];
            bandeau.EnableInClassList("poursuite", poursuite);
            jauge.style.display = avancement.HasValue ? DisplayStyle.Flex : DisplayStyle.None;
            niveau.style.width = Length.Percent(100f * (avancement ?? 0f));
        }

        // ---------- Attrapé ----------

        IEnumerator Echouer()
        {
            EnEchec = true;
            interfaces.Bloquees = true;
            voile.style.display = DisplayStyle.Flex;
            yield return Fondu(0f, 1f, dureeAssombrir);
            yield return new WaitForSeconds(dureeMessage);

            sauvegarde.Revenir();
            foreach (var garde in gardes) garde.Reinitialiser();
            foreach (var camera in cameras) camera.Reinitialiser();
            foreach (var porte in portes) porte.Refermer();
            foreach (var armoire in armoires) armoire.Retablir();
            foreach (var eclairage in eclairages) eclairage.Allumer();
            foreach (var sonnerie in sonneries) sonnerie.Arreter();
            EnEchec = false;
            interfaces.Bloquees = false;

            yield return Fondu(1f, 0f, dureeRetour);
            voile.style.display = DisplayStyle.None;
        }

        IEnumerator Fondu(float de, float a, float duree)
        {
            for (float t = 0f; t < duree; t += Time.deltaTime)
            {
                voile.style.opacity = Mathf.Lerp(de, a, t / duree);
                yield return null;
            }
            voile.style.opacity = a;
        }
    }
}
