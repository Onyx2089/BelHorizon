namespace Belhorizon
{
    /// <summary>Badge oublié dans le décor. Elias le garde même s'il est attrapé.</summary>
    public class BadgeTechnicien : Interactif
    {
        public override string Invite => "aide.badge";

        public override void Utiliser()
        {
            piratage.PrendreBadge();
            gameObject.SetActive(false);
        }
    }
}
