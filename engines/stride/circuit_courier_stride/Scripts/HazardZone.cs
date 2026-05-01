using Stride.Engine;

namespace CircuitCourier;

public class HazardZone : SyncScript
{
    public Entity Player { get; set; }
    public int Penalty { get; set; } = 1;
    public float Radius { get; set; } = 0.85f;
    public float SpinSpeed { get; set; } = 1.8f;

    public override void Update()
    {
        Entity.Transform.Rotation *= Stride.Core.Mathematics.Quaternion.RotationY(
            SpinSpeed * (float)Game.UpdateTime.Elapsed.TotalSeconds
        );

        if (Player == null)
            return;

        var distance = (Entity.Transform.WorldMatrix.TranslationVector - Player.Transform.WorldMatrix.TranslationVector).Length();
        if (distance <= Radius)
            Player.Get<CourierController>()?.ApplyHazardPenalty(Penalty);
    }
}
