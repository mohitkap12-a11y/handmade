---
name: ux-audit
description: Full UX audit of the repository (or given paths) by a fresh-eyes auditor agent, optionally verified by running the product. Produces a prioritized P0-P3 report, a comparable score with --score, and offers to fix.
argument-hint: "[paths | diff [base]] [--verify] [--score]"
disable-model-invocation: true
---

# /ux-audit

Arguments: $ARGUMENTS

1. Work out the scope: given paths; `diff [base]` (changed files vs base, default `main`, falling back to `master` or `HEAD~1`); or the whole repo.
2. Run the scanner for a quick lead list:
   `python3 "${CLAUDE_SKILL_DIR}/../handmade/scripts/ux_scan.py" . --json` (add `--diff <base>` for diff scope). Keep the JSON short; don't paste it all to the user.
3. **Delegate the review to the `ux-auditor` agent** (it has fresh context, so it doesn't grade its own work). Pass it the scope, the scanner JSON path or summary, and the DESIGN.md location if one exists. Ask for the full report.
4. If `--verify` was given, or the audit touched visual or CLI output and the environment can run the product, also delegate to the `ux-verifier` agent and merge its evidence into the report.
5. With `--score`, work out the score as `${CLAUDE_SKILL_DIR}/../handmade/references/core/scoring.md` says, and state what was read, run and skipped.
6. Present the report (P0 first) and ask which issues to fix: **all P0+P1**, pick by ID, or review only. Then fix with `/handmade:ux-polish` behavior: smallest diffs, re-verify each.
