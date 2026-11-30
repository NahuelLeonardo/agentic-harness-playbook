# Rule 02: Mandatory Verification Before Done

1. Never claim a change works based on static reading alone. Run the targeted unit tests, linters, or CLI checks after the final edit.
2. When modifying files under a multi-agent role, execute `scripts/check_agent_ownership.py --role <role> --files <changed_files>` to prove boundary compliance.
3. Report exact verification results (commands run and pass/fail counts) in the final handoff summary.
