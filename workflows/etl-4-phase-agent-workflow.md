# ETL 4-Phase Agentic Delivery Workflow

When building Data Warehouse pipelines with AI agents, asking a single prompt to "inspect the source, write the ETL, load history, and build the final business mart" almost always produces subtle bugs: wrong primary keys, silent duplicates, or broken business rules hidden behind passing syntax.

This workflow splits every ETL integration into **four explicit phases with Go/No-Go exit gates**.

```mermaid
flowchart LR
    P1["Phase 1: Discovery<br/>(DDL, PK, Cursor, Risks)"] -->|Gate 1: Brief Approved| P2["Phase 2: Pipeline Build<br/>(Extract, Staging, Bronze/Silver)"]
    P2 -->|Gate 2: Dry-Run & Lint Pass| P3["Phase 3: Dumps & Reconciliation<br/>(Backfill, Source vs DW Audit)"]
    P3 -->|Gate 3: Counts & Idempotency OK| P4["Phase 4: Business Stitching<br/>(Gold Marts, Rules, Lineage)"]
```

---

## Phase 1 — Initial Analysis & Discovery (`01_discovery_brief.md`)

**Goal:** Understand the operational source completely *before writing any ETL code*.

- Inspect source DDLs, `.graphml` diagrams, and sample `SELECT` outputs.
- Identify true business primary keys (including composite keys across multi-company systems).
- Determine the incremental cursor (`updated_at`, movement date, or monotonic ID) and date semantics (e.g., physical receipt date vs. order emission date).
- Flag data quality hazards: nullable keys, inconsistent encodings, late-arriving updates, or timezone shifts.
- **Exit Gate (Go/No-Go):** Written Discovery Brief reviewed and confirmed. Zero ETL code written during Phase 1.

---

## Phase 2 — Pipeline Construction (`02_build_work_order.md`)

**Goal:** Implement the ingestion script and technical Medallion layers cleanly within owned files.

- Select connector template based on volume and source type:
  - High-volume RDBMS -> Bash streaming CSV + PostgreSQL `COPY` + staging upsert.
  - Chunked RDBMS / REST API / SharePoint -> Python extractor -> partitioned Parquet/CSV + schema gate + quarantine.
- Implement Bronze table DDL (raw types + `_batch_id`, `_source_system`, `_ingested_at`) and Silver deduplication/casting views (`ROW_NUMBER()`).
- Wire structured JSON audit logs (`etl_run_audit`) and incremental cursor tracking (`etl_watermarks`).
- **Exit Gate (Go/No-Go):** Syntax checks (`bash -n`, unit tests), ownership guardrail pass (`check_agent_ownership.py`), and zero hardcoded credentials.

---

## Phase 3 — Controlled Dumps & Reconciliation (`03_volcado_reconciliation.md`)

**Goal:** Run real test dumps / historical backfills (`volcados`) and prove numerical accuracy before touching downstream business logic.

- Execute controlled historical window load (e.g., 7-day or 1-month slice) followed by a full backfill.
- Reconcile **Source vs. Bronze vs. Silver**:
  - Total row counts and distinct natural key counts.
  - Control totals (sum of units, sum of monetary amounts).
  - Quarantined row count and rejection reasons.
- Execute a **second consecutive run on the same window** to prove strict idempotency (zero duplicate rows, stable totals, watermark advances cleanly).
- **Exit Gate (Go/No-Go):** 100% numerical reconciliation within defined tolerance and proven idempotency on rerun.

---

## Phase 4 — Final Business Stitching (`04_business_stitching_signoff.md`)

**Goal:** Turn clean technical tables into trusted business marts and complete governance handoff.

- Join the validated Silver entity with adjacent domains (e.g., ERP sales + WMS stock + SharePoint targets) into conformed **Gold Marts**.
- Apply explicit business definitions (dead stock thresholds, fill rate formulas, fiscal calendar alignment).
- Validate edge cases directly against domain rules.
- Update the lineage manifest, regenerate Markdown/Mermaid lineage docs, and notify the target BI dashboard / semantic layer chat.
- **Exit Gate (Go/No-Go):** Business KPI sanity checks pass, lineage docs updated, and handoff note ready for BI consumers.
