# Circuit Courier Stride Script Pack

This folder contains a small Stride/Xenko-oriented C# script pack for the same Circuit Courier loop used in the Godot sample.

Suggested scene setup in Stride Game Studio:

1. Create a 3D scene with a player entity, pickup entities, hazard entities, and a delivery gate.
2. Attach `CourierController.cs` to the player entity.
3. Attach `EnergyPickup.cs` to pickup entities.
4. Attach `DeliveryGate.cs` to the gate entity.
5. Use simple primitives or imported sprites/meshes for the visual assets.

The scripts are intentionally compact and focus on standard Stride concepts: `SyncScript`, entity transforms, keyboard input, and proximity checks.
