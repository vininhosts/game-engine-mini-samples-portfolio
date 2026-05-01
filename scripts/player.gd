extends CharacterBody2D

@export var speed: float = 260.0
@export var play_bounds := Rect2(Vector2(32, 32), Vector2(896, 476))

func _physics_process(_delta: float) -> void:
	var direction := Input.get_vector("move_left", "move_right", "move_up", "move_down")
	velocity = direction * speed
	move_and_slide()
	global_position = global_position.clamp(play_bounds.position, play_bounds.position + play_bounds.size)
