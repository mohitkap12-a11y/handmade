---
name: ux-prototype
description: Build two or three working versions of a screen, page or interaction that differ on purpose, put them behind a switcher, and help the user choose. Use for "show me options", "try a few versions" or when a design question can't be settled in words.
argument-hint: "<screen or interaction> [number of versions]"
disable-model-invocation: true
---

# /ux-prototype: choose by looking

Build: $ARGUMENTS

1. For the look of a whole page, use `/handmade:ux-page` instead: one finished page tells the owner more than three sketches. Prototypes are for structure, interaction and flow.
2. Write the question the prototype answers in one line. If a rule in the `handmade` skill already answers it, say so and stop.
3. Name the axis each version differs on (structure, density, interaction, tone). Versions that differ only in colour are one version. Default to three, never more than four.
4. Build them with the project's own components, fonts and data shapes, in a clearly temporary place (`prototype/`, a dev-only route, or SwiftUI previews). Use the typical and worst sets from `${CLAUDE_SKILL_DIR}/../handmade/references/core/stress-data.md`.
5. Add a small switcher (keys 1 to 3, and visible buttons) that keeps the state between versions. It never ships.
6. Everything a person would press works, including a slow and a failed path. Nothing calls a real service.
7. Bring all versions to the same finish before anyone sees them. If one isn't worth finishing, drop it.
8. Show screenshots at phone and desktop width when you can. Say for each version what it is good at and what it costs. Give your pick.
9. When they choose: build the real one properly, delete the others and the switcher, and record the decision in `DESIGN.md`.
