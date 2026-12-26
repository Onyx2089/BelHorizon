using UnityEngine;

namespace Belhorizon
{
    /// <summary>Le téléphone vibre un petit coup quand il perd le signal, même rangé.</summary>
    [RequireComponent(typeof(AudioSource))]
    public class VibreurTelephone : MonoBehaviour
    {
        [SerializeField] Piratage piratage;
        [SerializeField] AudioClip coup;
        [SerializeField, Range(0, 1)] float volume = 0.6f;
        [Tooltip("Le signal doit remonter jusque-là avant que le téléphone puisse vibrer de nouveau.")]
        [SerializeField, Range(0, 1)] float signalRetrouve = 0.4f;

        AudioSource source;
        bool perdu;

        /// <summary>Nombre de fois où il a vibré.</summary>
        public int Coups { get; private set; }

        void Awake() => source = GetComponent<AudioSource>();

        void Update()
        {
            if (!piratage.ATelephone) return;
            if (perdu) { perdu = piratage.Signal < signalRetrouve; return; }
            if (!piratage.SansSignal) return;
            perdu = true;
            Coups++;
            source.PlayOneShot(coup, volume);
        }
    }
}
