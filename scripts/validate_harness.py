"""Static validator for the Agentic Harness (.agents/skills, .agents/rules, ownership_matrix.json).

Checks:
1. Every skill in `.agents/skills/*/SKILL.md` has valid YAML frontmatter (`name`, `description`).
2. Every always-on rule in `.agents/rules/*.md` is concise (<= 60 lines) to protect context window.
3. No two roles in `config/ownership_matrix.json` claim identical or directly overlapping root prefixes.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]


def _parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    meta: dict[str, str] = {}
    for line in parts[1].splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta


def _glob_prefix(pattern: str) -> str:
    return pattern.replace("\\", "/").split("*", 1)[0].rstrip("/")


def validate_harness(root_dir: Path = ROOT_DIR) -> list[str]:
    errors: list[str] = []

    # 1. Validate modular skills
    skills_dir = root_dir / ".agents" / "skills"
    skill_files = sorted(skills_dir.glob("*/SKILL.md"))
    if not skill_files:
        errors.append("No SKILL.md files found under .agents/skills/.")
    for sf in skill_files:
        meta = _parse_frontmatter(sf.read_text(encoding="utf-8"))
        if not meta.get("name"):
            errors.append(f"{sf.relative_to(root_dir)}: missing frontmatter 'name'.")
        if not meta.get("description"):
            errors.append(f"{sf.relative_to(root_dir)}: missing frontmatter 'description'.")

    # 2. Validate compact always-on rules
    rules_dir = root_dir / ".agents" / "rules"
    rule_files = sorted(rules_dir.glob("*.md"))
    if not rule_files:
        errors.append("No rule files found under .agents/rules/.")
    for rf in rule_files:
        lines = rf.read_text(encoding="utf-8").splitlines()
        if not lines:
            errors.append(f"{rf.relative_to(root_dir)}: empty rule file.")
        elif len(lines) > 60:
            errors.append(
                f"{rf.relative_to(root_dir)}: exceeds 60 lines ({len(lines)}); move detail into a SKILL.md."
            )

    # 3. Validate disjoint ownership matrix across roles
    matrix_path = root_dir / "config" / "ownership_matrix.json"
    if not matrix_path.exists():
        errors.append("Missing config/ownership_matrix.json.")
        return errors

    matrix = json.loads(matrix_path.read_text(encoding="utf-8"))
    roles: dict = matrix.get("roles", {})
    seen_prefixes: list[tuple[str, str, str]] = []  # (role_id, raw_glob, prefix)

    for role_id, cfg in roles.items():
        for glob_pat in cfg.get("owned_globs", []):
            prefix = _glob_prefix(glob_pat)
            for other_role, other_glob, other_prefix in seen_prefixes:
                if other_role == role_id:
                    continue
                if glob_pat == other_glob or (
                    prefix
                    and other_prefix
                    and (
                        prefix == other_prefix
                        or prefix.startswith(other_prefix + "/")
                        or other_prefix.startswith(prefix + "/")
                    )
                ):
                    errors.append(
                        f"Ownership overlap between '{role_id}' ({glob_pat}) and '{other_role}' ({other_glob})."
                    )
            seen_prefixes.append((role_id, glob_pat, prefix))

    return errors


if __name__ == "__main__":
    issues = validate_harness()
    if issues:
        print(f"[FAIL] Harness validation found {len(issues)} issue(s):")
        for err in issues:
            print(f"  - {err}")
        sys.exit(1)
    print("[OK] Agentic harness validated cleanly (skills, rules, and disjoint ownership matrix).")
