"""Unit tests for harness validation, file-ownership guardrails, and 4-phase stage gates."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR))

from scripts.check_agent_ownership import check_ownership
from scripts.check_stage_gates import check_walkthrough_gates
from scripts.validate_harness import validate_harness


class TestAgenticHarness(unittest.TestCase):
    def test_repository_harness_validates_cleanly(self) -> None:
        errors = validate_harness(ROOT_DIR)
        self.assertEqual(errors, [], f"Unexpected harness errors: {errors}")

    def test_ownership_guardrail_allows_owned_files_and_blocks_foreign_files(self) -> None:
        ok, violations = check_ownership(
            "sql-dw-engine",
            ["sql/02_silver_views.sql", "etl/templates/loader.py", "config/sql_catalog.json"],
        )
        self.assertTrue(ok)
        self.assertEqual(violations, [])

        ok_bad, violations_bad = check_ownership(
            "sql-dw-engine",
            ["frontend/src/App.tsx", "src/core/auth.py"],
        )
        self.assertFalse(ok_bad)
        self.assertEqual(len(violations_bad), 2)

    def test_architect_auditor_cannot_edit_production_code(self) -> None:
        ok_docs, _ = check_ownership("architect-auditor", ["docs/adr/003-new.md", "AGENTS.md"])
        self.assertTrue(ok_docs)

        ok_code, _ = check_ownership("architect-auditor", ["src/core/api.py"])
        self.assertFalse(ok_code)

    def test_validator_detects_overlapping_role_ownership(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".agents" / "skills" / "demo").mkdir(parents=True)
            (root / ".agents" / "skills" / "demo" / "SKILL.md").write_text(
                "---\nname: demo\ndescription: demo skill\n---\n# Demo\n",
                encoding="utf-8",
            )
            (root / ".agents" / "rules").mkdir(parents=True)
            (root / ".agents" / "rules" / "01.md").write_text("# Rule\nKeep safe.\n", encoding="utf-8")
            (root / "config").mkdir(parents=True)
            (root / "config" / "ownership_matrix.json").write_text(
                json.dumps(
                    {
                        "roles": {
                            "role-a": {"owned_globs": ["src/**"]},
                            "role-b": {"owned_globs": ["src/core/**"]},
                        }
                    }
                ),
                encoding="utf-8",
            )
            errors = validate_harness(root)
            self.assertTrue(any("Ownership overlap" in e for e in errors))

    def test_etl_4_phase_walkthrough_gates_pass_and_detect_open_gates(self) -> None:
        ok, errors = check_walkthrough_gates(ROOT_DIR / "examples" / "etl-4-phase-walkthrough")
        self.assertTrue(ok, f"Unexpected stage-gate errors: {errors}")

        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "01_discovery.md").write_text("- [x] Done\n", encoding="utf-8")
            (d / "02_build.md").write_text("- [ ] Still pending\n", encoding="utf-8")
            ok_bad, errs_bad = check_walkthrough_gates(d)
            self.assertFalse(ok_bad)
            self.assertTrue(any("unchecked" in e for e in errs_bad))
            self.assertTrue(any("03_" in e for e in errs_bad))


if __name__ == "__main__":
    unittest.main()
