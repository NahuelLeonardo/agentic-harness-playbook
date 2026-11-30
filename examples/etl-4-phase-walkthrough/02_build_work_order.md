# Phase 2 — Build Work Order: `pl_wms_inventory` (NovaRetail)

- **Workflow:** `workflows/etl-4-phase-agent-workflow.md`
- **Stage:** `02-build`
- **Assigned Role:** `sql-dw-engine`
- **Input Reference:** `01_discovery_brief.md`

---

## 1. Implementation Scope

- Implement chunked incremental extraction in `etl/templates/python/rdbms_incremental_etl.py` landing partitioned Parquet (`dt=YYYY-MM-DD`).
- Create `bronze.raw_wms_inventory` with `_batch_id`, `_source_system`, and `_ingested_at`.
- Create `silver.vw_inventory_clean` enforcing explicit casting, `ROW_NUMBER()` deduplication over `(store_code, sku_code, snapshot_date)`, and `is_dead_stock` flag.

## 2. File Ownership Boundary

- **Allowed:** `etl/**`, `sql/**`, `config/sql_*.json`
- **Forbidden:** `src/core/**`, `model/**`, `frontend/**`

## 3. Phase 2 Go/No-Go Gate

- [x] Extractor, Bronze DDL, and Silver view implemented inside owned paths
- [x] Ownership guardrail verified via `scripts/check_agent_ownership.py`
- [x] Unit tests and syntax checks pass with zero hardcoded secrets
