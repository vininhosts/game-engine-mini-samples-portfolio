# Circuit Courier: Game Engine Mini-Samples + Asset QA

A compact game-development portfolio project for digital-asset workflow review. It includes a playable Godot 4.x top-down collection prototype, smaller samples for Defold, Solar2D, Panda3D, and Stride, custom SVG game assets, data-driven balance settings, and a Python QA tool that validates asset references and simple game-balance constraints.

## Game concept

Guide a small courier ship through an arena, collect all energy pickups, avoid hazards, and reach the green delivery gate. The prototype is intentionally small, but it demonstrates core game-development tasks: scene composition, GDScript movement, signals, spawning, UI updates, input mapping, asset organization, and validation tooling.

## What is included

- Godot project file: `project.godot`
- Main scene and reusable scenes in `scenes/`
- GDScript gameplay code in `scripts/`
- Custom SVG sprites in `assets/sprites/`
- Multi-engine samples in `engines/`
- Asset and balance manifest in `data/asset_manifest.json`
- Engine sample manifest in `data/engine_samples.json`
- Python QA CLI for checking asset files, scene references, required tags, duplicate IDs, and balance constraints
- Pytest tests for the QA workflow

## Engine samples

- Godot: playable project with scenes, GDScript, input actions, spawning, signals, and HUD.
- Defold: Lua script sample with `game.project`, bootstrap collection, input binding, and update loop.
- Solar2D: Lua prototype with display objects, keyboard input, collision checks, and HUD text.
- Panda3D: Python `ShowBase` prototype with task updates, keyboard events, scene graph cards, and HUD text.
- Stride: C# script pack using `SyncScript`, entity transforms, input, pickups, hazards, and delivery-gate logic.

## Run in Godot

1. Open Godot 4.x.
2. Import this folder as a project.
3. Open `scenes/main.tscn`.
4. Press Play.

Controls:

- Move: WASD or arrow keys
- Restart: R

## Validate assets

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest
godot-asset-qa data/asset_manifest.json --project-root . --output examples/asset_qa_report.json
```

The test suite also validates that the multi-engine samples listed in `data/engine_samples.json` exist and are nonempty. See `examples/engine_sample_report.json` for the generated multi-engine sample report.

## Example report snippet

See `examples/asset_qa_report.json` for a complete generated report.

```json
{
  "game": "Circuit Courier",
  "engine": "Godot 4.x",
  "asset_count": 4,
  "summary_issues": []
}
```

## Why this is relevant

Game-development asset work often involves more than making a scene run. Teams also need clear asset manifests, consistent references, stable balance values, and quick checks before a dataset or prototype is handed off. This repo shows a small Godot game, cross-engine starter samples, and the kind of QA tooling that helps refine digital assets for AI and game-production workflows.

## References

- Godot GDScript exported properties: https://docs.godotengine.org/en/4.4/tutorials/scripting/gdscript/gdscript_exports.html
- Godot project export docs: https://docs.godotengine.org/en/4.4/tutorials/export/index.html
- Defold scripts manual: https://defold.com/manuals/script/
- Defold building blocks: https://defold.com/manuals/building-blocks/
- Solar2D configuration settings: https://docs.coronalabs.com/guide/basics/configSettings/
- Panda3D ShowBase manual: https://docs.panda3d.org/1.9/python/programming/showbase
- Stride scripts manual: https://doc.stride3d.net/latest/en/manual/scripts/index.html
