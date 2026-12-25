namespace Belhorizon
{
    /// <summary>Porte que rien n'ouvre pour l'instant : elle le dit quand Elias s'en approche.</summary>
    public class PorteVerrouillee : Interactif
    {
        public override string Invite => "aide.verrouillee";
        public override void Utiliser() { }
    }
}
