# Power BI Agentic Workflow — One Dedicated Chat per Dashboard

In large organizations with dozens of dashboards across Finance, Supply Chain, Operations, Retail, and HR, running all Power BI work inside a single agent session rapidly causes **context cross-contamination** (conflicting KPI definitions, wrong table names, and bloated history).

## Scaling Pattern: Isolation by Dashboard / Business Area

```mermaid
flowchart TB
    GOLD["PostgreSQL Gold Marts<br/>(Single Source of Truth)"]
    GOLD --> C1["Chat A: Executive Sales Dashboard<br/>(Isolated Context)"]
    GOLD --> C2["Chat B: Inventory & Dead Stock Dashboard<br/>(Isolated Context)"]
    GOLD --> C3["Chat C: Finance & Targets Dashboard<br/>(Isolated Context)"]
    GOLD --> C4["Chat D: Supply Chain Fulfillment Dashboard<br/>(Isolated Context)"]
```

- **Why one chat per dashboard:** Each dashboard owns its own KPI glossary, target audience, visual layout, and RLS scope. Isolating one chat per dashboard (or per business area) keeps context laser-focused and prevents an agent working on Finance from accidentally reusing Supply Chain assumptions.
- **Shared Contract:** All dashboard chats consume conformed **Gold Marts** from the Data Warehouse rather than writing ad-hoc transformations against raw operational tables.

---

## 4-Stage Execution Flow Inside Each Dashboard Chat

Even inside a single dedicated dashboard chat, work progresses in four ordered stages to avoid broken models and unverified DAX:

```mermaid
flowchart LR
    S1["1. KPI Scope & Grain<br/>(Business Questions + RLS)"] --> S2["2. Model & Query Folding<br/>(Star Schema TMDL + M)"]
    S2 --> S3["3. SQL vs DAX Audit<br/>(Totals Match + BPA Linter)"]
    S3 --> S4["4. Business Polish<br/>(Edge Cases + Metric Catalog)"]
```

1. **Stage 1 — KPI Scope & Grain Alignment:**
   - Confirm exact business questions, expected granularity (daily transactions vs. monthly targets vs. periodic stock snapshots), and RLS rules for that area.
2. **Stage 2 — Semantic Modeling & Query Folding:**
   - Connect to Gold views using Query-Folding-safe Power Query (M) parameters.
   - Enforce unidirectional `1:*` Star Schema relationships and place all measures in `_Measures` display folders.
3. **Stage 3 — Numeric Reconciliation & BPA Check:**
   - Reconcile key DAX totals directly against SQL Gold ground-truth queries.
   - Run static Best Practice checks (`DIVIDE()`, `VAR` caching, no bidirectional filters, `USERPRINCIPALNAME()` RLS validation).
4. **Stage 4 — Business Polish & Documentation:**
   - Verify edge cases (blank periods, YoY comparability, zero denominators) and regenerate the dashboard's `METRIC_CATALOG.md` before closing or compacting the chat.
