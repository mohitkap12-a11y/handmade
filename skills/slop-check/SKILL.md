---
name: slop-check
description: Fast anti-slop and UX check of only the current changes (git diff) before committing - generic visuals and copy, missing feedback/undo/states, accessibility misses, CLI etiquette. Use after building UI, pages, emails or CLI output.
argument-hint: "[base-ref]"
---

# /slop-check — check the diff, fix the obvious

Base: `$ARGUMENTS` (default: uncommitted changes plus commits not in `main`).

1. Get the changed user-facing files: `git diff --name-only <base>` plus `git diff --name-only` and untracked files (`git ls-files --others --exclude-standard`). Keep UI, copy, web, CLI, email and docs files.
2. Run the scanner on changed lines only:
   `python3 "${CLAUDE_SKILL_DIR}/../handmade/scripts/ux_scan.py" . --diff <base> --json`
3. Read every changed hunk yourself and check it against the `handmade` skill's `core/anti-slop.md`, `core/ai-tells.md`, `core/interaction-feedback.md` §2/§4, `core/states-and-copy.md`, and DESIGN.md if present. Look especially for:
   - banned phrases, emoji-as-icons, default gradients, fake stats or testimonials, placeholder copy
   - the newer AI look: one tell is a question, three on a page is a finding. Respect "Kept on purpose" in DESIGN.md
   - `transition: all`, ease-in, movement with no reduced-motion rule
   - async handlers without pending, re-entry guard or error UI; destructive actions without undo or confirm
   - missing empty, loading or error states for new views
   - icon-only controls without accessible names; hard-coded colors or fonts
   - CLI: errors on stdout, exit 0 on failure, color without TTY or `NO_COLOR` checks
4. Output a compact list: `[P#] file:line — problem → fix`. If nothing is found, say "No slop found in N changed files", plus one sentence on what you checked.
5. Fix P0/P1 items immediately if the user asked you to build the change. Otherwise ask before fixing. Never touch unchanged code.
