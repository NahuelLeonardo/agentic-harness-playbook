# ADR-002: Modular On-Demand Skills & Context Hygiene

- **Status:** Accepted
- **Context:** Placing every engineering standard, SQL rule, DAX checklist, and deployment script inside one massive system prompt degrades reasoning quality, increases token latency, and causes models to overlook critical instructions.

## Decision

1. **Keep Always-On Rules Minimal (`.agents/rules/`):**
   - Only universal invariants (security fail-closed, zero leaked secrets, mandatory verification before reporting completion) live in always-on rule files.
2. **Package Specialized Workflows as On-Demand Skills (`.agents/skills/<name>/SKILL.md`):**
   - Each skill declares a short YAML frontmatter (`name`, `description`) so agents load the full procedure only when a task matches that domain.
3. **Enforce Session Handoffs (`templates/session-handoff-template.md`):**
   - Long-running conversations close cleanly with a structured handoff artifact rather than accumulating stale tool logs indefinitely.

## Consequences

- **Positive:** Higher instruction adherence, reusable domain procedures across projects, and predictable context window usage.
- **Trade-off:** Requires keeping skill descriptions crisp and testing skill metadata in CI (`scripts/validate_harness.py`).
