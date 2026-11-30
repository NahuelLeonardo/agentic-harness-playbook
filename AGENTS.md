# AGENTS.md — Multi-Agent Operating Directive (NovaRetail Reference)

> Reference template showing how to coordinate specialized AI agent sessions on a shared Data + BI + Web repository without file collisions or context bloat.

---

## 1. Exclusive File-Ownership Matrix

Every agent role owns a strictly disjoint set of paths. **Rule:** No agent may edit files outside its assigned ownership scope unless explicitly authorized by a sequential Work Order from `architect-auditor`.

| Role ID | Scope | Exclusive Ownership (Allowed Paths) | Forbidden to Edit |
| :--- | :--- | :--- | :--- |
| `architect-auditor` | Global Architecture, Read-Only Audits & Work Orders | `docs/**`, `templates/**`, `AGENTS.md` | All application, ETL, SQL, and UI source code |
| `platform-core` | Core API, Auth/SSO, Router & Infrastructure | `src/core/**`, `deploy/**`, `Dockerfile`, `docker-compose*.yml` | `etl/**`, `sql/**`, `model/**`, `frontend/**` |
| `sql-dw-engine` | Data Warehouse SQL, Medallion Views & ETLs | `etl/**`, `sql/**`, `config/sql_*.json` | `src/core/**`, `model/**`, `frontend/**` |
| `bi-semantic-layer` | Power BI TMDL Model & DAX Pattern Library | `model/**`, `dax-patterns/**`, `power-query/**` | `src/core/**`, `etl/**`, `frontend/**` |
| `frontend-ui` | Web UI, Design System & Visual Components | `frontend/src/**`, `frontend/public/**` | `src/core/**`, `etl/**`, `sql/**`, `model/**` |

---

## 2. Parallelism & Context Hygiene Rules

- **Safe Parallelism:** Two agent sessions may run concurrently **only** when their owned paths in `config/ownership_matrix.json` have zero overlap.
- **Shared Files:** Cross-cutting configuration files (`docker-compose.yml`, root `App.tsx`, `AGENTS.md`) are updated sequentially via an explicit Work Order (`templates/work-order-template.md`).
- **Context Hygiene:**
  - Compact session history when working iteratively inside the same module.
  - Open a fresh session when switching modules or after closing a major milestone, passing a concise handoff summary (`templates/session-handoff-template.md`).
- **Verification Gate:** Every execution agent must run the relevant automated checks (`validate_harness.py`, unit tests, and `check_agent_ownership.py`) before reporting completion.
