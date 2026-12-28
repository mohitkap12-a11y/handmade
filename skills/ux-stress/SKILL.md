---
name: ux-stress
description: Break a screen with worst-case but legal data - long names, empty lists, huge numbers, missing images, other languages, narrow and wide windows - then report and fix what fails. Use before shipping lists, tables, cards, forms, profiles or dashboards, and for "text overflows" or "layout breaks".
argument-hint: "[screen or component] [--fix]"
---

# /ux-stress

Target: $ARGUMENTS

1. Load `${CLAUDE_SKILL_DIR}/../handmade/references/core/stress-data.md`.
2. Map every value on the screen to its source and its real limit (schema, API type, database column, input `maxlength`). Quote where you found the limit.
3. Build three data sets (typical, empty, worst) and a development-only way to switch them. Never write to real data.
4. Look at it: web at 320, 390, 768 and 1280 px, desktop at the smallest and largest window, terminal at 60 and 200 columns, iOS and Android at the largest text size. For the web, `python3 "${CLAUDE_SKILL_DIR}/../handmade/scripts/render_check.py" <url> --stress` does a first pass.
5. Report by harm: Broken, Misleading, Ugly. Each with the field, the value, where, and how it should give way.
6. With `--fix`, or after a yes, fix them with wrapping, truncation or clamping as the guide says, and run the same values again.
