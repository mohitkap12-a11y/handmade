---
name: ux-learn
description: Remember a design correction so it isn't repeated - turns the user's feedback into a dated rule in DESIGN.md, or into a scanner setting when it can be checked. Use when the user corrects a design choice, says "always", "never", "stop doing", or asks to remember a preference.
argument-hint: "[the correction]"
---

# /ux-learn

Correction: $ARGUMENTS

1. Find the correction in the user's own words or in how they edited your work. An edit counts only when the same thing was changed twice, or they said why.
2. Write one rule: what to do, where it applies, their words in quotes, the date. If they didn't give a reason, don't make one up. If it's unclear whether it applies everywhere or only here, ask.
3. If a rule like it exists, change that one. If it contradicts one, show both and ask which holds.
4. Prefer a check to a sentence. If the scanner can enforce it, use `.handmaderc.json` (`disable`, `keep`, `severity`), or a banned word in its `words` list.
5. Show the exact line and wait for a yes. Then add it under `## Learned` in `DESIGN.md`:
   `- 2026-12-27: No icons in the sidebar. "They all look the same to me." (sidebar only)`
6. Point out rules that no longer fit when you see them. Never remove one without asking.

Rules never switch off accessibility, undo or truthfulness.
