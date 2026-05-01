"""Validate a Godot asset manifest and project references."""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class ManifestOptions:
    required_tags: tuple[str, ...] = ("player", "collectible", "objective")
    min_pickups: int = 3
    max_hazard_ratio: float = 1.25


def load_manifest(path: str | Path) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def _res_to_path(root: Path, res_path: str) -> Path:
    if not res_path.startswith("res://"):
        raise ValueError(f"Godot resource path must start with res://, got {res_path}.")
    return root / res_path.removeprefix("res://")


def _referenced_resources(root: Path) -> set[str]:
    resources: set[str] = set()
    for file_path in list((root / "scenes").glob("*.tscn")) + list((root / "scripts").glob("*.gd")):
        text = file_path.read_text(encoding="utf-8")
        for chunk in text.split('"'):
            if chunk.startswith("res://"):
                resources.add(chunk)
    return resources


def build_manifest_report(
    manifest: dict[str, Any],
    *,
    project_root: str | Path,
    options: ManifestOptions | None = None,
) -> dict[str, Any]:
    options = options or ManifestOptions()
    root = Path(project_root)
    assets = manifest.get("assets", [])
    balance = manifest.get("balance", {})
    referenced = _referenced_resources(root)

    ids = [asset.get("id", "") for asset in assets]
    duplicate_ids = sorted(asset_id for asset_id, count in Counter(ids).items() if asset_id and count > 1)
    tag_counter: Counter[str] = Counter(tag for asset in assets for tag in asset.get("tags", []))
    report_assets: list[dict[str, Any]] = []
    summary_issues: set[str] = set()

    for asset in assets:
        issues: list[str] = []
        asset_path = asset.get("path", "")
        scene_path = asset.get("scene", "")

        for key in ("id", "type", "path", "scene", "tags"):
            if key not in asset or asset[key] in ("", None, []):
                issues.append(f"missing_{key}")

        if asset_path:
            try:
                if not _res_to_path(root, asset_path).exists():
                    issues.append("missing_asset_file")
            except ValueError:
                issues.append("invalid_asset_path")
        if scene_path:
            try:
                if not _res_to_path(root, scene_path).exists():
                    issues.append("missing_scene_file")
            except ValueError:
                issues.append("invalid_scene_path")
        if asset_path and asset_path not in referenced:
            issues.append("asset_not_referenced_by_scene_or_script")
        if scene_path and scene_path not in referenced and scene_path != "res://scenes/main.tscn":
            issues.append("scene_not_referenced_by_scene_or_script")

        summary_issues.update(issues)
        report_assets.append(
            {
                "id": asset.get("id"),
                "type": asset.get("type"),
                "path": asset_path,
                "scene": scene_path,
                "tags": asset.get("tags", []),
                "issues": issues,
            }
        )

    missing_tags = [tag for tag in options.required_tags if tag_counter[tag] == 0]
    if missing_tags:
        summary_issues.add("missing_required_asset_tags")
    if duplicate_ids:
        summary_issues.add("duplicate_asset_ids")

    pickup_count = int(balance.get("pickup_count", 0))
    hazard_count = int(balance.get("hazard_count", 0))
    score_to_win = int(balance.get("score_to_win", 0))
    balance_issues: list[str] = []
    if pickup_count < options.min_pickups:
        balance_issues.append("too_few_pickups")
    if score_to_win > pickup_count:
        balance_issues.append("score_to_win_exceeds_pickups")
    if pickup_count and hazard_count / pickup_count > options.max_hazard_ratio:
        balance_issues.append("hazard_density_too_high")
    summary_issues.update(balance_issues)

    return {
        "game": manifest.get("game"),
        "engine": manifest.get("engine"),
        "asset_count": len(assets),
        "asset_tags": dict(sorted(tag_counter.items())),
        "duplicate_asset_ids": duplicate_ids,
        "missing_required_tags": missing_tags,
        "referenced_resource_count": len(referenced),
        "balance": balance,
        "balance_issues": balance_issues,
        "assets": report_assets,
        "summary_issues": sorted(summary_issues),
    }
