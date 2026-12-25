using UnityEngine;

namespace Belhorizon
{
    /// <summary>Dit si Elias regarde un petit objet posé dans le décor.</summary>
    public static class Regard
    {
        public static bool Vise(Transform yeux, Vector3 objet, float distance, float angle)
        {
            Vector3 vers = objet - yeux.position;
            if (vers.magnitude > distance || Vector3.Angle(yeux.forward, vers) > angle) return false;
            // De l'objet vers les yeux : si le premier obstacle est Elias, rien ne le cache.
            // Un peu au-dessus de l'objet, pour ne pas toucher le meuble qui le porte.
            return !Physics.Linecast(objet + Vector3.up * 0.03f, yeux.position, out RaycastHit obstacle)
                   || obstacle.collider is CharacterController;
        }
    }
}
