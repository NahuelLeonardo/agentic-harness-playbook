# ADR-001: Exclusive File Ownership Matrix for Multi-Agent Execution

- **Status:** Accepted
- **Context:** Running multiple AI agent sessions on the same codebase without clear boundaries leads to conflicting edits on shared files, duplicate helper implementations, and silent regressions across backend, SQL, and frontend layers.

## Decision

1. **Partition Repository by Disjoint File Globs (`config/ownership_matrix.json`):**
   - Each specialized role owns an exclusive set of paths documented in `AGENTS.md` and enforced programmatically via `scripts/check_agent_ownership.py`.
2. **Isolate Coordination from Execution (`architect-auditor`):**
   - Cross-cutting reviews, architecture planning, and Work Order authoring happen in a read-only coordinator session that cannot modify runtime code directly.
3. **Fail-Closed CI / Hook Guardrail:**
   - `scripts/validate_harness.py` verifies at configuration time that no two roles claim overlapping ownership globs.

## Consequences

- **Positive:** Safe parallel agent execution, cleaner Git diffs, deterministic responsibilities, and lower review burden.
- **Trade-off:** Cross-module changes require breaking work into sequential or explicitly scoped Work Orders.
