using UnityEngine;

namespace Belhorizon
{
    /// <summary>Un groupe de lumières et d'objets lumineux qui s'allument et s'éteignent ensemble.</summary>
    public class Lampes : MonoBehaviour
    {
        [Tooltip("Ligne affichée par Moka quand il s'en occupe (clé de fr.txt). Vide : rien.")]
        [SerializeField] string ligne;
        [SerializeField] Light[] lumieres;
        [Tooltip("Abat-jour, écrans et voyants : ils ne brillent que si le groupe est allumé.")]
        [SerializeField] Renderer[] lueurs;
        [Tooltip("Force des objets lumineux une fois allumés. 1 : celle de leur couleur.")]
        [SerializeField, Min(0)] float eclat = 1f;
        [Tooltip("Durée pour s'allumer, en secondes.")]
        [SerializeField, Min(0)] float duree = 1.2f;
        [SerializeField] bool allumeAuDepart;

        static readonly int Emission = Shader.PropertyToID("_EmissionColor");

        float[] forces;
        float cible;

        public string Ligne => ligne;
        public bool Allume => cible > 0f;
        /// <summary>0 : éteint, 1 : allumé.</summary>
        public float Puissance { get; private set; }

        void Awake()
        {
            forces = new float[lumieres.Length];
            for (int i = 0; i < forces.Length; i++) forces[i] = lumieres[i].intensity;
            Allumer(allumeAuDepart, true);
        }

        public void Allumer(bool allume, bool aussitot = false)
        {
            cible = allume ? 1f : 0f;
            if (aussitot || duree <= 0f) Appliquer(cible);
        }

        void Update()
        {
            if (Puissance != cible) Appliquer(Mathf.MoveTowards(Puissance, cible, Time.deltaTime / duree));
        }

        void Appliquer(float puissance)
        {
            Puissance = puissance;
            for (int i = 0; i < forces.Length; i++)
            {
                lumieres[i].intensity = forces[i] * puissance;
                lumieres[i].enabled = puissance > 0f;
            }
            var bloc = new MaterialPropertyBlock();
            foreach (var rendu in lueurs)
            {
                var matieres = rendu.sharedMaterials;
                for (int i = 0; i < matieres.Length; i++)
                {
                    if (!matieres[i].IsKeywordEnabled("_EMISSION")) continue;
                    bloc.SetColor(Emission, matieres[i].GetColor(Emission) * (puissance * eclat));
                    rendu.SetPropertyBlock(bloc, i);
                }
            }
        }
    }
}
