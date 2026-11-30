"""Verify that a 4-phase agentic ETL walkthrough contains all stage artifacts and closed Go/No-Go gates.

Usage:
    python scripts/check_stage_gates.py examples/etl-4-phase-walkthrough
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
REQUIRED_PREFIXES = ("01_", "02_", "03_", "04_")


def check_walkthrough_gates(walkthrough_dir: Path) -> tuple[bool, list[str]]:
    errors: list[str] = []
    if not walkthrough_dir.exists() or not walkthrough_dir.is_dir():
        return False, [f"Walkthrough directory does not exist: {walkthrough_dir}"]

    md_files = sorted(walkthrough_dir.glob("*.md"))
    for prefix in REQUIRED_PREFIXES:
        matches = [f for f in md_files if f.name.startswith(prefix)]
        if not matches:
            errors.append(f"Missing required stage artifact starting with '{prefix}'.")
            continue

        stage_file = matches[0]
        text = stage_file.read_text(encoding="utf-8")
        checked = sum(1 for line in text.splitlines() if line.strip().startswith(("- [x] ", "- [X] ")))
        unchecked = [
            line.strip()
            for line in text.splitlines()
            if line.strip().startswith("- [ ] ")
        ]
        if checked == 0:
            errors.append(f"{stage_file.name}: no completed Go/No-Go gate checkboxes (`- [x]`) found.")
        if unchecked:
            errors.append(
                f"{stage_file.name}: {len(unchecked)} unchecked Go/No-Go gate item(s) remain open."
            )

    return len(errors) == 0, errors


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate 4-phase workflow artifacts and Go/No-Go gates.")
    parser.add_argument(
        "walkthrough_dir",
        type=Path,
        nargs="?",
        default=ROOT_DIR / "examples" / "etl-4-phase-walkthrough",
    )
    args = parser.parse_args()

    ok, errors = check_walkthrough_gates(args.walkthrough_dir)
    if not ok:
        print(f"[BLOCKED] Stage-gate verification failed for {args.walkthrough_dir}:")
        for err in errors:
            print(f"  - {err}")
        sys.exit(1)
    print(f"[OK] All 4 workflow phases and Go/No-Go gates passed in {args.walkthrough_dir}.")


if __name__ == "__main__":
    main()
