# AGENTS.md — Handmade

Instructions for coding agents that read AGENTS.md (Codex, Cursor, Gemini CLI, OpenCode, Amp, and others).

When you build, change or review anything a user sees or types into (app screens, menu bar apps, web pages, emails, charts, CLI commands, help text, errors, TUIs), follow the Handmade skill:

1. Read `skills/handmade/SKILL.md` and follow its steps.
2. Read the project's `DESIGN.md` if one exists. If not, create one from `skills/handmade/templates/DESIGN.md`, asking the user what you can't infer.
3. Load only the references for the surfaces you're working on (the routing table is in SKILL.md).
4. Before finishing, check your changes against `skills/handmade/references/review-checklist.md` and run:
   `python3 skills/handmade/scripts/ux_scan.py . --diff`
5. For a full review, use the prompt in `agents/ux-auditor.md`, ideally in a fresh session or as a subagent, so you don't review your own work with the same context.

If you vendor this repo into another project (for example under `.handmade/`), adjust the paths above.
