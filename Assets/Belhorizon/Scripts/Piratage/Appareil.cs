using System;
using UnityEngine;

namespace Belhorizon
{
    public enum Reseau { Public, ARM, SRV, APP, RDC, SER }
    public enum Icone { Distributeur, Lumiere, Camera, Porte, Serveur, Radio, Interphone, Ordinateur, Four, Hotte, Ascenseur, Compteur }

    /// <summary>Appareil piratable. Ses textes sont dans fr.txt, rangés par identifiant.</summary>
    public class Appareil : MonoBehaviour
    {
        [SerializeField] string id;
        [SerializeField] Reseau reseau;
        [SerializeField] Icone icone;
        [Tooltip("Position de l'icône sur le plan (X, Z).")]
        [SerializeField] Vector2 surLePlan;
        [Tooltip("Appareils entourés d'un halo par la commande info.")]
        [SerializeField] Appareil[] lies = Array.Empty<Appareil>();

        public string Id => id;
        public Reseau Reseau => reseau;
        public Icone Icone => icone;
        public Vector2 SurLePlan => surLePlan;
        public Appareil[] Lies => lies;
    }
}
