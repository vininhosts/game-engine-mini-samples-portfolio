"""CLI for validating the Godot mini-game asset manifest."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .manifest import ManifestOptions, build_manifest_report, load_manifest


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate a Godot game asset manifest.")
    parser.add_argument("manifest", type=Path, help="Path to asset_manifest.json")
    parser.add_argument("--project-root", type=Path, default=Path("."), help="Godot project root")
    parser.add_argument("--min-pickups", type=int, default=3)
    parser.add_argument("--max-hazard-ratio", type=float, default=1.25)
    parser.add_argument("--output", "-o", type=Path, help="Write JSON report to this path")
    return parser.parse_args()


def main() -> int:
    args = _parse_args()
    report = build_manifest_report(
        load_manifest(args.manifest),
        project_root=args.project_root,
        options=ManifestOptions(min_pickups=args.min_pickups, max_hazard_ratio=args.max_hazard_ratio),
    )
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
