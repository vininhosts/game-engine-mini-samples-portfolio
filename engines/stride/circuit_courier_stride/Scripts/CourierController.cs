using Stride.Core.Mathematics;
using Stride.Engine;
using Stride.Input;

namespace CircuitCourier;

public class CourierController : SyncScript
{
    public float Speed { get; set; } = 5.0f;
    public int Score { get; private set; }
    public int ScoreToWin { get; set; } = 8;

    public override void Update()
    {
        var movement = Vector3.Zero;

        if (Input.IsKeyDown(Keys.A) || Input.IsKeyDown(Keys.Left))
            movement.X -= 1.0f;
        if (Input.IsKeyDown(Keys.D) || Input.IsKeyDown(Keys.Right))
            movement.X += 1.0f;
        if (Input.IsKeyDown(Keys.W) || Input.IsKeyDown(Keys.Up))
            movement.Z -= 1.0f;
        if (Input.IsKeyDown(Keys.S) || Input.IsKeyDown(Keys.Down))
            movement.Z += 1.0f;

        if (movement.LengthSquared() > 0)
        {
            movement.Normalize();
            Entity.Transform.Position += movement * Speed * (float)Game.UpdateTime.Elapsed.TotalSeconds;
        }

        if (Input.IsKeyPressed(Keys.R))
            Score = 0;
    }

    public void AddEnergy(int amount)
    {
        Score += amount;
    }

    public void ApplyHazardPenalty(int amount)
    {
        Score = MathUtil.Clamp(Score - amount, 0, ScoreToWin);
    }

    public bool HasEnoughEnergy()
    {
        return Score >= ScoreToWin;
    }
}
