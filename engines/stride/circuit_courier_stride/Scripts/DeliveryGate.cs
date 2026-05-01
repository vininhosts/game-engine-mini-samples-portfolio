using Stride.Engine;

namespace CircuitCourier;

public class DeliveryGate : SyncScript
{
    public Entity Player { get; set; }
    public float Radius { get; set; } = 1.1f;
    public bool DeliveryComplete { get; private set; }

    public override void Update()
    {
        if (Player == null || DeliveryComplete)
            return;

        var distance = (Entity.Transform.WorldMatrix.TranslationVector - Player.Transform.WorldMatrix.TranslationVector).Length();
        if (distance <= Radius && Player.Get<CourierController>()?.HasEnoughEnergy() == true)
            DeliveryComplete = true;
    }
}
