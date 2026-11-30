# Work Order — WO-YYYY-MM-DD-001

- **Issued By:** `architect-auditor`
- **Assigned Role:** `<role_id from AGENTS.md>`
- **Execution Mode:** `parallel-safe` | `sequential-required`
- **Dependencies:** None | `WO-...`

---

## 1. Objective

Clear, single-paragraph description of the problem to solve and expected outcome.

## 2. File Ownership Boundary

- **Allowed Paths (In Scope):**
  - `path/to/owned_file_1`
  - `path/to/owned_file_2`
- **Forbidden Paths (Out of Scope):**
  - Any file outside the assigned role in `config/ownership_matrix.json`

## 3. Acceptance Criteria

- [ ] Functional requirement 1
- [ ] Security / fail-closed guardrail check
- [ ] Zero regressions on existing unit tests

## 4. Required Verification Commands

```bash
python scripts/check_agent_ownership.py --role <role_id> --files <modified_files>
pytest -v
```
