# Phase 1 — Discovery Brief: `pl_wms_inventory` (NovaRetail)

- **Workflow:** `workflows/etl-4-phase-agent-workflow.md`
- **Stage:** `01-discovery`
- **Author Role:** `architect-auditor`
- **Target Source:** Fictional SQL Server / MySQL WMS (`wms_inventory_snapshots`)

---

## 1. Schema & Key Findings

- **Natural Business Key:** `(store_code, sku_code, snapshot_date)` — surrogate `snapshot_id` is unique per export row.
- **Incremental Cursor:** `updated_at` (UTC ISO timestamp, indexed on source).
- **Date Semantics:** `snapshot_date` represents end-of-day stock closing date (semi-additive; never sum across multiple dates).

## 2. Identified Data Quality Risks

1. Late-arriving store syncs can re-emit rows for yesterday's `snapshot_date` -> requires idempotent `ON CONFLICT` upsert plus Silver `ROW_NUMBER()` deduplication.
2. Occasional negative `on_hand_units` adjustments on transit errors -> must be flagged or quarantined before Gold KPI computation.

## 3. Phase 1 Go/No-Go Gate

- [x] Source DDL and sample rows inspected
- [x] Business key and incremental cursor confirmed
- [x] Data quality hazards documented before writing ETL code
