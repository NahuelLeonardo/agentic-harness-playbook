<div align="right">
  <strong>English</strong> | <a href="./README.es.md">Español</a>
</div>

# Agentic Harness Playbook — Multi-Agent Governance, Skills & Delivery Workflows

A practical reference harness for running **multiple AI coding agents** on Data Warehouse, Power BI, and Full-Stack repositories without file collisions, context drift, or unverified changes.

Beyond static rules, this playbook documents **how real analytical delivery is phased with AI agents**:
- **ETL 4-Phase Gated Workflow:** separating **Discovery -> Pipeline Build -> Controlled Dumps & Reconciliation -> Final Business Stitching** with explicit Go/No-Go gates.
- **Enterprise Power BI Scaling:** isolating **one dedicated chat per dashboard / business area** (avoiding cross-domain context pollution) while following a structured 4-stage flow inside each chat.
- **Fail-Closed Harness Guardrails:** exclusive file ownership (`AGENTS.md` + `ownership_matrix.json`), modular on-demand `SKILL.md` modules, and CLI verification scripts.

![AI Engineering](https://img.shields.io/badge/AI%20Engineering-Multi--Agent%20Harness-1D4ED8)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![Governance](https://img.shields.io/badge/Governance-Fail--Closed%20Ownership%20%2B%20Stage%20Gates-047857)
![License](https://img.shields.io/badge/License-MIT-blue)

> **Note:** All roles, paths, and walkthrough examples belong to the synthetic **NovaRetail** demo ecosystem. No proprietary company rules, systems, or credentials are included.

---

## Multi-Agent Operating Model

```mermaid
flowchart TB
    ARCH["Role 0: Architect & Auditor<br/>(Read-Only Codebase + Docs/Work Orders)"]

    ARCH -->|"Work Order #1<br/>(Disjoint Files)"| CORE["Role 1: Platform Core & Security<br/>(src/core/, deploy/, docker/)"]
    ARCH -->|"Work Order #2<br/>(4-Phase ETL Flow)"| SQL["Role 2: SQL & DW Engine<br/>(etl/, sql/, config/sql_*)"]
    ARCH -->|"Conformed Gold Marts"| BI["Role 3: BI Dashboards<br/>(1 Isolated Chat per Dashboard/Area)"]
    ARCH -->|"Work Order #3<br/>(Disjoint Files)"| UI["Role 4: Frontend & UX<br/>(frontend/src/)"]

    CORE --> GATE["Guardrails & Verification<br/>(check_agent_ownership.py + check_stage_gates.py)"]
    SQL --> GATE
    BI --> GATE
    UI --> GATE
```

---

## Core Delivery Playbooks (`workflows/` & `examples/`)

1. **[ETL 4-Phase Agent Workflow](./workflows/etl-4-phase-agent-workflow.md):**
   - **Phase 1 — Discovery:** Source DDLs, `.graphml`, true business PK, incremental cursor, quality risks (zero ETL code written yet).
   - **Phase 2 — Pipeline Build:** Extractor (Bash `COPY` / Python Parquet / API / SharePoint), Bronze raw DDL, Silver deduplication views.
   - **Phase 3 — Controlled Dumps & Reconciliation:** Test dumps/backfills (`volcados`), Source vs. Bronze vs. Silver count/sum reconciliation, and double-run idempotency proof.
   - **Phase 4 — Final Business Stitching:** Gold business marts, cross-domain joins, lineage regeneration, and BI handoff.
   - **Worked Example:** See all 4 completed stage artifacts in [`examples/etl-4-phase-walkthrough/`](./examples/etl-4-phase-walkthrough/).
2. **[Power BI Chat-per-Dashboard Workflow](./workflows/powerbi-chat-per-dashboard-workflow.md):**
   - Explains why large multi-area BI teams isolate **one agent chat per dashboard/area** over shared PostgreSQL Gold marts, running **KPI Scope -> Star Schema & Query Folding -> SQL-vs-DAX Audit -> Business Polish & Metric Catalog** inside each chat.

---

## Repository Structure

```text
agentic-harness-playbook/
├── AGENTS.md                                           # Master multi-agent directive (NovaRetail)
├── config/
│   └── ownership_matrix.json                           # Disjoint file ownership globs per role
├── .agents/
│   ├── rules/
│   │   ├── 01-security-and-sanitization.md             # Compact always-on security rules
│   │   └── 02-verification-before-done.md              # Mandatory verification gate
│   └── skills/
│       ├── dw-etl-lineage-architect/SKILL.md           # 4-phase gated ETL & lineage skill
│       ├── bi-semantic-reviewer/SKILL.md               # Per-dashboard Power BI & DAX review skill
│       └── work-order-coordinator/SKILL.md             # Read-only architect -> Work Orders skill
├── workflows/
│   ├── etl-4-phase-agent-workflow.md                   # Discovery -> Build -> Dumps -> Stitching
│   └── powerbi-chat-per-dashboard-workflow.md          # 1 chat per dashboard + 4 internal stages
├── examples/
│   └── etl-4-phase-walkthrough/
│       ├── 01_discovery_brief.md
│       ├── 02_build_work_order.md
│       ├── 03_volcado_reconciliation.md
│       └── 04_business_stitching_signoff.md
├── templates/
│   ├── work-order-template.md
│   └── session-handoff-template.md
├── docs/
│   └── adr/
│       ├── 001-file-ownership-multi-agent-matrix.md
│       └── 002-modular-skills-and-context-hygiene.md
├── scripts/
│   ├── validate_harness.py                             # Validates YAML skills, rules & zero overlap
│   ├── check_agent_ownership.py                        # Fail-closed CLI checking edited file scope
│   └── check_stage_gates.py                            # Verifies 4-phase artifacts & closed Go/No-Go gates
└── tests/
    └── test_harness.py
```

---

## Quick Start

```bash
# 1. Validate SKILL.md frontmatter, always-on rules, and disjoint role ownership
python scripts/validate_harness.py

# 2. Validate that the 4-phase ETL walkthrough satisfies every Go/No-Go gate
python scripts/check_stage_gates.py examples/etl-4-phase-walkthrough

# 3. Verify file-ownership guardrails (pass vs. fail-closed block)
python scripts/check_agent_ownership.py --role sql-dw-engine --files sql/02_silver_views.sql etl/loader.py
python scripts/check_agent_ownership.py --role sql-dw-engine --files frontend/src/App.tsx

# 4. Run automated unit tests
python tests/test_harness.py -v
```
