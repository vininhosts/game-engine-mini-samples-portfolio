extends Node2D

const PICKUP_SCENE := preload("res://scenes/pickup.tscn")
const HAZARD_SCENE := preload("res://scenes/hazard.tscn")

@export var pickup_count: int = 8
@export var hazard_count: int = 6
@export var score_to_win: int = 8
@export var arena_bounds := Rect2(Vector2(80, 86), Vector2(800, 360))

@onready var player: CharacterBody2D = $Player
@onready var pickups: Node2D = $Pickups
@onready var hazards: Node2D = $Hazards
@onready var goal: Area2D = $Goal
@onready var score_label: Label = $UI/ScoreLabel
@onready var status_label: Label = $UI/StatusLabel

var score := 0
var active := true
var rng := RandomNumberGenerator.new()

func _ready() -> void:
	rng.seed = 20260501
	player.add_to_group("player")
	goal.reached.connect(_on_goal_reached)
	_spawn_pickups()
	_spawn_hazards()
	_update_hud()

func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("restart"):
		get_tree().reload_current_scene()

func _spawn_pickups() -> void:
	for index in range(pickup_count):
		var pickup := PICKUP_SCENE.instantiate()
		pickup.name = "EnergyPickup%02d" % index
		pickup.global_position = _random_point()
		pickup.collected.connect(_on_pickup_collected)
		pickups.add_child(pickup)

func _spawn_hazards() -> void:
	for index in range(hazard_count):
		var hazard := HAZARD_SCENE.instantiate()
		hazard.name = "Hazard%02d" % index
		hazard.global_position = _random_point()
		hazard.triggered.connect(_on_hazard_triggered)
		hazards.add_child(hazard)

func _random_point() -> Vector2:
	return Vector2(
		rng.randf_range(arena_bounds.position.x, arena_bounds.end.x),
		rng.randf_range(arena_bounds.position.y, arena_bounds.end.y)
	)

func _on_pickup_collected(points: int) -> void:
	if not active:
		return
	score += points
	_update_hud()

func _on_hazard_triggered(penalty: int) -> void:
	if not active:
		return
	score = max(score - penalty, 0)
	status_label.text = "Hazard hit. R to reset."
	_update_hud()

func _on_goal_reached() -> void:
	if score >= score_to_win:
		active = false
		status_label.text = "Delivery complete. R to run again."
	else:
		status_label.text = "Collect %d more energy." % (score_to_win - score)

func _update_hud() -> void:
	score_label.text = "Energy %d/%d" % [score, score_to_win]
