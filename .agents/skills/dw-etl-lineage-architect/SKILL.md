---
name: dw-etl-lineage-architect
description: Execute gated 4-phase ETL delivery with AI agents: Discovery -> Pipeline Build -> Controlled Dumps & Reconciliation -> Final Business Stitching & Lineage.
---

# DW ETL & Lineage Architect Skill

Use this skill when onboarding a new source system, building an incremental ETL script, running controlled backfills, or stitching final Gold business marts. Follow `workflows/etl-4-phase-agent-workflow.md` strictly — never skip phases or mix discovery with final business logic in a single prompt.

## Mandatory 4-Phase Procedure

1. **Phase 1 — Discovery (`01_discovery_brief.md`):**
   - Inspect source DDLs, `.graphml` diagrams, and sample `SELECT` rows.
   - Confirm natural business primary keys, incremental cursor (`updated_at` / ID), date semantics, and data quality hazards.
   - Stop at Gate 1 until the Discovery Brief is confirmed.
2. **Phase 2 — Pipeline Build (`02_build_work_order.md`):**
   - High-volume RDBMS bulk extract -> Bash streaming CSV + PostgreSQL `COPY` into staging + atomic `ON CONFLICT` upsert.
   - Chunked RDBMS / REST API / Spreadsheet -> Python extractor landing partitioned Parquet (`dt=YYYY-MM-DD`) + schema gate + quarantine.
   - Implement Bronze (raw + `_batch_id`, `_source_system`, `_ingested_at`) and Silver (`ROW_NUMBER()` dedup + explicit casting).
3. **Phase 3 — Controlled Dumps & Reconciliation (`03_volcado_reconciliation.md`):**
   - Run controlled test dumps / historical backfills (`volcados`).
   - Reconcile Source vs. Bronze vs. Silver counts, distinct keys, and numeric control totals.
   - Prove idempotency with a second consecutive run (zero duplicates, watermark preserved).
4. **Phase 4 — Final Business Stitching (`04_business_stitching_signoff.md`):**
   - Join validated Silver entities into conformed Gold marts enforcing business definitions.
   - Update lineage metadata, regenerate Markdown/Mermaid lineage docs, and hand off the Gold schema contract to the corresponding Power BI dashboard chat.
