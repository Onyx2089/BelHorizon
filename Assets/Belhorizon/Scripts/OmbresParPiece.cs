using UnityEngine;

namespace Belhorizon
{
    /// <summary>
    /// Les ombres coûtent cher. Seules les lampes de la pièce où se trouve Elias en font, et celles d'une pièce dont il est tout près.
    /// Une ombre apparaît et s'efface en douceur. Les autres lampes restent allumées, chacune limitée à sa pièce.
    /// </summary>
    public class OmbresParPiece : MonoBehaviour
    {
        [System.Serializable]
        public class Piece
        {
            public string nom;
            [Tooltip("Au sol : x et z du coin, puis largeur et profondeur.")] public Rect zone;
            public Light[] lampes;
        }

        public Piece[] pieces;
        [Tooltip("Distance à laquelle une pièce prépare ses ombres, en mètres.")] public float avance = 1.5f;
        [Tooltip("Temps d'apparition d'une ombre, en secondes.")] public float fondu = 0.5f;

        void OnEnable() => Regler(1);
        void LateUpdate() => Regler(Time.unscaledDeltaTime / Mathf.Max(fondu, 0.01f));

        /// <summary>Place les ombres d'un coup : départ du niveau, retour à une sauvegarde.</summary>
        public void Aussitot() => Regler(1);

        void Regler(float pas)
        {
            var vue = Camera.main;
            if (vue == null || pieces == null) return;
            Vector3 p = vue.transform.position;
            foreach (var piece in pieces)
            {
                Rect z = piece.zone;
                bool proche = p.x > z.xMin - avance && p.x < z.xMax + avance && p.z > z.yMin - avance && p.z < z.yMax + avance;
                foreach (var lampe in piece.lampes)
                {
                    float force = lampe.shadows == LightShadows.None ? 0 : lampe.shadowStrength;
                    force = Mathf.MoveTowards(force, proche ? 1 : 0, pas);
                    lampe.shadowStrength = force;
                    lampe.shadows = force > 0 ? LightShadows.Soft : LightShadows.None;
                }
            }
        }
    }
}
