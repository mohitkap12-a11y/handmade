# AGENTS.md — Handmade

Instructions for coding agents that read AGENTS.md (Codex, Cursor, Gemini CLI, OpenCode, Amp, and others).

When you build, change or review anything a user sees or types into (app screens, menu bar apps, web pages, dashboards, AI features, emails, charts, CLI commands, help text, errors, TUIs), follow the Handmade skill:

1. Read `skills/handmade/SKILL.md` and follow its steps.
2. Read the project's `DESIGN.md` if one exists. If not, create one from `skills/handmade/templates/DESIGN.md`, asking the user what you can't infer.
3. Load only the references for the surfaces you're working on (the routing table is in SKILL.md).
4. Before finishing, check your changes against `skills/handmade/references/review-checklist.md` and run:
   `python3 skills/handmade/scripts/ux_scan.py . --diff`
   For web pages, also measure the result: `python3 skills/handmade/scripts/render_check.py <folder or address>`
5. For a narrower job, follow the matching file in `skills/`: `ux-direct` (find a direction), `ux-redesign`, `ux-tune` (bolder, calmer, simpler), `ux-motion`, `ux-stress` (worst-case data), `ux-copy`, `ux-system` (tokens and components), `ux-learn` (remember a correction).
6. For a full review, use the prompt in `agents/ux-auditor.md`, ideally in a fresh session or as a subagent, so you don't review your own work with the same context.

If you vendor this repo into another project (for example under `.handmade/`), adjust the paths above.
