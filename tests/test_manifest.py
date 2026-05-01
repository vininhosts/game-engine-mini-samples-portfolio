from pathlib import Path

from godot_arcade_asset_qa import (
    build_engine_sample_report,
    build_manifest_report,
    load_engine_samples,
    load_manifest,
)


def test_manifest_report_is_clean_for_project_assets():
    root = Path(__file__).parents[1]
    manifest = load_manifest(root / "data" / "asset_manifest.json")

    report = build_manifest_report(manifest, project_root=root)

    assert report["game"] == "Circuit Courier"
    assert report["asset_count"] == 4
    assert report["summary_issues"] == []
    assert report["asset_tags"]["player"] == 1
    assert report["balance_issues"] == []


def test_manifest_report_flags_balance_problems():
    root = Path(__file__).parents[1]
    manifest = load_manifest(root / "data" / "asset_manifest.json")
    manifest["balance"] = dict(manifest["balance"], pickup_count=2, hazard_count=8, score_to_win=4)

    report = build_manifest_report(manifest, project_root=root)

    assert "too_few_pickups" in report["balance_issues"]
    assert "score_to_win_exceeds_pickups" in report["balance_issues"]
    assert "hazard_density_too_high" in report["balance_issues"]


def test_engine_samples_are_present_and_nonempty():
    root = Path(__file__).parents[1]
    config = load_engine_samples(root / "data" / "engine_samples.json")

    report = build_engine_sample_report(config, project_root=root)

    assert report["sample_count"] == 5
    assert report["engines"] == ["Godot", "Defold", "Solar2D", "Panda3D", "Stride"]
    assert report["summary_issues"] == []
