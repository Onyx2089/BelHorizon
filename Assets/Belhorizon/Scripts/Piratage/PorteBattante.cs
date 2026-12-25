using UnityEngine;

namespace Belhorizon
{
    /// <summary>Porte à code sur charnières. Elle s'arrête si quelqu'un est sur son chemin.</summary>
    public class PorteBattante : PorteCode
    {
        [Header("Battant")]
        [Tooltip("Charnière, par rapport à la porte fermée.")]
        [SerializeField] Vector3 charniere = new(0f, 0f, -0.468f);
        [Tooltip("Angle une fois ouverte, en degrés.")]
        [SerializeField, Range(-170, 170)] float angle = -90f;
        [SerializeField] Transform collision;
        [Tooltip("Voyant de la serrure : cadenas rouge fermé, ou vert ouvert une fois le code accepté. Sans code : vert quand elle est ouverte.")]
        [SerializeField] Renderer cadenasFerme;
        [SerializeField] Renderer cadenasOuvert;

        Vector3 axe, position, positionCollision;
        Quaternion rotation, rotationCollision;

        protected override bool SArreteSiOccupe => true;

        protected override Bounds Preparer()
        {
            (position, rotation) = (transform.position, transform.rotation);
            (positionCollision, rotationCollision) = (collision.position, collision.rotation);
            axe = transform.TransformPoint(charniere);
            // Tout ce que le battant balaie, de fermé à ouvert.
            Collider battant = collision.GetComponent<Collider>();
            var balayage = battant.bounds;
            Vector3 bord = positionCollision * 2f - axe;
            for (int i = 1; i <= 6; i++)
                balayage.Encapsulate(axe + Quaternion.AngleAxis(angle * i / 6f, Vector3.up) * Vector3.ProjectOnPlane(bord - axe, Vector3.up) + Vector3.up);
            return balayage;
        }

        protected override void Placer(float avancement)
        {
            var tourne = Quaternion.AngleAxis(angle * Mathf.SmoothStep(0f, 1f, avancement), Vector3.up);
            transform.SetPositionAndRotation(axe + tourne * (position - axe), tourne * rotation);
            collision.SetPositionAndRotation(axe + tourne * (positionCollision - axe), tourne * rotationCollision);
        }

        void LateUpdate()
        {
            bool libre = SansCode ? Ouverte : CodeAccepte;
            cadenasFerme.enabled = !libre;
            cadenasOuvert.enabled = libre;
        }
    }
}
