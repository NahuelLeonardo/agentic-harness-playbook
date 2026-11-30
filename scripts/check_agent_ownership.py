"""Fail-closed CLI guardrail verifying that an agent role only edited owned files.

Usage:
    python scripts/check_agent_ownership.py --role sql-dw-engine --files sql/02_silver_views.sql etl/loader.py
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
DEFAULT_MATRIX = ROOT_DIR / "config" / "ownership_matrix.json"


def glob_to_regex(pattern: str) -> re.Pattern[str]:
    """Convert a POSIX-style path glob supporting `**` and `*` into a strict regex."""
    normalized = pattern.replace("\\", "/").lstrip("./")
    parts: list[str] = []
    i = 0
    while i < len(normalized):
        if normalized[i : i + 3] == "**/":
            parts.append("(?:.*/)?")
            i += 3
        elif normalized[i : i + 2] == "**":
            parts.append(".*")
            i += 2
        elif normalized[i] == "*":
            parts.append("[^/]*")
            i += 1
        elif normalized[i] == "?":
            parts.append("[^/]")
            i += 1
        else:
            parts.append(re.escape(normalized[i]))
            i += 1
    return re.compile("^" + "".join(parts) + "$")


def is_file_owned_by_role(file_path: str, owned_globs: list[str]) -> bool:
    normalized = file_path.replace("\\", "/").lstrip("./")
    return any(glob_to_regex(pattern).match(normalized) for pattern in owned_globs)


def check_ownership(
    role_id: str,
    files: list[str],
    matrix_path: Path = DEFAULT_MATRIX,
) -> tuple[bool, list[str]]:
    """Return `(allowed, violations)` for the requested role and file list."""
    matrix = json.loads(matrix_path.read_text(encoding="utf-8"))
    roles: dict = matrix.get("roles", {})
    if role_id not in roles:
        return False, [f"Unknown role '{role_id}'. Valid roles: {sorted(roles.keys())}"]

    owned_globs: list[str] = roles[role_id].get("owned_globs", [])
    violations: list[str] = []
    for f in files:
        if not is_file_owned_by_role(f, owned_globs):
            violations.append(
                f"Role '{role_id}' is NOT authorized to edit '{f}' (allowed: {owned_globs})."
            )

    return len(violations) == 0, violations


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify agent file-ownership boundaries.")
    parser.add_argument("--role", required=True, help="Agent role ID defined in config/ownership_matrix.json")
    parser.add_argument("--files", nargs="+", required=True, help="Relative file paths modified by the agent")
    parser.add_argument("--matrix", type=Path, default=DEFAULT_MATRIX)
    args = parser.parse_args()

    allowed, violations = check_ownership(args.role, args.files, args.matrix)
    if not allowed:
        print("[BLOCKED] Agent file-ownership violation detected:")
        for v in violations:
            print(f"  - {v}")
        sys.exit(1)

    print(f"[OK] Role '{args.role}' is authorized for all {len(args.files)} file(s).")


if __name__ == "__main__":
    main()
