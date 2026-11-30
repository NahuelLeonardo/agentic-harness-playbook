# Phase 3 — Controlled Dump & Reconciliation Report: `pl_wms_inventory`

- **Workflow:** `workflows/etl-4-phase-agent-workflow.md`
- **Stage:** `03-reconciliation`
- **Executed By:** `sql-dw-engine`

---

## 1. Dump Reconciliation Summary (Synthetic 2026-10-15 Slice)

| Check | Source Extract | Bronze (`raw_wms_inventory`) | Silver (`vw_inventory_clean`) | Status |
| :--- | :---: | :---: | :---: | :---: |
| Total Rows | 4 | 4 | 4 | Match |
| Distinct `(store_code, sku_code, snapshot_date)` | 4 | 4 | 4 | Match |
| Sum of `on_hand_units` | 250 | 250 | 250 | Match |
| Dead Stock Units (`days_without_sale >= 60`) | 50 | 50 | 50 | Match |

## 2. Idempotency & Watermark Verification

- **Run 1 (`initial`):** Extracted `4` rows -> Loaded `4` rows -> Watermark updated to `2026-10-15T06:03:00Z`.
- **Run 2 (`immediate rerun`):** Extracted `0` delta rows -> Loaded `0` rows -> Silver row count remained `4` (zero duplicates).

## 3. Phase 3 Go/No-Go Gate

- [x] Source vs. Bronze vs. Silver counts and sums reconciled
- [x] Quarantine / rejection handling verified
- [x] Double-run idempotency and watermark persistence proven
