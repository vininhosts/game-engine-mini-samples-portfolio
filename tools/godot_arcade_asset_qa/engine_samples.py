"""Validate presence of the multi-engine game-development samples."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def load_engine_samples(path: str | Path) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def build_engine_sample_report(config: dict[str, Any], *, project_root: str | Path) -> dict[str, Any]:
    root = Path(project_root)
    samples = config.get("samples", [])
    entries: list[dict[str, Any]] = []
    summary_issues: set[str] = set()

    for sample in samples:
        required_files = [sample.get("entry_file", ""), *sample.get("core_files", [])]
        missing_files = [path for path in required_files if not (root / path).exists()]
        empty_files = [
            path
            for path in required_files
            if (root / path).exists() and not (root / path).read_text(encoding="utf-8").strip()
        ]
        issues: list[str] = []
        if missing_files:
            issues.append("missing_sample_files")
        if empty_files:
            issues.append("empty_sample_files")
        if len(sample.get("concepts", [])) < 3:
            issues.append("thin_concept_coverage")
        summary_issues.update(issues)

        entries.append(
            {
                "engine": sample.get("engine"),
                "language": sample.get("language"),
                "entry_file": sample.get("entry_file"),
                "file_count": len(required_files),
                "missing_files": missing_files,
                "empty_files": empty_files,
                "concepts": sample.get("concepts", []),
                "issues": issues,
            }
        )

    return {
        "portfolio": config.get("portfolio"),
        "sample_count": len(samples),
        "engines": [entry["engine"] for entry in entries],
        "samples": entries,
        "summary_issues": sorted(summary_issues),
    }
