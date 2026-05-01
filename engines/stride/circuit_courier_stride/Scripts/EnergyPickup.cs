using Stride.Engine;

namespace CircuitCourier;

public class EnergyPickup : SyncScript
{
    public Entity Player { get; set; }
    public int Value { get; set; } = 1;
    public float PickupRadius { get; set; } = 0.75f;

    public override void Update()
    {
        if (Player == null)
            return;

        var distance = (Entity.Transform.WorldMatrix.TranslationVector - Player.Transform.WorldMatrix.TranslationVector).Length();
        if (distance > PickupRadius)
            return;

        var controller = Player.Get<CourierController>();
        controller?.AddEnergy(Value);
        Entity.Scene.Entities.Remove(Entity);
    }
}
