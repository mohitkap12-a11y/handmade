---
name: ux-redesign
description: Redesign an existing page, site or screen without losing anything that worked - inventory first, agree the depth (polish, restyle or rebuild), build, then prove every link, claim and behaviour survived. Use for "redesign", "redo this page", "make this look better".
argument-hint: "<page, site or screen> [polish | restyle | rebuild]"
disable-model-invocation: true
---

# /ux-redesign

Target: $ARGUMENTS

1. **Inventory.** List every page, link target, claim, form, image, meta tag, analytics hook and anchor in scope, marked keep, change or ask. Save it as `.handmade/redesign/inventory.md`.
2. **Before.** Run the scanner and, for web, `python3 "${CLAUDE_SKILL_DIR}/../handmade/scripts/render_check.py" <dir or url> --out .handmade/redesign/before`. Keep the numbers and pictures.
3. **Depth.** Agree polish, restyle or rebuild, using the table in `${CLAUDE_SKILL_DIR}/../handmade/references/design/direction.md`. If the request doesn't say, propose one and why.
4. **Direction.** For polish, stay inside the current look. For a restyle, do `/handmade:ux-direct` first. For a rebuild, write the kept facts to a plain list, then have a new agent that hasn't seen the old page make the new one with `/handmade:ux-page`, starting from an empty folder.
5. **Build** in the existing stack. Facts and wording marked keep stay word for word. Addresses people may have linked to keep working.
6. **Review.** Before the owner sees a restyle or rebuild, a new `ux-critic` agent judges its screenshots mixed with references, as `design/direction.md` step 7 says.
7. **After.** Run the same checks at the same widths. Compare against the inventory line by line, and fix whatever went missing.
8. **Report:** before and after pictures, what changed, what was removed on purpose, numbers measured the same way on both sides, and what the owner still has to decide. If a number got worse, lead with it.
