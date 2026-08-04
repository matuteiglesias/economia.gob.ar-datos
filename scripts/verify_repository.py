#!/usr/bin/env python3
"""Check repository/workflow path consistency without network access."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
workflow = ROOT / ".github" / "workflows" / "update-dataset.yml"

if not workflow.is_file():
    print("ERROR: missing update workflow", file=sys.stderr)
    raise SystemExit(1)

text = workflow.read_text(encoding="utf-8")
failures: list[str] = []

expected_scripts = [f"{number:02d}_{name}.py" for number, name in [
    (1, "get_links"),
    (2, "download"),
    (3, "extract_zip"),
    (4, "extract_sqlite"),
    (5, "export_csv"),
]]

for script in expected_scripts:
    root_path = ROOT / script
    scripts_path = ROOT / "scripts" / script
    if f"python {script}" in text and not root_path.is_file():
        failures.append(
            f"workflow calls missing root file {script}; available={scripts_path.relative_to(ROOT)}"
        )

if "config/sources.json" in text and not (ROOT / "config" / "sources.json").is_file():
    alternatives = [path.relative_to(ROOT) for path in ROOT.glob("**/config/sources.json")]
    failures.append(
        "workflow references missing config/sources.json; "
        f"available={alternatives or 'none'}"
    )

if failures:
    for failure in failures:
        print(f"ERROR: {failure}", file=sys.stderr)
    raise SystemExit(1)

print("repository paths and workflow references are consistent")
