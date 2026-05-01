extends Area2D

signal triggered

@export var penalty: int = 1
@export var spin_speed: float = 2.4

func _ready() -> void:
	body_entered.connect(_on_body_entered)

func _process(delta: float) -> void:
	rotation += spin_speed * delta

func _on_body_entered(body: Node2D) -> void:
	if body.is_in_group("player"):
		triggered.emit(penalty)
