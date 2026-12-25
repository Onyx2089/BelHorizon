using System.Collections.Generic;
using UnityEngine;

namespace Belhorizon
{
    /// <summary>Lit les textes du jeu, rangés dans Textes/fr.txt.</summary>
    public class Textes
    {
        readonly Dictionary<string, string> lignes = new();

        public Textes(TextAsset fichier)
        {
            foreach (string brute in fichier.text.Split('\n'))
            {
                string ligne = brute.Trim();
                int egal = ligne.IndexOf('=');
                if (egal < 0 || ligne[0] == '#') continue;
                lignes[ligne[..egal].Trim()] = ligne[(egal + 1)..].Trim().Replace("\\n", "\n");
            }
        }

        public bool Existe(string cle) => lignes.ContainsKey(cle);

        public string this[string cle]
        {
            get
            {
                if (lignes.TryGetValue(cle, out string texte)) return texte;
                Debug.LogError("Texte manquant dans fr.txt : " + cle);
                return "[" + cle + "]";
            }
        }

        public string Avec(string cle, params object[] valeurs) => string.Format(this[cle], valeurs);
    }
}
