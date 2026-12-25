using UnityEngine;

namespace Belhorizon
{
    /// <summary>Note posée dans le décor. Elias retient le code quand il la regarde de près.</summary>
    public class NoteCode : MonoBehaviour
    {
        [SerializeField] PorteCode porte;
        [SerializeField] Piratage piratage;
        [Tooltip("Message qui donne son sens à la note : avant de l'avoir lu, Elias ne retient rien. Vide : aucun.")]
        [SerializeField] Document apres;
        [Tooltip("Nom de la note dans la session de l'ordinateur (clé de fr.txt).")]
        [SerializeField] string origine = "note.journal";
        [Tooltip("Distance entre les yeux et la note, en mètres.")]
        [SerializeField, Min(0)] float distanceLecture = 2f;
        [Tooltip("Écart maximal avec le centre de la vue, en degrés.")]
        [SerializeField, Range(1, 90)] float angleLecture = 20f;

        Transform yeux;

        public bool Lue => piratage.ConnaitCode(porte);

        void Start() => yeux = Camera.main.transform;

        void Update()
        {
            if (!Lue && (apres == null || apres.Lu) && Regard.Vise(yeux, transform.position, distanceLecture, angleLecture)) piratage.RetenirCode(porte, origine);
        }
    }
}
