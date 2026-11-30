---
name: bi-semantic-reviewer
description: Guide and audit isolated per-dashboard Power BI chats across KPI scope, Star Schema TMDL modeling, SQL-vs-DAX reconciliation, and RLS/CLS governance.
---

# BI Semantic & DAX Reviewer Skill

Use this skill inside a dedicated **per-dashboard Power BI chat** (following `workflows/powerbi-chat-per-dashboard-workflow.md`) to keep business-area context isolated while enforcing Tabular engineering standards.

## 4-Stage Review Checklist (Inside Each Dashboard Chat)

1. **KPI Scope & Grain:**
   - Confirm target business questions, granularity differences (daily sales vs. monthly targets vs. periodic stock snapshots), and RLS scope for this specific area.
2. **Dimensional Modeling & Query Folding:**
   - Enforce strict Star Schema (no fact-to-fact joins, no bidirectional analytical relationships unless justified in an ADR).
   - Verify Power Query (M) connects to conformed Gold marts preserving Query Folding.
3. **Numeric Audit & DAX Performance:**
   - Reconcile core DAX totals directly against PostgreSQL Gold SQL queries.
   - Require `VAR` caching, `DIVIDE()` for safe ratios, display folders, `formatString`, and `///` descriptions.
   - Verify dynamic RLS uses `USERPRINCIPALNAME()` and sensitive columns remain restricted.
4. **Business Polish & Documentation:**
   - Validate edge cases (blank periods, YoY comparability, dead stock rules) and regenerate `METRIC_CATALOG.md` before compacting or handing off the chat.
