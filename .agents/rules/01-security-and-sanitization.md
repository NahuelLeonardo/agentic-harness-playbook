# Rule 01: Security Fail-Closed & Zero-Secret Hygiene

1. Never hardcode credentials, API tokens, private IP addresses, or internal user paths inside source code, SQL scripts, or documentation. Always read secrets from environment variables and document placeholders in `.env.example`.
2. Treat all LLM-generated SQL or code paths touching analytical databases as untrusted input: require read-only sessions, AST validation, and server-side RLS/CLS enforcement.
3. Never edit files outside the active role's exclusive ownership scope defined in `AGENTS.md` and `config/ownership_matrix.json`.
